"""Image loading and preprocessing utilities for the Digital Image Processing project.

Provides a unified interface for loading images from disk, converting RGB/RGBA
images to grayscale, validating dimensions and data types, and normalizing
images into a consistent format for downstream modules (edge detection, noise,
denoising, histogram equalization, comparison, and GUI).
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple, Union

import cv2
import numpy as np

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}
ImageInput = Union[str, Path, np.ndarray]


def load_image(path: Union[str, Path], as_gray: bool = False) -> np.ndarray:
    """Load an image from disk as an RGB (or grayscale) uint8 NumPy array.

    Uses ``np.fromfile`` + ``cv2.imdecode`` so Unicode paths on Windows work
    reliably. OpenCV's default BGR channel order is converted to RGB.

    Args:
        path: Path to the image file on disk.
        as_gray: If True, return a 2D grayscale uint8 image.

    Returns:
        ``np.ndarray`` with dtype ``uint8``. Shape is ``(H, W)`` when
        ``as_gray=True``, or ``(H, W, 3)`` (RGB) when ``as_gray=False``.

    Raises:
        FileNotFoundError: If ``path`` does not exist.
        ValueError: If the file cannot be decoded as a valid image.
    """
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"Image file not found: {file_path}")

    raw_bytes = np.fromfile(str(file_path), dtype=np.uint8)
    decoded = cv2.imdecode(raw_bytes, cv2.IMREAD_UNCHANGED)
    if decoded is None:
        raise ValueError(f"Could not decode image file: {file_path}")

    image = _normalize_loaded_channels(decoded)
    if as_gray:
        return rgb_to_grayscale(image)
    return image


def _normalize_loaded_channels(image: np.ndarray) -> np.ndarray:
    """Convert decoded OpenCV image (BGR/BGRA/Gray, any bit depth) to uint8 RGB or Gray."""
    image_u8 = to_uint8(image)
    if image_u8.ndim == 2:
        return image_u8
    if image_u8.ndim == 3:
        channels = image_u8.shape[2]
        if channels == 1:
            return image_u8[:, :, 0]
        if channels == 3:
            return cv2.cvtColor(image_u8, cv2.COLOR_BGR2RGB)
        if channels == 4:
            return cv2.cvtColor(image_u8, cv2.COLOR_BGRA2RGB)
    raise ValueError(f"Unsupported image shape after decoding: {image.shape}")


def rgb_to_grayscale(image: np.ndarray) -> np.ndarray:
    """Convert an RGB/RGBA image to 2D grayscale using standard luminance weights.

    If the input is already 2D grayscale (or ``(H, W, 1)``), it is returned as a
    2D array without altering its values. Preserves ``uint8`` or floating dtype.

    Args:
        image: Input image array of shape ``(H, W)``, ``(H, W, 1)``,
            ``(H, W, 3)``, or ``(H, W, 4)``.

    Returns:
        2D grayscale ``np.ndarray`` of shape ``(H, W)``.
    """
    validate_image(image)

    if image.ndim == 2:
        return image.copy()
    if image.shape[2] == 1:
        return image[:, :, 0].copy()

    rgb = image[:, :, :3]
    if image.dtype == np.uint8:
        return cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)

    # ITU-R BT.601 luminance formula for float arrays
    weights = np.array([0.299, 0.587, 0.114], dtype=np.float64)
    gray = np.tensordot(rgb.astype(np.float64), weights, axes=([2], [0]))
    return gray.astype(image.dtype if np.issubdtype(image.dtype, np.floating) else np.float32)


def validate_image(
    image: np.ndarray,
    expected_ndim: Optional[Tuple[int, ...]] = (2, 3),
    expected_channels: Optional[Tuple[int, ...]] = (1, 3, 4),
) -> None:
    """Validate that an image is a non-empty NumPy array with valid shape and dtype.

    Args:
        image: Image array to validate.
        expected_ndim: Allowed numbers of dimensions (default: 2D or 3D).
        expected_channels: Allowed channel counts when ``image.ndim == 3``.

    Raises:
        TypeError: If ``image`` is not a ``np.ndarray`` or has unsupported dtype.
        ValueError: If ``image`` is empty or has invalid dimensions/channels.
    """
    if not isinstance(image, np.ndarray):
        raise TypeError(f"Expected numpy.ndarray, got {type(image).__name__}")
    if image.size == 0:
        raise ValueError("Image array is empty.")
    if expected_ndim is not None and image.ndim not in expected_ndim:
        raise ValueError(f"Expected image with ndim in {expected_ndim}, got {image.ndim}D shape {image.shape}")
    if image.shape[0] < 1 or image.shape[1] < 1:
        raise ValueError(f"Image height and width must be >= 1, got {image.shape}")
    if image.ndim == 3 and expected_channels is not None and image.shape[2] not in expected_channels:
        raise ValueError(
            f"Expected channel count in {expected_channels}, got {image.shape[2]} (shape {image.shape})"
        )
    if not (np.issubdtype(image.dtype, np.integer) or np.issubdtype(image.dtype, np.floating)):
        raise TypeError(f"Unsupported image dtype: {image.dtype}")


def to_uint8(image: np.ndarray) -> np.ndarray:
    """Convert an image array to ``uint8`` in the range ``[0, 255]``.

    - Floating arrays in ``[0.0, 1.0]`` are scaled by 255 and rounded.
    - Floating arrays outside ``[0.0, 1.0]`` are clipped to ``[0, 255]``.
    - 16-bit integer arrays (``uint16``) are scaled down from ``[0, 65535]``.
    """
    validate_image(image)
    if image.dtype == np.uint8:
        return image.copy()
    if image.dtype == np.uint16:
        return np.clip(np.round(image.astype(np.float32) / 257.0), 0, 255).astype(np.uint8)
    if np.issubdtype(image.dtype, np.floating):
        min_val = float(np.nanmin(image))
        max_val = float(np.nanmax(image))
        scaled = image * 255.0 if (min_val >= 0.0 and max_val <= 1.0) else image
        return np.clip(np.round(scaled), 0, 255).astype(np.uint8)
    return np.clip(image, 0, 255).astype(np.uint8)


def to_float(image: np.ndarray, normalize: bool = True, dtype: np.dtype = np.float32) -> np.ndarray:
    """Convert an image array to floating-point (``float32`` by default).

    Args:
        image: Input image array.
        normalize: If True, scale ``uint8``/``uint16`` values into ``[0.0, 1.0]``.
        dtype: Target floating dtype (e.g., ``np.float32`` or ``np.float64``).
    """
    validate_image(image)
    target_dtype = np.dtype(dtype)
    if not np.issubdtype(target_dtype, np.floating):
        raise TypeError(f"Target dtype must be floating-point, got {target_dtype}")

    if not normalize:
        return image.astype(target_dtype)

    if image.dtype == np.uint8:
        return image.astype(target_dtype) / np.array(255.0, dtype=target_dtype)
    if image.dtype == np.uint16:
        return image.astype(target_dtype) / np.array(65535.0, dtype=target_dtype)
    if np.issubdtype(image.dtype, np.floating):
        min_val = float(np.nanmin(image))
        max_val = float(np.nanmax(image))
        if min_val >= 0.0 and max_val <= 1.0:
            return image.astype(target_dtype)
        return np.clip(image / 255.0, 0.0, 1.0).astype(target_dtype)
    return np.clip(image.astype(target_dtype) / 255.0, 0.0, 1.0).astype(target_dtype)


def resize_image(
    image: np.ndarray,
    target_size: Optional[Tuple[int, int]] = None,
    max_side: Optional[int] = None,
) -> np.ndarray:
    """Resize an image to ``(width, height)`` or constrain its longest side.

    Args:
        image: Input image array.
        target_size: Exact ``(width, height)`` to resize to.
        max_side: Maximum allowed pixels on the longest dimension (preserves aspect ratio).
    """
    validate_image(image)
    height, width = image.shape[:2]

    if target_size is not None:
        new_w, new_h = target_size
        if new_w <= 0 or new_h <= 0:
            raise ValueError(f"target_size must have positive dimensions, got {target_size}")
        interp = cv2.INTER_AREA if (new_w < width and new_h < height) else cv2.INTER_LINEAR
        return cv2.resize(image, (new_w, new_h), interpolation=interp)

    if max_side is not None:
        if max_side <= 0:
            raise ValueError(f"max_side must be positive, got {max_side}")
        longest = max(height, width)
        if longest <= max_side:
            return image.copy()
        scale = max_side / float(longest)
        new_w = max(1, int(round(width * scale)))
        new_h = max(1, int(round(height * scale)))
        return cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_AREA)

    return image.copy()


def get_image_info(image: np.ndarray) -> Dict[str, object]:
    """Return a summary dictionary of image shape, channels, dtype, and value range."""
    validate_image(image)
    channels = 1 if image.ndim == 2 else image.shape[2]
    return {
        "height": int(image.shape[0]),
        "width": int(image.shape[1]),
        "channels": int(channels),
        "ndim": int(image.ndim),
        "dtype": str(image.dtype),
        "min": float(np.min(image)),
        "max": float(np.max(image)),
    }


def preprocess_image(
    source: ImageInput,
    grayscale: bool = True,
    target_size: Optional[Tuple[int, int]] = None,
    max_side: Optional[int] = None,
    as_float: bool = False,
) -> np.ndarray:
    """Unified preprocessing pipeline for all downstream project modules.

    Steps:
        1. Load the image from disk (if a path is provided) or validate the array.
        2. Optionally resize to ``target_size`` or constrain by ``max_side``.
        3. Convert to 2D grayscale (when ``grayscale=True``).
        4. Convert to unified dtype: ``uint8`` in ``[0, 255]`` (default) or
           ``float32`` in ``[0.0, 1.0]`` (when ``as_float=True``).

    Args:
        source: File path or NumPy image array.
        grayscale: Convert to 2D grayscale if True; keep RGB if False.
        target_size: Optional ``(width, height)`` resize target.
        max_side: Optional max length for the longest side (keeps aspect ratio).
        as_float: If True, return ``float32`` normalized to ``[0.0, 1.0]``;
            otherwise return ``uint8`` in ``[0, 255]``.

    Returns:
        Preprocessed ``np.ndarray`` ready for edge detection, filtering, or GUI display.
    """
    if isinstance(source, (str, Path)):
        image = load_image(source, as_gray=False)
    else:
        validate_image(source)
        image = source.copy()

    if target_size is not None or max_side is not None:
        image = resize_image(image, target_size=target_size, max_side=max_side)

    if grayscale:
        image = rgb_to_grayscale(image)

    return to_float(image, normalize=True) if as_float else to_uint8(image)


def load_images_from_folder(
    folder: Union[str, Path],
    extensions: Iterable[str] = SUPPORTED_EXTENSIONS,
    grayscale: bool = True,
    target_size: Optional[Tuple[int, int]] = None,
    as_float: bool = False,
) -> List[Tuple[str, np.ndarray]]:
    """Load and preprocess all supported images in a folder (useful for batch evaluation).

    Returns:
        List of ``(filename, preprocessed_image)`` tuples sorted by filename.
    """
    folder_path = Path(folder)
    if not folder_path.is_dir():
        raise NotADirectoryError(f"Folder not found: {folder_path}")

    allowed = {ext.lower() for ext in extensions}
    results: List[Tuple[str, np.ndarray]] = []
    for entry in sorted(folder_path.iterdir()):
        if entry.is_file() and entry.suffix.lower() in allowed:
            img = preprocess_image(
                entry,
                grayscale=grayscale,
                target_size=target_size,
                as_float=as_float,
            )
            results.append((entry.name, img))
    return results
