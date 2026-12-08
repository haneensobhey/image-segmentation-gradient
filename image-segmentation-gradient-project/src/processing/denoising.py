"""Noise reduction filters. Owned by Rayan."""
import cv2
import numpy as np
from src.processing.image_utils import validate_grayscale, ensure_odd_kernel_size

def gaussian_denoise(image: np.ndarray, kernel_size: int = 5, sigma: float = 1.0) -> np.ndarray:
    """Reduce smooth Gaussian noise with a Gaussian blur."""
    validate_grayscale(image)
    ensure_odd_kernel_size(kernel_size)
    if sigma <= 0:
        raise ValueError("sigma must be > 0.")
    return cv2.GaussianBlur(image.copy(), (kernel_size, kernel_size), sigma)

def median_denoise(image: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    """Reduce salt-and-pepper noise with a median filter."""
    validate_grayscale(image)
    ensure_odd_kernel_size(kernel_size)
    return cv2.medianBlur(image.copy(), kernel_size)
