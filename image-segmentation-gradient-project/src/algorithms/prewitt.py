"""Prewitt edge detector. Owned by Asmaa."""
import cv2
import numpy as np
from src.processing.image_utils import validate_grayscale

PREWITT_X = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]], dtype=np.float32)
PREWITT_Y = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]], dtype=np.float32)

def detect_prewitt(image: np.ndarray, threshold: float = 80.0) -> dict[str, np.ndarray]:
    """Return Prewitt x/y gradients, magnitude and a binary edge map."""
    validate_grayscale(image)
    if threshold < 0:
        raise ValueError("threshold must be non-negative.")
    gx = cv2.filter2D(image.copy(), cv2.CV_32F, PREWITT_X)
    gy = cv2.filter2D(image.copy(), cv2.CV_32F, PREWITT_Y)
    magnitude = cv2.magnitude(gx, gy)
    edges = (magnitude >= threshold).astype(np.uint8) * 255
    return {"gx": gx, "gy": gy, "magnitude": magnitude, "edges": edges}
