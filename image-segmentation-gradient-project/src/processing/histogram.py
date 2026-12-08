"""Histogram analysis and equalization. Owned by Roqa."""
import cv2
import numpy as np
from src.processing.image_utils import validate_grayscale

def calculate_histogram(image: np.ndarray) -> np.ndarray:
    """Return a 256-bin histogram as a one-dimensional int64 array."""
    validate_grayscale(image)
    return np.bincount(image.ravel(), minlength=256).astype(np.int64)

def equalize_histogram(image: np.ndarray) -> np.ndarray:
    """Apply global histogram equalization and return a new grayscale image."""
    validate_grayscale(image)
    return cv2.equalizeHist(image.copy())
