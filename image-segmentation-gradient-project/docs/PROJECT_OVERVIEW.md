# Project Overview

## Background
An image is a grid of pixels. Many object boundaries create changes in brightness. Gradient-based operators estimate how quickly brightness changes and mark strong changes as edges.

## Problem definition
The team will implement and compare Sobel, Prewitt, and Laplacian of Gaussian (LoG) detectors. The study asks how image preparation, contrast enhancement, noise, and filtering change detected boundaries.

## Motivation
A controlled comparison helps explain the trade-off between noise sensitivity, edge localization, smoothing, and parameter selection.

## Scope
Included: grayscale loading, validation, preprocessing, two noise models, two denoising filters, global histogram equalization, three edge detectors, visual/numerical comparison, optional ground-truth metrics, GUI, tests, and report.

Excluded unless approved: semantic object recognition, deep learning, automatic object classification, guaranteed closed contours, and a complete region-label segmentation algorithm.

## Functional requirements
1. Load supported local image files and report unreadable paths.
2. Standardize working images to 2-D uint8 grayscale.
3. Generate reproducible Gaussian and salt-and-pepper noise.
4. Apply Gaussian and median denoising.
5. Calculate a 256-bin histogram and equalize contrast.
6. Produce Sobel, Prewitt, and LoG outputs.
7. Compare detectors on identical input images/settings.
8. Calculate precision, recall, F1, and IoU when aligned ground truth exists.
9. Display and save outputs using the GUI.
10. Save comparison figures and metric tables.

## Non-functional requirements
Readable beginner-level code, modular ownership, deterministic tests, no machine-specific paths, no unexpected mutation, clear exceptions, English documentation, and reproducible experiment settings.

## Deliverables
Source modules, automated tests, GUI, documentation, result images/tables, and final presentation/report.

## Limitations
An edge map is a set of likely boundaries. It does not assign semantic classes or necessarily form closed object contours. Global histogram equalization can amplify noise. Smoothing reduces noise but can remove fine edges. Pixel metrics penalize small shifts strongly and should be supplemented with visual inspection or a tolerance-based boundary metric if approved.
