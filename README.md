# Physical Axes / Sample Finder

A shared project for **ImageJ (Java)** and a **Python desktop application** (PyQt5 preferred, Tkinter fallback).

## Project status

- ImageJ v2.1: existing baseline, not yet committed here.
- v2.2: **requirements only**; not a validated release.
- Python: initial geometry/prototype available in the project starter ZIP; the complete source has not yet been committed here.

## Repository plan

- `imagej/`: Java ImageJ plugin
- `python/`: Python implementation and GUI launchers
- `tests/`: numerical and configuration tests
- `docs/SPEC_v2.2.md`: authoritative feature requirements
- `docs/VALIDATION.md`: test procedure and acceptance gates
- `AGENTS.md`: instructions for coding agents
- `.github/workflows/`: continuous integration

Use `docs/SPEC_v2.2.md` as the shared contract. Do not mark requirements implemented or validated without code and test evidence. Angle-constrained physical tilt fitting requires a camera model; a generic four-corner homography alone does not determine unique physical tilt angles.

The full starter code bundle was provided in the ChatGPT conversation as `ImageJ-Physical-Axes-GitHub-Starter.zip`. Commit its source files and documentation here, excluding `__pycache__` and other generated files.
