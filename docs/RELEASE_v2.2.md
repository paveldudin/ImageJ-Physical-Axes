# Physical Axes v2.2 + XML configuration — development package

The **current complete source** was generated in ChatGPT as `Physical-Axes-v2.2-XML-Source.zip`. Separate Java and Python ZIPs were also supplied.

## XML format

- ImageJ: `imagej/profiles.example.xml` is a Java `Properties` XML document. The updated Java source loads/saves `~/.imagej-physical-axes-v2/profiles.xml`, migrating legacy `profiles.properties` when needed.
- Python: `python/physical_axes.example.xml` is an XML configuration with `physical_axes version="2.2"`. Updated `python/physical_axes/config.py` reads/writes it and migrates a matching existing JSON file; the updated Python launcher uses `python/physical_axes.xml` as its default path.
- **The two XML schemas are not interchangeable.** Their sample presets correspond, but their storage mechanisms differ. Edit captions and image filenames in the appropriate example file.

## Verification

- 16 Python unit tests passed locally, including XML roundtrip, special character escaping, old JSON migration, perspective mapping and plate offset tests.
- Java source modified to use Java Properties XML; a real ImageJ/JAR compile and UI test is outstanding.
- Physical ST/SZ tilt-angle constrained fitting still needs a calibrated camera model.

## GitHub import status

GitHub contains the shared spec, Python geometry core, XML-aware Python config module, tests, and both XML example files. **Java plugin source and full Python GUI have NOT been imported to GitHub.** They are present in the complete ZIP supplied in conversation. Do not treat GitHub as a complete v2.2 release until those remaining files are imported and validated.

**Release readiness: NO.**
