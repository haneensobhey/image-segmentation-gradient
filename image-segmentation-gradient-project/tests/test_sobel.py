import numpy as np
import pytest
from src.algorithms.sobel import detect_sobel

def test_sobel_contract_and_no_mutation():
    image = np.zeros((32, 32), dtype=np.uint8)
    image[:, 16:] = 255
    original = image.copy()
    result = detect_sobel(image, threshold=50)
    assert set(result) == {"gx", "gy", "magnitude", "edges"}
    assert result["edges"].shape == image.shape
    assert result["edges"].dtype == np.uint8
    assert set(np.unique(result["edges"])).issubset({0, 255})
    assert np.array_equal(image, original)

def test_sobel_rejects_color():
    with pytest.raises(ValueError):
        detect_sobel(np.zeros((4, 4, 3), dtype=np.uint8))
def test_sobel_finds_edge_in_correct_place():
    image = np.zeros((32, 32), dtype=np.uint8)
    image[:, 16:] = 255

    edges = detect_sobel(image)["edges"]

    columns = np.unique(np.nonzero(edges)[1])
    assert columns.tolist() == [15, 16]