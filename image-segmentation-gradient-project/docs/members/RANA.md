# Rana — Individual Learning and Work Guide

## 1. Project context
The team is building **Image Segmentation Using Gradient-Based Edge Detection**. It studies how classical edge detectors respond to image intensity changes. The complete system loads an image, optionally enhances or corrupts/filters it, detects edges, compares results, displays them, and saves outputs.

## 2. Your role: GUI Development
You build the desktop window that lets a user upload an image, select operations, view results, and save output.

## 3. Concepts and terminology
GUI: graphical user interface. Widget: button, label, dropdown. Event: user action. Callback: function run after an event. Event loop: Tkinter waits for and handles events.

## 4. Mathematics you should understand
No image-processing formula is required. The GUI should call existing public functions rather than reimplement algorithms.

## 5. Libraries and setup
Tkinter/ttk, Pillow `Image.fromarray`, `ImageTk.PhotoImage`, NumPy. Tkinter usually ships with Python; Pillow is in requirements.

From the repository root, create/activate the virtual environment and run `pip install -r requirements.txt`. Use imports from the `src` package; do not copy library files into your module.

## 6. Implementation process
1. Create a Tk root and clear title.
2. Add upload button and file dialog.
3. Load via preprocessing.load_image.
4. Call selected detector/filter/noise/equalization function.
5. Display a resized preview while retaining full-resolution result for saving.
6. Catch exceptions and show message boxes.
7. Save with Pillow or OpenCV.

## 7. Exact public functions
- `launch_gui() -> None`
- `ImageSegmentationApp(root: tk.Tk)`

Do not rename these functions or change parameter defaults without contract approval.

## 8. Input and output agreement
The GUI passes canonical grayscale arrays to modules and saves the actual full-resolution result.

## 9. Beginner example and reasoning
Start by creating a small synthetic image or using a tiny test array. Print its `shape`, `dtype`, `min()`, and `max()`. Call your public function with the smallest valid parameters. Inspect each returned value and compare it with the contract. The goal is to understand why each operation exists, not just to copy a code block.

```python
import numpy as np
from src.interface.gui import launch_gui

sample = np.zeros((32, 32), dtype=np.uint8)
sample[8:24, 8:24] = 180
result = launch_gui(sample)
print(type(result))
```
If your module is under `src/`, use the actual import path `from src...`; the example above is a conceptual first call and may need the documented package import.

## 10. Independent testing
Test no-image actions, valid upload, each detector, operations, and saving. Use a small sample image.

Run:
```bash
python -m pytest tests -q
python -m pytest tests/test_integration.py -q
```
Use the exact test filename in the repository; remove the space before `.py` if your shell copied it separately.

## 11. Common mistakes and troubleshooting
Common errors: losing PhotoImage reference; doing algorithm work in button callbacks by duplicating code; saving resized preview; freezing UI with heavy work.

When a test fails, record the full traceback, input shape/dtype/range, command, and Python version. Do not hide errors with broad `except: pass`.

## 12. Files you own and files you must not edit
**Owned files:** gui.py, tests/test_gui_smoke.py if added  
**Main code ownership:** `src/interface/gui.py`

Do not edit another member's owned module. Shared files require review and approval. Haneen owns integration coordination, not your implementation.

## 13. Dependencies and hand-offs
You depend on Nada's loader and public interfaces from Amira, Asmaa, Sadoo, Zahraa, Rayan, Roqa, and Amal.

## 14. Communication and change control
Coordinate interface changes with each owner; do not alter their algorithm implementation.
If you discover that the current contract cannot express your correct solution, open an issue first. Include a minimal example, proposed signature/output, affected consumers, and migration plan. Wait for approval before changing the public interface.

## 15. Git workflow
Branch: `feature/rana-gui`

```bash
git switch main
git pull origin main
git switch -c feature/rana-gui
# edit only your owned files and tests
python -m pytest -q
git add <your-files>
git commit -m "feat(rana): complete assigned module"
git push -u origin feature/rana-gui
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
