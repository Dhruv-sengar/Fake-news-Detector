"""
Training script for fake news detection model.
Loads data, preprocesses text, trains classifier, and saves model artifacts.
"""

import argparse
import json
import os
import re
import string
from datetime import datetime
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split


class NewsClassifierTrainer:
    """Handles training and evaluation of fake news classifier."""

    def __init__(self, model_type="logistic_regression", random_state=42):
        """
        Initialize trainer.
        
        Args:
            model_type: Type of model to train ('logistic_regression' or 'random_forest')
            random_state: Random seed for reproducibility
        """
        self.model_type = model_type
        self.random_state = random_state
        self.vectorizer = None
        self.model = None
        self.metrics = {}

    def preprocess_text(self, text):
        """
        Preprocess text data.
        
        Args:
            text: Input text string
            
        Returns:
            Cleaned and preprocessed text
        """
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
        
        # Basic stopword removal (common English stopwords)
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

    def load_and_prepare_data(self, csv_path):
        """
        Load and prepare dataset.
        
        Args:
            csv_path: Path to CSV file with 'text' and 'label' columns
            
        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        print(f"Loading data from {csv_path}...")
        df = pd.read_csv(csv_path)
        
        # Validate required columns
        if 'text' not in df.columns or 'label' not in df.columns:
            raise ValueError("CSV must contain 'text' and 'label' columns")
        
        # Remove any missing values
        df = df.dropna(subset=['text', 'label'])
        
        print(f"Loaded {len(df)} samples")
        print(f"Label distribution:\n{df['label'].value_counts()}")
        
        # Preprocess text
        print("Preprocessing text...")
        df['cleaned_text'] = df['text'].apply(self.preprocess_text)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            df['cleaned_text'],
            df['label'],
            test_size=0.2,
            random_state=self.random_state,
            stratify=df['label']
        )
        
        print(f"Training samples: {len(X_train)}")
        print(f"Testing samples: {len(X_test)}")
        
        return X_train, X_test, y_train, y_test

    def vectorize_text(self, X_train, X_test):
        """
        Vectorize text using TF-IDF.
        
        Args:
            X_train: Training text data
            X_test: Testing text data
            
        Returns:
            Tuple of (X_train_vec, X_test_vec)
        """
        print("Vectorizing text with TF-IDF...")
        
        # Initialize TF-IDF vectorizer
        self.vectorizer = TfidfVectorizer(
            max_features=5000,  # Limit vocabulary size
            min_df=2,  # Ignore terms that appear in less than 2 documents
            max_df=0.8,  # Ignore terms that appear in more than 80% of documents
            ngram_range=(1, 2),  # Use unigrams and bigrams
            sublinear_tf=True  # Apply sublinear tf scaling
        )
        
        # Fit and transform training data
        X_train_vec = self.vectorizer.fit_transform(X_train)
        
        # Transform test data
        X_test_vec = self.vectorizer.transform(X_test)
        
        print(f"Vocabulary size: {len(self.vectorizer.vocabulary_)}")
        print(f"Training matrix shape: {X_train_vec.shape}")
        
        return X_train_vec, X_test_vec

    def train_model(self, X_train, y_train):
        """
        Train classification model.
        
        Args:
            X_train: Training features
            y_train: Training labels
        """
        print(f"Training {self.model_type} model...")
        
        if self.model_type == "logistic_regression":
            self.model = LogisticRegression(
                max_iter=1000,
                random_state=self.random_state,
                class_weight='balanced'  # Handle class imbalance
            )
        elif self.model_type == "random_forest":
            self.model = RandomForestClassifier(
                n_estimators=100,
                random_state=self.random_state,
                class_weight='balanced',
                max_depth=20,
                min_samples_split=5
            )
        else:
            raise ValueError(f"Unknown model type: {self.model_type}")
        
        self.model.fit(X_train, y_train)
        print("Model training complete!")

    def evaluate_model(self, X_test, y_test):
        """
        Evaluate model performance.
        
        Args:
            X_test: Test features
            y_test: Test labels
            
        Returns:
            Dictionary of evaluation metrics
        """
        print("Evaluating model...")
        
        # Make predictions
        y_pred = self.model.predict(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        
        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        
        # Classification report
        class_report = classification_report(y_test, y_pred, zero_division=0)
        
        self.metrics = {
            'accuracy': float(accuracy),
            'precision': float(precision),
            'recall': float(recall),
            'f1_score': float(f1),
            'confusion_matrix': cm.tolist(),
            'model_type': self.model_type,
            'timestamp': datetime.now().isoformat(),
            'vocabulary_size': len(self.vectorizer.vocabulary_)
        }
        
        # Print results
        print("\n" + "="*50)
        print("MODEL EVALUATION RESULTS")
        print("="*50)
        print(f"Accuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1 Score:  {f1:.4f}")
        print("\nConfusion Matrix:")
        print(cm)
        print("\nClassification Report:")
        print(class_report)
        print("="*50 + "\n")
        
        return self.metrics

    def save_artifacts(self, output_dir):
        """
        Save model, vectorizer, and metrics.
        
        Args:
            output_dir: Directory to save artifacts
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Save model
        model_path = output_path / 'model.joblib'
        joblib.dump(self.model, model_path)
        print(f"Model saved to {model_path}")
        
        # Save vectorizer
        vectorizer_path = output_path / 'vectorizer.joblib'
        joblib.dump(self.vectorizer, vectorizer_path)
        print(f"Vectorizer saved to {vectorizer_path}")
        
        # Save metrics
        metrics_path = output_path / 'metrics.json'
        with open(metrics_path, 'w') as f:
            json.dump(self.metrics, f, indent=2)
        print(f"Metrics saved to {metrics_path}")


def main():
    """Main training pipeline."""
    parser = argparse.ArgumentParser(description='Train fake news detection model')
    parser.add_argument(
        '--data',
        type=str,
        default='data/sample_news.csv',
        help='Path to CSV file with text and label columns'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='models',
        help='Output directory for model artifacts'
    )
    parser.add_argument(
        '--model',
        type=str,
        default='logistic_regression',
        choices=['logistic_regression', 'random_forest'],
        help='Type of model to train'
    )
    
    args = parser.parse_args()
    
    # Initialize trainer
    trainer = NewsClassifierTrainer(model_type=args.model)
    
    # Load and prepare data
    X_train, X_test, y_train, y_test = trainer.load_and_prepare_data(args.data)
    
    # Vectorize text
    X_train_vec, X_test_vec = trainer.vectorize_text(X_train, X_test)
    
    # Train model
    trainer.train_model(X_train_vec, y_train)
    
    # Evaluate model
    trainer.evaluate_model(X_test_vec, y_test)
    
    # Save artifacts
    trainer.save_artifacts(args.output)
    
    print("\n✅ Training pipeline completed successfully!")


if __name__ == "__main__":
    main()
