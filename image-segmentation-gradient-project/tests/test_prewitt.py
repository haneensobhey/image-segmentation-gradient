import numpy as np
from src.algorithms.prewitt import detect_prewitt

def test_prewitt_output():
    image = np.zeros((20, 20), dtype=np.uint8)
    image[10:, :] = 200
    result = detect_prewitt(image)
    assert result["gx"].shape == image.shape
    assert result["gy"].dtype == np.float32
    assert result["edges"].dtype == np.uint8
