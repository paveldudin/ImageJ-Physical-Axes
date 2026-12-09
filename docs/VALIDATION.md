# Validation log

| Check | Result | Scope | Notes |
|---|---|---|---|
| Python unittest: 8/8 | Previously passed | Core prototype | Recorded when starter ZIP was prepared, 2026-12-09; needs CI confirmation after commit |
| Java v2.1 source | Available in starter ZIP, not yet committed | ImageJ | Compiling against actual ImageJ JAR not yet performed |
| Java v2.2 | NOT IMPLEMENTED | Java | Requirements documented in SPEC_v2.2.md |
| PyQt5 GUI runtime | NOT TESTED | Python | Qt runtime not available in preparation environment |
| Tkinter GUI runtime | NOT TESTED | Python | Interactive desktop not tested |
| Contrast edge refinement on actual images | NOT VALIDATED | Both | Need sample images and quantitative criteria |
| Physical ST/SZ tilt constrained fit | NOT IMPLEMENTED | Both | Requires camera model |
| Python manual axes tab, ticks/labels, multi-image | NOT IMPLEMENTED | Python | Prototype only |
| Python Save as | NOT IMPLEMENTED | Python | Still pending |

**Release readiness: NO.** Do not claim readiness until end-to-end GUI, numerical and persistence tests pass.