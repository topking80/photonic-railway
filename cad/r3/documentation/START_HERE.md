# PHOTONIC RAILWAY R3 — Complete system and teardown
Start with the completed system model:

- `assemblies/MASTER_PHOTONIC_RAILWAY_R3.step`: full colored CAD review assembly.
- `previews/MASTER_PHOTONIC_RAILWAY_R3.png`: complete system CAD-derived rendering.
- `previews/MASTER_PHOTONIC_RAILWAY_R3.glb`: colored interactive model.
- `assemblies/TEARDOWN_SYSTEM_ASSEMBLIES.step`: complete system separated into named major assembly families.
- `previews/TEARDOWN_SYSTEM_ASSEMBLIES.png`: system-level visual teardown.
- `assemblies/TEARDOWN_A*.step`: separated component groups for selected shell, lander, cargo pod, excavator, LAN node and power subsystem.
- `documentation/Part_Group_Register.csv`: named component groups, CAD paths and graphical solid counts.
- `documentation/System_Teardown_Layout.csv`: the master teardown layout.
- `documentation/SOURCE_TRACEABILITY.md`: original reference sources, assumptions and limitations.

The package includes generated STEP and STL component groups (some grouped by visual material), complete subsystem STEP assemblies, source Python, mesh previews, and the reference-rebuilt orbital shell CAD under `orbital_R2/`. Use STEP in your preferred mechanical CAD application; use GLB in a 3D viewer. The teardown is a parts-review configuration, not a real assembly or disassembly procedure.

The complete package is a geometry-based visual reconstruction, not actual current native production CAD.
