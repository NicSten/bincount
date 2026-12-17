# Release blockers
Severity and likelihood each run 1–5. Rank by product and resolve safety before powered trials.

|S×L|Failure|First test and response|
|---|---|---|
|5×4|Miss retail economics|Obtain beam, pack and molding RFQs. Restrict to direct if landed exceeds $32.34 at $98 (0% quoted).|
|4×4|Lot variation causes miscounts|Weigh 100 pieces individually. Separate lots and retest if CV exceeds 0.5%.|
|5×3|Cell heats or backfeeds|Use battery emulator at 3 V, check polarity and charge current before pack attachment. Stop on thermal fault.|
|4×3|Beam creep or tray rub|Hold 5 kg for 30 min and repeat four corners. Shim fixed foot and reject >2 g error.|
|4×3|Wrong calibration mass|Verify with independent 2 kg standard after every setup. Reject wrong span.|
|3×3|Switching ripple|Compare eight-sample spread on lab supply and battery. Reroute bridge pair if above 1.5 g.|
|4×2|Overload or impact|Measure beam travel with dial indicator. Set stops after vendor proof-load review. No impact tests until then.|

## Added by design audit • 2026-12-15
- 5×3. A loaded first tare still masks payload. Require verified empty startup before every run. Check moment capacity with vendor for far corner 115 mm sideways and 60 mm fore/aft, about 6.36 N·m at 5 kg before dead load.
- 4×3. A 0.51 g teach bias at 100 g can turn 400 g into 99 pieces. Test repeatable teaching and lot dispersion separately from absolute accuracy. Remove sample and re-teach if biased.
- 3×3. An extra 20% draw cuts active runtime to 7.84 h. Log battery-side Wh for a full shift before fixing pack size.

## Added by the design audit (2026-12-17)
- 5×4. Bridge repeatability, creep and hysteresis are not in the count sim. 4 g counts need ≤0.18 g RMS reading-to-reading on a 10 kg cell; a named commercial single-point cell (Rice Lake RL1010) lists 0.02% FS combined error, 2 g at 10 kg, and 2.0 mV/V output. Measure 20 place-remove cycles at 100 g and 400 g before choosing the cell; consider a lower-capacity cell or a larger sample if it fails.
- 2×2 (was 4×3, CAD fixed 2026-12-17). USB-C receptacle had no PCB under it. Board front edge now 3 mm from the inner wall with the receptacle face on the wall face, 7 of its 10 mm envelope on the PCB (`cad/measure_fits.py` checks this). Remaining: the plug overmold must pass the 15 × 9 mm wall aperture (assumed 12.35 × 6.5 mm overmold); try the shortest-neck cables users own before tooling.
- 3×3. Calibration is RAM-only and any single bad ADC frame resets it. Store slope in NVS and require several consecutive faults before reset (E-6).
