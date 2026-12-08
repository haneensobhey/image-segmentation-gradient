# Shared Technical Contract

**Status:** Proposed baseline; team approval required before parallel implementation.  
**Version:** 1.0-proposed  
**Owner:** Haneen coordinates the document; all members approve interfaces they consume.

## 1. Runtime and dependencies
- Python 3.11.x is the proposed baseline.
- Required packages: NumPy, opencv-python, SciPy, Matplotlib, Pillow, pytest.
- Tkinter is from the Python standard library; Linux may require the OS package `python3-tk`.
- Install from the repository's `requirements.txt`. Do not add dependencies without documenting purpose and approval.

## 2. Standard image representation
- Working image: `numpy.ndarray`, shape `(height, width)`, exactly 2 dimensions.
- Color input at the loading boundary: 3 channels, explicitly tagged `RGB` or `BGR`.
- The canonical pipeline is grayscale only. `load_image` reads with OpenCV and returns grayscale.
- Canonical pixel dtype: `np.uint8`; range 0..255 inclusive.
- Gradient and Laplacian intermediate arrays: `np.float32`, same height and width.
- Binary edge map: `np.uint8`, 0 for background and 255 for detected edge.
- Never silently interpret a 3-channel array as grayscale.
- Functions must not mutate caller-owned input. Copy before in-place operations.
- Shape must be preserved unless a function explicitly documents otherwise.
- Empty arrays and unsupported dimensions/dtypes must raise clear exceptions.

## 3. Public function interfaces
| Module | Public function | Input | Output |
|---|---|---|---|
| preprocessing | `load_image(path)` | str or Path | grayscale uint8 HxW |
| preprocessing | `to_grayscale(image, color_order='RGB')` | uint8 HxW or HxWx3 | new grayscale uint8 HxW |
| preprocessing | `validate_image(image)` | ndarray | same validated array |
| sobel | `detect_sobel(image, threshold=80.0)` | grayscale uint8, nonnegative threshold | dict: gx, gy, magnitude float32; edges uint8 |
| prewitt | `detect_prewitt(image, threshold=80.0)` | grayscale uint8, nonnegative threshold | same dict format |
| log | `detect_log(image, sigma=1.0, threshold=5.0, kernel_size=5)` | grayscale uint8 | smoothed uint8; laplacian float32; edges uint8 |
| noise | `add_gaussian_noise(image, mean=0.0, sigma=20.0, seed=None)` | grayscale uint8 | new grayscale uint8 |
| noise | `add_salt_pepper_noise(image, amount=0.05, salt_ratio=0.5, seed=None)` | grayscale uint8 | new grayscale uint8 |
| denoising | `gaussian_denoise(image, kernel_size=5, sigma=1.0)` | grayscale uint8 | new grayscale uint8 |
| denoising | `median_denoise(image, kernel_size=3)` | grayscale uint8 | new grayscale uint8 |
| histogram | `calculate_histogram(image)` | grayscale uint8 | int64 shape `(256,)` |
| histogram | `equalize_histogram(image)` | grayscale uint8 | new grayscale uint8 |
| comparison | `compare_detectors(image, threshold=80.0, sigma=1.0, log_threshold=5.0)` | grayscale uint8 | dict of 3 named binary maps |
| comparison | `calculate_metrics(prediction, ground_truth)` | same-shaped binary-like arrays | dict of four float metrics |
| comparison | `save_comparison_grid(original, edge_maps, output_path)` | arrays and path | Path |
| comparison | `save_metrics_csv(rows, output_path)` | non-empty list of dictionaries | Path |
| GUI | `launch_gui()` | none | runs Tk event loop |
| integration | `run_pipeline(image_path, output_dir=..., equalize=False, noise='none', denoise='none')` | path and options | dict containing processed image, maps, comparison path |

## 4. Return conventions and errors
- Detector dictionaries use exact keys `gx`, `gy`, `magnitude`, `edges` for Sobel/Prewitt; LoG uses `smoothed`, `laplacian`, `edges`.
- All edge maps are binary uint8 arrays containing only 0 and 255.
- Raise `TypeError` for wrong Python/NumPy types and `ValueError` for invalid values/shapes. `load_image` raises `FileNotFoundError` when unreadable.
- File-writing functions create parent directories where appropriate and return the written `Path`.
- No function should print progress as a side effect; the application layer may print status.

## 5. Mandatory engineering rules
1. Do not independently redefine shared image formats.
2. Do not create circular imports. Algorithms may import shared validation; processing modules must not import GUI.
3. Avoid unnecessary global mutable variables.
4. Never hardcode a personal computer path.
5. Do not mutate inputs unexpectedly.
6. Do not change public signatures or dictionary keys without approved contract change.
7. Keep shared utilities in `src/processing/image_utils.py`; do not duplicate validators.
8. Algorithm and processing modules must not import Tkinter or Pillow GUI display code.
9. Keep public functions small and documented.
10. Use English identifiers, comments, and docstrings.

## 6. Ownership
- Nada: `src/processing/preprocessing.py`
- Amira: `src/algorithms/sobel.py`
- Asmaa: `src/algorithms/prewitt.py`
- Sadoo: `src/algorithms/log.py`
- Zahraa: `src/processing/noise.py`
- Rayan: `src/processing/denoising.py`
- Roqa: `src/processing/histogram.py`
- Amal: `src/evaluation/comparison.py` and experiment artifacts
- Rana: `src/interface/gui.py`
- Haneen: `src/main.py`, root launcher, integration coordination, shared documentation
- Shared protected files: `src/processing/image_utils.py`, `src/config.py`, contract/interface documents, `requirements.txt`. Changes require review from affected members and Haneen.

## 7. Contract compliance checklist
Before a PR, each member confirms:
- [ ] Exact function name and signature retained.
- [ ] Input shape/dtype/range validated.
- [ ] Output shape/dtype/range match contract.
- [ ] Input remains unchanged.
- [ ] Clear exceptions for invalid inputs.
- [ ] English docstring and type hints included.
- [ ] Unit tests pass.
- [ ] No GUI import in processing/algorithm code.
- [ ] No unapproved dependencies or interface changes.
- [ ] Member guide and module interface remain accurate.

## 8. Approval
All 10 members should review the proposed representation and interfaces. Record acceptance in `docs/DECISION_LOG.md`. Parallel implementation should begin only after approval. Until then, treat this contract as a proposed interface baseline, not a claim that the team has approved it.
