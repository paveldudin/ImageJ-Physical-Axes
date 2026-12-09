# Physical Axes / Sample Finder

Shared project for an ImageJ Java plugin and Python desktop application (PyQt5 preferred, Tkinter fallback).

## GitHub status (December 9, 2026)

This repository contains the shared v2.2 specification, agent instructions, Python coordinate engine, **XML-aware Python configuration**, tests, and editable XML configuration examples.

**The full Java plugin and Python GUI are currently available in the separately distributed `Physical-Axes-v2.2-XML-Source.zip`, not yet committed here.** See [development release notes](docs/RELEASE_v2.2.md).

## Configuration files

- [ImageJ example XML](imagej/profiles.example.xml) → copy to `~/.imagej-physical-axes-v2/profiles.xml`. Java uses XML-encoded `java.util.Properties`; an existing `profiles.properties` is imported by the XML-enabled Java version.
- [Python example XML](python/physical_axes.example.xml) → copy to `python/physical_axes.xml` in the extracted Python project. The XML-enabled Python launcher defaults to this path and migrates an existing `python/physical_axes.json`.

**These are separate XML schemas**, not directly interchangeable. Both have the five Optics entries and Standard/In-operando/Square plates. Filenames and captions are defined in the XML; preview images are optional.

## Test

```bash
python -m unittest discover -s tests -v
```

Local test run on the full XML package: **16 passed**. GitHub CI tests the subset currently committed; graphical runtime testing is still required.

## Important development documents

- [v2.2 specification](docs/SPEC_v2.2.md)
- [Agent instructions](AGENTS.md)
- [Validation status](docs/VALIDATION.md)
- [Current release/import notes](docs/RELEASE_v2.2.md)

3D physical ST/SZ tilt angles are not uniquely determined by the four-corner homography without camera calibration.
