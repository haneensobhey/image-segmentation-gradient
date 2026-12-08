# Contributing

## Before coding
1. Clone the repository and install `requirements.txt`.
2. Read `START_HERE.md`, your member guide, and the Shared Technical Contract.
3. Confirm contract approval in `DECISION_LOG.md`.
4. Create only your assigned feature branch.

## Branches
- `feature/nada-preprocessing`
- `feature/amira-sobel`
- `feature/asmaa-prewitt`
- `feature/sadoo-log`
- `feature/zahraa-noise`
- `feature/rayan-denoising`
- `feature/roqa-histogram`
- `feature/amal-comparison`
- `feature/rana-gui`
- `feature/haneen-integration`

## Commands
```bash
git switch main
git pull origin main
git switch -c feature/amira-sobel
# edit your owned files
python -m pytest -q
git add src/algorithms/sobel.py tests/test_sobel.py
git commit -m "feat(sobel): implement gradient edge detector"
git push -u origin feature/amira-sobel
```

## Commit format
`type(scope): short imperative description`
Types: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`.

## Pull requests
Use the PR template. Include actual member name, Task ID, files, tests, screenshots/results if relevant, and contract checklist. Request review from Haneen and any affected module owner.

## Merge rules
- No direct pushes to `main`.
- Require at least one review and passing tests.
- Do not merge unresolved contract changes.
- Prefer small PRs limited to owned files.
- Keep `main` runnable.

## Conflicts
Fetch latest `main`, inspect both versions, discuss ownership with the other author, resolve deliberately, run tests, and explain resolution in the PR. Do not blindly choose "ours" or "theirs".

## Main protection
Enable branch protection: require pull request, one approval, status checks, and no force pushes/deletion. If GitHub plan/settings do not expose a setting, document the available equivalent.
