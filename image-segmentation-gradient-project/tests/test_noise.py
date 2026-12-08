import numpy as np
from src.processing.noise import add_gaussian_noise, add_salt_pepper_noise

def test_gaussian_seed_reproducible_and_non_mutating():
    image = np.full((20, 20), 120, dtype=np.uint8)
    original = image.copy()
    a = add_gaussian_noise(image, seed=7)
    b = add_gaussian_noise(image, seed=7)
    assert np.array_equal(a, b)
    assert np.array_equal(image, original)

def test_salt_pepper_seed_reproducible():
    image = np.full((10, 10), 100, dtype=np.uint8)
    assert np.array_equal(add_salt_pepper_noise(image, seed=3),
                          add_salt_pepper_noise(image, seed=3))
