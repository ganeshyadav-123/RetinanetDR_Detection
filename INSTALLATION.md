# Installation Guide - Diabetic Retinopathy Detection Website

This guide will help you set up and run the Diabetic Retinopathy Detection website on your system.

## Table of Contents
- [System Requirements](#system-requirements)
- [Installation Steps](#installation-steps)
- [Running the Application](#running-the-application)
- [Troubleshooting](#troubleshooting)
- [Updating](#updating)

## System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.14+, or Linux
- **Python**: 3.8 or higher
- **RAM**: 2GB minimum (4GB+ recommended)
- **Storage**: 3GB+ free space
- **Internet**: For initial installation only

### Recommended Requirements
- **OS**: Ubuntu 20.04 LTS, macOS 12+, or Windows 11
- **Python**: 3.10 or higher
- **RAM**: 8GB+
- **Storage**: 5GB+ free space
- **GPU**: NVIDIA GPU with CUDA 11.8+ (optional, for faster inference)

### Supported Browsers
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Installation Steps

### Step 1: Clone/Download the Project

Navigate to the project directory:
```bash
cd /path/to/MiniprojectSem/website
```

### Step 2: Check Python Installation

Verify Python 3.8+ is installed:
```bash
python --version
# or
python3 --version
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/)

### Step 3: Create Virtual Environment

#### On macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

#### On Windows (Command Prompt):
```bash
python -m venv venv
venv\Scripts\activate.bat
```

#### On Windows (PowerShell):
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

You should see `(venv)` in your terminal prompt.

### Step 4: Upgrade pip

```bash
pip install --upgrade pip
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- PyTorch (deep learning)
- OpenCV (image processing)
- And other required packages

**Installation time**: 5-10 minutes (first time)

### Step 6: Configure Environment

Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` file with your settings:
```
FLASK_ENV=development
SECRET_KEY=change-this-to-random-string
MODEL_PATH=../final_dr_model_full.pt
```

### Step 7: Verify Model File

Ensure the trained model is in the correct location:
```
MiniprojectSem/
├── final_dr_model_full.pt
└── website/
    ├── app.py
    └── ...
```

If your model is in a different location, update `MODEL_PATH` in `.env`

### Step 8: Create Required Directories

```bash
mkdir -p uploads logs
```

## Running the Application

### Quick Start

#### macOS/Linux:
```bash
bash run.sh
```

#### Windows:
```bash
run.bat
```

Or manually:
```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate.bat  # Windows

# Run the application
python app.py
```

### Access the Application

Open your browser and navigate to:
```
http://localhost:5000
```

You should see the RetinaCare homepage.

### Stop the Application

Press `Ctrl+C` in the terminal.

## Using the Application

### Home Page (`/`)
- Overview of the application
- Key features and statistics
- Quick access to detection

### Detection Page (`/detection`)
1. **Upload Image**: Click or drag-drop a retinal image
2. **Analyze**: Click the "Analyze Image" button
3. **View Results**: 
   - Classification result
   - Confidence score
   - Probability distribution
   - Clinical recommendations
4. **Download Report**: Save analysis as text file

### About Page (`/about`)
- Detailed clinical information
- Classification levels explanation
- Treatment options
- FAQ and disclaimer

## Advanced Configuration

### Change Port

In `app.py`, find the last line and change:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change 5000
```

Or run:
```bash
python app.py --port 5001
```

### Enable GPU Support

If you have an NVIDIA GPU:
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

The application will automatically use GPU if available.

### Production Deployment

Install Gunicorn:
```bash
pip install gunicorn
```

Run with Gunicorn:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Troubleshooting

### Issue: "Python command not found"
**Solution**: 
- Install Python from [python.org](https://www.python.org/downloads/)
- On macOS, use: `brew install python3`
- On Linux: `sudo apt-get install python3 python3-pip`

### Issue: "ModuleNotFoundError"
**Solution**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate.bat  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "Model not loaded"
**Solution**:
- Verify `final_dr_model_full.pt` exists in correct location
- Update `MODEL_PATH` in `config.py`
- Check file permissions: `ls -l final_dr_model_full.pt`

### Issue: "Port 5000 already in use"
**Solution**:
```bash
# On macOS/Linux
lsof -i :5000  # Find process
kill -9 <PID>  # Kill process

# On Windows
netstat -ano | findstr :5000  # Find process
taskkill /PID <PID> /F  # Kill process

# Or use different port
python app.py --port 5001
```

### Issue: "GPU not detected"
**Solution**:
```bash
# Check CUDA availability
python -c "import torch; print(torch.cuda.is_available())"

# If False, install CPU version or appropriate CUDA version
# Application will work on CPU (slower)
```

### Issue: "Out of memory error"
**Solution**:
- Reduce image size in `config.py`: `IMG_SIZE = 256`
- Use CPU instead of GPU
- Close other applications

### Issue: "Slow inference"
**Solution**:
- Use GPU (if available)
- Check system resources
- Reduce image resolution
- Restart the application

## Verification

### Verify Installation

```bash
# Check Python version
python --version

# Activate virtual environment
source venv/bin/activate  # macOS/Linux

# Check installed packages
pip list

# Test import
python -c "import torch; import flask; print('OK')"
```

### Verify Application

1. Start the application: `python app.py`
2. Open: `http://localhost:5000`
3. Navigate through pages
4. Upload a test image
5. Verify results display correctly

## Updating the Application

### Update Dependencies

```bash
# Activate virtual environment
source venv/bin/activate

# Update packages
pip install --upgrade -r requirements.txt
```

### Update Model

Replace the `final_dr_model_full.pt` file with a newer version.

## Getting Help

### Common Issues
- Check the [Troubleshooting](#troubleshooting) section
- Review `README.md` for detailed documentation

### Logs
- Check `logs/app.log` for error messages
- Run in debug mode for more verbose output

### Support
- Email: info@retinacare.com
- Documentation: See `README.md`

## Security Notes

⚠️ **Before Production**:
1. Change `SECRET_KEY` in `.env`
2. Set `FLASK_ENV=production`
3. Set `DEBUG=False`
4. Use HTTPS (SSL/TLS)
5. Implement proper authentication
6. Ensure HIPAA compliance for medical data

## Next Steps

1. ✅ Installation complete
2. 📖 Read [README.md](README.md) for feature details
3. 🧪 Test with sample retinal images
4. 🚀 Deploy for production (if needed)
5. 📞 Set up support infrastructure

---

**Last Updated**: December 2025
**Version**: 1.0.0
