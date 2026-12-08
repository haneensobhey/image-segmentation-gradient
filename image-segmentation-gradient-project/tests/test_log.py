import numpy as np
import pytest
from src.algorithms.log import detect_log

def test_log_output():
    image = np.zeros((30, 30), dtype=np.uint8)
    image[10:20, 10:20] = 255
    result = detect_log(image)
    assert set(result) == {"smoothed", "laplacian", "edges"}
    assert result["edges"].shape == image.shape
    assert result["laplacian"].dtype == np.float32

def test_log_rejects_even_kernel():
    with pytest.raises(ValueError):
        detect_log(np.zeros((10, 10), dtype=np.uint8), kernel_size=4)
