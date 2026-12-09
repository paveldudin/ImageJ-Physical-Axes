# Physical Axes v2.2 development source — 2026-12-09

Java ImageJ and standalone Python sources were generated together in the ChatGPT conversation as **Physical-Axes-v2.2-Source.zip**. **This document is not a claim that the source files have been uploaded to this GitHub repository.** Import the full contents of the ZIP (including `imagej/Physical_Axes_.java`, `python/`, `tests/`, `docs/`) before treating GitHub as the authoritative source.

## Verification performed locally

- 14/14 Python unit tests passed (projective and affine geometry, reversed axes, plate SZ displacement, configuration persistence, synthetic contrast edges, independent image state).
- Python sources passed `compileall`.
- Java source compiled against local ImageJ API stubs, **not an actual `ij.jar`**.
- Tkinter application started under Xvfb without immediate exception.
- PyQt5 was not installed; no PyQt5 GUI run.
- No live Fiji/ImageJ GUI or realistic microscope photo validation performed.

## Remaining requirements

- Real ImageJ compilation and interactive behavior.
- Physical ST/SZ tilt-constrained fitting (requires a calibrated camera model); present code saves rotation modes/ranges but does not apply them as constraints.
- Python overlay tick labels and complete UI parity, robust real-image edge validation.

**Release status: development / scientifically unvalidated.** See `docs/SPEC_v2.2.md` and `AGENTS.md`.