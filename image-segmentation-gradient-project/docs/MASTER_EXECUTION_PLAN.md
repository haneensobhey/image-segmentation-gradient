# Master Execution Plan

No calendar deadlines are assigned. Add dates only after the team agrees.

## Phase 1 — Project Setup and Architecture
- Objective: agree on environment, repository, image format, interfaces.
- Tasks: Nada through Haneen review contract; Haneen creates repository; everyone installs dependencies.
- Responsible: Haneen coordinates; all members verify setup.
- Dependencies: none.
- Deliverables: repository clone, working virtual environment, contract approval record.
- Acceptance: all members can import `src` modules and run pytest.
- Completion: team approval recorded in DECISION_LOG.

## Phase 2 — Image Loading and Preprocessing
- Tasks: Nada tests RGB/BGR/grayscale handling, invalid paths, dimensions and dtype.
- Responsible: Nada.
- Dependencies: Phase 1.
- Deliverable: preprocessing module and tests.
- Acceptance: supported images load to 2-D uint8 grayscale without mutating source arrays.
- Completion: PR merged and tests pass.

## Phase 3 — Core Algorithm Implementation
- Tasks: Amira implements Sobel; Asmaa implements Prewitt; Sadoo implements LoG; each studies kernels, gradients/second derivatives, thresholds, parameter effects.
- Responsible: Amira, Asmaa, Sadoo.
- Dependencies: contract approval and image validation helper.
- Deliverables: algorithm modules, unit tests, parameter notes.
- Acceptance: output shape/dtype/keys match contract; synthetic step-edge tests behave plausibly.
- Completion: three reviewed PRs merged.

## Phase 4 — Noise Simulation and Filtering
- Tasks: Zahraa implements seeded Gaussian and impulse noise; Rayan implements Gaussian and median filtering.
- Responsible: Zahraa, Rayan.
- Dependencies: contract approval.
- Deliverables: modules, tests, controlled examples.
- Acceptance: seeded reproducibility; filters preserve shape/dtype; input remains unchanged.
- Completion: reviewed PRs merged.

## Phase 5 — Image Enhancement
- Tasks: Roqa implements histogram and equalization; compare histograms and edge maps before/after.
- Responsible: Roqa, with Amal consuming outputs.
- Dependencies: preprocessing.
- Deliverables: histogram module, plots or experiment notes.
- Acceptance: histogram has 256 bins and total count equals pixel count.
- Completion: PR merged and behavior documented.

## Phase 6 — Comparison and Evaluation
- Tasks: Amal runs detectors on identical arrays, creates grids/tables, evaluates only where ground truth is aligned.
- Responsible: Amal.
- Dependencies: algorithm modules; noise/denoising/equalization for experiment matrix.
- Deliverables: comparison functions, experiment CSVs/plots, limitations.
- Acceptance: same input/settings are used; no fabricated metrics; ground-truth availability recorded.
- Completion: reproducible comparison evidence committed (not large raw datasets).

## Phase 7 — GUI Development
- Tasks: Rana connects upload, operation options, algorithm selection, side-by-side display, save.
- Responsible: Rana.
- Dependencies: public module interfaces; may develop UI shell with synthetic image before algorithms merge.
- Deliverable: GUI module.
- Acceptance: GUI uses shared functions and reports errors clearly.
- Completion: manual GUI checklist passed.

## Phase 8 — Integration
- Tasks: Haneen wires pipeline, CLI and GUI entry points, checks imports and output paths.
- Responsible: Haneen; module owners fix their own module defects.
- Dependencies: stable reviewed modules.
- Deliverable: runnable end-to-end application.
- Acceptance: clean image passes through selected options and three detectors; files saved.
- Completion: integration tests pass and blockers assigned to owners.

## Phase 9 — Testing and Validation
- Tasks: all owners run unit tests; Haneen runs integration suite; Amal checks experiment fairness and metric limitations.
- Responsible: all members; Haneen coordinates.
- Dependencies: integration.
- Deliverable: test evidence, issue list, validated outputs.
- Acceptance: automated tests pass; manual GUI test recorded; no known critical blocker.
- Completion: readiness checklist reviewed.

## Phase 10 — Final Documentation and Presentation
- Tasks: each member contributes method, settings, screenshots/results, limitations; Haneen coordinates final report.
- Responsible: Haneen coordinates; all members write their section.
- Dependencies: completed experiments.
- Deliverables: final report, slides, demo, reproducibility instructions.
- Acceptance: claims match actual results and parameter settings are recorded.
- Completion: team sign-off.

## Parallel work and hand-offs
After contract approval, Sobel, Prewitt, LoG, noise, denoising, and histogram modules can be developed in parallel. Nada's preprocessing is an early dependency for image-file integration but algorithm unit tests can use synthetic arrays. Amal can prepare experiment tables while algorithms are being built, but cannot report detector results until real outputs exist. Rana can build the GUI shell against the contract, then connect tested functions. Haneen creates integration tests and CLI orchestration; she does not rewrite module implementations.

## Risk controls
- Interface drift: contract review and changelog.
- Algorithm differences: common test images, parameter logs, and identical inputs.
- Beginner setup errors: shared setup guide and reproducible venv instructions.
- Integration bottleneck: small PRs and early imports/tests.
- Unsupported claims: distinguish measured evidence from expectations.
