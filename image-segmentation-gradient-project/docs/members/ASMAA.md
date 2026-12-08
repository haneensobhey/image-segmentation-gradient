# Asmaa — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Prewitt Edge Detection
You implement a first-derivative edge detector using Prewitt's 3x3 neighborhood kernels.

## 3. Concepts and terminology
Kernel: a matrix of weights. Horizontal/vertical gradient: intensity change along an axis. Magnitude combines both directions. Binary edge map marks strong responses.

## 4. Mathematics you should understand
Gx = I * Kx; Gy = I * Ky; M = sqrt(Gx^2 + Gy^2). Compare M with threshold T. Standard Prewitt kernels use columns/rows of -1, 0, +1.

## 5. Libraries and setup
OpenCV `cv2.filter2D`, `cv2.magnitude`; NumPy arrays.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Validate input as grayscale uint8.
2. Define kernels as float32 arrays.
3. Filter source into float32 gx and gy.
4. Compute magnitude and threshold to 0/255.
5. Return exact dictionary keys.

## 7. Exact public functions
- `detect_prewitt(image: np.ndarray, threshold: float = 80.0) -> dict[str, np.ndarray]`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
gx, gy, magnitude float32 HxW; edges uint8 HxW 0/255.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.algorithms.prewitt import detect_prewitt

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = detect_prewitt(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Use synthetic vertical and horizontal step edges. Check output dimensions and inspect response orientation. Compare to Sobel using the same image.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_prewitt.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: transposing kernels; using uint8 output for signed gradients; inconsistent threshold scale; changing result keys.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** prewitt.py, tests/test_prewitt.py  
**Main code ownership:** `src/algorithms/prewitt.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You need shared image validation. Amal needs your edge map; Rana/Haneen call it.

## 14. Communication and change control
Notify all consumers before changing the detector interface.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/asmaa-prewitt`

```bash
git switch main
git pull origin main
git switch -c feature/asmaa-prewitt
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(asmaa): complete assigned module"
git push -u origin feature/asmaa-prewitt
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
