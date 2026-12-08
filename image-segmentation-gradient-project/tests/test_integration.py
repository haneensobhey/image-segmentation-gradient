import cv2
import numpy as np
from src.evaluation.comparison import compare_detectors
from src.main import run_pipeline
from src.processing.denoising import gaussian_denoise
from src.processing.histogram import equalize_histogram
from src.processing.noise import add_gaussian_noise


def test_processing_to_detection_flow():
    image = np.zeros((40, 40), dtype=np.uint8)
    image[10:30, 10:30] = 180
    changed = equalize_histogram(image)
    noisy = add_gaussian_noise(changed, seed=11)
    clean = gaussian_denoise(noisy)
    maps = compare_detectors(clean)
    assert len(maps) == 3
    assert all(edge.shape == image.shape for edge in maps.values())


def test_run_pipeline_saves_outputs(tmp_path):
    image = np.zeros((32, 32), dtype=np.uint8)
    image[8:24, 8:24] = 180
    source = tmp_path / "input.png"
    cv2.imwrite(str(source), image)

    run_pipeline(source, output_dir=tmp_path / "out")

    for name in ("sobel_edges", "prewitt_edges", "log_edges", "comparison"):
        assert (tmp_path / "out" / f"{name}.png").exists()