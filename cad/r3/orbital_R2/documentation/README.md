# Photonic Railway — Reference-rebuilt orbital CAD, Revision 2
**Concept owner:** Mathew Pennington. **Reference:** Photonic Railway, CC BY 4.0, https://github.com/topking80/photonic-railway.

## Basis and scope
This is the second, visually reconstructed CAD iteration. It replaces the smooth ring treatment from R1 for the three orbital relay shells only. The visual design is based directly on **PR-FM-002 Rev 2.14, PDF pages 108–110**, including founder sheets **F-35 (Shell 3), F-36 (Shell 2), F-37 (Shell 4)**. The online repository's Rev 2.23 README cross-checks the architecture and common 4.9 m tunnel standard, but the current Rev 2.23 PDF bytes and native CAD files were not available from the repository connector. The founder sheets describe older configurations, and their older tunnel sizes and hardware quantities differ from subsequent revisions. The R2 geometry incorporates the common opening approach as an approximate visual constraint, while retaining the reference sheet style. The resulting models are not controlled geometry for the latest revision.

| Assembly | Reference | Visual characteristics |
|---|---|---|
| SHELL_2_EML_1 | F-36 | Largest shell; titanium-colored open cage, segmented equipment skin, 4 solar silhouette wings |
| SHELL_3_EML_2 | F-35 | Smaller relay shell; olive-green open cage, tall orbital ring, 3 solar silhouette wings |
| SHELL_4_LLO | F-37 | Compact low-lunar-orbit shell with bronze/olive visual accents, segmented housings and 3 solar silhouette wings |

The CAD features **open truss cages, meridional ribs, circumferential hoops, diagonal visual rods, segmented toroidal body panels, enclosed equipment features, solar wing silhouettes, radiation-panel envelopes, and closed docking instrument housings**, with separate named material groups. The number of visual rods, covers, and cells in the CAD is a graphical construction decision; it is NOT a verified engineering BOM.

## Model use
- `assemblies/*.step`: full colored CAD assembly files.
- `assemblies/*.stl`: medium-detail whole model meshes.
- `components/*`: named visual subsystem / material groups in both STEP and STL.
- `previews/*`: direct rendered images from CAD-exported meshes, plus colored GLB inspection files.
- `source/*`: reproducible CadQuery 2.7 and Blender 4.3 source.

These files are a **visual concept reconstruction**. The founder sheet silhouettes and public envelope figures were used as visual guides; numerical coordinates, structural member sizes, housing proportions, solar cells, subsystem placements, and panel spacing are unverified artistic approximations, not manufacture-ready dimensions or a physical unit system. Interfaces, internally functioning hardware, fastening, seals, optical and propulsion systems, control, loading, thermal and electrical details are not designed. No compatibility, engineering performance or flight qualification is claimed. The additional cryogenic depot TANK module, current revision changes, lander, pods, robots, and lunar base are outside this revision and remain to be reference-rebuilt separately.

## Rebuild
```sh
python source/build_shells.py
blender -b -t 5 -P source/render_shells.py
```
