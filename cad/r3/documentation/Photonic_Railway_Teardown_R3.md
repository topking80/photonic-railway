# Photonic Railway — System Teardown R3

**Review order:** completed system first, then the separated major assembly families. This is a geometric review layout, not a physical disassembly procedure or a released design. The model does not establish current design dimensions, flight readiness, functioning internals or a verified hardware BOM.

## 1. CAD configuration index

| CAD configuration | Content |
|---|---|
| MASTER_PHOTONIC_RAILWAY_R3.step | Full integrated architecture |
| TEARDOWN_SYSTEM_ASSEMBLIES.step | 24 major assembly families separately arranged |
| TEARDOWN_A03_SHELL_2_EML_1.step | Relay-shell component groups |
| TEARDOWN_A11_SHELL_5_LUNAR_LANDER.step | Lander visual component groups |
| TEARDOWN_A06_PR_POD_001.step | Standard cargo pod component groups |
| TEARDOWN_A13_DR_2_EXCAVATOR.step | Excavator droid visual parts |
| TEARDOWN_A17_PR_LSN_001_NETWORK_NODE.step | LAN node component groups |
| TEARDOWN_A18_PR_POWER_002.step | Power module component groups |

## 2. Full subsystem register

These counts are counts of separately exported visual group files and their CAD geometric objects, not flight hardware quantities.

| Assembly | Exported visual groups | Geometric objects |
|---|---:|---:|
| A01_EARTH_ORBIT_DEPOT | 9 | 205 |
| A02_SHELL_1_OUTER_FAIRING | 5 | 23 |
| A06_PR_POD_001 | 11 | 57 |
| A07_PCS_2 | 11 | 57 |
| A08_CPC_3 | 11 | 57 |
| A09_LWC_4 | 11 | 57 |
| A10_POD_TRANSFER_CARRIAGE | 7 | 28 |
| A11_SHELL_5_LUNAR_LANDER | 20 | 92 |
| A12_DR_1_SCOUT | 18 | 165 |
| A13_DR_2_EXCAVATOR | 22 | 176 |
| A14_DR_3_PAVER | 21 | 257 |
| A15_DR_4_HANDLER | 22 | 176 |
| A16_DR_5_SERVICE | 22 | 176 |
| A17_PR_LSN_001_NETWORK_NODE | 11 | 30 |
| A18_PR_POWER_002 | 19 | 87 |
| A19_COMMS_TOWER | 5 | 39 |
| A20_SOLAR_TOWER | 4 | 33 |
| A21_HABITAT_AND_SHELTER | 5 | 13 |
| A22_CRYO_WATER_AND_ISRU_DEPOT | 10 | 32 |
| A23_CARGO_YARD_HARDWARE | 6 | 85 |
| A24_MIRROR_COMMUNICATIONS_ARRAY | 6 | 12 |
| A03_SHELL_2_EML_1 | 24 | 778 |
| A04_SHELL_3_EML_2 | 24 | 611 |
| A05_SHELL_4_LLO | 24 | 607 |
| A25_LUNAR_BASE_S0_S5 | 5 | 12 |

**Total:** 333 separately named visual component groups across 25 assembly or scene-family identifiers.

## 3. Teardown group breakdown

### A01_EARTH_ORBIT_DEPOT

- main spine — silver
- module enclosures — white
- module bands — gold
- visiting hub — silver, black
- backbone truss — silver
- solar wing — gold, blue
- instrument housings — gold

### A02_SHELL_1_OUTER_FAIRING

- split half 1 — white
- interior bands — silver
- split half 2 — white
- base adapter — gold
- visible external fittings — black

### A06_PR_POD_001

- pod body — white
- end caps — silver
- end collar — gold, black
- exterior service housings — silver
- body rim bands — gold
- solar skin — gold, blue
- access panels — gray
- visual guide shoes — gold
- surface detail — black

### A07_PCS_2

- pod body — white
- end caps — silver
- end collar — blue, black
- exterior service housings — silver
- body rim bands — blue
- solar skin — gold, blue
- access panels — gray
- visual guide shoes — gold
- surface detail — black

### A08_CPC_3

- pod body — white
- end caps — silver
- end collar — cyan, black
- exterior service housings — silver
- body rim bands — cyan
- solar skin — gold, blue
- access panels — gray
- visual guide shoes — gold
- surface detail — black

### A09_LWC_4

- pod body — white
- end caps — silver
- end collar — red, black
- exterior service housings — silver
- body rim bands — red
- solar skin — gold, blue
- access panels — gray
- visual guide shoes — gold
- surface detail — black

### A10_POD_TRANSFER_CARRIAGE

- carriage base — silver
- carriage side frame — gold
- wheel envelopes — black, silver
- track envelope — gray
- track cross member — silver
- visual cradle — black

