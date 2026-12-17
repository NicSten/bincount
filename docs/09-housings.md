# Mechanical concept

|[Assembled](../assets/assembly.png)|[Controls](../assets/front.png)|[Internal](../assets/interior.png)|[Removal](../assets/lift.gif)|
|---|---|---|---|

|Feature|Value|Reason|
|---|---|---|
|ABS body|190 × 200 × 35 mm with lid|Room for front PCB away from beam|
|ABS tray|160 × 120 × 22 mm plus skirt|1 mm nominal side play on carrier for removal|
|Aluminum carrier|150 × 110 × 4 mm|Spread load across live end|
|Beam envelope|130 × 16 × 20 mm|6 mm clearance below flexure, 3 mm above|
|Electronics|154 × 44 × 14 mm|Integrate ESP32, charger and ADC on one board|

The 92.7 cm³ tray at assumed 1.05 g/cm³ plus 65.8 cm³ plate and 6.2 cm³ riser at 2.7 g/cm³ total about 292 g before screws. Weigh the final stack against 700 g. Dry indoor use only. Print shell and tray flat in PETG for fit, machine carrier, then review ABS draft, ribs, sink and tooling. Provide flush fasteners at plate and base. Use a rigid backing plate if base flex shifts readings. Pilot holes assume M3 inserts. Match inserts to coupon tests first.

The board's front edge sits 3 mm behind the front wall so the USB-C receptacle (front face on the inner wall) is soldered to the PCB; the plug overmold enters a 15 × 9 mm wall aperture. Every fit space in `design/params.yaml` is measured from the CadQuery model by `cad/measure_fits.py` (written to `cad/out/fits.json`), not typed. CAD checks positive-volume intersections. Electronics, keys, battery and beam represent envelopes. Confirm bolt pattern, flush head seats, feet, pack restraint and swelling, connector reach, wire bend space, stop travel and beam orientation against purchased parts before manufacture. Bench breakouts are external. This is a packaging study.
