import { useState, useEffect } from 'react';
import './App.css';
import PredictionForm from './components/PredictionForm';
import PredictionHistory from './components/PredictionHistory';
import RetrainForm from './components/RetrainForm';
import ModelInfo from './components/ModelInfo';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function App() {
  const [predictions, setPredictions] = useState([]);
  const [modelInfo, setModelInfo] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Load prediction history from localStorage on mount
  useEffect(() => {
    const savedPredictions = localStorage.getItem('predictionHistory');
    if (savedPredictions) {
      try {
        setPredictions(JSON.parse(savedPredictions));
      } catch (e) {
        console.error('Error loading prediction history:', e);
      }
    }

    // Fetch model info
    fetchModelInfo();
  }, []);

  // Save predictions to localStorage whenever they change
  useEffect(() => {
    if (predictions.length > 0) {
      localStorage.setItem('predictionHistory', JSON.stringify(predictions));
    }
  }, [predictions]);

  const fetchModelInfo = async () => {
    try {
      const [healthRes, metricsRes] = await Promise.all([
        fetch(`${API_BASE_URL}/health`),
        fetch(`${API_BASE_URL}/metrics`)
      ]);

      const health = await healthRes.json();
      const metrics = await metricsRes.json();

      setModelInfo({ ...health, ...metrics });
    } catch (err) {
      console.error('Error fetching model info:', err);
    }
  };

  const handlePredict = async (text) => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_BASE_URL}/predict`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Prediction failed');
      }

      const data = await response.json();

      // Add to prediction history
      const newPrediction = {
        id: Date.now(),
        text,
        result: data.predictions[0],
        timestamp: data.timestamp,
        modelVersion: data.model_version,
        processingTime: data.processing_time_ms,
      };

      setPredictions([newPrediction, ...predictions]);
      return newPrediction;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  const handleRetrain = async (apiKey, data) => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_BASE_URL}/retrain`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'x-api-key': apiKey,
        },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Retraining failed');
      }

      const result = await response.json();

      // Refresh model info
      await fetchModelInfo();

      return result;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  const clearHistory = () => {
    setPredictions([]);
    localStorage.removeItem('predictionHistory');
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <div className="logo-section">
            <svg className="logo-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M12 2L2 7L12 12L22 7L12 2Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
              <path d="M2 17L12 22L22 17" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
              <path d="M2 12L12 17L22 12" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
            <h1>Fake News Detector</h1>
          </div>
          <p className="subtitle">AI-Powered News Verification System</p>
        </div>
      </header>

      <main className="app-main">
        <div className="container">
          {error && (
            <div className="error-banner">
              <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                <path d="M12 8V12" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                <circle cx="12" cy="16" r="1" fill="currentColor" />
              </svg>
              <span>{error}</span>
              <button onClick={() => setError(null)} className="close-btn">×</button>
            </div>
          )}

          <div className="grid">
            <div className="main-column">
              <PredictionForm onPredict={handlePredict} loading={loading} />
              <PredictionHistory predictions={predictions} onClear={clearHistory} />
            </div>

            <div className="sidebar-column">
              <ModelInfo modelInfo={modelInfo} />
              <RetrainForm onRetrain={handleRetrain} loading={loading} />
            </div>
          </div>
        </div>
      </main>

      <footer className="app-footer">
        <p>© 2025 Fake News Detector | Built with React, FastAPI & scikit-learn</p>
      </footer>
    </div>
  );
}

export default App;
