# Sadoo — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Laplacian of Gaussian (LoG)
LoG first smooths an image to reduce noise, then measures second-order intensity changes. Sign changes in the Laplacian can indicate edges.

## 3. Concepts and terminology
Gaussian smoothing: weighted blur controlled by sigma. Laplacian: second spatial derivative. Zero crossing: neighboring values change sign. Sigma controls smoothing scale; threshold rejects weak crossings.

## 4. Mathematics you should understand
Gaussian G(x,y) = (1/(2πσ²)) exp(-(x²+y²)/(2σ²)); LoG response = ∇²(G * I). A zero crossing occurs when neighboring Laplacian values have opposite signs and sufficient contrast.

## 5. Libraries and setup
OpenCV `cv2.GaussianBlur`; SciPy `scipy.ndimage.laplace`; NumPy.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Validate grayscale input and odd kernel size.
2. Blur with a Gaussian kernel and positive sigma.
3. Convert smoothed pixels to float32 before Laplacian.
4. Compare neighboring Laplacian signs.
5. Keep crossings only when response difference meets threshold.
6. Return smoothed image, Laplacian response, and binary map.

## 7. Exact public functions
- `detect_log(image: np.ndarray, sigma: float = 1.0, threshold: float = 5.0, kernel_size: int = 5) -> dict[str, np.ndarray]`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
smoothed uint8 HxW; laplacian float32 HxW; edges uint8 HxW 0/255.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.algorithms.log import detect_log

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = detect_log(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Test a clean step edge and a noisy step edge. Vary sigma and threshold one at a time. Record how smoothing affects fine details.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_log.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: using integer arithmetic for derivatives; even kernel sizes; confusing sign change with exact zero; over-smoothing.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** log.py, tests/test_log.py  
**Main code ownership:** `src/algorithms/log.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You need the shared grayscale format. Amal, Rana and Haneen consume your map.

## 14. Communication and change control
Discuss threshold scale and zero-crossing definition with Amal before interface changes.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/sadoo-log`

```bash
git switch main
git pull origin main
git switch -c feature/sadoo-log
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(sadoo): complete assigned module"
git push -u origin feature/sadoo-log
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
