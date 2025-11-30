import './ModelInfo.css';

function ModelInfo({ modelInfo }) {
    if (!modelInfo) {
        return (
            <div className="card model-info-card">
                <div className="card-header">
                    <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <rect x="3" y="3" width="18" height="18" rx="2" stroke="currentColor" strokeWidth="2" />
                        <path d="M9 9H15M9 15H15M9 12H15" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                    </svg>
                    <h2>Model Info</h2>
                </div>
                <div className="loading-state">
                    <div className="spinner"></div>
                    <p>Loading model information...</p>
                </div>
            </div>
        );
    }

    const getStatusColor = () => {
        if (modelInfo.status === 'healthy') return 'success';
        if (modelInfo.status === 'degraded') return 'warning';
        return 'danger';
    };

    return (
        <div className="card model-info-card">
            <div className="card-header">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <rect x="3" y="3" width="18" height="18" rx="2" stroke="currentColor" strokeWidth="2" />
                    <path d="M9 9H15M9 15H15M9 12H15" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                </svg>
                <h2>Model Info</h2>
            </div>

            <div className="info-content">
                <div className="status-indicator">
                    <div className={`status-dot ${getStatusColor()}`}></div>
                    <span className="status-text">
                        {modelInfo.status === 'healthy' ? 'Model Active' : 'Model Unavailable'}
                    </span>
                </div>

                <div className="info-grid">
                    <div className="info-item">
                        <span className="info-label">Version</span>
                        <span className="info-value">{modelInfo.model_version || 'N/A'}</span>
                    </div>

                    {modelInfo.accuracy !== null && modelInfo.accuracy !== undefined && (
                        <div className="info-item">
                            <span className="info-label">Accuracy</span>
                            <span className="info-value highlight">
                                {(modelInfo.accuracy * 100).toFixed(1)}%
                            </span>
                        </div>
                    )}

                    {modelInfo.f1_score !== null && modelInfo.f1_score !== undefined && (
                        <div className="info-item">
                            <span className="info-label">F1 Score</span>
                            <span className="info-value">
                                {(modelInfo.f1_score * 100).toFixed(1)}%
                            </span>
                        </div>
                    )}

                    {modelInfo.precision !== null && modelInfo.precision !== undefined && (
                        <div className="info-item">
                            <span className="info-label">Precision</span>
                            <span className="info-value">
                                {(modelInfo.precision * 100).toFixed(1)}%
                            </span>
                        </div>
                    )}

                    {modelInfo.recall !== null && modelInfo.recall !== undefined && (
                        <div className="info-item">
                            <span className="info-label">Recall</span>
                            <span className="info-value">
                                {(modelInfo.recall * 100).toFixed(1)}%
                            </span>
                        </div>
                    )}

                    {modelInfo.model_type && (
                        <div className="info-item">
                            <span className="info-label">Algorithm</span>
                            <span className="info-value capitalize">{modelInfo.model_type.replace('_', ' ')}</span>
                        </div>
                    )}

                    {modelInfo.vocabulary_size && (
                        <div className="info-item">
                            <span className="info-label">Vocabulary</span>
                            <span className="info-value">{modelInfo.vocabulary_size.toLocaleString()} words</span>
                        </div>
                    )}
                </div>

                {modelInfo.last_updated && (
                    <div className="last-updated">
                        <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                            <path d="M4 4V9H4.58152M19.9381 11C19.446 7.05369 16.0796 4 12 4C8.64262 4 5.76829 6.06817 4.58152 9M4.58152 9H9M20 20V15H19.4185M19.4185 15C18.2317 17.9318 15.3574 20 12 20C7.92038 20 4.55399 16.9463 4.06189 13M19.4185 15H15" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                        </svg>
                        <span>Updated {new Date(modelInfo.last_updated).toLocaleDateString()}</span>
                    </div>
                )}
            </div>
        </div>
    );
}

export default ModelInfo;
