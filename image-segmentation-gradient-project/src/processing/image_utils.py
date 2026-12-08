"""Shared image validation and conversion helpers."""
from __future__ import annotations
import numpy as np

def validate_grayscale(image: np.ndarray, *, name: str = "image") -> np.ndarray:
    """Validate a non-empty 2-D uint8 grayscale image and return it unchanged."""
    if not isinstance(image, np.ndarray):
        raise TypeError(f"{name} must be a NumPy array.")
    if image.ndim != 2:
        raise ValueError(f"{name} must be a 2-D grayscale array; received shape {image.shape}.")
    if image.size == 0:
        raise ValueError(f"{name} must not be empty.")
    if image.dtype != np.uint8:
        raise TypeError(f"{name} must have dtype uint8; received {image.dtype}.")
    return image

def to_uint8(image: np.ndarray) -> np.ndarray:
    """Clip numeric image values to [0, 255] and return a uint8 copy."""
    if not isinstance(image, np.ndarray) or not np.issubdtype(image.dtype, np.number):
        raise TypeError("image must be a numeric NumPy array.")
    return np.clip(image, 0, 255).astype(np.uint8)

def ensure_odd_kernel_size(size: int, *, minimum: int = 3) -> int:
    """Validate an odd positive kernel size."""
    if not isinstance(size, int) or size < minimum or size % 2 == 0:
        raise ValueError(f"kernel_size must be an odd integer >= {minimum}.")
    return size
