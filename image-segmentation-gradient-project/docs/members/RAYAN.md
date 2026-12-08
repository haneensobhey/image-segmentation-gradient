# Rayan — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Noise Removal
You reduce unwanted variations while trying to preserve real boundaries.

## 3. Concepts and terminology
Denoising: reducing random variation. Gaussian filter: weighted local average, good for smooth Gaussian noise. Median filter: neighborhood median, often effective against isolated black/white impulses. Kernel size: neighborhood width.

## 4. Mathematics you should understand
Gaussian output is a weighted sum of nearby pixels. Median output is the middle sorted neighborhood value. Use an odd kernel so there is a central pixel.

## 5. Libraries and setup
OpenCV `cv2.GaussianBlur`, `cv2.medianBlur`.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Validate image.
2. Check odd kernel size >= 3.
3. Apply Gaussian blur for Gaussian-like noise.
4. Apply median filter for salt-and-pepper noise.
5. Return a new array; compare before/after visually and with metrics only when reference is valid.

## 7. Exact public functions
- `gaussian_denoise(image: np.ndarray, kernel_size: int = 5, sigma: float = 1.0) -> np.ndarray`
- `median_denoise(image: np.ndarray, kernel_size: int = 3) -> np.ndarray`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
New uint8 HxW array.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.processing.denoising import gaussian_denoise, median_denoise

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = gaussian_denoise(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Create synthetic noisy image from a known clean array. Verify output shape and that median reduces impulse outliers in a small test. Do not claim universal quality improvement.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_denoising.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: choosing an even kernel; assuming one filter suits all noise; over-blurring edges; using wrong sigma scale.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** denoising.py, tests/test_denoising.py  
**Main code ownership:** `src/processing/denoising.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You need shared format; Zahraa supplies noise experiments; Amal evaluates; Rana/Haneen integrate.

## 14. Communication and change control
Coordinate with Zahraa and Amal when filter defaults or supported kernels change.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/rayan-denoising`

```bash
git switch main
git pull origin main
git switch -c feature/rayan-denoising
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(rayan): complete assigned module"
git push -u origin feature/rayan-denoising
```
Open a Pull Request into `main`. Fill every field in `.github/pull_request_template.md`, including your actual name, Task ID, tests, and contract compliance. Request review from Haneen and affected consumers.

## 16. Acceptance criteria
- [ ] Public signatures exactly match `MODULE_INTERFACES.md`.
- [ ] Inputs are validated and errors are understandable.
- [ ] Outputs match shape, dtype, range, and documented keys.
- [ ] Input arrays are not unexpectedly modified.
- [ ] Unit tests cover valid and invalid cases.
- [ ] Docstrings and comments are in English.
- [ ] No unapproved dependencies or interface changes.
- [ ] PR includes evidence and is reviewed.

## 17. Final submission checklist
- [ ] Read the theory and can explain the main concepts in your own words.
- [ ] Implemented and tested every owned public function.
- [ ] Added/updated tests.
- [ ] Updated experiment notes if relevant.
- [ ] Ran the test suite.
- [ ] Opened a PR with Task ID and actual member name.
- [ ] Responded to review comments and confirmed merge.
