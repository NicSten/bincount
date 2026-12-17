# Stage record
Checks mark local deliverables. Open gates are tracked separately.
2026-12-15 • ESP32 counting scale, precision bridge converter, OLED, sample, tare, calibration, 5 kg, USB-C battery, removable tray, below USD 99. No purchases authorized.

- [x] 00 Initialize constraints and local gates · `design/params.yaml`
- [x] 01 Set acceptance assumptions · `docs/01-client-brief.md`
- [x] 02 Document ADC evidence and unresolved market pricing · `docs/07-market-research.md`
- [x] 03 Trace user and derived requirements · `docs/02-requirements.md`
- [x] 04 Budget bridge and display interfaces · `docs/03-system-design.md`
- [x] 05 Model landed cost by channel · `bom/bom.csv,docs/05-bom-and-cost.md`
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
