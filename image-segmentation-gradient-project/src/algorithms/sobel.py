"""Sobel edge detector. Owned by Amira."""
import cv2
import numpy as np
from src.processing.image_utils import validate_grayscale

def detect_sobel(image: np.ndarray, threshold: float = 80.0) -> dict[str, np.ndarray]:
    """Return Sobel x/y gradients, magnitude and a binary edge map."""
    validate_grayscale(image)
    if threshold < 0:
        raise ValueError("threshold must be non-negative.")
    source = image.copy()
    gx = cv2.Sobel(source, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(source, cv2.CV_32F, 0, 1, ksize=3)
    magnitude = cv2.magnitude(gx, gy)
    edges = (magnitude >= threshold).astype(np.uint8) * 255
    return {"gx": gx, "gy": gy, "magnitude": magnitude, "edges": edges}
