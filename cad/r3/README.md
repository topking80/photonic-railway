# Photonic Railway | R3 reference CAD
**Status: conceptual geometry, not a controlled flight or fabrication design.** The Rev 2.23 technical plan remains the governing paper-study baseline; R3 is a separate visual reconstruction from earlier Rev 2.14 reference sheets and project illustrations.

![Full system CAD overview](previews/master.jpg)

![Separated major assembly families](previews/teardown.jpg)

## Contents
- [Teardown and engineering gaps](documentation/Photonic_Railway_Teardown_R3.md)
- [Reference traceability](documentation/SOURCE_TRACEABILITY.md)
- [333 visual component-group register](documentation/Part_Group_Register.csv)
- [System teardown layout](documentation/System_Teardown_Layout.csv)
- [Original generated-artifact file validation](documentation/Validation.csv)
- [Example native STEP](samples/A24_MIRROR_COMMUNICATIONS_ARRAY.step)
- Complete CadQuery source for all orbital and surface major families, including six separated component-group configurations.

## Rebuild
Python 3.12 and CadQuery 2.7.0 were used for the original model. Optional renders use Blender 4.3.2. From this folder, run:

```sh
python -m venv .venv
# Activate .venv for your shell.
python -m pip install -r requirements.txt
python build.py
python build.py --render  # optional, Blender must be on PATH
```

The build creates individual STEP/STL files under components/ and orbital_R2/components/, 36 assembly/review scene configurations including the master and system teardown, and their component register. Blender opens the generated STL meshes to derive visual previews and GLB files. Keep generated CAD files in a distribution archive rather than the Git history. The separately delivered complete archive is 140,076,463 bytes; its original SHA-256 is a9aac1b393e6a1c7ee42a5f6a9a4dbda6b39eabc7db9328da5d412cd9a88e67a (generated STEP metadata and zip timestamps may differ on rebuild).

The imported masters and 333 paired component checks passed file validation in the original package. The check is not a structural, interference, power, thermal, functional or flight qualification. The source drawings are earlier than Rev 2.23; current dimensions and subsystem details remain unresolved. See the traceability record. No native Rev 2.23 production CAD was available.

Concept attribution: Mathew Pennington, Photonic Railway, CC BY 4.0; see repository LICENSE.
