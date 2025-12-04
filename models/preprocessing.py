"""
Image preprocessing utilities for retinal image analysis
"""

import cv2
import numpy as np
import torch
import logging

logger = logging.getLogger(__name__)


def apply_bilateral_filter(image, d=9, sigma_color=75, sigma_space=75):
    """
    Apply bilateral filter to reduce noise while preserving edges
    
    Args:
        image: Input image (BGR format)
        d: Diameter of pixel neighborhood
        sigma_color: Filter sigma in the color space
        sigma_space: Filter sigma in the coordinate space
    
    Returns:
        Filtered image
    """
    try:
        filtered = cv2.bilateralFilter(image, d, sigma_color, sigma_space)
        return filtered
    except Exception as e:
        logger.error(f"Error applying bilateral filter: {str(e)}")
        return image


def apply_clahe(image):
    """
    Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
    
    Args:
        image: Input image (BGR format)
    
    Returns:
        Image with enhanced contrast
    """
    try:
        # Convert to LAB color space
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        
        # Apply CLAHE to L channel
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        l = clahe.apply(l)
        
        # Merge channels
        lab = cv2.merge([l, a, b])
        
        # Convert back to BGR
        enhanced = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        return enhanced
    except Exception as e:
        logger.error(f"Error applying CLAHE: {str(e)}")
        return image


def preprocess_retinal_image(image_path, img_size=512, use_bilateral=True, use_clahe=True):
    """
    Preprocess retinal image with comprehensive preprocessing pipeline
    
    Args:
        image_path: Path to input image
        img_size: Target image size
        use_bilateral: Whether to apply bilateral filter
        use_clahe: Whether to apply CLAHE
    
    Returns:
        Preprocessed image tensor and original image
    """
    try:
        # Read image
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Could not read image from {image_path}")
        
        original_img = img.copy()
        
        # Resize
        img = cv2.resize(img, (img_size, img_size))
        
        # Apply bilateral filter
        if use_bilateral:
            img = apply_bilateral_filter(img)
        
        # Apply CLAHE
        if use_clahe:
            img = apply_clahe(img)
        
        # Normalize to [0, 1]
        img = img.astype(np.float32) / 255.0
        
        # Convert BGR to RGB
        img_rgb = cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_BGR2RGB)
        img_rgb = img_rgb.astype(np.float32) / 255.0
        
        # Convert to tensor (CHW format)
        img_tensor = torch.from_numpy(img_rgb).permute(2, 0, 1).unsqueeze(0)
        
        logger.info(f"Image preprocessed successfully: {img_tensor.shape}")
        
        return img_tensor, original_img
        
    except Exception as e:
        logger.error(f"Error preprocessing image: {str(e)}")
        return None, None


def normalize_image(image, mean=None, std=None):
    """
    Normalize image with mean and std
    
    Args:
        image: Input image tensor
        mean: Mean values for normalization
        std: Standard deviation values for normalization
    
    Returns:
        Normalized image tensor
    """
    if mean is None:
        mean = torch.tensor([0.485, 0.456, 0.406])
    if std is None:
        std = torch.tensor([0.229, 0.224, 0.225])
    
    try:
        for i in range(3):
            image[:, i, :, :] = (image[:, i, :, :] - mean[i]) / std[i]
        return image
    except Exception as e:
        logger.error(f"Error normalizing image: {str(e)}")
        return image


def resize_image(image, size):
    """Resize image to specified size"""
    try:
        return cv2.resize(image, (size, size), interpolation=cv2.INTER_LINEAR)
    except Exception as e:
        logger.error(f"Error resizing image: {str(e)}")
        return image
