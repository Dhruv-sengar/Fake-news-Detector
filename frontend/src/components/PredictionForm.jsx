import { useState } from 'react';
import './PredictionForm.css';

function PredictionForm({ onPredict, loading }) {
    const [text, setText] = useState('');
    const [result, setResult] = useState(null);
    const [predicting, setPredicting] = useState(false);

    const handleSubmit = async (e) => {
        e.preventDefault();

        if (!text.trim()) {
            return;
        }

        setPredicting(true);
        setResult(null);

        try {
            const prediction = await onPredict(text);
            setResult(prediction);
        } catch (error) {
            console.error('Prediction error:', error);
        } finally {
            setPredicting(false);
        }
    };

    const handleClear = () => {
        setText('');
        setResult(null);
    };

    const exampleTexts = [
        "Scientists have discovered a new planet that could support life in a nearby solar system",
        "BREAKING: Aliens have landed in New York City and are demanding to speak to world leaders!!!",
        "New study shows regular exercise can reduce risk of heart disease by up to 30 percent"
    ];

    const loadExample = (example) => {
        setText(example);
        setResult(null);
    };

    return (
        <div className="card prediction-form-card">
            <div className="card-header">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M9 12L11 14L15 10" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                    <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                </svg>
                <h2>Analyze News</h2>
            </div>

            <form onSubmit={handleSubmit}>
                <div className="input-group">
                    <label htmlFor="news-text">Enter News Text</label>
                    <textarea
                        id="news-text"
                        className="textarea"
                        value={text}
                        onChange={(e) => setText(e.target.value)}
                        placeholder="Paste or type news article text here..."
                        disabled={predicting || loading}
                    />
                </div>

                <div className="example-buttons">
                    <span className="example-label">Try examples:</span>
                    {exampleTexts.map((example, index) => (
                        <button
                            key={index}
                            type="button"
                            className="example-btn"
                            onClick={() => loadExample(example)}
                            disabled={predicting || loading}
                        >
                            Example {index + 1}
                        </button>
                    ))}
                </div>

                <div className="form-actions">
                    <button
                        type="submit"
                        className="btn btn-primary"
                        disabled={!text.trim() || predicting || loading}
                    >
                        {predicting ? (
                            <>
                                <span className="spinner"></span>
                                Analyzing...
                            </>
                        ) : (
                            <>
                                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                    <path d="M13 2L3 14H12L11 22L21 10H12L13 2Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                                </svg>
                                Analyze News
                            </>
                        )}
                    </button>

                    <button
                        type="button"
                        className="btn btn-secondary"
                        onClick={handleClear}
                        disabled={predicting || loading}
                    >
                        Clear
                    </button>
                </div>
            </form>

            {result && (
                <div className="prediction-result">
                    <div className={`result-badge ${result.result.label}`}>
                        <div className="badge-icon">
                            {result.result.label === 'real' ? (
                                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                    <path d="M9 12L11 14L15 10" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                                    <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                                </svg>
                            ) : (
                                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                    <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                                    <path d="M15 9L9 15M9 9L15 15" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                                </svg>
                            )}
                        </div>
                        <div className="badge-content">
                            <div className="badge-label">
                                {result.result.label === 'real' ? 'Likely Real' : 'Likely Fake'}
                            </div>
                            <div className="badge-confidence">
                                Confidence: {(result.result.score * 100).toFixed(1)}%
                            </div>
                        </div>
                    </div>

                    <div className="probability-bars">
                        <h3>Class Probabilities</h3>
                        {Object.entries(result.result.probabilities).map(([label, prob]) => (
                            <div key={label} className="probability-item">
                                <div className="probability-header">
                                    <span className="probability-label">{label}</span>
                                    <span className="probability-value">{(prob * 100).toFixed(1)}%</span>
                                </div>
                                <div className="probability-bar">
                                    <div
                                        className={`probability-fill ${label}`}
                                        style={{ width: `${prob * 100}%` }}
                                    />
                                </div>
                            </div>
                        ))}
                    </div>

                    <div className="result-meta">
                        <div className="meta-item">
                            <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                                <path d="M12 6V12L16 14" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                            </svg>
                            <span>{result.processingTime.toFixed(0)}ms</span>
                        </div>
                        <div className="meta-item">
                            <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                <path d="M20 7H4C2.89543 7 2 7.89543 2 9V19C2 20.1046 2.89543 21 4 21H20C21.1046 21 22 20.1046 22 19V9C22 7.89543 21.1046 7 20 7Z" stroke="currentColor" strokeWidth="2" />
                                <path d="M16 21V5C16 3.89543 15.1046 3 14 3H10C8.89543 3 8 3.89543 8 5V21" stroke="currentColor" strokeWidth="2" />
                            </svg>
                            <span>{result.modelVersion}</span>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
}

export default PredictionForm;
