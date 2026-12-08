# Zahraa — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Noise Addition
You create controlled corruption so the team can study how noise affects edge detection.

## 3. Concepts and terminology
Noise: random pixel variation. Gaussian noise: values sampled from a bell-shaped distribution. Salt-and-pepper: random pixels replaced by bright white or dark black. Seed: repeatable random generator starting state.

## 4. Mathematics you should understand
Gaussian: noisy = image + N(mean, sigma²), clipped to 0..255. Impulse: choose amount*N pixels; salt_ratio controls how many become 255 versus 0.

## 5. Libraries and setup
NumPy `np.random.default_rng`, `rng.normal`, `rng.choice`, `np.clip`.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Validate image and parameters.
2. Create a local generator with default_rng(seed); do not use global random state.
3. Make a copy before changing selected pixels.
4. For Gaussian noise, use float32 arithmetic and clip/cast.
5. For impulse noise, sample unique flat indices.

## 7. Exact public functions
- `add_gaussian_noise(image: np.ndarray, mean: float = 0.0, sigma: float = 20.0, seed: int | None = None) -> np.ndarray`
- `add_salt_pepper_noise(image: np.ndarray, amount: float = 0.05, salt_ratio: float = 0.5, seed: int | None = None) -> np.ndarray`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
New uint8 HxW image. Same input and seed must produce identical output. Original remains unchanged.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.processing.noise import add_gaussian_noise, add_salt_pepper_noise

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = add_gaussian_noise(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Run twice with seed=7 and compare arrays. Check min/max, changed pixel count, amount=0 and amount=1.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_noise.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: editing original input; values outside 0..255; non-repeatable global random calls; sampling duplicate indices unintentionally.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** noise.py, tests/test_noise.py  
**Main code ownership:** `src/processing/noise.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You need standard image validation. Rayan uses your noisy images; Amal compares them; Rana exposes options.

## 14. Communication and change control
Tell Rayan and Amal if noise parameter meanings or defaults change.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/zahraa-noise`

```bash
git switch main
git pull origin main
git switch -c feature/zahraa-noise
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(zahraa): complete assigned module"
git push -u origin feature/zahraa-noise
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
