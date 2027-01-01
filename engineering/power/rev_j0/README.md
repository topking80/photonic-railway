# PR-POWER-002 Rev J0 — candidate power architecture
**Engineering-change proposal and implemented screening model, not a frozen Rev J hardware release.** Rev 2.23 remains the published paper-study baseline. R3 reference CAD is retained; the J0 power assembly is a replacement candidate for the A18 visual subsystem, not an integrated or dimensioned flight model.

## Selected design
Supply daylight loads directly from independently conditioned solar arrays; use a protected, sectionalized electrical distribution architecture. A buffer battery supplies transitions and short transients. A stationary regenerative fuel cell (RFC) handles the long-duration energy store with independent local survival reserves. Schedule flexible workloads in sunlight, avoid reconversion through storage, and assess thermal recovery and reduced auxiliary consumption with measured system input/output. Never assume a laser or remote node is available for survival. Each orbital node, lander and rover requires its own energy and safe-state allocation. No hardware voltages, gas handling, vessel geometry or operational controls are selected by this package.

## Reproduce the screening
Python 3.10+ (standard library only):
```sh
python -m unittest -v
python power_model.py
```
- [Design change and rationale](DESIGN_CHANGE.md)
- [Model inputs](inputs.json)
- [Efficiency, reserve and peak scenarios](results/scenarios.csv)
- [Charge-window sensitivity](results/recharge_windows.csv)
- [Routing illustration](results/routing_example.csv)
- [Phase gate disposition](results/phase_gate.csv)
- [Functional CAD zoning](cad/README.md)

![J0 functional zoning](cad/previews/functional_zones.jpg)
![J0 separated package view](cad/previews/teardown_zones.jpg)

The design targets 40% common-boundary round-trip efficiency (RTE) as a candidate, evaluates 35–45%, and keeps the source baseline of 31.3% until measured evidence supports a change. At 40%, replenishing 37.463 kWh requires 93.6575 kWh instead of 119.6901 kWh (conditional 21.75% reduction). The separate Rev I 1.4 kW × 336 h module requires 470.4 kWh before peaks or reserve; do not equate it with the base survival budget. No mission-performance or hazard-test evidence is asserted. O-147 remains HOLD.
