import numpy as np
import cv2
from skimage import exposure

ALLOWED_TYPES = ["image/jpeg", "image/png"]

def validate_file_type(upload_file):
    if upload_file.content_type not in ALLOWED_TYPES:
        return False, "Only JPG/PNG images are allowed"
    return True, ""

def load_image(pil_image):
    # PIL -> OpenCV (BGR)
    img = np.array(pil_image)
    return cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

def check_blur(img):
    # Variance of Laplacian (low = blurry)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    score = cv2.Laplacian(gray, cv2.CV_64F).var()
    return score > 80  # threshold

def check_brightness(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mean = gray.mean()
    return 60 < mean < 200  # avoid too dark/bright

def basic_quality_checks(img):
    if not check_blur(img):
        return False, "Image appears blurry. Please upload a clearer photo."
    if not check_brightness(img):
        return False, "Lighting is not suitable. Use natural light."
    return True, ""

# --- Lightweight region heuristics (not perfect, but useful for demo) ---

def is_likely_palm(img):
    # Skin-tone-ish + relatively uniform region
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # crude skin mask range
    lower = np.array([0, 30, 60])
    upper = np.array([20, 150, 255])
    mask = cv2.inRange(hsv, lower, upper)
    ratio = mask.mean() / 255.0
    return ratio > 0.15  # enough skin pixels

def is_likely_eyelid(img):
    # Look for a bright/pinkish inner region + edges (eye structure)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    edge_ratio = edges.mean() / 255.0
    # eyelid images tend to have more edges than flat palm
    return edge_ratio > 0.03