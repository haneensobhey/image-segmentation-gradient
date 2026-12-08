import numpy as np
from src.processing.denoising import gaussian_denoise, median_denoise

def test_filters_preserve_contract_and_input():
    image = np.zeros((15, 15), dtype=np.uint8)
    image[7, 7] = 255
    original = image.copy()
    for output in (gaussian_denoise(image), median_denoise(image)):
        assert output.shape == image.shape
        assert output.dtype == np.uint8
    assert np.array_equal(image, original)
