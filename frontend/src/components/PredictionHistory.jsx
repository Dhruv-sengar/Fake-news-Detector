import './PredictionHistory.css';

function PredictionHistory({ predictions, onClear }) {
    if (predictions.length === 0) {
        return (
            <div className="card history-card">
                <div className="card-header">
                    <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                        <path d="M12 6V12L16 14" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                    </svg>
                    <h2>Prediction History</h2>
                </div>
                <div className="empty-state">
                    <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <path d="M9 12H15M12 9V15M21 12C21 16.9706 16.9706 21 12 21C7.02944 21 3 16.9706 3 12C3 7.02944 7.02944 3 12 3C16.9706 3 21 7.02944 21 12Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                    </svg>
                    <p>No predictions yet</p>
                    <span>Analyze some news to see your history here</span>
                </div>
            </div>
        );
    }

    return (
        <div className="card history-card">
            <div className="card-header">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="2" />
                    <path d="M12 6V12L16 14" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
                </svg>
                <h2>Prediction History</h2>
                <button className="clear-history-btn" onClick={onClear} title="Clear history">
                    <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <path d="M3 6H5H21" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                        <path d="M8 6V4C8 3.46957 8.21071 2.96086 8.58579 2.58579C8.96086 2.21071 9.46957 2 10 2H14C14.5304 2 15.0391 2.21071 15.4142 2.58579C15.7893 2.96086 16 3.46957 16 4V6M19 6V20C19 20.5304 18.7893 21.0391 18.4142 21.4142C18.0391 21.7893 17.5304 22 17 22H7C6.46957 22 5.96086 21.7893 5.58579 21.4142C5.21071 21.0391 5 20.5304 5 20V6H19Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                    </svg>
                </button>
            </div>

            <div className="history-list">
                {predictions.map((prediction) => (
                    <div key={prediction.id} className="history-item">
                        <div className="history-header">
                            <span className={`history-label ${prediction.result.label}`}>
                                {prediction.result.label === 'real' ? '✓ Real' : '✗ Fake'}
                            </span>
                            <span className="history-score">
                                {(prediction.result.score * 100).toFixed(0)}%
                            </span>
                        </div>
                        <p className="history-text">{prediction.text}</p>
                        <div className="history-footer">
                            <span className="history-time">
                                {new Date(prediction.timestamp).toLocaleString()}
                            </span>
                            <span className="history-version">{prediction.modelVersion}</span>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}

export default PredictionHistory;
