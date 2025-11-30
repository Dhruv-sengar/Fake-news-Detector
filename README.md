# 🔍 Fake News Detector

A production-ready full-stack web application for detecting fake news using machine learning. Built with React.js, FastAPI, and scikit-learn.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![React](https://img.shields.io/badge/react-18.2-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)

## ✨ Features

- **🤖 Machine Learning**: Logistic Regression classifier with TF-IDF vectorization
- **🎨 Modern UI**: Beautiful, responsive React interface with dark theme
- **⚡ Real-time Predictions**: Fast news classification with confidence scores
- **📊 Model Metrics**: Accuracy, precision, recall, and F1 score tracking
- **🔄 Retraining**: API endpoint to retrain model with new data
- **🐳 Docker Support**: Full Docker Compose setup for easy deployment
- **🧪 Testing**: Comprehensive test suite with pytest
- **🔒 Security**: API key protection, rate limiting, CORS configuration
- **📈 History**: Local storage of prediction history

## 🏗️ Architecture

```
news-detector/
├── app/                    # FastAPI backend
│   ├── main.py            # API endpoints and logic
│   └── requirements.txt   # Python dependencies
├── data/                   # Data and training scripts
│   ├── load_and_train.py  # Model training pipeline
│   └── sample_news.csv    # Sample dataset
├── frontend/              # React frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── App.jsx       # Main application
│   │   └── App.css       # Styles
│   └── nginx.conf        # Nginx configuration
├── models/                # Trained model artifacts
├── tests/                 # Test suite
├── .github/workflows/     # CI/CD pipelines
├── docker-compose.yml     # Docker orchestration
├── Dockerfile.backend     # Backend container
├── Dockerfile.frontend    # Frontend container
├── Makefile              # Convenience commands
└── README.md             # This file
```

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.11+ (for local development)
- Node.js 18+ (for local development)

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/news-detector.git
cd news-detector
```

### 2. Set Up Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env and set your API key
# API_KEY=your_secure_api_key_here
```

### 3. Train the Model

```bash
# Using Make
make train

# Or directly with Python
python data/load_and_train.py --data data/sample_news.csv --output models
```

This will:
- Load and preprocess the sample dataset
- Train a Logistic Regression classifier
- Save the model and vectorizer to `models/`
- Print evaluation metrics

### 4. Start the Application

```bash
# Build and start all services
docker-compose up --build

# Or using Make
make up
```

The application will be available at:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### 5. Stop the Application

```bash
docker-compose down

# Or using Make
make down
```

## 📖 Usage

### Web Interface

1. Open http://localhost:3000 in your browser
2. Enter or paste news text in the textarea
3. Click "Analyze News" to get a prediction
4. View results with confidence scores and probabilities
5. Check prediction history in the sidebar

### API Usage

#### Predict Single Text

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Scientists have discovered a new planet that could support life"
  }'
```

**Response:**
```json
{
  "predictions": [
    {
      "label": "real",
      "score": 0.92,
      "probabilities": {
        "real": 0.92,
        "fake": 0.08
      }
    }
  ],
  "model_version": "v1",
  "timestamp": "2025-11-29T21:00:00",
  "processing_time_ms": 45.2
}
```

#### Predict Multiple Texts

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "texts": [
      "Scientists discover new planet",
      "Miracle cure found!!!"
    ]
  }'
```

#### Health Check

```bash
curl http://localhost:8000/health
```

#### Get Model Metrics

```bash
curl http://localhost:8000/metrics
```

#### Retrain Model

```bash
curl -X POST "http://localhost:8000/retrain" \
  -H "Content-Type: application/json" \
  -H "x-api-key: your_api_key" \
  -d '{
    "labeled_examples": [
      {"text": "Breaking scientific discovery", "label": "real"},
      {"text": "You won'\''t believe this trick!", "label": "fake"}
    ]
  }'
```

## 🛠️ Development

### Local Development (Without Docker)

#### Backend

```bash
# Install dependencies
cd app
pip install -r requirements.txt

# Run development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Or using Make
make dev-backend
```

#### Frontend

```bash
# Install dependencies
cd frontend
npm install

# Run development server
npm run dev

# Or using Make
make dev-frontend
```

### Running Tests

```bash
# Install test dependencies
pip install -r tests/requirements.txt

# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=app --cov-report=html

# Or using Make
make test
```

### Linting

```bash
# Backend
pylint app/main.py data/load_and_train.py

# Frontend
cd frontend && npm run lint

# Or using Make
make lint
```

## 📊 Model Details

