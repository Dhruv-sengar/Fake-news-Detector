# Example API Requests for News Detector

## Health Check
curl http://localhost:8000/health

## Get Model Metrics
curl http://localhost:8000/metrics

## Predict Single News Text
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Scientists have discovered a new planet in a nearby solar system that could potentially support life"
  }'

## Predict Multiple News Texts
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "texts": [
      "Scientists discover new planet that could support life",
      "BREAKING: Aliens have landed in New York City!!!",
      "New study shows regular exercise reduces heart disease risk"
    ]
  }'

## Example Real News
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "The Federal Reserve announced today that it will maintain current interest rates following its monthly meeting. Economic indicators show moderate growth in the manufacturing sector."
  }'

## Example Fake News
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "SHOCKING: Doctors discover miracle cure that pharmaceutical companies dont want you to know about! Click here to learn the one weird trick!"
  }'

## Retrain Model (requires API key)
curl -X POST "http://localhost:8000/retrain" \
  -H "Content-Type: application/json" \
  -H "x-api-key: changeme" \
  -d '{
    "labeled_examples": [
      {"text": "Breaking scientific discovery published in peer-reviewed journal", "label": "real"},
      {"text": "You wont believe what this celebrity said! Doctors hate this trick!", "label": "fake"},
      {"text": "Local government announces new infrastructure project with detailed budget", "label": "real"},
      {"text": "URGENT: Drinking this one ingredient will make you immortal!!!", "label": "fake"}
    ]
  }'

## Expected Response Format for Prediction
# {
#   "predictions": [
#     {
#       "label": "real",
#       "score": 0.92,
#       "probabilities": {
#         "real": 0.92,
#         "fake": 0.08
#       }
#     }
#   ],
#   "model_version": "v1",
#   "timestamp": "2025-11-29T21:00:00.000000",
#   "processing_time_ms": 45.2
# }

## Expected Response Format for Health Check
# {
#   "status": "healthy",
#   "model_loaded": true,
#   "vectorizer_loaded": true,
#   "model_version": "v1",
#   "timestamp": "2025-11-29T21:00:00.000000"
# }

## Expected Response Format for Metrics
# {
#   "accuracy": 0.85,
#   "precision": 0.87,
#   "recall": 0.83,
#   "f1_score": 0.85,
#   "model_type": "logistic_regression",
#   "vocabulary_size": 5000,
#   "last_updated": "2025-11-29T21:00:00.000000"
# }
