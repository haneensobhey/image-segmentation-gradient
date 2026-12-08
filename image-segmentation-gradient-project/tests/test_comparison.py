import numpy as np
import pytest
from src.evaluation.comparison import compare_detectors, calculate_metrics, save_comparison_grid

def test_compare_returns_three_maps(tmp_path):
    image = np.zeros((24, 24), dtype=np.uint8)
    image[6:18, 6:18] = 255
    maps = compare_detectors(image)
    assert set(maps) == {"Sobel", "Prewitt", "LoG"}
    assert all(value.shape == image.shape for value in maps.values())
    path = save_comparison_grid(image, maps, tmp_path / "grid.png")
    assert path.exists()

def test_metrics_known_counts():
    pred = np.array([[255, 255], [0, 0]], dtype=np.uint8)
    truth = np.array([[255, 0], [255, 0]], dtype=np.uint8)
    metrics = calculate_metrics(pred, truth)
    assert metrics["precision"] == 0.5
    assert metrics["recall"] == 0.5
    assert metrics["f1"] == 0.5
    assert metrics["iou"] == 1/3

def test_metrics_shape_mismatch():
    with pytest.raises(ValueError):
        calculate_metrics(np.zeros((2,2)), np.zeros((3,3)))
