"""
Model utility functions for loading and managing the PyTorch model
"""

import os
import torch
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class ModelManager:
    """Manages model loading and inference"""
    
    def __init__(self, model_path, device='cpu'):
        self.model_path = model_path
        self.device = torch.device(device)
        self.model = None
        self.is_loaded = False
    
    def load_model(self):
        """Load the PyTorch model"""
        try:
            if not os.path.exists(self.model_path):
                logger.error(f"Model file not found at {self.model_path}")
                return False
            
            logger.info(f"Loading model from {self.model_path}...")
            
            # Load the model
            checkpoint = torch.load(self.model_path, map_location=self.device)
            
            # Handle different checkpoint formats
            if isinstance(checkpoint, dict):
                if 'model' in checkpoint:
                    self.model = checkpoint['model']
                elif 'state_dict' in checkpoint:
                    # If only state_dict, you'll need to recreate the model architecture
                    logger.warning("Loading state_dict only. Model architecture must be defined elsewhere.")
                    self.model = checkpoint['state_dict']
                else:
                    self.model = checkpoint
            else:
                self.model = checkpoint
            
            # Set to evaluation mode
            if hasattr(self.model, 'eval'):
                self.model.eval()
            
            self.is_loaded = True
            logger.info("Model loaded successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            return False
    
    def predict(self, image_tensor):
        """Make a prediction on an image tensor"""
        if not self.is_loaded:
            raise RuntimeError("Model not loaded. Call load_model() first.")
        
        try:
            with torch.no_grad():
                image_tensor = image_tensor.to(self.device)
                output = self.model(image_tensor)
                probabilities = torch.nn.functional.softmax(output, dim=1)
                confidence, prediction = torch.max(probabilities, 1)
                
                return {
                    'prediction': prediction.item(),
                    'confidence': confidence.item(),
                    'probabilities': probabilities[0].cpu().numpy()
                }
        except Exception as e:
            logger.error(f"Error during prediction: {str(e)}")
            raise
    
    def get_device(self):
        """Get the device being used"""
        return str(self.device)
    
    def to_eval_mode(self):
        """Set model to evaluation mode"""
        if self.model and hasattr(self.model, 'eval'):
            self.model.eval()


def get_model_device():
    """Get the best available device"""
    if torch.cuda.is_available():
        device = 'cuda'
        logger.info(f"Using GPU: {torch.cuda.get_device_name(0)}")
    else:
        device = 'cpu'
        logger.info("Using CPU")
    
    return device


def get_model_info(model):
    """Get information about the model"""
    try:
        total_params = sum(p.numel() for p in model.parameters())
        trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
        
        return {
            'total_parameters': total_params,
            'trainable_parameters': trainable_params,
            'model_type': str(type(model))
        }
    except Exception as e:
        logger.error(f"Error getting model info: {str(e)}")
        return None