### Algorithm

- **Classifier**: Logistic Regression (with balanced class weights)
- **Vectorization**: TF-IDF (5000 max features, unigrams + bigrams)
- **Preprocessing**: Lowercase, punctuation removal, stopword filtering

### Training

The training pipeline (`data/load_and_train.py`):
1. Loads CSV data with `text` and `label` columns
2. Preprocesses text (lowercase, remove URLs, punctuation, stopwords)
3. Splits data 80/20 (train/test) with stratification
4. Vectorizes using TF-IDF
5. Trains Logistic Regression classifier
6. Evaluates on test set
7. Saves model, vectorizer, and metrics

### Performance

On the sample dataset:
- **Accuracy**: ~85-90%
- **Precision**: ~85-90%
- **Recall**: ~85-90%
- **F1 Score**: ~85-90%

*Note: Performance will vary based on dataset quality and size.*

### Alternative Models

To use Random Forest instead of Logistic Regression:

```bash
python data/load_and_train.py --data data/sample_news.csv --output models --model random_forest
```

## 🗂️ Dataset

### Sample Dataset

The included `data/sample_news.csv` contains 25 example news texts (real and fake) for demonstration.

### Using Your Own Dataset

1. Prepare a CSV file with columns: `text`, `label`
2. Labels should be: `real` or `fake`
3. Train the model:

```bash
python data/load_and_train.py --data path/to/your/dataset.csv --output models
```

### Public Datasets

For better performance, use larger public datasets:

- **Kaggle Fake News**: https://www.kaggle.com/c/fake-news/data
- **LIAR Dataset**: https://www.cs.ucsb.edu/~william/data/liar_dataset.zip
- **FakeNewsNet**: https://github.com/KaiDMML/FakeNewsNet

## 🔒 Security Considerations

### API Key Protection

- The `/retrain` endpoint requires an API key (set in `.env`)
- Never commit your `.env` file to version control
- Use strong, randomly generated API keys in production

### Rate Limiting

- Prediction endpoint: 30 requests/minute per IP
- Retrain endpoint: 5 requests/hour per IP
- Adjust limits in `app/main.py` as needed

### CORS Configuration

- Currently allows `localhost:3000` and `localhost:5173`
- Update `allow_origins` in `app/main.py` for production domains

### Data Privacy

- Avoid training on data containing PII (Personally Identifiable Information)
- Implement data retention policies
- Consider GDPR/privacy regulations

### Model Security

- Monitor for adversarial inputs
- Implement input validation and sanitization
- Track model drift and retrain periodically
- Version control your models

## 🐳 Docker Commands

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Remove volumes
docker-compose down -v

# Rebuild and restart
docker-compose up --build --force-recreate
```

## 📝 Makefile Commands

```bash
make help       # Show available commands
make install    # Install dependencies
make train      # Train the model
make up         # Start services
make down       # Stop services
make build      # Build Docker images
make test       # Run tests
make lint       # Run linters
make clean      # Clean generated files
make logs       # View logs
```

## 🧪 Testing

### Test Structure

```
tests/
├── test_api.py         # API endpoint tests
├── test_training.py    # Training pipeline tests
└── requirements.txt    # Test dependencies
```

### Running Specific Tests

```bash
# Test API only
pytest tests/test_api.py -v

# Test training only
pytest tests/test_training.py -v

# Test with coverage
pytest tests/ --cov=app --cov-report=html
```

## 🚨 Troubleshooting

### Model Not Found Error

```bash
# Train the model first
python data/load_and_train.py --data data/sample_news.csv --output models
```

### Port Already in Use

```bash
# Change ports in docker-compose.yml or stop conflicting services
docker-compose down
lsof -ti:8000 | xargs kill -9  # Kill process on port 8000
lsof -ti:3000 | xargs kill -9  # Kill process on port 3000
```

### Docker Build Fails

```bash
# Clean Docker cache
docker system prune -a
docker-compose build --no-cache
```

### Frontend Can't Connect to Backend

- Check that backend is running: `curl http://localhost:8000/health`
- Verify `VITE_API_URL` in `frontend/.env`
- Check CORS settings in `app/main.py`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- **Python**: Follow PEP 8, use Black formatter
- **JavaScript**: Follow Airbnb style guide, use ESLint
- **Commits**: Use conventional commits format

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **scikit-learn** for machine learning capabilities
- **FastAPI** for the excellent web framework
- **React** and **Vite** for the frontend
- **Docker** for containerization

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Built with ❤️ using React, FastAPI, and scikit-learn**