### A11_SHELL_5_LUNAR_LANDER

- main body envelope — white
- upper dome — white
- upper deck — silver
- body frame rims — silver
- upper docking envelope — gold
- surface detail — silver
- side equipment capsules — gold
- capsule bands — silver
- landing support visual — silver
- landing feet — gold
- cargo bay frame — black
- cargo bay floor — gray
- cargo crate visual — white, gold, black
- cargo ramp visual — gray
- ramp visual treads — silver
- service panel visual — blue
- mast housings — silver, glass

### A12_DR_1_SCOUT

- chassis enclosure — white, gold, black
- decorative access panels — black, silver
- underframe — black
- wheel outer — black
- wheel hub — silver, gold
- tread visual — gray
- static suspension silhouette — gold
- solar roof — gold, blue
- sensor mast — silver, glass
- roof details — black
- bumper sensor — gold, glass

### A13_DR_2_EXCAVATOR

- chassis enclosure — white, gold, black
- decorative access panels — black, silver
- underframe — black
- wheel outer — black
- wheel hub — silver, gold
- tread visual — gray
- static suspension silhouette — gold
- solar roof — gold, blue
- sensor mast — silver, glass
- roof details — black
- bumper sensor — gold, glass
- tool arm silhouette — gold, silver, black
- tool envelope — gray

### A14_DR_3_PAVER

- chassis enclosure — white, gold, black
- decorative access panels — black, silver
- underframe — black
- track envelope — black
- wheel outer — black
- wheel hub — silver, gold
- tread visual — gray
- track pad silhouette — gray
- solar roof — gold, blue
- sensor mast — silver, glass
- roof details — black
- bumper sensor — gold, glass
- front tool head — silver
- front tool visual ribs — gold

### A15_DR_4_HANDLER

- chassis enclosure — white, gold, black
- decorative access panels — black, silver
- underframe — black
- wheel outer — black
- wheel hub — silver, gold
- tread visual — gray
- static suspension silhouette — gold
- solar roof — gold, blue
- sensor mast — silver, glass
- roof details — black
- bumper sensor — gold, glass
- tool arm silhouette — gold, silver, black
- cargo envelope — white

### A16_DR_5_SERVICE

- chassis enclosure — white, gold, black
- decorative access panels — black, silver
- underframe — black
- wheel outer — black
- wheel hub — silver, gold
- tread visual — gray
- static suspension silhouette — gold
- solar roof — gold, blue
- sensor mast — silver, glass
- roof details — black
- bumper sensor — gold, glass
- tool arm silhouette — gold, silver, black
- utility tool envelope — white

### A17_PR_LSN_001_NETWORK_NODE

- electronics housing — white, gold, black
- support visual — gold
- feet visual — black
- solar wings — blue
- instrument mast — silver, gold
- dish surface — silver, gold
- dish feed visual — black

### A18_PR_POWER_002

- platform — gray
- frame — silver
- storage envelopes — silver
- storage identification bands — cyan, red
- buffer battery — silver, gold, black
- electrolyzer enclosure — silver, gold, black
- electronics enclosure — silver, gold, black
- fuel cell enclosure — silver, gold, black
- thermal enclosure — black, silver

### A19_COMMS_TOWER

- tower base — gold
- tower lattice — silver, gold
- dish envelope — silver
- instrument box — black

### A20_SOLAR_TOWER

- tower base — silver
- mast — gold
- panel frame — silver
- solar segments — blue

### A21_HABITAT_AND_SHELTER

- central envelope — white
- end cap — silver
- cover bands — gold
- windows housing — glass
- frame supports — gray

### A22_CRYO_WATER_AND_ISRU_DEPOT

- sealed storage envelopes — silver
- identification bands — cyan, red, blue
- ISRU equipment enclosure — white, gold, black
- ISRU equipment detail — black, silver
- equipment skid — gray

### A23_CARGO_YARD_HARDWARE

- cargo crates — white, gold, black
- cargo rack — silver
- rack posts — gold
- rack frame — silver

### A24_MIRROR_COMMUNICATIONS_ARRAY

- instrument base — black
- optical housing — gold
- mirror face — silver
- visual collar — silver
- backup RF housing — silver
- navigation housing — cyan

### A03_SHELL_2_EML_1

- 01 SEGMENTED BODY — foil, navy, carbon
- 02 SEAMS AND TRIM — gold
- 03 EQUIPMENT DETAILS — gold, silver
- 04 LONGITUDINAL HOOPS — titanium
- 05 MERIDIONAL RIBS — titanium
- 06 LATTICE BRACING — titanium
- 07 EXTERIOR PANELS — glass, ceramic
- 08 DOCKING HOUSINGS — carbon, silver, gold, black
- 09 INSTRUMENT HOUSINGS — gold, silver
- 10 SOLAR ARRAY WINGS — silver, gold, navy, carbon
- 11 RADIATOR ENVELOPES — silver, carbon
- 12 TUNNEL RIM ENVELOPES — silver

