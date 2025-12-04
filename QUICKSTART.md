# 🚀 Quick Start Guide - RetinaCare

Get the Diabetic Retinopathy Detection website running in 5 minutes!

## Prerequisites

- Python 3.8+
- pip or conda
- The trained model: `final_dr_model_full.pt`

## Quick Installation (macOS/Linux)

```bash
# 1. Navigate to website folder
cd /path/to/MiniprojectSem/website

# 2. Run setup (one command)
bash setup.sh

# 3. Run the application
bash run.sh

# 4. Open browser
# Visit: http://localhost:5000
```

## Quick Installation (Windows)

```bash
# 1. Navigate to website folder
cd \path\to\MiniprojectSem\website

# 2. Run setup (double-click or run in cmd)
setup.bat

# 3. Run the application
run.bat

# 4. Open browser
# Visit: http://localhost:5000
```

## Manual Installation

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate.bat  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

## What You'll See

✅ **Home Page** (http://localhost:5000/)
- Application overview
- Key features
- Classification levels
- Statistics

✅ **Detection Page** (http://localhost:5000/detection)
- Upload retinal image (drag & drop)
- Click "Analyze"
- See instant results:
  - Classification (0-4)
  - Confidence score
  - Probability chart
  - Clinical recommendations
- Download report

✅ **About Page** (http://localhost:5000/about)
- Clinical information
- Technology details
- Classification levels
- FAQ & disclaimers

## File Structure Overview

```
website/
├── app.py                    ← Main application
├── requirements.txt          ← Dependencies
├── config.py                 ← Settings
├── templates/                ← HTML pages (6 files)
├── static/
│   ├── css/style.css        ← Styling
│   └── js/                  ← JavaScript (2 files)
├── models/                   ← Utilities
├── uploads/                  ← Your uploads go here
└── README.md                 ← Full documentation
```

## Testing the API

```bash
# Health check
curl http://localhost:5000/api/health

# Upload an image for analysis
curl -X POST http://localhost:5000/api/detect \
  -F "file=@/path/to/image.jpg"

# Get class information
curl http://localhost:5000/api/class-info
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Module not found" | Activate venv and install: `pip install -r requirements.txt` |
| "Model not found" | Ensure `final_dr_model_full.pt` is in parent directory |
| "Port already in use" | Change port in app.py or kill process using port 5000 |
| "GPU not available" | App works on CPU (slower but still functional) |

For detailed help, see `INSTALLATION.md`

## Key Features

✨ **5-Class Classification**
- No DR (Normal)
- Mild NPDR
- Moderate NPDR
- Severe NPDR
- PDR (Proliferative)

🎯 **High Accuracy**: 99%+ on test data

⚡ **Fast**: Analysis in < 1 second

📊 **Detailed Results**:
- Confidence scores
- Probability distribution
- Clinical recommendations

## Important Notes

⚠️ **Medical Disclaimer**
This tool supports clinical decision-making. Always:
- Get results reviewed by an ophthalmologist
- Do not use for self-diagnosis
- Follow professional medical advice

## Next Steps

1. ✅ Installation complete
2. 📖 Read `README.md` for full documentation
3. 🧪 Test with sample retinal images
4. 🔧 Customize in `config.py` if needed
5. 🚀 Deploy for production (use Gunicorn)

## Useful Commands

```bash
# Stop the application
Ctrl+C

# Check what's using port 5000 (Linux/Mac)
lsof -i :5000

# Kill process using port 5000
kill -9 <PID>

# View logs
tail -f logs/app.log

# Update dependencies
pip install --upgrade -r requirements.txt
```

## Configuration

Edit `.env` file to customize:
```
FLASK_ENV=development      # or production
PORT=5000                  # Change port
DEBUG=True                 # Disable in production
SECRET_KEY=your-key        # Change this!
```

## Production Deployment

For production, use Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

Or Docker:
```bash
docker build -t retinopathy .
docker run -p 5000:5000 retinopathy
```

## Support

- 📖 **README.md** - Complete guide
- 📚 **INSTALLATION.md** - Setup help
- 🔌 **API_DOCUMENTATION.md** - API reference
- 💬 **PROJECT_SUMMARY.txt** - Technical details

## Getting Help

Common issues and solutions in `INSTALLATION.md`

---

**That's it!** 🎉 Your retinopathy detection website is running!

For questions: info@retinacare.com
