# Amal — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Comparison & Evaluation
You ensure detectors are compared fairly and report evidence rather than unsupported opinions.

## 3. Concepts and terminology
Controlled experiment: change one factor at a time. Ground truth: trusted target boundary map. TP: predicted edge matches truth; FP: extra predicted edge; FN: missed true edge. Precision, recall, F1, IoU summarize overlap.

## 4. Mathematics you should understand
Precision=TP/(TP+FP); Recall=TP/(TP+FN); F1=2PR/(P+R); IoU=TP/(TP+FP+FN). This starter uses nonzero as positive and zero when denominator is zero.

## 5. Libraries and setup
NumPy logical operations; Matplotlib subplots/imshow/savefig; Python csv module. Use same image and settings for all detectors.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Run each detector on the exact same input array.
2. Keep thresholds/settings recorded and avoid tuning one method unfairly.
3. Generate a grid and CSV table.
4. Only calculate metrics when ground truth is spatially aligned and meaningful.
5. Discuss exact-pixel metric sensitivity to one-pixel shifts.
6. Record dataset, image identifier, parameters, and random seed.

## 7. Exact public functions
- `compare_detectors(image: np.ndarray, threshold: float = 80.0, sigma: float = 1.0, log_threshold: float = 5.0) -> dict[str, np.ndarray]`
- `calculate_metrics(prediction: np.ndarray, ground_truth: np.ndarray) -> dict[str, float]`
- `save_comparison_grid(original: np.ndarray, edge_maps: dict[str, np.ndarray], output_path: str | Path) -> Path`
- `save_metrics_csv(rows: list[dict[str, object]], output_path: str | Path) -> Path`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
Dictionary with Sobel, Prewitt, LoG maps; metric dictionary precision/recall/f1/iou; saved files return Path.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.evaluation.comparison import compare_detectors, calculate_metrics

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = compare_detectors(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Use synthetic binary maps with known TP/FP/FN. Test equal shapes and shape mismatch. Verify saved plot and CSV exist.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_comparison.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: comparing different source images; comparing different preprocessing without labeling; treating no-ground-truth visual judgment as metric; cherry-picking thresholds.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** comparison.py, tests/test_comparison.py, results tables and plots  
**Main code ownership:** `src/evaluation/comparison.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You depend on algorithm outputs and processing modules for experimental conditions. Rana/Haneen consume comparison outputs.

## 14. Communication and change control
Notify all detector owners if output format needed by comparison is inadequate; propose contract change before altering calls.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/amal-comparison`

```bash
git switch main
git pull origin main
git switch -c feature/amal-comparison
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(amal): complete assigned module"
git push -u origin feature/amal-comparison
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
