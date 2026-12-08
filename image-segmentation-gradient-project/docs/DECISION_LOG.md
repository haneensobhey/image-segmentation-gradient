# Decision Log

| ID | Decision | Status | Rationale | Affected members | Approval/evidence |
|---|---|---|---|---|---|
| D-001 | Python 3.11 baseline | Proposed | Broad package compatibility and beginner support | All | Pending team approval |
| D-002 | Canonical grayscale image is HxW uint8, range 0..255 | Proposed | One predictable pipeline representation | All | Pending team approval |
| D-003 | OpenCV for image I/O and common filters; SciPy for LoG Laplacian | Proposed | Familiar, compact implementations | Nada, Rayan, Sadoo | Pending team approval |
| D-004 | Tkinter for GUI | Proposed | Included with standard Python distribution in common installers | Rana | Pending team approval |
| D-005 | Use pytest and synthetic unit-test images | Proposed | Repeatable tests without dataset dependency | All | Pending team approval |
| D-006 | Edge maps are boundary candidates, not semantic segmentation | Accepted technical clarification | Correct scope definition | All | Project requirement |

Add a row for every decision that changes scope, dependency, public interface, dataset, or evaluation protocol. Record approvers and date in the evidence column.
