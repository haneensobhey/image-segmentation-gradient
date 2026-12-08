# Roqa — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Histogram Equalization
You count how often each grayscale intensity occurs and redistribute intensities to improve global contrast.

## 3. Concepts and terminology
Histogram: count of pixels at each intensity. Equalization: map intensities using cumulative distribution. Contrast: separation between dark and bright values.

## 4. Mathematics you should understand
For level k, histogram h(k); cumulative count C(k)=Σ h(i). Equalization uses a scaled cumulative distribution, typically mapping to 0..255.

## 5. Libraries and setup
NumPy `np.bincount`; OpenCV `cv2.equalizeHist`; Matplotlib `plt.hist`/bar charts for visualization.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Validate grayscale input.
2. Use bincount with minlength=256.
3. Check histogram sum equals H*W.
4. Apply equalizeHist to a copy.
5. Compare histogram and edge maps before/after.

## 7. Exact public functions
- `calculate_histogram(image: np.ndarray) -> np.ndarray`
- `equalize_histogram(image: np.ndarray) -> np.ndarray`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
Histogram int64 shape (256,); equalized image uint8 HxW.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.processing.histogram import calculate_histogram, equalize_histogram

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = calculate_histogram(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Test a constant image and a low-contrast ramp. Plot histogram before/after. Explain that equalization may also amplify noise.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_histogram.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: histogram bins not fixed to 256; confusing counts with normalized probabilities; changing image shape; expecting every image to improve.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** histogram.py, tests/test_histogram.py  
**Main code ownership:** `src/processing/histogram.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You need standard grayscale image. Amal compares enhanced/original conditions; Rana and Haneen integrate.

## 14. Communication and change control
Notify Amal if equalization method or output convention changes.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/roqa-histogram`

```bash
git switch main
git pull origin main
git switch -c feature/roqa-histogram
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(roqa): complete assigned module"
git push -u origin feature/roqa-histogram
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
