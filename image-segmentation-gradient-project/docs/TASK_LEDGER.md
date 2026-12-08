# Task Ledger

Statuses: Not Started, In Progress, Blocked, In Review, Done. Deadlines are editable TBD; no dates are assumed.

| Task ID | Task | Assigned member | Priority | Status | Dependencies | Expected output | Acceptance criteria | Review status | Deadline |
|---|---|---|---|---|---|---|---|---|---|
| IMG-001 | Approve shared image contract | All; Haneen coordinates | Critical | In Progress | None | Signed decision log | All 10 acknowledge contract | Pending | TBD |
| IMG-002 | Implement image loading and grayscale conversion | Nada | High | Not Started | IMG-001 | preprocessing.py | Shape/dtype/error tests pass | Pending | TBD |
| ALG-001 | Implement Sobel gradients and threshold | Amira | High | Not Started | IMG-001 | sobel.py | Correct output keys and tests | Pending | TBD |
| ALG-002 | Implement Prewitt gradients and threshold | Asmaa | High | Not Started | IMG-001 | prewitt.py | Correct output keys and tests | Pending | TBD |
| ALG-003 | Implement LoG zero crossings | Sadoo | High | Not Started | IMG-001 | log.py | Parameter and synthetic tests | Pending | TBD |
| NOI-001 | Implement seeded noise generators | Zahraa | High | Not Started | IMG-001 | noise.py | Reproducibility tests pass | Pending | TBD |
| FIL-001 | Implement Gaussian and median filters | Rayan | High | Not Started | IMG-001 | denoising.py | Output and mutation tests pass | Pending | TBD |
| HIS-001 | Implement histogram and equalization | Roqa | Medium | Not Started | IMG-001 | histogram.py | 256 bins and output tests | Pending | TBD |
| EVA-001 | Implement comparison and metrics | Amal | High | Not Started | ALG-001/2/3 | comparison.py | Same-image comparison; metric tests | Pending | TBD |
| GUI-001 | Build GUI and connect public functions | Rana | Medium | Not Started | IMG-001; module interfaces | gui.py | Manual GUI checklist | Pending | TBD |
| INT-001 | Build application pipeline | Haneen | High | Not Started | All module contracts | main.py | End-to-end tests pass | Pending | TBD |
| DOC-001 | Collect methods, parameters, evidence for report | All; Haneen coordinates | Medium | Not Started | Experiments | Final report | Reproducible claims | Pending | TBD |

Update status, deadline, blocker, and review status during each team check-in. Add tasks rather than silently expanding an existing task.
