"""Image loading and standardization. Owned by Nada."""
from __future__ import annotations
from pathlib import Path
import cv2
import numpy as np
from src.processing.image_utils import validate_grayscale

def load_image(path: str | Path) -> np.ndarray:
    """Load an image from disk and return a grayscale uint8 copy."""
    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise FileNotFoundError(f"Could not read image: {path}")
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

def to_grayscale(image: np.ndarray, *, color_order: str = "RGB") -> np.ndarray:
    """Convert a 2-D grayscale or 3-channel color array to grayscale uint8."""
    if not isinstance(image, np.ndarray) or image.size == 0:
        raise ValueError("image must be a non-empty NumPy array.")
    if image.ndim == 2:
        if image.dtype != np.uint8:
            raise TypeError("Grayscale input must use uint8.")
        return image.copy()
    if image.ndim != 3 or image.shape[2] != 3:
        raise ValueError("Color input must have shape (height, width, 3).")
    if image.dtype != np.uint8:
        raise TypeError("Color input must use uint8.")
    order = color_order.upper()
    if order == "RGB":
        code = cv2.COLOR_RGB2GRAY
    elif order == "BGR":
        code = cv2.COLOR_BGR2GRAY
    else:
        raise ValueError("color_order must be 'RGB' or 'BGR'.")
    return cv2.cvtColor(image, code)

def validate_image(image: np.ndarray) -> np.ndarray:
    """Validate the project's standard grayscale representation."""
    validate_grayscale(image)
    return image
