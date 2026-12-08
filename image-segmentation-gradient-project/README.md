<<<<<<< HEAD
# Image Segmentation Using Gradient-Based Edge Detection

A modular Digital Image Processing project that studies Sobel, Prewitt, and Laplacian of Gaussian (LoG) edge detection, and how preprocessing, noise, denoising, and histogram equalization affect the resulting edge maps.

## Problem statement
Images contain intensity changes that often correspond to object boundaries. Edge detectors highlight these changes. Their outputs are **edge maps**, not semantic labels: an edge map does not identify object classes or guarantee closed, complete object regions. Boundary-based segmentation may use edge maps as one stage, followed by grouping, contour completion, or region analysis.

## Objectives
- Load and standardize images.
- Experiment with Sobel, Prewitt, and LoG.
- Add Gaussian and salt-and-pepper noise reproducibly.
- Apply suitable denoising filters.
- Study histogram equalization and contrast effects.
- Compare detectors under controlled conditions.
- Evaluate against ground-truth boundaries when available.
- Provide a desktop GUI and reproducible results.

## Features
Image loading, grayscale conversion, noise simulation, Gaussian/median filtering, histogram calculation/equalization, three edge detectors, comparison grids, CSV metrics, Tkinter interface, pytest tests.

## Technologies
Python 3.11 (proposed), NumPy, OpenCV, SciPy, Matplotlib, Pillow, pytest, and Python's Tkinter.

## Architecture
Public modules live under `src/`. Processing and algorithms do not import the GUI. `src/main.py` orchestrates the pipeline; the GUI calls the same public functions. See [Technical Architecture](docs/TECHNICAL_ARCHITECTURE.md), [Integration Guide](docs/INTEGRATION_GUIDE.md), and [Shared Contract](docs/SHARED_TECHNICAL_CONTRACT.md).

## Repository structure
```text
src/algorithms/       Sobel, Prewitt, LoG
src/processing/       loading, noise, denoising, histogram, shared validation
src/evaluation/       comparison, metrics, plots, CSV
src/interface/        Tkinter GUI
tests/                automated tests
docs/                 project and team documentation
docs/members/         individual learning/work guides
data/raw/             local input images (not committed)
results/              generated outputs (not committed)
assets/               approved project assets
.github/              PR and issue templates
```

## Installation
Python 3.11 is the proposed baseline. Tkinter is included with most standard Windows/macOS Python installers; on some Linux distributions install the OS package `python3-tk`.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run
From the repository root:
```bash
python main.py --gui
python main.py data/raw/sample.png
python main.py data/raw/sample.png --equalize --noise gaussian --denoise gaussian
```
The command-line pipeline saves edge maps and `comparison.png` in `results/`. The GUI supports upload, processing operations, detection, and saving a result.

## Test
```bash
python -m pytest -q
```
Tests use synthetic arrays; no external image dataset is required.

## Official team responsibilities
| Member | Responsibility | Main deliverable |
|---|---|---|
| Nada | Image Loading & Preprocessing | `preprocessing.py` |
| Amira | Sobel Edge Detection | `sobel.py` |
| Asmaa | Prewitt Edge Detection | `prewitt.py` |
| Sadoo | Laplacian of Gaussian (LoG) | `log.py` |
| Zahraa | Noise Addition | `noise.py` |
| Rayan | Noise Removal | `denoising.py` |
| Roqa | Histogram Equalization | `histogram.py` |
| Amal | Comparison & Evaluation | `comparison.py` and result tables/plots |
| Rana | GUI Development | `gui.py` |
| Haneen | Integration, Testing & Documentation | `main.py`, integration, final report |

## Contribution
Read [START_HERE](docs/START_HERE.md), your member guide, the shared contract, and [CONTRIBUTING](docs/CONTRIBUTING.md) before coding. Work on your assigned feature branch and open a pull request. Do not change shared interfaces without approval.

## Expected outputs
Three binary edge maps, comparison visualization, optional metric CSV, and a final report documenting settings, observations, limitations, and evidence.

## Known limitations
- Classical edge detectors do not perform semantic segmentation.
- Default thresholds are starting values, not universally optimal.
- LoG zero-crossing behavior depends on smoothing and threshold settings.
- Metric scores require aligned, meaningful ground-truth boundaries.
- GUI controls currently use simple defaults; richer parameter widgets and side-by-side previews are team extension tasks.
- Dataset selection and final experimental protocol require team approval.

# image-segmentation-gradient-project
