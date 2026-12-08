# Amira — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Sobel Edge Detection
You estimate horizontal and vertical brightness changes. Large gradient magnitude values indicate likely boundaries.

## 3. Concepts and terminology
Kernel: small matrix slid over an image. Convolution/filtering: weighted neighborhood calculation. Gradient: direction and rate of intensity change. Magnitude: combined strength. Threshold: cutoff used to make a binary map.

## 4. Mathematics you should understand
Gx = I * Kx; Gy = I * Ky; M = sqrt(Gx^2 + Gy^2). Edge(x,y)=255 when M >= T, otherwise 0. Sobel kernels emphasize the center row/column.

## 5. Libraries and setup
OpenCV `cv2.Sobel`, `cv2.magnitude`; NumPy. Import `cv2`, `numpy`.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Validate grayscale input.
2. Compute x gradient with dx=1, dy=0 and y gradient with dx=0, dy=1 using CV_32F.
3. Compute magnitude without converting gradients to uint8 first.
4. Threshold magnitude and create a uint8 0/255 map.
5. Return all four arrays under exact contract keys.

## 7. Exact public functions
- `detect_sobel(image: np.ndarray, threshold: float = 80.0) -> dict[str, np.ndarray]`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
gx, gy and magnitude are float32 HxW; edges is uint8 HxW containing only 0 or 255.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.algorithms.sobel import detect_sobel

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = detect_sobel(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Create a black image with a white vertical rectangle. Inspect gx/gy/magnitude and verify edges appear near transitions. Test threshold changes.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_sobel.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: converting signed gradients directly to uint8; swapping x/y; thresholding before magnitude; mutating input.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** sobel.py, tests/test_sobel.py  
**Main code ownership:** `src/algorithms/sobel.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You need the shared grayscale contract. Amal compares your output; Rana and Haneen display/integrate it.

## 14. Communication and change control
Tell Amal/Rana/Haneen before any return-key or threshold behavior change.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/amira-sobel`

```bash
git switch main
git pull origin main
git switch -c feature/amira-sobel
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(amira): complete assigned module"
git push -u origin feature/amira-sobel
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
