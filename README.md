# Photonic Railway

An open technical study of an uncrewed cislunar cargo railway from LEO through EML-1 and EML-2 and LLO to the lunar surface. The line is built from nested toroidal-shell nodes, linked by laser for power, timing, and navigation, and uses a common 4.9 m tunnel standard. Surface work uses a 600 kg-class lander and specialized droids.

This is a paper study only. No hardware has been built or tested. The current revision is Rev 2.23.

Author: Mathew Pennington, Sevierville, TN

## License and use

The work is released under the Creative Commons Attribution 4.0 International license (CC BY 4.0). There are no patents. Anyone may use, check, or build on the plan, including for commercial use, provided they give attribution. See [LICENSE](LICENSE) for the full legal text.

This repository and the study are not affiliated with or endorsed by SpaceX.

## Credit

The concept builds on photonic propulsion work by Dr. Young K. Bae (ykbcorp.com).

## Calculated estimates (Rev 2.23)

These figures are calculated estimates, not tested values. Proposed values are kept separate from calculated ones.

- Programme cost: mid $4,913.4M, low $3,327.5M, high $10,572.8M
- BOM flight mass: 80,760.8 kg
- 13 landings and 20 launches
- Night power: a 40 kWh regenerative fuel cell against a 37.463 kWh worst-case need, using round-trip efficiency 0.313

## Open items

- O-145: the choice between 12 and 13 landings is undecided.
- O-147: the survival-tier night-power margin is -31.65% before the fuel cell lands.
- O-148: launch cost is understated by about $371M and is not yet in the totals.
- O-150: compatibility with the International Docking System Standard (IDSS) has not been checked.

## Files

- [LICENSE](LICENSE): CC BY 4.0 legal text

- [Rev 2.23 technical plan](Photonic_Railway_Technical_Plan_Rev2.23_share.pdf) and [Rev 2.23 appendices](Photonic_Railway_Rev2.23_Appendices.pdf): governing paper-study baseline.
- [R3 reference CAD and teardown](cad/r3/README.md): full source, visual assembly and teardown previews, component register, example native STEP, validation records and regeneration instructions. R3 is not a fabrication-ready or flight-qualified design and does not revise Rev 2.23.
- [PR-POWER-002 Rev J0 candidate power architecture](engineering/power/rev_j0/README.md): direct-daylight and hybrid storage design change, tested energy screening, reserve/recharge sensitivities and standalone functional CAD zoning. This is a proposal; Rev 2.23 remains governing, the 40% RTE target is unverified, and O-147 remains HOLD.
