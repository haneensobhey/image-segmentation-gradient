"""Histogram calculation and histogram equalization.

Part of the "Image Segmentation Using Gradient-Based Edge Detection" project.
Place this file at ``src/processing/histogram.py`` (or next to the other
modules, matching the repository layout).

Image contract
--------------
* Input: 2-D grayscale NumPy array, ``uint8`` (values 0-255).
  Other integer/float 2-D arrays are accepted and converted to ``uint8``
  with clipping (floats in [0, 1] are scaled to [0, 255]).
* Output: 2-D ``uint8`` array with the SAME shape as the input.
* The caller's array is never modified (a new array is always returned).

Public functions
----------------
calculate_histogram(image)        -> counts per gray level (length 256)
calculate_cdf(image)              -> cumulative distribution (0..1)
equalize_histogram(image)         -> contrast-enhanced image
plot_histograms(before, after)    -> matplotlib figure (optional helper)
"""

from __future__ import annotations

import numpy as np

LEVELS = 256


def _validate_image(image) -> np.ndarray:
    """Return a 2-D uint8 copy of ``image`` or raise a clear error."""
    if image is None:
        raise ValueError("image is None")

    arr = np.asarray(image)

    if arr.ndim != 2:
        raise ValueError(
            f"Expected a 2-D grayscale image, got array with shape {arr.shape}. "
            "Convert to grayscale first (see preprocessing.py)."
        )
    if arr.size == 0:
        raise ValueError("image is empty")

    if arr.dtype == np.uint8:
        return arr.copy()

    if np.issubdtype(arr.dtype, np.floating):
        if not np.all(np.isfinite(arr)):
            raise ValueError("image contains NaN or infinite values")
        # Floats in [0, 1] are treated as normalized images.
        if arr.max() <= 1.0 and arr.min() >= 0.0:
            arr = arr * 255.0
        return np.clip(np.rint(arr), 0, 255).astype(np.uint8)

    if np.issubdtype(arr.dtype, np.integer) or arr.dtype == bool:
        return np.clip(arr.astype(np.int64), 0, 255).astype(np.uint8)

    raise ValueError(f"Unsupported image dtype: {arr.dtype}")


def calculate_histogram(image) -> np.ndarray:
    """Count how many pixels have each gray level.

    Returns
    -------
    np.ndarray of shape (256,), dtype int64.  ``hist[k]`` is the number of
    pixels whose value is ``k``.  ``hist.sum() == image.size``.
    """
    img = _validate_image(image)
    return np.bincount(img.ravel(), minlength=LEVELS).astype(np.int64)


def calculate_cdf(image) -> np.ndarray:
    """Normalized cumulative distribution function of the gray levels.

    Returns an array of shape (256,) with values in [0, 1]; the last value
    is always 1.0.
    """
    hist = calculate_histogram(image)
    return np.cumsum(hist) / hist.sum()


def equalize_histogram(image) -> np.ndarray:
    """Histogram equalization of a grayscale image.

    Classic formula, using the first non-zero CDF value (``cdf_min``)::

        new(k) = round( (cdf(k) - cdf_min) / (N - cdf_min) * 255 )

    where ``cdf`` is the cumulative pixel count and ``N`` the total number
    of pixels.  A constant image (only one gray level) has nothing to
    stretch, so an unchanged copy is returned.

    Returns
    -------
    np.ndarray, 2-D ``uint8``, same shape as the input.
    """
    img = _validate_image(image)

    hist = np.bincount(img.ravel(), minlength=LEVELS)
    cdf = np.cumsum(hist)
    total = img.size

    nonzero = np.nonzero(hist)[0]
    if nonzero.size == 1:  # constant image
        return img

    cdf_min = cdf[nonzero[0]]
    lut = np.rint((cdf - cdf_min) / float(total - cdf_min) * (LEVELS - 1))
    lut = np.clip(lut, 0, LEVELS - 1).astype(np.uint8)

    return lut[img]


def plot_histograms(before, after=None, title: str = "Histogram equalization"):
    """Show image(s) and their histograms side by side (for the report/GUI).

    Parameters
    ----------
    before : original grayscale image
    after  : optional equalized image (computed automatically if omitted)

    Returns the matplotlib ``Figure``.  Call ``fig.savefig(...)`` to save it.
    """
    import matplotlib

    import matplotlib.pyplot as plt

    before_img = _validate_image(before)
    after_img = equalize_histogram(before_img) if after is None else _validate_image(after)

    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    fig.suptitle(title)

    for col, (img, name) in enumerate(((before_img, "Original"), (after_img, "Equalized"))):
        axes[0, col].imshow(img, cmap="gray", vmin=0, vmax=255)
        axes[0, col].set_title(name)
        axes[0, col].axis("off")

        axes[1, col].bar(np.arange(LEVELS), calculate_histogram(img), width=1.0, color="gray")
        axes[1, col].set_xlim(0, LEVELS - 1)
        axes[1, col].set_xlabel("Gray level")
        axes[1, col].set_ylabel("Pixels")
        axes[1, col].set_title(f"{name} histogram")

    fig.tight_layout()
    return fig
