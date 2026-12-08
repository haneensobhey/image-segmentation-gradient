# Nada — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Image Loading & Preprocessing
An image file stores pixels. Your job is to turn a user's file into the one standard format every later module understands.

## 3. Concepts and terminology
Pixel: one image sample. RGB: red-green-blue channel order. BGR: blue-green-red order used by OpenCV file loading. Grayscale: one brightness value per pixel. Array shape: number of rows and columns. dtype: NumPy storage type.

## 4. Mathematics you should understand
No advanced formula is required. A common grayscale conversion is Y = 0.299R + 0.587G + 0.114B for RGB values. OpenCV performs the conversion accurately.

## 5. Libraries and setup
OpenCV (`cv2.imread`, `cv2.cvtColor`) and NumPy. Install with `pip install opencv-python numpy`; import using `import cv2` and `import numpy as np`.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Read a path using OpenCV and check whether the result is None.
2. Convert BGR loaded data to grayscale with `cv2.COLOR_BGR2GRAY`.
3. For arrays supplied by another module, require an explicit RGB/BGR label.
4. Check 2-D shape, uint8 dtype, non-empty data.
5. Return a copy when converting an already grayscale array.

## 7. Exact public functions
- `load_image(path: str | Path) -> np.ndarray`
- `to_grayscale(image: np.ndarray, *, color_order: str = 'RGB') -> np.ndarray`
- `validate_image(image: np.ndarray) -> np.ndarray`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
A 2-D uint8 array with shape (height, width), values 0..255. Never return a 3-channel image from load_image.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.processing.preprocessing import load_image, to_grayscale

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = load_image(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Use a tiny 2x2 RGB array to test channel ordering; test a missing file; print shape, dtype, min and max.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_preprocessing.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: confusing RGB and BGR; forgetting imread can return None; passing float images; assuming all images have three channels.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** preprocessing.py, tests/test_preprocessing.py  
**Main code ownership:** `src/processing/preprocessing.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
All downstream members need your standardized array. You depend only on the shared contract and OpenCV.

## 14. Communication and change control
None may change the shared format; notify Amira, Asmaa, Sadoo, Zahraa, Rayan, Roqa, Amal, Rana, and Haneen if behavior or signature is proposed to change.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/nada-preprocessing`

```bash
git switch main
git pull origin main
git switch -c feature/nada-preprocessing
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(nada): complete assigned module"
git push -u origin feature/nada-preprocessing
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
