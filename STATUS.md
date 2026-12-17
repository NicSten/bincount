# Stage record
Checks mark local deliverables. Open gates are tracked separately.
2026-12-15 • ESP32 counting scale, precision bridge converter, OLED, sample, tare, calibration, 5 kg, USB-C battery, removable tray, below USD 99. No purchases authorized.

- [x] 00 Initialize constraints and local gates · `design/params.yaml`
- [x] 01 Set acceptance assumptions · `docs/01-client-brief.md`
- [x] 02 Document ADC evidence and unresolved market pricing · `docs/07-market-research.md`
- [x] 03 Trace user and derived requirements · `docs/02-requirements.md`
- [x] 04 Budget bridge and display interfaces · `docs/03-system-design.md`
- [ ] 05 Model landed cost by channel · `bom/bom.csv,docs/05-bom-and-cost.md` (open: the stage also writes this project's file in Deft-Works-Designs/inventory/projects/, which doesn't exist yet)
- [x] 06 Bound active runtime and charging losses · `docs/04-power-budget.md`
- [x] 07 Rank release risks and first tests · `docs/06-risks-and-open-questions.md`
- [x] 08 Simulate quantization and lot variation · `sim/results.csv,assets/demo.gif`
- [x] 09 Implement and compile ESP32 bench firmware · `firmware/scale/src/main.cpp`
- [x] 10 Export collision-checked solids, renders and animated media · `cad/out/bincount.step,assets/lift.gif`
- [x] 11 Generate bench nets and bring-up sequence · `docs/08-bench-wiring.md,docs/wiring/bench.png`

Open gates • Supplier pages blocked. Market comparisons need live prices and the production BOM is entirely estimated. No physical build or purchase. Verify corner load and runtime before release. Inventory recorded separately on the bincount-inventory branch. Assumptions in docs/01. Decisions for the next phase include channel and validation spend.

- [x] 12 Audit six findings and correct overload, ADC framing and demo sampling · `docs/10-design-audit.md`
- [x] 13 Publish prototype decision and reproducibility guide · `README.md,docs/00-one-pager.md`
- [x] 14 Second design audit: 11 findings, 4 fixed · `docs/10-design-audit.md`

## Decisions waiting on Nic

- USB-C placement (default picked 2026-12-17): board front edge 3 mm behind the inner wall, receptacle face on the inner wall face (7 of 10 mm on the PCB), 15 × 9 mm wall aperture for the plug overmold. Alternative: a mid-mount receptacle with the board edge at the wall.
- Pack choice and its protection-circuit trip current. Until then the cell-side peak budget (0.712 A) is checked against the TPS63070 input current limit (3.05 A); the candidate Adafruit 2011 page states only a ~0.5 A standard discharge.
- BOM is 0% distributor-quoted. Approve converting the LCSC/DigiKey spot prices from the second audit into dated quotes and getting RFQs for cell, pack and molding.
- Fit convention (default picked): an off-centre part is judged by its tighter side gap (`cad/measure_fits.py`). Battery X now shows 160 mm of room because nothing but the lid posts bounds it; a pack restraint still has to be designed.

## Log

- 2026-12-17 Standard v2: CLAUDE.md added; host test uses CHECK with exit code; budgets carry need_basis (cell-side peak fixed to 0.712 A against the TPS63070 3.05 A limit); power.rails for TPS63070, DevKitC AMS1117 and BQ24074; USB-C board moved 4 mm forward and every fit space measured from CAD (`cad/measure_fits.py`); sim/repro.yaml; headline numbers marked. Gate --slow 0 fail, 1 warn (BOM 0% quoted). Commits 79abb30..a0691a1 and this one.
