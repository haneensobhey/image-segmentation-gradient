import numpy as np
from src.evaluation.comparison import compare_detectors
from src.processing.noise import add_gaussian_noise
from src.processing.denoising import gaussian_denoise
from src.processing.histogram import equalize_histogram

def test_processing_to_detection_flow():
    image = np.zeros((40, 40), dtype=np.uint8)
    image[10:30, 10:30] = 180
    changed = equalize_histogram(image)
    noisy = add_gaussian_noise(changed, seed=11)
    clean = gaussian_denoise(noisy)
    maps = compare_detectors(clean)
    assert len(maps) == 3
    assert all(edge.shape == image.shape for edge in maps.values())
