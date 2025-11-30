# 🚀 Quick Start Guide - News Detector

Get the fake news detector running in under 5 minutes!

## ✅ Prerequisites Check

Make sure you have:
- [ ] Docker Desktop installed and running
- [ ] Git installed (if cloning from repository)

## 📥 Step 1: Get the Code

If you haven't already:
```bash
cd "d:\fake news dtector\news-detector"
```

## ⚙️ Step 2: Configure Environment

```bash
# Copy the environment template
copy .env.example .env

# Optional: Edit .env to change the API key
# notepad .env
# Change API_KEY=changeme to something secure
```

## 🤖 Step 3: Verify Setup

```bash
# Run the verification script
python verify_setup.py
```

You should see all green checkmarks ✅

## 🐳 Step 4: Start the Application

```bash
# Build and start all services
docker-compose up --build
```

Wait for the services to start. You'll see:
```
news-detector-backend   | INFO:     Application startup complete.
news-detector-frontend  | nginx started
```

## 🌐 Step 5: Access the Application

Open your browser and go to:

- **Frontend UI**: http://localhost:3000
- **API Documentation**: http://localhost:8000/docs
- **API Health Check**: http://localhost:8000/health

## 🎯 Step 6: Test It Out

### Using the Web Interface:

1. Go to http://localhost:3000
2. Try one of the example texts or paste your own
3. Click "Analyze News"
4. See the prediction with confidence scores!

### Using the API:

Open a new terminal and try:

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d "{\"text\": \"Scientists have discovered a new planet that could support life\"}"
```

## 🛑 Stopping the Application

```bash
# Press Ctrl+C in the terminal running docker-compose
# Or in a new terminal:
docker-compose down
```

## 🔧 Alternative: Run Without Docker

### Backend Only:
```bash
cd app
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Only:
```bash
cd frontend
npm install
npm run dev
```

## 📊 Retrain the Model

If you want to retrain with your own data:

```bash
# Prepare a CSV file with columns: text, label
# Then run:
python data/load_and_train.py --data path/to/your/data.csv --output models
```

Or use the API:
```bash
curl -X POST "http://localhost:8000/retrain" \
  -H "Content-Type: application/json" \
  -H "x-api-key: changeme" \
  -d "{\"labeled_examples\": [{\"text\": \"News text here\", \"label\": \"real\"}]}"
```

## 🆘 Troubleshooting

### Port Already in Use?
```bash
# Check what's using the port
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# Kill the process or change ports in docker-compose.yml
```

### Model Not Found?
```bash
# Train the model
python data/load_and_train.py --data data/sample_news.csv --output models
```

### Docker Issues?
```bash
# Clean up Docker
docker-compose down -v
docker system prune -a
docker-compose up --build
```

### Frontend Can't Connect to Backend?
- Check backend is running: `curl http://localhost:8000/health`
- Verify VITE_API_URL in frontend/.env
- Check browser console for CORS errors

## 📚 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [EXAMPLES.md](EXAMPLES.md) for more API examples
- See [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for complete feature list
- Review [CONTRIBUTING.md](CONTRIBUTING.md) if you want to contribute

## 🎉 You're All Set!

Your fake news detector is now running. Start analyzing news articles and see the AI in action!

---

**Need Help?** Check the troubleshooting section above or open an issue on GitHub.
