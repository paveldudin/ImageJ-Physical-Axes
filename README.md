# Physical Axes / Sample Finder

Repository for two implementations of one image-metrology workflow:
- ImageJ Java plugin
- Standalone Python GUI (PyQt5 preferred; Tkinter fallback)

## Current GitHub contents

**Committed:** shared v2.2 requirements (`docs/SPEC_v2.2.md`), agent guidance (`AGENTS.md`), validation log, issue backlog, Python coordinate engine and configuration defaults, eight Python unit tests, GitHub Actions CI.

**Not yet imported:** ImageJ v2.1 baseline source (`imagej/Physical_Axes_.java`), the Python desktop launch and GUI files (`python/run.py`, `python/physical_axes/app.py`, `qt_gui.py`, `tk_gui.py`). These are in the previously supplied `ImageJ-Physical-Axes-GitHub-Starter.zip`, not yet in this repository.

**Not implemented or validated:** complete v2.2 functionality, physical ST/SZ tilt-constrained fitting, and live GUI tests.

## Tests

```bash
python -m unittest discover -s tests -v
```

Eight numerical/configuration tests passed in the preparation environment on 2026-12-09; GitHub Actions is configured to run them on pushes and pull requests. Live CI status should be checked on the Actions tab.

## Structure

- `python/physical_axes/core.py`: homographies, physical rectangle mapping, optional local edge refinement
- `python/physical_axes/config.py`: presets and persistence
- `tests/`: Python regression suite
- `docs/SPEC_v2.2.md`: agreed requirements
- `docs/VALIDATION.md`: validation gates and known gaps
- `AGENTS.md`: instructions for coding agents

Read `docs/SPEC_v2.2.md` before making changes. Do not equate four-corner homography with uniquely determined 3D physical tilt angles: the latter requires a camera model.

Source ZIP supplied in conversation: `ImageJ-Physical-Axes-GitHub-Starter.zip`. Import its remaining source files while excluding compiled caches.
