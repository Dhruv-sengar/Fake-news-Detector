"""
FastAPI backend for fake news detection.
Provides endpoints for prediction, retraining, health checks, and metrics.
"""

import json
import os
import time
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Union

import joblib
import pandas as pd
import uvicorn
from fastapi import FastAPI, File, Header, HTTPException, Request, UploadFile, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

# Import training module
import sys
sys.path.append(str(Path(__file__).parent.parent / 'data'))
from load_and_train import NewsClassifierTrainer


# ============================================================================
# Configuration
# ============================================================================

MODEL_PATH = os.getenv('MODEL_PATH', '../models/model.joblib')
VECTORIZER_PATH = os.getenv('VECTORIZER_PATH', '../models/vectorizer.joblib')
API_KEY = os.getenv('API_KEY', 'changeme')
MODEL_VERSION = os.getenv('MODEL_VERSION', 'v1')


# ============================================================================
# Pydantic Models
# ============================================================================

class PredictionRequest(BaseModel):
    """Request model for single or batch prediction."""
    text: Optional[str] = Field(None, description="Single text to classify")
    texts: Optional[List[str]] = Field(None, description="Multiple texts to classify")
    
    class Config:
        json_schema_extra = {
            "example": {
                "text": "Scientists discover new planet that could support life"
            }
        }


class PredictionResult(BaseModel):
    """Result for a single prediction."""
    label: str = Field(..., description="Predicted label (real/fake)")
    score: float = Field(..., description="Confidence score (0-1)")
    probabilities: dict = Field(..., description="Probabilities for each class")


class PredictionResponse(BaseModel):
    """Response model for predictions."""
    predictions: List[PredictionResult]
    model_version: str
    timestamp: str
    processing_time_ms: float


class RetrainRequest(BaseModel):
    """Request model for retraining."""
    labeled_examples: Optional[List[dict]] = Field(
        None,
        description="List of {text, label} dictionaries"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "labeled_examples": [
                    {"text": "Breaking news about scientific discovery", "label": "real"},
                    {"text": "You won't believe this miracle cure!", "label": "fake"}
                ]
            }
        }


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    model_loaded: bool
    vectorizer_loaded: bool
    model_version: str
    timestamp: str


class MetricsResponse(BaseModel):
    """Metrics response."""
    accuracy: Optional[float] = None
    precision: Optional[float] = None
    recall: Optional[float] = None
    f1_score: Optional[float] = None
    model_type: Optional[str] = None
    vocabulary_size: Optional[int] = None
    last_updated: Optional[str] = None


# ============================================================================
# Initialize FastAPI App
# ============================================================================

# Rate limiter
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Fake News Detection API",
    description="API for detecting fake news using machine learning",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add rate limiter to app
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================================
# Global Variables
# ============================================================================

model = None
vectorizer = None
metrics = {}


# ============================================================================
# Helper Functions
# ============================================================================

def load_model_artifacts():
    """Load model and vectorizer from disk."""
    global model, vectorizer, metrics
    
    try:
        model_path = Path(MODEL_PATH)
        vectorizer_path = Path(VECTORIZER_PATH)
        
        if not model_path.exists():
            print(f"⚠️  Model not found at {model_path}")
            return False
        
        if not vectorizer_path.exists():
            print(f"⚠️  Vectorizer not found at {vectorizer_path}")
            return False
        
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        
        # Load metrics if available
        metrics_path = model_path.parent / 'metrics.json'
        if metrics_path.exists():
            with open(metrics_path, 'r') as f:
                metrics = json.load(f)
        
        print(f"✅ Model and vectorizer loaded successfully")
        return True
        
    except Exception as e:
        print(f"❌ Error loading model artifacts: {e}")
        return False


def preprocess_text(text: str) -> str:
    """Preprocess text using the same logic as training."""
    import re
    import string
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    
    # Remove user mentions and hashtags
    text = re.sub(r'\@\w+|\#', '', text)
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    # Basic stopword removal
    stopwords = {
        'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', 
        'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself',
        'she', 'her', 'hers', 'herself', 'it', 'its', 'itself', 'they', 'them',
        'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this',
        'that', 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been',
        'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing',
        'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until',
        'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between',
        'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to',
        'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again',
        'further', 'then', 'once'
    }
    
    words = text.split()
    words = [word for word in words if word not in stopwords]
    
    return ' '.join(words)


