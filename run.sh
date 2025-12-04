#!/bin/bash
# Run script for Diabetic Retinopathy Detection Web Application

echo "=========================================="
echo "Starting Retinopathy Detection Website"
echo "=========================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Running setup..."
    bash setup.sh
fi

# Activate virtual environment
source venv/bin/activate

# Check if model file exists
if [ ! -f "../final_dr_model_full.pt" ]; then
    echo ""
    echo "⚠ WARNING: Model file not found at ../final_dr_model_full.pt"
    echo "Please ensure the model file is in the correct location."
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo ""
echo "Starting Flask application..."
echo "Application will be available at http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start the application
python app.py
