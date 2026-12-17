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

## Second audit (Dec 17, 2026)

**Verdict** — The architecture still holds for a bench prototype: the HX711 signal chain, pin map, interface budgets, power and cost arithmetic all recompute to the documented values, and every host test, the simulation CSV and the gate check reproduce. What the first audit missed is that the headline count accuracy rests on an ideal bridge: the teach reading's error is multiplied by count/sample = 4, so 4 g counts need about 0.18 g RMS reading-to-reading repeatability, roughly ten times better than the 0.02% FS (2 g) combined error a named commercial single-point cell lists. That makes load-cell choice the deciding risk, not lot variation. Two gate entries were gamed or mis-derived (an HX711 clock budget that cannot fail, a PCB fit measured to the shell wall through the lid posts) and the firmware hard-coded a slope window that would reject the common 2 mV/V cells; those are fixed. The USB-C receptacle has no board to sit on, calibration is RAM-only despite factory-calibration labor in the BOM, and nothing warns of a flat pack; those stay open.

| # | Severity | Finding | Status | Fix or next step |
|---|---|---|---|---|
| 1 | Major | Count sim (and README/one-pager "10,000 of 10,000 exact") models only lot CV and HX711 noise. Adding independent bridge error per reading: 0.18 g RMS → 95.0% exact, 0.25 g → 86%, 0.5 g → 56%, 2 g → 15% (4 g parts, CV 0.5%); 2 g parts halve every margin. Rice Lake RL1010 lists 0.02% FS combined error = 2 g at 10 kg. | Open | Added S-5 and risk. Measure 20 place-remove cycles at 100 g and 400 g on the candidate cell, rerun with measured σ. Consider lower capacity, larger teach sample or re-teach. README and one-pager now state the ideal-bridge assumption. |
| 2 | Moderate | USB-C receptacle envelope (y −100…−90, 10 mm long) lies entirely in the 3 mm wall plus 7 mm board-to-wall gap; board starts at y −90, so the connector has zero PCB overlap. Nominal CAD interference passes only because the parts don't touch. | Open | Move the board front edge to ~3 mm from the inner wall (or use a mid-mount receptacle) and rerun `cad/bincount_housing.py`. Added to docs/06. |
| 3 | Moderate | Calibration lives in RAM; any single bad frame or saturated code (`scale=Scale()`) wipes it. Users would need 1 kg and 2 kg masses after every power-up, while the BOM carries 9 min of factory calibration labor. | Open | Added E-6: store slope in NVS, reset only after several consecutive faults; host-test the fault counter. |
| 4 | Moderate | No battery monitoring or low-battery requirement. TPS63070 holds 3.3 V until the pack protection trips, so the scale dies mid-count without warning. | Open | Added E-7: ADC1 divider on the pack, warn and suppress counts before cutoff. |
| 5 | Moderate | Gate gaming: "HX711 clocks/s 250 of 10,000" used the 50 µs maximum high time as a maximum rate. That limit is a minimum rate per pulse, so the 2% budget could never fail even if pulses violated it. | Fixed | params budget is now PD_SCK high time, 2 µs of 50 µs (power-down above 60 µs); docs/03 and docs/08 updated. |
| 6 | Moderate | `scale.h` hard-coded 215 codes/g and a 150–280 calibration window instead of deriving them from params. A 2.0 mV/V cell (RL1010 and many single-point cells) gives 430 codes/g and would be rejected forever. | Fixed | `BC_CODES_PER_G` computed from settings.h; window 0.7–1.3× nominal (same behavior today). New host tests at 1.31× (reject) and 1.296× (accept). BOM bridge line now specifies 1.0 mV/V. |
| 7 | Minor | PCB X fit used the 184 mm shell interior, but lid-post bosses at x ±85 (r 5) bound the board's y range, leaving 160 mm. | Fixed | space_mm 160: needs 158, passes with 1 mm spare. |
| 8 | Minor | Host test is asserts with side effects; built with `-DNDEBUG` it checks nothing and changes the call sequence. | Fixed | `#undef NDEBUG` at top of host_test.cpp. |
| 9 | Minor | Several fit spaces are not derived from geometry (battery Y 48, tray-on-deck Y 130, beam Z 26, PCB Y 54). All understate the real room, so not unsafe, but they don't trace to the CAD. | Open | Derive each from the CAD coordinates when the CAD is next rerun. |
| 10 | Minor | Supply peak budget limit (1 A) is a self-set "procurement minimum", not a part rating. TPS63070 is rated 2 A; the binding limit is the pack protection circuit, which has no datasheet yet. | Open | Take the pack PCM continuous rating as the limit once a pack is chosen. |
| 11 | Minor | Price spot checks: HX711 IC $0.28 @1k (LCSC C43656) vs $0.85; ESP32-WROOM-32E-N4 from $2.55 (LCSC C701341) vs $3.60; TPS63070RNMR $1.95 @500, $1.79 @3k (DigiKey) vs $2.20 for the whole populated circuit (likely ~$0.2–0.4 low). Net BOM looks ~$1 conservative; still 0% quoted. | Open | Convert these to quotes with dated URLs in bom.csv when the BOM is next rolled up. |