### A04_SHELL_3_EML_2

- 01 SEGMENTED BODY — foil, navy, carbon
- 02 SEAMS AND TRIM — gold
- 03 EQUIPMENT DETAILS — gold, silver
- 04 LONGITUDINAL HOOPS — olive
- 05 MERIDIONAL RIBS — olive
- 06 LATTICE BRACING — olive
- 07 EXTERIOR PANELS — glass, ceramic
- 08 DOCKING HOUSINGS — carbon, silver, gold, black
- 09 INSTRUMENT HOUSINGS — gold, silver
- 10 SOLAR ARRAY WINGS — silver, gold, navy, carbon
- 11 RADIATOR ENVELOPES — silver, carbon
- 12 TUNNEL RIM ENVELOPES — silver

### A05_SHELL_4_LLO

- 01 SEGMENTED BODY — foil, navy, carbon
- 02 SEAMS AND TRIM — gold
- 03 EQUIPMENT DETAILS — gold, silver
- 04 LONGITUDINAL HOOPS — bronze
- 05 MERIDIONAL RIBS — bronze
- 06 LATTICE BRACING — bronze
- 07 EXTERIOR PANELS — glass, ceramic
- 08 DOCKING HOUSINGS — carbon, silver, gold, black
- 09 INSTRUMENT HOUSINGS — gold, silver
- 10 SOLAR ARRAY WINGS — silver, gold, navy, carbon
- 11 RADIATOR ENVELOPES — silver, carbon
- 12 TUNNEL RIM ENVELOPES — silver

### A25_LUNAR_BASE_S0_S5

- landing pad — gray
- landing pad marking — gold
- berm visual — ground
- access path — gray
- cargo yard surface — gray

## 4. Verification and limits

The file integrity and CAD import check results are in Validation.csv. See SOURCE_TRACEABILITY.md for the founder-sheet references and revision reconciliation limitations.

This model is a reference-driven architecture visualization. Its CAD geometry is editable as exported solids/compounds, but it is not a functional or manufacturable design.

## 5. Design-review teardown: unresolved engineering work

| Family | What the CAD shows | What must be reconciled or defined before detailed engineering |
|---|---|---|
| Earth orbit depot | Modular spine, berthing volumes, backbone lattice, solar wings, visiting-vehicle envelope | Controlled docking envelope, load paths, launch segmentation, module interfaces, service and access envelopes |
| Shell 1 fairing | Split external shell, visible support bands and adapter | Launch vehicle envelope, separation clearance and structural interfaces |
| Shells 2–4 | Distinct segmented relay bodies, lattice structures, open tunnel, optical/service housings, solar and radiator envelopes | Common transfer-tunnel interface; structural joints, optical alignment, service access, thermal boundaries and individual equipment interfaces |
| Cargo pod fleet | Common pod envelope and visually differentiated cargo, consumables, cryogenic and water variants | Reconcile controlled envelope, actual cargo limits, variant-specific internal layouts, docking and handling interfaces |
| Transfer carriage | Cradle, guidance envelope and representative wheels | Confirm rail profile, swept envelope, capture interface and stopping-function requirements; mechanisms and electronics are not resolved |
| Shell 5 lander | Rounded cargo body, external equipment capsules, landing supports, cargo bay and ramp | Cargo transfer clearance, landing footprint, vehicle mass properties, pressure/thermal envelope and actual mechanisms |
| DR-1–DR-5 | Five visually differentiated surface robots with work-tool envelopes | Reference-versus-text geometry reconciliation, mobility envelope, interchangeable tools, service accessibility and equipment placement |
| Surface LAN and comms | Node housing, mast, solar surfaces and optical/RF envelope | Link architecture, actual electrical/mechanical interfaces, deployment and terrain constraints |
| Regenerative power module | Distinct closed equipment and storage envelopes | Validated energy budget, thermal conditions, equipment allocation and safe separation/interface constraints; no functional electrical or fluid design |
| Lunar base and ISRU | Surface equipment zones, shelter, landing pad, storage and operations area | Site survey, equipment spacing and access, dust mitigation, utility interfaces, surface hazards and mission requirements |
| Mirror/communications array | Representative optical, RF and navigation instrument housings | Alignment and unobstructed field of regard, controlled interfaces, subsystem allocation |

**Disposition: conceptual CAD review only.** The next design milestone would require an authoritative drawing register and controlled native or dimensioned CAD for each subsystem, followed by requirement-to-geometry reconciliation and independent engineering review. The package's separated layouts support inspecting different assemblies; they do not certify collision-free assembly or any functional mechanism.
