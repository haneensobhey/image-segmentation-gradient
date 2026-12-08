# Haneen — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: Integration, Testing & Documentation
You connect completed modules into one runnable application and maintain the integration picture. You coordinate defects; each owner fixes their own module.

## 3. Concepts and terminology
Integration: connect independently built modules. Pipeline: ordered processing steps. Unit test: one function. Integration test: modules work together. End-to-end: user input through saved output.

## 4. Mathematics you should understand
The pipeline passes a grayscale array from one function to the next. Each module should preserve shape/dtype according to the contract.

## 5. Libraries and setup
Python imports/argparse/pathlib; pytest; project modules. No special image algorithm is owned by this role.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Read and track the contract version.
2. Create a pipeline that loads once and applies selected optional operations.
3. Call all three detectors through comparison module.
4. Save maps and comparison outputs.
5. Keep CLI and GUI entry points thin.
6. Run tests and assign defects to the owning member.
7. Update docs only when they match approved interfaces and measured behavior.

## 7. Exact public functions
- `run_pipeline(image_path: str | Path, output_dir: str | Path = RESULTS_DIR, equalize: bool = False, noise: str = 'none', denoise: str = 'none') -> dict[str, object]`
- `main() -> None`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
Return dictionary keys processed_image, edge_maps, comparison_path. CLI saves outputs in selected results directory.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.main import run_pipeline

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = run_pipeline(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Run pipeline on a small image with no options, then one option at a time. Confirm all three maps and comparison figure exist. Run integration pytest.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_integration.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: fixing another member's code instead of assigning owner; importing GUI from algorithms; running commands outside repository root; changing signatures without approval.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** src/main.py, main.py, tests/test_integration.py, integration documentation and final report coordination  
**Main code ownership:** `src/main.py and main.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You consume every module. Every module owner depends on your clear integration errors and contract tracking.

## 14. Communication and change control
Never silently rewrite member modules. Open an issue with exact input, expected behavior, traceback, and assign it to the owner.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/haneen-integration`

```bash
git switch main
git pull origin main
git switch -c feature/haneen-integration
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(haneen): complete assigned module"
git push -u origin feature/haneen-integration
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
