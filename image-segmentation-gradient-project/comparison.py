"""Algorithm comparison and optional ground-truth metrics. Owned by Amal."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from src.algorithms.sobel import detect_sobel
from src.algorithms.prewitt import detect_prewitt
from src.algorithms.log import detect_log
from src.processing.image_utils import validate_grayscale


def compare_detectors(
    image: np.ndarray,
    threshold: float = 80.0,
    sigma: float = 1.0,
    log_threshold: float = 5.0
) -> dict[str, np.ndarray]:
    """Run all detectors on the same grayscale image and return their edge maps."""

    validate_grayscale(image)

    return {
        "Sobel": detect_sobel(image, threshold)["edges"],
        "Prewitt": detect_prewitt(image, threshold)["edges"],
        "LoG": detect_log(image, sigma, log_threshold)["edges"],
    }


def calculate_metrics(
    prediction: np.ndarray,
    ground_truth: np.ndarray
) -> dict[str, float]:
    """Calculate precision, recall, F1 and IoU for binary maps (nonzero = positive)."""

    if prediction.shape != ground_truth.shape:
        raise ValueError(
            "prediction and ground_truth must have identical shapes."
        )

    pred = np.asarray(prediction) > 0
    truth = np.asarray(ground_truth) > 0

    tp = int(np.logical_and(pred, truth).sum())
    fp = int(np.logical_and(pred, ~truth).sum())
    fn = int(np.logical_and(~pred, truth).sum())

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall
        else 0.0
    )

    iou = (
        tp / (tp + fp + fn)
        if tp + fp + fn
        else 0.0
    )

    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "iou": iou
    }


def save_comparison_grid(
    original: np.ndarray,
    edge_maps: dict[str, np.ndarray],
    output_path: str | Path
) -> Path:
    """Save original and named edge maps in a Matplotlib comparison grid."""

    validate_grayscale(original)

    items = [("Original", original), *edge_maps.items()]

    fig, axes = plt.subplots(
        1,
        len(items),
        figsize=(3 * len(items), 3)
    )

    if len(items) == 1:
        axes = [axes]

    for ax, (name, image) in zip(axes, items):
        ax.imshow(image, cmap="gray")
        ax.set_title(name)
        ax.axis("off")

    fig.tight_layout()

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fig.savefig(path, dpi=100)
    plt.close(fig)

    return path


def save_metrics_csv(
    rows: list[dict[str, object]],
    output_path: str | Path
) -> Path:
    """Write metric dictionaries to CSV; all rows must use the same keys."""

    if not rows:
        raise ValueError("rows must not be empty.")

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)

    return path
