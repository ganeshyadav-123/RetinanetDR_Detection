"""
Configuration file for the Diabetic Retinopathy Detection application
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent.resolve()

# Flask Configuration
class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = False
    TESTING = False
    
    # File upload configuration
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
    
    # Model configuration
    MODEL_PATH = os.path.join(BASE_DIR.parent, 'final_dr_model_full.pt')
    IMG_SIZE = 512
    
    # Database configuration (if needed in future)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Image preprocessing
    USE_BILATERAL = True
    USE_CLAHE = True


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    # In production, ensure these are set via environment variables
    SECRET_KEY = os.environ.get('SECRET_KEY')


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB for testing


# Select configuration based on environment
config_name = os.environ.get('FLASK_ENV', 'development').lower()
if config_name == 'production':
    config = ProductionConfig
elif config_name == 'testing':
    config = TestingConfig
else:
    config = DevelopmentConfig
