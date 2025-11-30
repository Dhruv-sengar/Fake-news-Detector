#!/usr/bin/env python3
"""
Setup verification script for News Detector.
Checks that all components are properly configured.
"""

import sys
from pathlib import Path
import json


def check_file_exists(filepath, description):
    """Check if a file exists."""
    if Path(filepath).exists():
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description} missing: {filepath}")
        return False


def check_directory_exists(dirpath, description):
    """Check if a directory exists."""
    if Path(dirpath).is_dir():
        print(f"✅ {description}: {dirpath}")
        return True
    else:
        print(f"❌ {description} missing: {dirpath}")
        return False


def main():
    """Run all verification checks."""
    print("=" * 60)
    print("News Detector - Setup Verification")
    print("=" * 60)
    print()
    
    all_checks_passed = True
    
    # Check directories
    print("📁 Checking directories...")
    all_checks_passed &= check_directory_exists("app", "Backend directory")
    all_checks_passed &= check_directory_exists("data", "Data directory")
    all_checks_passed &= check_directory_exists("frontend", "Frontend directory")
    all_checks_passed &= check_directory_exists("models", "Models directory")
    all_checks_passed &= check_directory_exists("tests", "Tests directory")
    print()
    
    # Check backend files
    print("🐍 Checking backend files...")
    all_checks_passed &= check_file_exists("app/main.py", "FastAPI application")
    all_checks_passed &= check_file_exists("app/requirements.txt", "Backend dependencies")
    print()
    
    # Check data files
    print("📊 Checking data files...")
    all_checks_passed &= check_file_exists("data/load_and_train.py", "Training script")
    all_checks_passed &= check_file_exists("data/sample_news.csv", "Sample dataset")
    print()
    
    # Check model files
    print("🤖 Checking model files...")
    model_exists = check_file_exists("models/model.joblib", "Trained model")
    vectorizer_exists = check_file_exists("models/vectorizer.joblib", "Vectorizer")
    metrics_exists = check_file_exists("models/metrics.json", "Model metrics")
    
    if model_exists and metrics_exists:
        try:
            with open("models/metrics.json", "r") as f:
                metrics = json.load(f)
            print(f"   📈 Model Accuracy: {metrics.get('accuracy', 0):.2%}")
            print(f"   📈 Model F1 Score: {metrics.get('f1_score', 0):.2%}")
        except Exception as e:
            print(f"   ⚠️  Could not read metrics: {e}")
    
    all_checks_passed &= model_exists and vectorizer_exists and metrics_exists
    print()
    
    # Check frontend files
    print("⚛️  Checking frontend files...")
    all_checks_passed &= check_file_exists("frontend/src/App.jsx", "React App")
    all_checks_passed &= check_file_exists("frontend/package.json", "Frontend dependencies")
    all_checks_passed &= check_file_exists("frontend/vite.config.js", "Vite config")
    print()
    
    # Check Docker files
    print("🐳 Checking Docker files...")
    all_checks_passed &= check_file_exists("docker-compose.yml", "Docker Compose")
    all_checks_passed &= check_file_exists("Dockerfile.backend", "Backend Dockerfile")
    all_checks_passed &= check_file_exists("Dockerfile.frontend", "Frontend Dockerfile")
    print()
    
    # Check configuration files
    print("⚙️  Checking configuration files...")
    all_checks_passed &= check_file_exists(".env.example", "Environment template")
    all_checks_passed &= check_file_exists("Makefile", "Makefile")
    all_checks_passed &= check_file_exists(".gitignore", "Git ignore")
    print()
    
    # Check documentation
    print("📚 Checking documentation...")
    all_checks_passed &= check_file_exists("README.md", "Main README")
    all_checks_passed &= check_file_exists("EXAMPLES.md", "API examples")
    all_checks_passed &= check_file_exists("CONTRIBUTING.md", "Contributing guide")
    all_checks_passed &= check_file_exists("PROJECT_SUMMARY.md", "Project summary")
    print()
    
    # Check tests
    print("🧪 Checking tests...")
    all_checks_passed &= check_file_exists("tests/test_api.py", "API tests")
    all_checks_passed &= check_file_exists("tests/test_training.py", "Training tests")
    print()
    
    # Final summary
    print("=" * 60)
    if all_checks_passed:
        print("✅ All checks passed! Your setup is complete.")
        print()
        print("Next steps:")
        print("1. Copy .env.example to .env and update API_KEY")
        print("2. Run: docker-compose up --build")
        print("3. Open: http://localhost:3000")
        print()
        return 0
    else:
        print("❌ Some checks failed. Please review the output above.")
        print()
        print("To fix:")
        print("1. Ensure you're in the news-detector directory")
        print("2. Run: python data/load_and_train.py --data data/sample_news.csv --output models")
        print("3. Run this script again")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
