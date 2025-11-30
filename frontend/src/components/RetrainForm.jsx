import { useState } from 'react';
import './RetrainForm.css';

function RetrainForm({ onRetrain, loading }) {
    const [apiKey, setApiKey] = useState('');
    const [examples, setExamples] = useState('');
    const [isExpanded, setIsExpanded] = useState(false);
    const [retraining, setRetraining] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const handleSubmit = async (e) => {
        e.preventDefault();

        if (!apiKey.trim()) {
            setError('API key is required');
            return;
        }

        if (!examples.trim()) {
            setError('Training examples are required');
            return;
        }

        setRetraining(true);
        setError(null);
        setResult(null);

        try {
            // Parse examples (expecting format: text|label per line)
            const lines = examples.trim().split('\n');
            const labeledExamples = lines.map(line => {
                const [text, label] = line.split('|').map(s => s.trim());
                if (!text || !label) {
                    throw new Error('Invalid format. Use: text|label');
                }
                return { text, label };
            });

            const retrainResult = await onRetrain(apiKey, { labeled_examples: labeledExamples });
            setResult(retrainResult);
            setExamples('');
        } catch (err) {
            setError(err.message);
        } finally {
            setRetraining(false);
        }
    };

    return (
        <div className="card retrain-card">
            <div className="card-header">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M4 4V9H4.58152M19.9381 11C19.446 7.05369 16.0796 4 12 4C8.64262 4 5.76829 6.06817 4.58152 9M4.58152 9H9M20 20V15H19.4185M19.4185 15C18.2317 17.9318 15.3574 20 12 20C7.92038 20 4.55399 16.9463 4.06189 13M19.4185 15H15" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                </svg>
                <h2>Retrain Model</h2>
                <button
                    className="expand-btn"
                    onClick={() => setIsExpanded(!isExpanded)}
                    title={isExpanded ? 'Collapse' : 'Expand'}
                >
                    <svg
                        viewBox="0 0 24 24"
                        fill="none"
                        xmlns="http://www.w3.org/2000/svg"
                        style={{ transform: isExpanded ? 'rotate(180deg)' : 'rotate(0deg)' }}
                    >
                        <path d="M19 9L12 16L5 9" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                    </svg>
                </button>
            </div>

            {isExpanded && (
                <div className="retrain-content">
                    <div className="warning-banner">
                        <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                            <path d="M12 9V13M12 17H12.01M21 12C21 16.9706 16.9706 21 12 21C7.02944 21 3 16.9706 3 12C3 7.02944 7.02944 3 12 3C16.9706 3 21 7.02944 21 12Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                        </svg>
                        <span>Protected endpoint - API key required</span>
                    </div>

                    <form onSubmit={handleSubmit}>
                        <div className="input-group">
                            <label htmlFor="api-key">API Key</label>
                            <input
                                id="api-key"
                                type="password"
                                className="input"
                                value={apiKey}
                                onChange={(e) => setApiKey(e.target.value)}
                                placeholder="Enter your API key"
                                disabled={retraining || loading}
                            />
                        </div>

                        <div className="input-group">
                            <label htmlFor="examples">
                                Training Examples
                                <span className="label-hint">(Format: text|label, one per line)</span>
                            </label>
                            <textarea
                                id="examples"
                                className="textarea"
                                value={examples}
                                onChange={(e) => setExamples(e.target.value)}
                                placeholder="Scientists discover new planet|real&#10;Miracle cure found!!!|fake"
                                disabled={retraining || loading}
                                rows="6"
                            />
                        </div>

                        <button
                            type="submit"
                            className="btn btn-primary"
                            disabled={!apiKey.trim() || !examples.trim() || retraining || loading}
                        >
                            {retraining ? (
                                <>
                                    <span className="spinner"></span>
                                    Retraining...
                                </>
                            ) : (
                                <>
                                    <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                        <path d="M4 4V9H4.58152M19.9381 11C19.446 7.05369 16.0796 4 12 4C8.64262 4 5.76829 6.06817 4.58152 9M4.58152 9H9M20 20V15H19.4185M19.4185 15C18.2317 17.9318 15.3574 20 12 20C7.92038 20 4.55399 16.9463 4.06189 13M19.4185 15H15" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                                    </svg>
                                    Retrain Model
                                </>
                            )}
                        </button>
                    </form>

                    {error && (
                        <div className="retrain-error">
                            <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                                <path d="M12 8V12" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                                <circle cx="12" cy="16" r="1" fill="currentColor" />
                            </svg>
                            <span>{error}</span>
                        </div>
                    )}

                    {result && (
                        <div className="retrain-success">
                            <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                                <path d="M9 12L11 14L15 10" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                                <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                            </svg>
                            <div>
                                <strong>Model retrained successfully!</strong>
                                {result.metrics && (
                                    <div className="metrics-summary">
                                        <span>Accuracy: {(result.metrics.accuracy * 100).toFixed(1)}%</span>
                                        <span>F1: {(result.metrics.f1_score * 100).toFixed(1)}%</span>
                                    </div>
                                )}
                            </div>
                        </div>
                    )}
                </div>
            )}
        </div>
    );
}

export default RetrainForm;
