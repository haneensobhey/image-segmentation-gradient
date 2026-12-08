# Team Roles and Responsibility Matrix

| Member | Role | Owned deliverable | Must coordinate with | Must not take over |
|---|---|---|---|---|
| Nada | Image Loading & Preprocessing | `src/processing/preprocessing.py` | All modules consuming images | Algorithm implementations |
| Amira | Sobel Edge Detection | `src/algorithms/sobel.py` | Amal, Rana, Haneen | Other detectors |
| Asmaa | Prewitt Edge Detection | `src/algorithms/prewitt.py` | Amal, Rana, Haneen | Other detectors |
| Sadoo | Laplacian of Gaussian (LoG) | `src/algorithms/log.py` | Amal, Rana, Haneen | Other detectors |
| Zahraa | Noise Addition | `src/processing/noise.py` | Rayan, Amal, Rana | Denoising implementation |
| Rayan | Noise Removal | `src/processing/denoising.py` | Zahraa, Amal, Rana | Noise generation |
| Roqa | Histogram Equalization | `src/processing/histogram.py` | Amal, Rana, Haneen | Edge algorithms |
| Amal | Comparison & Evaluation | `src/evaluation/comparison.py`, results | Algorithm owners, Zahraa, Rayan, Roqa | Rewriting detectors |
| Rana | GUI Development | `src/interface/gui.py` | All public API owners | Algorithm logic |
| Haneen | Integration, Testing & Documentation | `src/main.py`, root launcher, integration docs/tests coordination | All members | Rewriting unfinished member modules |

Haneen coordinates integration. Each owner remains responsible for making their module tested, documented, and integration-ready. If a defect is found, Haneen creates/assigns an issue to the owner rather than silently replacing the implementation.
