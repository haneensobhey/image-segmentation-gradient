"""Noise removal for grayscale images (Gaussian and median filtering).

Owner: Roqa (Noise Removal). Location in the repository:
``src/processing/denoising.py``.

Contract summary (see docs/SHARED_TECHNICAL_CONTRACT.md):
    * Input and output are 2-D ``numpy.uint8`` arrays (values 0..255).
    * The input array is never modified; a new array is returned.
    * Shape and dtype are preserved.
    * ``TypeError`` is raised for wrong types, ``ValueError`` for invalid values.
    * Nothing is printed and no GUI code is imported.

Which filter for which noise:
    * ``gaussian_denoise``: suited to Gaussian (additive, random) noise.
    * ``median_denoise``: suited to salt-and-pepper (impulse) noise.
"""

from __future__ import annotations

import numbers

import cv2
import numpy as np

from src.processing.preprocessing import validate_image

__all__ = ["gaussian_denoise", "median_denoise"]


def _check_kernel_size(kernel_size: int) -> int:
    """Validate that ``kernel_size`` is an odd integer of at least 3.

    Args:
        kernel_size: Side length of the square filter window.

    Returns:
        The same value as a plain ``int``.

    Raises:
        TypeError: If ``kernel_size`` is not an integer (``bool`` is rejected).
        ValueError: If ``kernel_size`` is smaller than 3 or even.
    """
    if isinstance(kernel_size, bool) or not isinstance(kernel_size, numbers.Integral):
        raise TypeError("kernel_size must be an integer")
    kernel_size = int(kernel_size)
    if kernel_size < 3 or kernel_size % 2 == 0:
        raise ValueError("kernel_size must be an odd integer >= 3")
    return kernel_size


def gaussian_denoise(image: np.ndarray, kernel_size: int = 5, sigma: float = 1.0) -> np.ndarray:
    """Reduce noise with a Gaussian low-pass filter.

    Each pixel is replaced by a weighted average of its neighbours, where
    nearby pixels weigh more. This smooths random (Gaussian) noise but also
    blurs edges: a larger ``kernel_size`` or ``sigma`` removes more noise and
    blurs more.

    Args:
        image: Grayscale image, 2-D ``uint8``.
        kernel_size: Odd window size, at least 3 (for example 3, 5, 7).
        sigma: Standard deviation of the Gaussian, must be greater than 0.

    Returns:
        A new grayscale ``uint8`` array with the same shape as ``image``.

    Raises:
        TypeError: If ``image`` is not a valid array, or ``kernel_size`` /
            ``sigma`` have the wrong type.
        ValueError: If the image is empty or not 2-D, ``kernel_size`` is not
            an odd integer >= 3, or ``sigma`` is not positive.
    """
    validate_image(image)
    kernel_size = _check_kernel_size(kernel_size)
    if isinstance(sigma, bool) or not isinstance(sigma, numbers.Real):
        raise TypeError("sigma must be a real number")
    sigma = float(sigma)
    if not np.isfinite(sigma) or sigma <= 0.0:
        raise ValueError("sigma must be a finite number greater than 0")

    # cv2.GaussianBlur returns a new array, so the caller's image is untouched.
    result = cv2.GaussianBlur(image, (kernel_size, kernel_size), sigmaX=sigma, sigmaY=sigma)
    return result.astype(np.uint8, copy=False)


def median_denoise(image: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    """Reduce impulse (salt-and-pepper) noise with a median filter.

    Each pixel is replaced by the median of its neighbourhood, so isolated
    extreme values (0 or 255) are discarded instead of being averaged in.
    Edges are preserved better than with a Gaussian filter, but a large
    ``kernel_size`` removes thin lines and small details.

    Args:
        image: Grayscale image, 2-D ``uint8``.
        kernel_size: Odd window size, at least 3 (for example 3, 5, 7).

    Returns:
        A new grayscale ``uint8`` array with the same shape as ``image``.

    Raises:
        TypeError: If ``image`` is not a valid array or ``kernel_size`` is
            not an integer.
        ValueError: If the image is empty or not 2-D, or ``kernel_size`` is
            not an odd integer >= 3.
    """
    validate_image(image)
    kernel_size = _check_kernel_size(kernel_size)

    # Copy first: cv2.medianBlur may need a contiguous buffer, and we never
    # want to share memory with the caller's array.
    result = cv2.medianBlur(np.ascontiguousarray(image.copy()), kernel_size)
    return result.astype(np.uint8, copy=False)
