import numpy as np
from src.processing.histogram import calculate_histogram, equalize_histogram

def test_histogram_counts_all_pixels():
    image = np.array([[0, 0, 255], [20, 20, 20]], dtype=np.uint8)
    hist = calculate_histogram(image)
    assert hist.shape == (256,)
    assert hist.sum() == image.size
    assert hist[20] == 3

def test_equalization_preserves_shape_dtype():
    image = np.tile(np.arange(256, dtype=np.uint8), (4, 1))
    output = equalize_histogram(image)
    assert output.shape == image.shape and output.dtype == np.uint8
