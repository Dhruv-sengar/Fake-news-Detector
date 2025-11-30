"""
Unit tests for the training module.
"""

import sys
from pathlib import Path
import tempfile
import pandas as pd
import pytest

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from data.load_and_train import NewsClassifierTrainer


class TestNewsClassifierTrainer:
    """Tests for NewsClassifierTrainer class."""

    @pytest.fixture
    def sample_data(self):
        """Create sample training data."""
        data = {
            'text': [
                'Scientists discover new planet',
                'Miracle cure found!!!',
                'Research shows exercise benefits',
                'You won\'t believe this trick!',
                'Study published in journal',
            ],
            'label': ['real', 'fake', 'real', 'fake', 'real']
        }
        return pd.DataFrame(data)

    @pytest.fixture
    def trainer(self):
        """Create trainer instance."""
        return NewsClassifierTrainer(model_type='logistic_regression')

    def test_preprocess_text(self, trainer):
        """Test text preprocessing."""
        text = "BREAKING: Scientists Discover NEW Planet!!!"
        processed = trainer.preprocess_text(text)
        
        # Should be lowercase
        assert processed.islower()
        # Should not contain punctuation
        assert '!' not in processed
        assert ':' not in processed

    def test_load_and_prepare_data(self, trainer, sample_data):
        """Test data loading and preparation."""
        # Save sample data to temp file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            sample_data.to_csv(f.name, index=False)
            temp_path = f.name
        
        try:
            X_train, X_test, y_train, y_test = trainer.load_and_prepare_data(temp_path)
            
            # Check that data was split
            assert len(X_train) > 0
            assert len(X_test) > 0
            assert len(y_train) > 0
            assert len(y_test) > 0
            
            # Check total samples
            total = len(X_train) + len(X_test)
            assert total == len(sample_data)
        finally:
            Path(temp_path).unlink()

    def test_vectorize_text(self, trainer, sample_data):
        """Test text vectorization."""
        # Prepare data
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            sample_data.to_csv(f.name, index=False)
            temp_path = f.name
        
        try:
            X_train, X_test, y_train, y_test = trainer.load_and_prepare_data(temp_path)
            X_train_vec, X_test_vec = trainer.vectorize_text(X_train, X_test)
            
            # Check vectorizer was created
            assert trainer.vectorizer is not None
            
            # Check shapes
            assert X_train_vec.shape[0] == len(X_train)
            assert X_test_vec.shape[0] == len(X_test)
            assert X_train_vec.shape[1] == X_test_vec.shape[1]
        finally:
            Path(temp_path).unlink()

    def test_train_model(self, trainer, sample_data):
        """Test model training."""
        # Prepare data
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            sample_data.to_csv(f.name, index=False)
            temp_path = f.name
        
        try:
            X_train, X_test, y_train, y_test = trainer.load_and_prepare_data(temp_path)
            X_train_vec, X_test_vec = trainer.vectorize_text(X_train, X_test)
            trainer.train_model(X_train_vec, y_train)
            
            # Check model was created
            assert trainer.model is not None
            
            # Check model can make predictions
            predictions = trainer.model.predict(X_test_vec)
            assert len(predictions) == len(X_test)
        finally:
            Path(temp_path).unlink()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
