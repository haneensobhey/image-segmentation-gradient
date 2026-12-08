"""Noise simulation. Owned by Zahraa."""
import numpy as np
from src.processing.image_utils import validate_grayscale, to_uint8

def add_gaussian_noise(image: np.ndarray, mean: float = 0.0, sigma: float = 20.0,
                       seed: int | None = None) -> np.ndarray:
    """Add reproducible Gaussian noise; sigma is measured in pixel levels."""
    validate_grayscale(image)
    if sigma < 0:
        raise ValueError("sigma must be non-negative.")
    rng = np.random.default_rng(seed)
    noisy = image.astype(np.float32) + rng.normal(mean, sigma, image.shape)
    return to_uint8(noisy)

def add_salt_pepper_noise(image: np.ndarray, amount: float = 0.05,
                          salt_ratio: float = 0.5, seed: int | None = None) -> np.ndarray:
    """Add impulse noise; amount is the fraction of pixels affected."""
    validate_grayscale(image)
    if not 0 <= amount <= 1 or not 0 <= salt_ratio <= 1:
        raise ValueError("amount and salt_ratio must be between 0 and 1.")
    rng = np.random.default_rng(seed)
    result = image.copy()
    count = int(round(amount * image.size))
    indices = rng.choice(image.size, size=count, replace=False)
    salt_count = int(round(count * salt_ratio))
    flat = result.reshape(-1)
    flat[indices[:salt_count]] = 255
    flat[indices[salt_count:]] = 0
    return result
