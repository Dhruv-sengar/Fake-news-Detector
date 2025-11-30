.PHONY: help up down build train test lint clean install

# Default target
help:
	@echo "News Detector - Available Commands:"
	@echo "  make install    - Install all dependencies"
	@echo "  make train      - Train the ML model"
	@echo "  make up         - Start all services with Docker Compose"
	@echo "  make down       - Stop all services"
	@echo "  make build      - Build Docker images"
	@echo "  make test       - Run tests"
	@echo "  make lint       - Run linters"
	@echo "  make clean      - Clean up generated files"
	@echo "  make logs       - View logs from all services"

# Install dependencies
install:
	@echo "Installing backend dependencies..."
	cd app && pip install -r requirements.txt
	@echo "Installing frontend dependencies..."
	cd frontend && npm install
	@echo "Dependencies installed successfully!"

# Train the model
train:
	@echo "Training fake news detection model..."
	python data/load_and_train.py --data data/sample_news.csv --output models --model logistic_regression
	@echo "Model training complete!"

# Start services
up:
	@echo "Starting News Detector services..."
	docker-compose up -d
	@echo "Services started! Backend: http://localhost:8000 | Frontend: http://localhost:3000"

# Stop services
down:
	@echo "Stopping News Detector services..."
	docker-compose down
	@echo "Services stopped!"

# Build Docker images
build:
	@echo "Building Docker images..."
	docker-compose build
	@echo "Build complete!"

# Run tests
test:
	@echo "Running tests..."
	pytest tests/ -v
	@echo "Tests complete!"

# Run linters
lint:
	@echo "Running linters..."
	cd app && pylint main.py || true
	cd frontend && npm run lint || true
	@echo "Linting complete!"

# View logs
logs:
	docker-compose logs -f

# Clean up
clean:
	@echo "Cleaning up..."
	rm -rf models/*.joblib
	rm -rf models/*.json
	rm -rf data/retrain_temp.csv
	rm -rf __pycache__
	rm -rf .pytest_cache
	@echo "Cleanup complete!"

# Development mode (run without Docker)
dev-backend:
	@echo "Starting backend in development mode..."
	cd app && uvicorn main:app --reload --host 0.0.0.0 --port 8000

dev-frontend:
	@echo "Starting frontend in development mode..."
	cd frontend && npm run dev
