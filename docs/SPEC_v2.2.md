# Physical Axes / Sample Finder v2.2 — authoritative requested specification

This is a **requested specification**, not a claim that the features have been implemented or tested. Java ImageJ and Python desktop applications should behave equivalently where possible.

## Calibration and image lifetime

- **PA-01** Two tabs: manual axes and landing rectangle. Manual tab captures ST and SZ positive directions, pixel scale in micron/pixel or mm/pixel, optional equal ST/SZ scaling, line of known length, reference point or midpoint of line, and physical coordinates of this reference. Non-destructive overlay with ticks and physical labels; no resampling.
- **PA-02** Landing-rectangle tab: select four corners and compute plane projective homography, preserving azimuthal rotation about rectangle normal and arbitrary ST/SZ direction reversals. Display axes through assigned rectangle centre, even when physical centre is nonzero. Reject degenerate quadrilaterals.
- **PA-03** Strongest local contrast edge refinement: enabled by default, checkbox “Skip automatic refinement” initially unchecked. Refine manual edges locally with robust lines and intersect them. Keep initial polygon for comparison, report failures.
- **PA-04** Persistent plugin window when opening/switching/closing images; active image shown, independent calibration and overlay per image, relaunch focuses existing window.
- **PA-05** Adjustable axes thickness in Settings: 1–10 pixels, 0.5-pixel increments, default 2, instant non-destructive redraw.

## Named Optics and Sample plate configurations

- **PA-06** Independent named configurations; Optics holds centres and offsets, Sample plate holds dimensions and plate-specific SZ displacement.
- **PA-07** Editable Optics table in Settings: ZP1_high, ZP2_middle, ZP3_low, Capillary, MacroMirror. Initially known default centre for ZP1_high: ST=-1.25 mm, SZ=41 mm. All other centre values unspecified and must not be invented.
- **PA-08** Editable sample plate table: Standard 11 x 15.5 mm, delta SZ 0; In-operando 12 x 12 mm, delta SZ +3.5 mm; Square 12 x 12 mm, delta SZ 0. Deltas follow positive SZ. Optics centre corresponds to Standard reference centre.
- **PA-09** Additional ST/SZ offsets default 0. Rectangle-centre assignment: STc = SToptics + SToffset; SZc = SZoptics + SZoffset + plate_delta_SZ. Shift numerical coordinates, not fitted rectangle pixels.
- **PA-10** Autosave valid completed edits to current Optics (centres, offsets) and Sample plate (dimensions). Accept dot/comma decimal separators; no partial-field saves. Report autosave type/name/values in status line. Replace Save with Save as to create a new named entity; restore settings on launch.
- **PA-11** Each table always shows a Default radio column, exactly one default per category. Show explicit default in Settings and main window. Active selection does not change default.
- **PA-12** Read-only image preview beside each table: filename and caption from config, load relative to plugin/script folder, aspect ratio preserved. If image missing show blank image region, caption still shown. No Assign/Remove buttons.
- **PA-13** Same Sample plate image and caption in main window, updated with active sample plate and independent from microscopy image.

## Rotation controls and limits

- **PA-14** Settings panel holds ST rotation modes 0°, 13.4°, manual, automatic-from-rectangle. For fixed/manual angles optional automatic refinement within +/-range; default enabled, range +/-1°. Store modes and values in Optics.
- **PA-15** SZ rotation modes 0°, manual, automatic-from-rectangle, similarly refining within default +/-1°. ST and SZ fitted jointly.
- **PA-16** Four-corner homography does not uniquely determine true 3D camera tilt angles. Physical-angle constrained fitting requires explicit camera model/calibration; label assumptions and unvalidated estimates.

## Acceptance checks

1. Synthetic identity, rotated and projective quadrilaterals: forward/inverse error < 1e-6 pixels for well-conditioned examples.
2. Edge refinement on synthetic sharp contrast, chamfer, noise, low contrast; compare vertices and confidence.
3. Presets/defaults, decimal 41.25 and 41,25, restart persistence, Save as isolation.
4. In-operando vs Standard at identical optics: +3.5 mm centre SZ physically for both SZ directions.
5. Missing preview file independent of caption; preview follows row; no assign controls.
6. Multi-image plugin persistence, no cross-calibration; axes overlay, thickness and Unicode micro/degree signs.
7. Test actual Java plugin, PyQt5 and Tkinter GUIs; report OS/dependency versions and skipped tests.