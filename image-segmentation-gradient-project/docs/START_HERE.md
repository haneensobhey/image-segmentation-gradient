# Start Here — Team Onboarding

## First session: everyone
1. Read `README.md` and `PROJECT_OVERVIEW.md`.
2. Read `SHARED_TECHNICAL_CONTRACT.md` and `MODULE_INTERFACES.md`.
3. Discuss proposed decisions D-001 to D-005 and record approval.
4. Install Python 3.11 and create a virtual environment.
5. Run `pip install -r requirements.txt`.
6. Run `python -m pytest -q`.
7. Open your guide under `docs/members/`.

## Your first coding session
- Do not start by writing a large program.
- Read the theory section of your guide.
- Run the smallest example and inspect array shape/dtype/min/max.
- Implement one function at a time.
- Add tests before opening a PR.
- Keep your changes within your ownership boundary.

## Team hand-off
The producer owns correctness and tests. The consumer checks the interface and reports a reproducible issue. Haneen coordinates the hand-off but does not rewrite a producer's module.

## Setup commands
```bash
git clone <REPOSITORY_URL>
cd image-segmentation-gradient-project
python -m venv .venv
# activate the environment, then:
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m pytest -q
```

## If something fails
Capture the full command and error text, Python version (`python --version`), and package list (`pip freeze`). Open an issue with steps to reproduce. Never send passwords or access tokens in an issue.
