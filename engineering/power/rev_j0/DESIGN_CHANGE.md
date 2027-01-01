# ECP-POWER-J0 — power efficiency architecture and verification plan
**Status:** proposed, implemented in a screening model and standalone functional-zoning CAD. Not approved for flight, construction, pressurized/reactive systems or procurement. No modification of source Rev 2.23 PDF; reconcile current plan and appendices before approval.

## 1. Current design bases and scope boundary
| Case | Source | Required net delivered energy |
|---|---|---:|
| Base survival tier | Rev 2.23 repository README | 37.463 kWh (reported worst-case); 40 kWh RFC capacity at 0.313 RTE, capacity boundary unresolved |
| PR-POWER-002 emergency | Owner Rev I preliminary layout, pp. 1–2 | 1.4 kW net continuous × 336 h = 470.4 kWh; 10 kW peak, 5 minute duration assumption |
| One peak sensitivity | J0 calculation, 1 assumed event | 470.4 + (10 − 1.4) × 5/60 = 471.116667 kWh |

These are separate cases. Do not add them or substitute one for the other until loads and asset allocation are reconciled. Rev I also carried an indicative installed 573–1,103 kg mass (excludes array/cart), 3 kWh nominal buffer placeholder, and provisional 1.8–2.0 kW net fuel-cell target. None is a qualified rating. Resolve whether peak frequency changes the 14-day energy, instantaneous output, battery usable capacity, cold performance and life. The published O-147 early-phase margin is −31.65%; the underlying phase-specific demand and available energy are unknown, so do not derive kWh from the 37.463 kWh figure.

## 2. Selected functional architecture
- Local daylight PV and independently isolated power conditioning feed critical, operational and flexible load tiers; no RFC charge/discharge detour for simultaneously available daylight loads.
- Local battery buffer supports startup/transition/transients and permitted short ride-through; maintain adequate reserve and battery health without forcing routine long-duration cycling. Technology and rating depend on qualified environmental data.
- Stationary RFC system supplies long-duration night loads. Distinct packaged reactant-storage, electrolyzer, fuel-cell and thermal-service zones; reactant hardware selection, separation, thermal, containment, control logic, and interfaces require independent safety and environmental review.
- Solar surplus replenishes storage only after required daytime loads and local reserves. Flexible construction, charging, nonessential processing and optional ISRU should be scheduled in daylight if mission constraints allow. No night-load reduction credited until the demand schedule is verified.
- Sectionalized protected distribution; independent survival capability for each exposed asset. Opt-in optical power experiments must never be prerequisites for safe-state or night survival.
- Split stationary energy bank and mobile service buffer to avoid transporting the entire long-duration store. Prior 573–1,103 kg envelope is not a mass estimate for J0; reconcile the 600 kg-class lander, packaging and launch manifest.
- Decrease parasitic demand and validate useful thermal recovery using measured, end-to-end system balance; no speculative thermal savings credited.

## 3. Engineering trade
| Alternative | Decision | Justification and residual risk |
|---|---|---|
| Battery only | Conditional short-duration use | High conversion efficiency, but long-outage mass and sustained cycling/thermal burden require a mass trade. |
| RFC only for all loads | Rejected | Unnecessary round-trip losses and transient duty. |
| Direct solar + short buffer + RFC long storage | Candidate preferred | Preserves endurance, avoids needless cycling, modular servicing; requires verified RTE, auxiliary, storage/thermal and lifecycle performance. |
| Independent continuous generation (future) | Comparative feasibility option | May reduce storage burden, but independent generation capacity, logistics and approvals are outside J0. |
| Optical energy dependence | Rejected for safety baseline | Availability/pointing and energy closure unproven. |

NASA's FY2026 RFC status describes closed-loop system development and lab demonstration, not a flight-qualified design. Earlier NASA South Pole and equator analyses find significant reactant thermal and power management losses. NASA 2020/21 technology-development RTE thresholds/goals were 50/55%; the 35% reported model value was unreliable due to incomplete thermal design. J0 screens 35/40/45% as proposed end-to-end scenarios rather than claiming those values are achieved. Sources below.

## 4. Numerical trade and capacity targets
Definition: eta = delivered load-side electrical energy / charging electrical energy at the common boundary; include system auxiliaries, storage and power conversion consistently. Do not count same losses a second time.

| RTE | Base recharge for 37.463 kWh | Emergency recharge for 471.116667 kWh (one peak) | Reduction vs 31.3% |
|---:|---:|---:|---:|
| 31.3% | 119.690 kWh | 1,505.165 kWh | 0% |
| 35% | 107.037 kWh | 1,346.048 kWh | 10.57% |
| 40% candidate | 93.658 kWh | 1,177.792 kWh | 21.75% |
| 45% stretch | 83.251 kWh | 1,046.926 kWh | 30.44% |

