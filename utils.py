import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
import cv2

def enhance_image_quality(image):
    """Enhance image quality for better disease detection"""
    
    if isinstance(image, np.ndarray):
        image = Image.fromarray(image)
    
    # Enhance contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(1.2)
    
    # Enhance sharpness
    enhancer = ImageEnhance.Sharpness(image)
    image = enhancer.enhance(1.1)
    
    # Enhance color saturation
    enhancer = ImageEnhance.Color(image)
    image = enhancer.enhance(1.1)
    
    return image

def detect_leaf_area(image):
    """Detect and extract leaf areas from the image"""
    
    # Convert PIL to OpenCV format
    if isinstance(image, Image.Image):
        image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    else:
        image_cv = image
    
    # Convert to HSV for better color detection
    hsv = cv2.cvtColor(image_cv, cv2.COLOR_BGR2HSV)
    
    # Define range for green colors (leaves)
    lower_green = np.array([35, 40, 40])
    upper_green = np.array([85, 255, 255])
    
    # Create mask for green areas
    mask = cv2.inRange(hsv, lower_green, upper_green)
    
    # Apply morphological operations to clean up the mask
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    
    # Apply mask to original image
    result = cv2.bitwise_and(image_cv, image_cv, mask=mask)
    
    # Convert back to PIL
    result_pil = Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    
    return result_pil, mask

def calculate_disease_severity(image, mask=None):
    """Calculate approximate disease severity based on affected area"""
    
    if isinstance(image, Image.Image):
        image_np = np.array(image)
    else:
        image_np = image
    
    # Convert to HSV for analysis
    hsv = cv2.cvtColor(image_np, cv2.COLOR_RGB2HSV)
    
    # Define ranges for healthy green and diseased areas
    healthy_green_lower = np.array([35, 50, 50])
    healthy_green_upper = np.array([85, 255, 255])
    
    diseased_lower = np.array([10, 50, 50])  # Brown/yellow diseased areas
    diseased_upper = np.array([30, 255, 255])
    
    # Create masks
    healthy_mask = cv2.inRange(hsv, healthy_green_lower, healthy_green_upper)
    diseased_mask = cv2.inRange(hsv, diseased_lower, diseased_upper)
    
    # Calculate areas
    healthy_area = np.sum(healthy_mask > 0)
    diseased_area = np.sum(diseased_mask > 0)
    total_area = healthy_area + diseased_area
    
    if total_area > 0:
        severity = diseased_area / total_area
    else:
        severity = 0.0
    
    return {
        'severity_percentage': severity * 100,
        'healthy_area': healthy_area,
        'diseased_area': diseased_area,
        'severity_level': get_severity_level(severity)
    }

def get_severity_level(severity):
    """Convert numerical severity to descriptive level"""
    if severity < 0.1:
        return "Minimal"
    elif severity < 0.3:
        return "Mild"
    elif severity < 0.6:
        return "Moderate"
    else:
        return "Severe"

def extract_color_features(image):
    """Extract color-based features for disease analysis"""
    
    if isinstance(image, Image.Image):
        image_np = np.array(image)
    else:
        image_np = image
    
    # Convert to different color spaces
    lab = cv2.cvtColor(image_np, cv2.COLOR_RGB2LAB)
    hsv = cv2.cvtColor(image_np, cv2.COLOR_RGB2HSV)
    
    # Calculate color statistics
    features = {}
    
    # RGB statistics
    features['mean_r'] = np.mean(image_np[:,:,0])
    features['mean_g'] = np.mean(image_np[:,:,1])
    features['mean_b'] = np.mean(image_np[:,:,2])
    
    # LAB statistics (better for color analysis)
    features['mean_l'] = np.mean(lab[:,:,0])  # Lightness
    features['mean_a'] = np.mean(lab[:,:,1])  # Green-Red
    features['mean_b_lab'] = np.mean(lab[:,:,2])  # Blue-Yellow
    
    # HSV statistics
    features['mean_h'] = np.mean(hsv[:,:,0])  # Hue
    features['mean_s'] = np.mean(hsv[:,:,1])  # Saturation
    features['mean_v'] = np.mean(hsv[:,:,2])  # Value
    
    # Color variance (indicator of disease spots)
    features['color_variance'] = np.var(image_np)
    
    return features

def validate_image(image):
    """Validate uploaded image for plant disease detection"""
    
    errors = []
    warnings = []
    
    # Check image size
    width, height = image.size
    if width < 100 or height < 100:
        errors.append("Image is too small. Please upload an image at least 100x100 pixels.")
    
    # Check aspect ratio
    aspect_ratio = width / height
    if aspect_ratio > 3 or aspect_ratio < 0.33:
        warnings.append("Unusual aspect ratio. Square or rectangular images work best.")
    
    # Check if image is too dark or too bright
    image_np = np.array(image)
    brightness = np.mean(image_np)
    
    if brightness < 50:
        warnings.append("Image appears too dark. Better lighting may improve detection.")
    elif brightness > 200:
        warnings.append("Image appears overexposed. Try reducing lighting.")
    
    # Check for color information
    if len(image_np.shape) < 3:
        errors.append("Please upload a color image for better disease detection.")
    
    return {
        'is_valid': len(errors) == 0,
        'errors': errors,
        'warnings': warnings
    }
