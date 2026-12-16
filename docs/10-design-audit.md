# Independent design audit · 2b77164

**Verdict** — Proceed to a current-limited bench prototype only. The nominal signal and count budgets hold. Two firmware paths can conceal faults. Production fit, accuracy, runtime and cost remain unproven. Status below records the reviewed revision.

|#|Severity|Finding|Status|Fix or next step|
|---|---|---|---|---|
|1|Major|Taring at 4 kg then adding 2 kg reports 2 kg despite 6 kg payload. Instructions alone guard this case.|Open|Keep an empty-tray reference across subsequent tares. Test cumulative overload. Require empty startup.|
|2|Major|Stuck-low DOUT produces valid-looking zero codes. A disconnect between readiness and the library's blocking wait can freeze the previous display.|Open|Check return high after pulse 25 and bound the whole transaction. Inject both faults.|
|3|Moderate|An 800 g reference yields 172 codes/g and passes calibration. Even compliant ±2 g errors can spoil a count. A 100.51 g teach with 400 g final rounds to 99.|Open|Verify independently at 2 kg and measure differential error at teach and final loads.|
|4|Moderate|20% more continuous load reduces runtime to 7.84 h.|Open|Measure at full brightness through cutoff.|
|5|Moderate|The live attachment is 35 mm off center. A 5 kg far corner load at 130 mm radius applies 6.36 N·m.|Open|Confirm allowable eccentricity and proof load before corner trials.|
|6|Minor|Demo averages eight conversions each tick then averages eight ticks. This understates visible noise.|Open|Use one raw code per tick.|

**Requirements traceability** — Retain P-1–P-5 subject to corner tests and volume quotes. Retain S-1–S-3 with separate blind count and weight tests. Record exact successes and retries across 100 independent lots. E-1 needs measured noise, E-2 a discharge test and E-3 the additional fault injections above. Distinguish measured 5001 g from true load given ±2 g uncertainty.

|Area|Independent check|Result|
|---|---|---|
|Gates and logic|Python gate checker, pins against wiring, eight additions and at most ten min/max comparisons per window|0 failures or warnings. Even 1,000 cycles each at 10 Hz takes 0.075% of one 240 MHz core before I/O.|
|Signal|330 nV/g, 214.75 codes/g, 1.65 V bias within 1.2–2 V, 1.881 mV of 12.89 mV|0.152 g RMS raw. Combined lot and ADC error ≈0.110 pieces RMS. Seeded 10,000-trial exact rates reproduced at 100%, 83.95%, 44.56%. Adding 5 dB noise still gave 100% nominal in a further run.|
|Interfaces|1,200 × 9 × 10 = 108 kb/s of assumed 400 kb/s. HX711 25 × 10 pulses/s|Scope 0.2–50 µs high time and 186 ns estimated I²C rise. Average rate cannot prove pulse compliance.|
|Power and cost|0.5346 W / 0.85, 5.92 Wh. All 14 quantity bases reviewed, three switches and one each other line including 9 minutes labor|9.41 h nominal. 0.712 A startup at 3 V. 0.8 W charger loss at 5 V to 3 V. $38.50 × 1.12 = $43.12. No verified prices.|
|Fit|3 mm shell, board front gap 7 mm, pack rear gap 7 mm, riser 3 mm each side, skirt and keys 1 mm each side, USB aperture 2 mm each side|Nominal only. Check plug shoulder, harness bends, swelling, flush seats and stop travel on physical parts.|

**Changes made** — Added this independent review. Implementation and retest are tracked separately.

**Next tests**

1. Replay faults and calibration counterexamples on host.
2. Scope the converter and log zero drift before blind lots and corner loads.
3. Obtain written component limits and quotes. Test charging on an emulator before connecting a cell.

**Sources** — [HX711 tables and timing](https://github.com/sparkfun/HX711-Load-Cell-Amplifier/blob/master/datasheets/hx711F_EN.pdf), [blocking read](https://github.com/bogde/HX711/blob/0.7.5/src/HX711.cpp), [bench references](08-bench-wiring.md). SSD1306 timing taken from params.yaml, not independently verified. Live [OLED](https://www.adafruit.com/product/326), [pack](https://www.adafruit.com/product/2011) and [ADC board](https://www.sparkfun.com/load-cell-amplifier-hx711.html) requests all returned proxy 403.

## Implementation follow-up by the designer

|Finding|Disposition|Evidence|
|---|---|---|
|1|Fixed in logic|Initial baseline retained. Regression rejects a loaded 4 kg tare and suppresses counts at 6 kg. First startup must still be empty.|
|2|Fixed in logic|Removed blocking library call. Fixed 25-clock reader checks readiness and DOUT release. Fake-pin tests cover stuck low, high before transaction and signed data. Scope hardware timing and disconnect behavior next.|
|3|Partly fixed|Added 2 kg verification before teaching. Host regression rejects 800 g substituted for 1 kg at the independent check. Differential error and physical repeatability remain open.|
|4–5|Open|Measure discharge and obtain eccentric loading limits.|
|6|Fixed|Regenerated animation with one code per tick. Monte Carlo CSV unchanged.|

Rebuilt ESP32 firmware, reran C++ tests with undefined behavior sanitizer and regenerated media. Added requirements S-4, E-4, E-5 and risk tests. These are designer checks after the independent review.