**Checks run**
- `python3 tools/gate_check.py` (before): 0 fail, 0 warn. After fixes: 0 fail, 0 warn (HX711 PD_SCK 2 of 50 µs = 4%; PCB X needs 158 of 160 mm).
- `g++ -std=c++11 -Wall -Wextra test_host/host_test.cpp` (firmware/scale): pass, no warnings, before and after.
- `g++ -std=c++17 -fsanitize=undefined,address -g test_host/host_test.cpp`: pass, no sanitizer reports.
- `g++ -std=c++17 -DNDEBUG test_host/host_test.cpp`: "passed" before only because every assert was removed; after `#undef NDEBUG` it runs the checks and passes.
- `python3 sim/bincount_sim.py`: identical to sim/results.csv (CV 0.005 → 1.0, 0.02 → 0.8395, 0.05 → 0.4456).
- `python3 sim/error.py`: 214.75 codes/g, 0.152 g RMS per reading, 0.087 + 0.068 → 0.110 pieces RMS combined.
- `python3 tools/bom_total.py`: matches bom/summary.md ($38.50 BOM, $43.12 landed).
- `python3 tools/verify.py`: links, GIFs, pins, C++ regressions and CSV pass.
- `python3 tools/headers.py`: regenerated pins.h and settings.h with no diff.
- Independent Monte Carlo (numpy, 20,000–40,000 trials): CV 0.6% → 99.98%; noise +5 dB → 99.93%; 2 g parts → 99.84%; 95% exact holds up to CV ≈1.4% with an ideal bridge; bridge σ 0.18 g → 95.0%.
- Hand recompute: 1.881 mV of ±12.89 mV; 1.65 V common mode within 1.2–2.0 V; 1,200 B × 9 × 10 Hz = 108 kb/s of 400 kb/s; 0.5346 W / 0.85 = 0.629 W, 5.92 Wh → 9.41 h; 0.712 A at 3 V; 0.8 W charger loss; tray + plate + riser 292 g.
- Not run: `pio run` (PlatformIO not available) and the CAD, render and media scripts (need cadquery, trimesh, numba, matplotlib, ffmpeg). A by-eye check of main.cpp found no Arduino-ESP32 API errors; GPIO 21/22/25/26/27/32/33 avoid straps, flash and input-only pins, no ADC2 analog reads, no radio.

**Sources (second audit)** — [TPS63070 product page](https://www.ti.com/product/TPS63070), [BQ24074 product page](https://www.ti.com/product/BQ24074), [TPS63070RNMR DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/TPS63070RNMR/6175216), [HX711 LCSC C43656](https://www.lcsc.com/product-image/C43656.html), [ESP32-WROOM-32E-N4 LCSC](https://lcsc.com/product-detail/WiFi-Modules_Espressif-Systems-ESP32-WROOM-32E-N4_C701341.html), [Rice Lake RL1010 single-point cell](https://www.ricelake.com/products/rice-lake-rl1010-aluminum-single-point-load-cell/).

## Standard v2 pass (Dec 17, 2026)

`python3 tools/gate_check.py --slow` went from 1 fail, 28 warn to 0 fail, 1 warn.

**Changed**
- Second-audit finding 2 (USB-C) fixed: board front edge 3 mm from the inner wall (was 7 mm); board, mounts, screen and keys move 4 mm forward; receptacle face on the inner wall face with 7 of 10 mm on the PCB; front-wall aperture 15 × 9 mm for an assumed 12.35 × 6.5 mm plug overmold. STEP/STL, renders and lift.gif regenerated. Default picked; see STATUS.md.
- Finding 9 fixed: every fit space is measured from the CadQuery model by `cad/measure_fits.py` (bounding boxes; side fits use part + 2 × the tighter side gap, stacked fits seat-to-cover) into `cad/out/fits.json`, which fails if params.yaml disagrees. New values: PCB Y 50 (was 54), battery X 160 (90), Y 54 (48), Z 29 (26), beam X 154 (150), Y 50 (28), USB X/Z now overmold vs 15/9 mm aperture (receptacle 10/4 vs 14/8). All pass with ≥ 0.5 mm margin; tray seat X/Y sit exactly at 0.5 mm.
- Finding 10 addressed: the supply-peak budget mixed a 3.3 V-side need (0.55 A) with a self-set 1 A limit. It is now the cell-side peak, 550 mA × 3.3 V / (3.0 V × 0.85) = 0.712 A, against the TPS63070's 3050 mA minimum input current limit (23%). Still open: the pack's own discharge limit (no pack chosen).
- `power.rails` added: TPS63070 23% of its input limit (its 2 A output rating doesn't cover 3.0 → 3.3 V); bench DevKitC V4 AMS1117-3.3 182 mA, 0.35 W, Tj ≈ 72 °C; BQ24074 ≤ 1.13 W, Tj ≈ 90 °C. All under 70% and 105 °C.
- Every budget has a `need_basis`; all four recompute to their stated need.
- Host test no longer relies on assert: CHECK macro, failure count, non-zero exit; passes with `-Wall -Wextra -Werror -UNDEBUG` and with `-DNDEBUG`.
- `sim/repro.yaml` regenerates `sim/results.csv` and `cad/out/fits.json` byte for byte. Headline BOM, landed, quoted share, retail and four params numbers are marked for `tools/sync_numbers.py`.

**Still open**
- BOM 0% distributor-quoted (the one remaining gate warning); the second audit's LCSC/DigiKey spot prices aren't converted yet.
- Pack discharge/protection rating; TPS63070 start-up from a 3.0 V cell (scope it); plug overmold size of real cables.
- Second-audit findings 1, 3, 4 and 11 unchanged. `pio run` not run here (registry blocked); CI compiles.
