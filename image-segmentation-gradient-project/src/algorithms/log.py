"""Laplacian of Gaussian edge detector. Owned by Sadoo."""
import cv2
import numpy as np
from scipy import ndimage
from src.processing.image_utils import validate_grayscale, ensure_odd_kernel_size

def detect_log(image: np.ndarray, sigma: float = 1.0, threshold: float = 5.0,
               kernel_size: int = 5) -> dict[str, np.ndarray]:
    """Smooth, apply Laplacian, and detect sign changes across neighboring pixels."""
    validate_grayscale(image)
    ensure_odd_kernel_size(kernel_size)
    if sigma <= 0 or threshold < 0:
        raise ValueError("sigma must be > 0 and threshold must be >= 0.")
    smooth = cv2.GaussianBlur(image.copy(), (kernel_size, kernel_size), sigma)
    laplacian = ndimage.laplace(smooth.astype(np.float32))
    positive = laplacian > 0
    negative = laplacian < 0
    zero_crossing = np.zeros(image.shape, dtype=bool)
    for axis in (0, 1):
        shifted = np.roll(laplacian, 1, axis=axis)
        shifted_positive = np.roll(positive, 1, axis=axis)
        shifted_negative = np.roll(negative, 1, axis=axis)
        crossing = ((positive & shifted_negative) | (negative & shifted_positive))
        strength = np.abs(laplacian - shifted)
        zero_crossing |= crossing & (strength >= threshold)
    edges = zero_crossing.astype(np.uint8) * 255
    return {"smoothed": smooth, "laplacian": laplacian, "edges": edges}
