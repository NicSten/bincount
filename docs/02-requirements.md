# Acceptance matrix
| ID | Requirement | Target | Why | Verify by |
|---|---|---|---|---|
|P-1|Net load|0–5000 g plus ≤700 g moving hardware|Preserve stated payload with tray|Bench weights in 1 kg steps up and down|
|P-2|Controls|3 discrete tare, teach and calibration switches|Gloved operation without menus|Bench exercise each 50 times|
|P-3|Readout|128×64 OLED shows g and pcs|Catch a wrong sample|Visual check with 100 screws|
|P-4|Tray|Tool-free removal and return|Pour parts into bins|20 cycles then check zero within 1 g|
|P-5|Price|Under $99 direct|Meet client ceiling|Confirm quotes before tooling|
|S-1|Count|≥95% exact at 100 pieces of 4 g with mass CV ≤0.5%, 25-piece sample|Avoid recounting uniform batches|Simulate then blind test 100 lots|
|S-2|Response|Stable within 2 s after settling|Limit operator delay|Time 20 additions at bench|
|S-3|Calibration|1 kg reference, ±2 g centered across range|Limit systematic error|Independent standards at five points|
|E-1|Signal|ESP32, single point cell, 24-bit HX711|Resolve small bridge changes|Read raw codes and check polarity|
|E-2|Battery|USB-C recharge and ≥8 h active|Cover one work shift|Discharge at full brightness then recharge both plug orientations|
|E-3|Fault|Suppress counts on ADC timeout or overload|Avoid stale inventory entries|Unplug ADC and inject 5001 g equivalent|
|S-4|Span check|2 kg within ±2 g before teach|Reject incorrect calibration mass|Host wrong-span vector and bench standard|
|E-4|Reference integrity|No re-tare beyond ±2 g from original empty baseline|Loaded zero masks overload|Host 4 kg re-tare then 6 kg|
|E-5|ADC framing|DOUT high after 25 clocks, fault after 600 ms without ready|Detect stuck data lines|Fake GPIO and bench disconnect|

|S-5|Bridge repeatability|≤0.18 g RMS reading-to-reading at teach and final loads (≤0.0018% of 10 kg FS)|Monte Carlo: the teach reading error is multiplied by count/sample = 4, so 0.18 g RMS drops 4 g counts to 95% exact and 0.5 g to 56%|20 place-remove cycles of 100 g and 400 g on the chosen cell, then rerun sim with the measured σ|
|E-6|Calibration persistence|Slope and span check survive power cycle and ADC fault; factory-calibrated units need no masses at the bench|BOM carries 9 min calibration labor, but firmware keeps calibration in RAM only|Power-cycle 20 times and compare 2 kg reading within ±2 g|
|E-7|Low battery|Warn before the pack protection cuts off; suppress counts below the warning|Buck-boost holds 3.3 V until the pack trips, so the display dies mid-count without warning|Discharge on emulator, check warning ≥10 min before cutoff|

S-4, E-4 and E-5 added by design audit 2026-12-15. S-5, E-6 and E-7 added by the design audit (2026-12-17).
