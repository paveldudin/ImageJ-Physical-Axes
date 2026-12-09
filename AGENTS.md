# Physical Axes / Sample Finder — agent instructions

Maintain two implementations from one shared specification: ImageJ Java plugin and Python desktop (PyQt5 preferred, Tkinter fallback).

1. Read docs/SPEC_v2.2.md and docs/VALIDATION.md before modifying code.
2. Track each PA-xx feature as requested, implemented, tested, or validated. Never conflate implementation with validation.
3. Keep coordinate conventions, optics centres, plate geometry, offsets and persistent data equivalent across implementations.
4. Geometry must be unit-testable without GUI dependencies. Explicitly document corner order, ST/SZ direction, pixel Y orientation and positive delta-SZ.
5. A four-corner homography corrects projective distortion but does not uniquely determine 3D physical tilt. Physical tilt-angle fitting needs a declared camera model and intrinsics; do not invent values.
6. Refine edges by strongest local absolute normal gradient near user polygon; reject degenerate or uncertain fits and report failure.
7. Keep calibration/overlays independent per image; never copy a previous image's homography on switching.
8. Autosave valid completed edits only, report status. Preserve existing presets on Save as.
9. Image previews use filenames/captions from config relative to plugin/script directory. Blank when image absent; no image assignment buttons.
10. No invented optical position values. Record all migrations from v2.1.
11. Before claiming a release validated: Python unit tests, roundtrip+degenerate tests, persistence, real ImageJ API compilation, GUI tests in Java/Qt/Tk and multi-image switching. Report skipped checks.
12. For a PR include requirement IDs, changed files, exact tests/results, unresolved risks and release readiness. Do not auto-merge.

Suggested first task: build shared numerical conformance fixtures for Java and Python, then implement the v2.2 requirements.