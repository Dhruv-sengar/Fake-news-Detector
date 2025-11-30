"""
Unit tests for the fake news detection API.
"""

import json
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from app.main import app

client = TestClient(app)


class TestHealthEndpoint:
    """Tests for health check endpoint."""

    def test_health_check(self):
        """Test health endpoint returns correct structure."""
        response = client.get("/health")
        assert response.status_code == 200
        
        data = response.json()
        assert "status" in data
        assert "model_loaded" in data
        assert "vectorizer_loaded" in data
        assert "model_version" in data
        assert "timestamp" in data


class TestMetricsEndpoint:
    """Tests for metrics endpoint."""

    def test_metrics_endpoint(self):
        """Test metrics endpoint is accessible."""
        response = client.get("/metrics")
        assert response.status_code == 200
        
        data = response.json()
        # Metrics might be empty if model not trained yet
        assert isinstance(data, dict)


class TestPredictionEndpoint:
    """Tests for prediction endpoint."""

    def test_predict_with_text(self):
        """Test prediction with single text."""
        payload = {
            "text": "Scientists have discovered a new planet that could support life"
        }
        
        response = client.post("/predict", json=payload)
        
        # Might fail if model not loaded, which is expected
        if response.status_code == 200:
            data = response.json()
            assert "predictions" in data
            assert "model_version" in data
            assert "timestamp" in data
            assert "processing_time_ms" in data
            assert len(data["predictions"]) == 1
            
            prediction = data["predictions"][0]
            assert "label" in prediction
            assert "score" in prediction
            assert "probabilities" in prediction
        else:
            # Model not loaded - expected in test environment
            assert response.status_code == 503

    def test_predict_with_texts(self):
        """Test prediction with multiple texts."""
        payload = {
            "texts": [
                "Scientists discover new planet",
                "Miracle cure found!!!"
            ]
        }
        
        response = client.post("/predict", json=payload)
        
        if response.status_code == 200:
            data = response.json()
            assert len(data["predictions"]) == 2
        else:
            assert response.status_code == 503

    def test_predict_empty_text(self):
        """Test prediction with empty text returns error."""
        payload = {"text": ""}
        
        response = client.post("/predict", json=payload)
        assert response.status_code in [400, 503]

    def test_predict_no_input(self):
        """Test prediction without text or texts returns error."""
        payload = {}
        
        response = client.post("/predict", json=payload)
        assert response.status_code == 422  # Validation error


class TestRetrainEndpoint:
    """Tests for retrain endpoint."""

    def test_retrain_without_api_key(self):
        """Test retrain without API key returns 401."""
        payload = {
            "labeled_examples": [
                {"text": "Test news", "label": "real"}
            ]
        }
        
        response = client.post("/retrain", json=payload)
        assert response.status_code == 401

    def test_retrain_with_invalid_api_key(self):
        """Test retrain with invalid API key returns 401."""
        payload = {
            "labeled_examples": [
                {"text": "Test news", "label": "real"}
            ]
        }
        
        headers = {"x-api-key": "invalid_key"}
        response = client.post("/retrain", json=payload, headers=headers)
        assert response.status_code == 401


class TestRootEndpoint:
    """Tests for root endpoint."""

    def test_root(self):
        """Test root endpoint returns welcome message."""
        response = client.get("/")
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "docs" in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
