import numpy as np
import pytest
from src.processing.preprocessing import to_grayscale, validate_image, load_image

def test_grayscale_copy_and_validation():
    image = np.arange(16, dtype=np.uint8).reshape(4, 4)
    result = to_grayscale(image)
    assert result.shape == image.shape and result.dtype == np.uint8
    assert not np.shares_memory(result, image)
    assert validate_image(result) is result

def test_rgb_conversion_shape():
    rgb = np.zeros((5, 6, 3), dtype=np.uint8)
    assert to_grayscale(rgb, color_order="RGB").shape == (5, 6)

def test_invalid_dimensions():
    with pytest.raises(ValueError):
        to_grayscale(np.zeros((2, 2, 4), dtype=np.uint8))
