# Integration Guide

## Purpose
This guide explains how the independently owned modules connect. The integration coordinator is Haneen; each module owner remains responsible for fixing and validating their own module.

## Import direction
- `src.processing` contains shared image handling and transformations.
- `src.algorithms` contains independent edge detectors.
- `src.evaluation` calls the three detectors and evaluates their outputs.
- `src.main` orchestrates the pipeline.
- `src.interface.gui` is an outer user interface that calls public functions.
- Algorithms and processing modules must never import `src.main` or the GUI.

## One complete data journey
1. The user selects an image file.
2. `load_image(path)` reads it and returns grayscale `uint8`, shape `(height, width)`.
3. Optional `equalize_histogram(image)` returns an enhanced image.
4. Optional `add_gaussian_noise(...)` or `add_salt_pepper_noise(...)` creates a new noisy image.
5. Optional `gaussian_denoise(...)` or `median_denoise(...)` returns a filtered image.
6. `compare_detectors(image)` calls Sobel, Prewitt, and LoG using the same processed input.
7. Each detector returns a binary edge map with the same height and width.
8. `save_comparison_grid(...)` saves a visual comparison; the application saves each edge map.
9. The GUI displays the output and lets the user save the full-resolution result.

## Example call
```python
from src.main import run_pipeline

result = run_pipeline(
    "data/raw/example.png",
    output_dir="results/demo",
    equalize=True,
    noise="gaussian",
    denoise="gaussian",
)
print(result["edge_maps"].keys())
print(result["comparison_path"])
```

## Run modules independently
From repository root:
```bash
python -c "from src.processing.preprocessing import load_image; print('preprocessing import OK')"
python -c "from src.algorithms.sobel import detect_sobel; print('Sobel import OK')"
python -m pytest tests/test_sobel.py -q
```
Use the tests as the preferred independent check; do not add `if __name__ == '__main__'` demo code to production modules unless the team approves it.

## Run the full application
```bash
python -m pytest -q
python main.py data/raw/example.png
python main.py --gui
```

## Integration failure checklist
- Run from repository root.
- Confirm virtual environment is active.
- Check the import path starts with `src.`.
- Print array `shape`, `dtype`, `min`, and `max` at the failing boundary.
- Confirm grayscale HxW uint8 format.
- Compare function signature and return keys with the contract.
- Run the failing module test alone, then the integration test.
- Assign the defect to the owner of the failing module. Haneen coordinates diagnosis and records the issue; she does not rewrite that module.

## Handoffs
| Producer | Delivers | Consumer |
|---|---|---|
| Nada | grayscale HxW uint8 image | all processing and detector modules |
| Zahraa | noisy grayscale image | Rayan, Amal, Rana, Haneen |
| Rayan | denoised grayscale image | detector modules, Amal, Rana, Haneen |
| Roqa | equalized image and histogram | detector modules, Amal, Rana, Haneen |
| Amira | Sobel result dictionary | Amal, Rana, Haneen |
| Asmaa | Prewitt result dictionary | Amal, Rana, Haneen |
| Sadoo | LoG result dictionary | Amal, Rana, Haneen |
| Amal | edge-map dictionary, metrics/plots | Rana, Haneen, report |
| Rana | GUI entry point | end users and demo |
| Haneen | integrated pipeline and tests | whole team |
