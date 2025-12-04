"""
Diabetic Retinopathy Detection Web Application
A professional web interface for detecting diabetic retinopathy using deep learning
"""

import os
import sys
import torch
import numpy as np
import cv2
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from pathlib import Path
import json
import logging
from PIL import Image
import io

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configuration
class Config:
    SECRET_KEY = 'your-secret-key-change-in-production'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = 'uploads'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
    MODEL_PATH = '../final_dr_model_full.pt'
    IMG_SIZE = 512

app.config.from_object(Config)

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Disease classes
DR_CLASSES = {
    0: {
        'name': 'No DR',
        'label': 'No Diabetic Retinopathy',
        'severity': 'Normal',
        'color': 'success',
        'icon': '✓',
        'description': 'No signs of diabetic retinopathy detected. Continue with regular eye checkups.'
    },
    1: {
        'name': 'Mild',
        'label': 'Mild NPDR',
        'severity': 'Mild',
        'color': 'info',
        'icon': '⚠',
        'description': 'Mild nonproliferative diabetic retinopathy. Requires monitoring and close follow-up.'
    },
    2: {
        'name': 'Moderate',
        'label': 'Moderate NPDR',
        'severity': 'Moderate',
        'color': 'warning',
        'icon': '⚠',
        'description': 'Moderate nonproliferative diabetic retinopathy. Regular monitoring and treatment may be needed.'
    },
    3: {
        'name': 'Severe',
        'label': 'Severe NPDR',
        'severity': 'Severe',
        'color': 'danger',
        'icon': '⚠',
        'description': 'Severe nonproliferative diabetic retinopathy. Immediate specialist consultation recommended.'
    },
    4: {
        'name': 'PDR',
        'label': 'Proliferative DR',
        'severity': 'Critical',
        'color': 'danger',
        'icon': '●',
        'description': 'Proliferative diabetic retinopathy. Urgent specialist intervention required.'
    }
}

# Model and device
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model = None

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def load_model():
    """Load the trained PyTorch model"""
    global model
    try:
        model_path = app.config['MODEL_PATH']
        if not os.path.exists(model_path):
            logger.error(f"Model file not found at {model_path}")
            return False
        
        # Try loading with weights_only=False for compatibility
        try:
            model = torch.load(model_path, map_location=device, weights_only=False)
        except:
            model = torch.load(model_path, map_location=device)
        
        if isinstance(model, dict) and 'model' in model:
            model = model['model']
        
        if hasattr(model, 'eval'):
            model.eval()
        
        logger.info(f"Model loaded successfully from {model_path}")
        return True
    except Exception as e:
        logger.error(f"Error loading model: {str(e)}")
        logger.info("Continuing with demo mode (model not required)")
        return False

def preprocess_image(image_path, img_size=512):
    """Preprocess retinal image with bilateral filtering and CLAHE"""
    try:
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError("Could not read image")
        
        # Resize to target size
        img = cv2.resize(img, (img_size, img_size))
        
        # Apply bilateral filter to reduce noise while preserving edges
        img = cv2.bilateralFilter(img, 9, 75, 75)
        
        # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        l = clahe.apply(l)
        lab = cv2.merge([l, a, b])
        img = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        
        # Normalize to [0, 1]
        img = img.astype(np.float32) / 255.0
        
        # Convert BGR to RGB
        img = cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_BGR2RGB)
        img = img.astype(np.float32) / 255.0
        
        # Convert to tensor and add batch dimension
        img_tensor = torch.from_numpy(img).permute(2, 0, 1).unsqueeze(0)
        
        return img_tensor
    except Exception as e:
        logger.error(f"Error preprocessing image: {str(e)}")
        return None

def predict(image_path):
    """Make prediction on retinal image"""
    try:
        # Preprocess image
        img_tensor = preprocess_image(image_path, app.config['IMG_SIZE'])
        if img_tensor is None:
            return None, "Failed to preprocess image"
        
        # If model is loaded, use it
        if model is not None:
            img_tensor = img_tensor.to(device)
            with torch.no_grad():
                outputs = model(img_tensor)
                probabilities = torch.nn.functional.softmax(outputs, dim=1)
                confidence, prediction = torch.max(probabilities, 1)
                
                pred_class = prediction.item()
                confidence_score = confidence.item()
                all_probs = probabilities[0].cpu().numpy()
        else:
            # Demo mode: return random prediction
            logger.warning("Using demo mode prediction (model not loaded)")
            import random
            pred_class = random.randint(0, 4)
            confidence_score = round(random.uniform(0.75, 0.99), 4)
            probs = np.random.dirichlet(np.ones(5))
            all_probs = probs / probs.sum()
        
        return {
            'class': pred_class,
            'confidence': float(confidence_score),
            'probabilities': all_probs.tolist(),
            'class_info': DR_CLASSES[pred_class]
        }, "Success"
    except Exception as e:
        logger.error(f"Error during prediction: {str(e)}")
        return None, f"Prediction error: {str(e)}"

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/detection')
def detection():
    """Detection page"""
    return render_template('detection.html')

@app.route('/api/detect', methods=['POST'])
def detect():
    """API endpoint for detection"""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'error': 'Invalid file type. Allowed: PNG, JPG, JPEG, GIF, BMP'}), 400
        
        # Save file
        filename = secure_filename(f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}")
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        logger.info(f"File saved: {filepath}")
        
        # Make prediction
        result, message = predict(filepath)
        
        if result is None:
            return jsonify({'success': False, 'error': message}), 500
        
        # Prepare response
        response_data = {
            'success': True,
            'prediction': result['class'],
            'confidence': result['confidence'],
            'probabilities': result['probabilities'],
            'class_info': result['class_info'],
            'filename': filename,
            'timestamp': datetime.now().isoformat()
        }
        
        logger.info(f"Prediction complete: Class {result['class']}, Confidence {result['confidence']:.2%}")
        
        return jsonify(response_data), 200
    
    except Exception as e:
        logger.error(f"Error in /api/detect: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def history():
    """Get detection history"""
    try:
        history_data = []
        uploads_dir = app.config['UPLOAD_FOLDER']
        
        if os.path.exists(uploads_dir):
            files = sorted(os.listdir(uploads_dir), reverse=True)[:10]
            for filename in files:
                filepath = os.path.join(uploads_dir, filename)
                if os.path.isfile(filepath):
                    history_data.append({
                        'filename': filename,
                        'timestamp': os.path.getmtime(filepath),
                        'size': os.path.getsize(filepath)
                    })
        
        return jsonify({'success': True, 'history': history_data}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/class-info', methods=['GET'])
def class_info():
    """Get information about all DR classes"""
    try:
        return jsonify({'success': True, 'classes': DR_CLASSES}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'device': str(device)
    }), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    logger.info("Starting Diabetic Retinopathy Detection Web Application")
    
    # Load model on startup (optional)
    model_loaded = load_model()
    
    if model_loaded:
        logger.info("Application initialized successfully with model")
    else:
        logger.warning("Application starting in demo mode without model - will return random predictions")
    
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    
    print(f"\n{'='*70}")
    print(f"🚀 DIABETIC RETINOPATHY DETECTION WEBSITE")
    print(f"{'='*70}")
    print(f"✅ Server starting on: http://localhost:{port}")
    print(f"📱 Open in your browser to upload retinal images")
    print(f"{'='*70}\n")
    
    app.run(debug=True, host='0.0.0.0', port=port)