# ============================================================================
# Startup Event
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Load model on startup."""
    print("🚀 Starting Fake News Detection API...")
    load_model_artifacts()


# ============================================================================
# API Endpoints
# ============================================================================

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint."""
    return {
        "message": "Fake News Detection API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint.
    Returns the status of the API and whether models are loaded.
    """
    return HealthResponse(
        status="healthy" if model is not None and vectorizer is not None else "degraded",
        model_loaded=model is not None,
        vectorizer_loaded=vectorizer is not None,
        model_version=MODEL_VERSION,
        timestamp=datetime.now().isoformat()
    )


@app.get("/metrics", response_model=MetricsResponse, tags=["Metrics"])
async def get_metrics():
    """
    Get model performance metrics.
    Returns accuracy, precision, recall, F1 score, and other metadata.
    """
    if not metrics:
        return MetricsResponse()
    
    return MetricsResponse(
        accuracy=metrics.get('accuracy'),
        precision=metrics.get('precision'),
        recall=metrics.get('recall'),
        f1_score=metrics.get('f1_score'),
        model_type=metrics.get('model_type'),
        vocabulary_size=metrics.get('vocabulary_size'),
        last_updated=metrics.get('timestamp')
    )


@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
@limiter.limit("30/minute")
async def predict(request: Request, prediction_request: PredictionRequest):
    """
    Predict whether news text is real or fake.
    
    Accepts either a single text or multiple texts.
    Returns predictions with confidence scores.
    """
    start_time = time.time()
    
    # Check if model is loaded
    if model is None or vectorizer is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not loaded. Please train the model first."
        )
    
    # Prepare texts for prediction
    texts = []
    if prediction_request.text:
        texts = [prediction_request.text]
    elif prediction_request.texts:
        texts = prediction_request.texts
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Either 'text' or 'texts' must be provided"
        )
    
    # Validate input
    if not texts or all(not t.strip() for t in texts):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Text cannot be empty"
        )
    
    try:
        # Preprocess texts
        cleaned_texts = [preprocess_text(text) for text in texts]
        
        # Vectorize
        X = vectorizer.transform(cleaned_texts)
        
        # Predict
        predictions = model.predict(X)
        probabilities = model.predict_proba(X)
        
        # Get class labels
        classes = model.classes_
        
        # Format results
        results = []
        for pred, probs in zip(predictions, probabilities):
            prob_dict = {cls: float(prob) for cls, prob in zip(classes, probs)}
            max_prob = max(probs)
            
            results.append(PredictionResult(
                label=str(pred),
                score=float(max_prob),
                probabilities=prob_dict
            ))
        
        processing_time = (time.time() - start_time) * 1000
        
        return PredictionResponse(
            predictions=results,
            model_version=MODEL_VERSION,
            timestamp=datetime.now().isoformat(),
            processing_time_ms=round(processing_time, 2)
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Prediction error: {str(e)}"
        )


@app.post("/retrain", tags=["Training"])
@limiter.limit("5/hour")
async def retrain(
    request: Request,
    retrain_request: RetrainRequest = None,
    file: UploadFile = File(None),
    x_api_key: str = Header(None)
):
    """
    Retrain the model with new data.
    
    Protected endpoint requiring API key.
    Accepts either JSON labeled examples or CSV file upload.
    """
    # Verify API key
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    
    try:
        # Prepare training data
        temp_csv_path = Path("./data/retrain_temp.csv")
        
        if file:
            # Handle CSV upload
            contents = await file.read()
            temp_csv_path.write_bytes(contents)
            
        elif retrain_request and retrain_request.labeled_examples:
            # Handle JSON examples
            df = pd.DataFrame(retrain_request.labeled_examples)
            
            if 'text' not in df.columns or 'label' not in df.columns:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Examples must contain 'text' and 'label' fields"
                )
            
            df.to_csv(temp_csv_path, index=False)
            
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Either file or labeled_examples must be provided"
            )
        
        # Train new model
        trainer = NewsClassifierTrainer(model_type='logistic_regression')
        X_train, X_test, y_train, y_test = trainer.load_and_prepare_data(str(temp_csv_path))
        X_train_vec, X_test_vec = trainer.vectorize_text(X_train, X_test)
        trainer.train_model(X_train_vec, y_train)
        new_metrics = trainer.evaluate_model(X_test_vec, y_test)
        trainer.save_artifacts('./models')
        
        # Reload model artifacts
        load_model_artifacts()
        
        # Clean up temp file
        if temp_csv_path.exists():
            temp_csv_path.unlink()
        
        return {
            "message": "Model retrained successfully",
            "metrics": new_metrics,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Retraining error: {str(e)}"
        )


# ============================================================================
# Error Handlers
# ============================================================================

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Internal server error",
            "error": str(exc),
            "timestamp": datetime.now().isoformat()
        }
    )


# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
