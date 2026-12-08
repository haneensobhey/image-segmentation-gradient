#############Rayan
"""Noise simulation functions for grayscale images."""

import numpy as np

from src.processing.image_utils import validate_grayscale, to_uint8


def _validate_number(value, name):
    """Validate a finite numeric parameter."""
    if isinstance(value, (bool, np.bool_)) or not isinstance(
        value, (int, float, np.integer, np.floating)
    ):
        raise TypeError(f"{name} must be a numeric value.")

    if not np.isfinite(value):
        raise ValueError(f"{name} must be finite.")


def add_gaussian_noise(
    image: np.ndarray,
    mean: float = 0.0,
    sigma: float = 20.0,
    seed: int | None = None,
) -> np.ndarray:
    """Add reproducible Gaussian noise to a grayscale uint8 image."""
    validate_grayscale(image)

    _validate_number(mean, "mean")
    _validate_number(sigma, "sigma")

    if sigma < 0:
        raise ValueError("sigma must be non-negative.")

    if seed is not None and (
        isinstance(seed, (bool, np.bool_))
        or not isinstance(seed, (int, np.integer))
    ):
        raise TypeError("seed must be an integer or None.")

    rng = np.random.default_rng(seed)

    noise = rng.normal(mean, sigma, image.shape)
    noisy_image = image.astype(np.float32) + noise

    return to_uint8(noisy_image)


def add_salt_pepper_noise(
    image: np.ndarray,
    amount: float = 0.05,
    salt_ratio: float = 0.5,
    seed: int | None = None,
) -> np.ndarray:
    """Add reproducible salt-and-pepper noise to a grayscale uint8 image."""
    validate_grayscale(image)

    _validate_number(amount, "amount")
    _validate_number(salt_ratio, "salt_ratio")

    if not 0 <= amount <= 1:
        raise ValueError("amount must be between 0 and 1.")

    if not 0 <= salt_ratio <= 1:
        raise ValueError("salt_ratio must be between 0 and 1.")

    if seed is not None and (
        isinstance(seed, (bool, np.bool_))
        or not isinstance(seed, (int, np.integer))
    ):
        raise TypeError("seed must be an integer or None.")

    rng = np.random.default_rng(seed)

    result = image.copy()

    total_pixels = image.size
    noisy_pixels = int(round(amount * total_pixels))

    indices = rng.choice(
        total_pixels,
        size=noisy_pixels,
        replace=False,
    )

    salt_pixels = int(round(noisy_pixels * salt_ratio))

    flat_result = result.reshape(-1)

    flat_result[indices[:salt_pixels]] = 255
    flat_result[indices[salt_pixels:]] = 0

    return result
