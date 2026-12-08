# Coding Standards

- Use Python 3.11 and type hints on public functions.
- Use four spaces, descriptive `snake_case` names, and English docstrings.
- Keep functions focused and validate inputs at public boundaries.
- Use absolute imports from `src`.
- Do not mutate input arrays; make a copy before operations that may modify.
- Avoid global mutable state and hardcoded local paths.
- Use `pathlib.Path` for filesystem paths.
- Use constants for repeated defaults; explain non-obvious parameters.
- Keep algorithm code independent of Tkinter and GUI display.
- Raise meaningful `TypeError`, `ValueError`, or `FileNotFoundError`.
- Add a pytest test for normal behavior, invalid input, output shape/dtype, and mutation.
- Never commit virtual environments, raw datasets, or generated bulky results.
- Do not report metrics without recording image, settings, and ground-truth source.
