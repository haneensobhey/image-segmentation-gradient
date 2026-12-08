"""Prewitt edge detector.

Input:
    A 2-D grayscale NumPy array with dtype uint8.

Output:
    A dictionary containing:
        gx: horizontal gradient (float32)
        gy: vertical gradient (float32)
        magnitude: gradient magnitude (float32)
        edges: binary edge map (uint8, values 0 or 255)
"""

import cv2
import numpy as np

from src.processing.image_utils import validate_grayscale


PREWITT_X = np.array(
    [
        [-1, 0, 1],
        [-1, 0, 1],
        [-1, 0, 1],
    ],
    dtype=np.float32,
)

PREWITT_Y = np.array(
    [
        [-1, -1, -1],
        [0, 0, 0],
        [1, 1, 1],
    ],
    dtype=np.float32,
)


def detect_prewitt(
    image: np.ndarray,
    threshold: float = 80.0,
) -> dict[str, np.ndarray]:
    """Detect edges using the Prewitt operator.

    Args:
        image: Grayscale image as a 2-D uint8 NumPy array.
        threshold: Minimum gradient magnitude required to mark an edge.

    Returns:
        Dictionary with gx, gy, magnitude, and edges arrays.

    Raises:
        TypeError: If image is not a uint8 NumPy array.
        ValueError: If image is not a valid grayscale image or threshold
            is negative.
    """
    validate_grayscale(image)

    if threshold < 0:
        raise ValueError("threshold must be non-negative.")

    # Calculate gradients in the horizontal and vertical directions.
    gx = cv2.filter2D(image, cv2.CV_32F, PREWITT_X)
    gy = cv2.filter2D(image, cv2.CV_32F, PREWITT_Y)

    # Combine both gradients to measure edge strength.
    magnitude = cv2.magnitude(gx, gy)

    # Convert the gradient magnitude into a binary edge map.
    edges = (magnitude >= threshold).astype(np.uint8) * 255

    return {
        "gx": gx,
        "gy": gy,
        "magnitude": magnitude,
        "edges": edges,
    }