Reserve is a separate capacity requirement: target usable at end of life = 1.2 × required delivered energy (proposed 20% reserve, not standard). Base 44.9556 kWh usable; if 80% of nominal is usable, nameplate sensitivity 56.1945 kWh. Emergency with one peak 565.34 kWh usable (706.675 kWh nominal at illustrative 80% usable). 40 kWh usable would imply 6.77% baseline reserve for 37.463 kWh; it would miss proposed 20% by 4.9556 kWh. No store rating is specified by J0: reconcile rated/usable and EOL capacity.

At 40% RTE, 240 valid charging hours require average **net surplus available for recharge**, after daylight loads, of 0.390 kW base or 4.907 kW emergency with one peak. If full reserve were used, 0.468 and 5.889 kW respectively. Site illumination, outages, actual day loads, array EOL performance, dust/thermal, limits and reserve policy determine real solar capacity. These are not PV nameplate ratings. For short versus long charge windows, see generated tables.

For illustration, delivering 10 kWh flexible work directly at a presumed 96% path efficiency consumes 10.417 kWh input vs 25.000 kWh through a candidate 40%-RTE store. A time shift could save 14.583 kWh at the common boundary. No credit taken in survival or 1.4 kW emergency numbers.

## 5. Proposed requirements and acceptance gates
| ID | Requirement / evidence | Status |
|---|---|---|
| PWR-J0-01 | Separate survival/EPS and emergency load profiles; owner approves boundaries and each outage/peak schedule. | OPEN |
| PWR-J0-02 | Maintain proposed 20% EOL usable-energy reserve for each exposed phase (owner decision required). | HOLD O-147 |
| PWR-J0-03 | Demonstrate >=40% common-boundary RTE across representative duty and thermal conditions, incl. auxiliaries; 45% stretch. | TARGET ONLY |
| PWR-J0-04 | Verify direct-path conversion and actual flexible-work scheduling; independently measure battery energy throughput, temperature and life. | OPEN |
| PWR-J0-05 | Verify recharge energy against usable illumination and net surplus with margin; independent safe state during source loss. | OPEN |
| PWR-J0-06 | Close installed mass, EOL capacity, bus/interface limits, thermal and fault containment; independently review safety, service, hazard and disposal plans. | OPEN |
| PWR-J0-07 | No dependency on experimental optical power or initial ISRU for survival. | PROPOSED |
| PWR-J0-08 | Advance lead-in energy availability or defer exposing dependent hardware until phase gate verified. Reconcile O-145 and O-148 if launch/landing scope changes. | HOLD |

Ground concept test: qualified team verifies end-to-end electrical energy, load/charge/recovery boundaries, degraded modes and safe-state; obtain environmental and lifetime test evidence before selecting hardware. No field operating or hazardous assembly procedures are defined. The code is a deterministic arithmetic screening model; phase gate cannot certify safe operation or qualification. CAD depicts closed functional equipment allowances only, no functional vessels, piping, interface dimensions or safety distances.

## Sources
- S1: [Photonic Railway Rev 2.23 repository README at original baseline](https://github.com/topking80/photonic-railway/blob/f26fe352fb557b4bc425bccd91732df57c102d62/README.md).
- S2: Owner PR-POWER-002 Rev I Preliminary Engineering Layout, pp. 1–2, 5–8 (28 Oct 2026); project copy. Rev 2.23 technical PDFs were not accessible as full text during review, so reconcile the proposal with them.
- S3: NASA, [Fiscal Year 2026 Regenerative Fuel Cell Technology Status Update](https://ntrs.nasa.gov/citations/20260009403).
- S4: NASA, [Lunar South Pole RFC System Efficiency Analysis](https://ntrs.nasa.gov/citations/20220010931); [Lunar Equator RFC System Efficiency Analysis](https://ntrs.nasa.gov/citations/20210014627).
- S5: NASA, [2021 RFC project annual review](https://ntrs.nasa.gov/citations/20210021204), development metrics and caveats.
- S6: NASA, [Moon Base Systems](https://www.nasa.gov/moonbase-systems/), power and site-specific duration considerations.
- S7: NASA, [Lunar Surface Technology](https://www.nasa.gov/lunar-surface-technology/), solar/storage and dust-mitigation technology context.

Concept credit: Mathew Pennington / Photonic Railway, CC BY 4.0; original concept Dr. Young K. Bae. This is not NASA approval.
