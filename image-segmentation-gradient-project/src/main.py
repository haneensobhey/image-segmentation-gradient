"""Command-line entry point and integration pipeline. Owned by Haneen."""
from pathlib import Path
import argparse
import cv2
from src.processing.preprocessing import load_image
from src.processing.histogram import equalize_histogram
from src.processing.noise import add_gaussian_noise, add_salt_pepper_noise
from src.processing.denoising import gaussian_denoise, median_denoise
from src.evaluation.comparison import compare_detectors, save_comparison_grid
from src.config import RESULTS_DIR

def run_pipeline(image_path: str | Path, output_dir: str | Path = RESULTS_DIR,
                 equalize: bool = False, noise: str = "none",
                 denoise: str = "none") -> dict[str, object]:
    """Run optional processing and all three detectors; save maps and a grid."""
    image = load_image(image_path)
    if equalize:
        image = equalize_histogram(image)
    if noise == "gaussian":
        image = add_gaussian_noise(image, seed=42)
    elif noise == "salt_pepper":
        image = add_salt_pepper_noise(image, seed=42)
    elif noise != "none":
        raise ValueError("noise must be none, gaussian, or salt_pepper.")
    if denoise == "gaussian":
        image = gaussian_denoise(image)
    elif denoise == "median":
        image = median_denoise(image)
    elif denoise != "none":
        raise ValueError("denoise must be none, gaussian, or median.")
    maps = compare_detectors(image)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    for name, edge_map in maps.items():
        cv2.imwrite(str(destination / f"{name.lower()}_edges.png"), edge_map)
    grid = save_comparison_grid(image, maps, destination / "comparison.png")
    return {"processed_image": image, "edge_maps": maps, "comparison_path": grid}

def main() -> None:
    parser = argparse.ArgumentParser(description="Gradient-based edge detection.")
    parser.add_argument("image", nargs="?", help="Path to an input image.")
    parser.add_argument("--gui", action="store_true", help="Launch the Tkinter GUI.")
    parser.add_argument("--equalize", action="store_true")
    parser.add_argument("--noise", choices=["none", "gaussian", "salt_pepper"], default="none")
    parser.add_argument("--denoise", choices=["none", "gaussian", "median"], default="none")
    args = parser.parse_args()
    if args.gui:
        from src.interface.gui import launch_gui
        launch_gui()
        return
    if not args.image:
        parser.error("Provide an image path or use --gui.")
    result = run_pipeline(args.image, equalize=args.equalize, noise=args.noise, denoise=args.denoise)
    print(f"Saved comparison to: {result['comparison_path']}")

if __name__ == "__main__":
    main()
