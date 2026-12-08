# Module Interfaces

All signatures below mirror the starter code and Shared Technical Contract v1.0-proposed. Paths are relative to the repository root.

## Preprocessing — Nada
```python
load_image(path: str | Path) -> np.ndarray
to_grayscale(image: np.ndarray, *, color_order: str = "RGB") -> np.ndarray
validate_image(image: np.ndarray) -> np.ndarray
```
`load_image` returns HxW uint8 grayscale; raises `FileNotFoundError` if unreadable. `to_grayscale` accepts uint8 HxW or HxWx3 and returns a new HxW array. Example: `gray = to_grayscale(rgb_array, color_order="RGB")`.

## Sobel — Amira
```python
detect_sobel(image: np.ndarray, threshold: float = 80.0) -> dict[str, np.ndarray]
```
Returns `gx`, `gy`, `magnitude` as float32 HxW and `edges` as uint8 HxW (0/255). Example: `result = detect_sobel(gray, threshold=90); edge_map = result["edges"]`.

## Prewitt — Asmaa
```python
detect_prewitt(image: np.ndarray, threshold: float = 80.0) -> dict[str, np.ndarray]
```
Same return keys and shape/dtypes as Sobel.

## LoG — Sadoo
```python
detect_log(image: np.ndarray, sigma: float = 1.0, threshold: float = 5.0, kernel_size: int = 5) -> dict[str, np.ndarray]
```
Returns `smoothed` uint8 HxW, `laplacian` float32 HxW, and `edges` uint8 HxW. `sigma > 0`, threshold >= 0, odd kernel >= 3.

## Noise — Zahraa
```python
add_gaussian_noise(image: np.ndarray, mean: float = 0.0, sigma: float = 20.0, seed: int | None = None) -> np.ndarray
add_salt_pepper_noise(image: np.ndarray, amount: float = 0.05, salt_ratio: float = 0.5, seed: int | None = None) -> np.ndarray
```
Both return a new uint8 HxW image. Seed makes output repeatable.

## Denoising — Rayan
```python
gaussian_denoise(image: np.ndarray, kernel_size: int = 5, sigma: float = 1.0) -> np.ndarray
median_denoise(image: np.ndarray, kernel_size: int = 3) -> np.ndarray
```
Both return a new uint8 HxW image; kernel sizes must be odd and >= 3.

## Histogram — Roqa
```python
calculate_histogram(image: np.ndarray) -> np.ndarray
equalize_histogram(image: np.ndarray) -> np.ndarray
```
Histogram is int64 shape `(256,)`; its sum equals image pixel count. Equalization returns uint8 HxW.

## Comparison — Amal
```python
compare_detectors(image: np.ndarray, threshold: float = 80.0, sigma: float = 1.0, log_threshold: float = 5.0) -> dict[str, np.ndarray]
calculate_metrics(prediction: np.ndarray, ground_truth: np.ndarray) -> dict[str, float]
save_comparison_grid(original: np.ndarray, edge_maps: dict[str, np.ndarray], output_path: str | Path) -> Path
save_metrics_csv(rows: list[dict[str, object]], output_path: str | Path) -> Path
```
Detector keys are exactly `Sobel`, `Prewitt`, `LoG`. Metrics use nonzero as positive. Shape mismatch raises `ValueError`. Pixel metrics are exact-overlap metrics and sensitive to one-pixel shifts.

## GUI — Rana
```python
launch_gui() -> None
```
Starts the Tkinter event loop. GUI calls public processing functions and must not duplicate algorithm logic.

## Integration — Haneen
```python
run_pipeline(image_path: str | Path, output_dir: str | Path = RESULTS_DIR, equalize: bool = False, noise: str = "none", denoise: str = "none") -> dict[str, object]
```
Returns keys `processed_image`, `edge_maps`, `comparison_path`. `noise` options: `none`, `gaussian`, `salt_pepper`; `denoise`: `none`, `gaussian`, `median`.

## Exceptions and usage
Pass a grayscale `uint8` NumPy array unless the function explicitly accepts a color array or path. Do not pass a PIL Image object directly. Convert PIL images to NumPy arrays and standardize through preprocessing first.
