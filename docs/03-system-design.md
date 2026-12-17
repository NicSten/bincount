# Signal path
Lift-off tray → aluminum carrier → 10 kg single-point bridge → HX711 A128 at 10 Hz → ESP32-WROOM-32E → SSD1306 over I²C. No radio or cloud. A 5 kg cell would already exceed rating at full payload with hardware. Require ≤700 g moving mass and ≥160 × 120 mm rated platform. Verify corner error before committing the beam.

At 5.7 kg gross and nominal 1 mV/V sensitivity the signal is <!-- dw:p:budgets.2.need -->1.881 mV<!-- /dw -->. With ±<!-- dw:p:budgets.2.limit -->12.89 mV<!-- /dw --> range expect 215 counts/g. Tare subtracts a stable eight-reading mean. A known kilogram sets the slope. Teach stores net grams divided by 25. Round net divided by that mean only after the eight-reading spread falls below 1.5 g. A teach error of 0.5% moves a count of 100 by about half a piece. Larger batches need tighter sorting.

At most 1200 bytes per OLED redraw including addressing × 9 clocks × 10 Hz uses 27% at 400 kHz. HX711 needs 25 pulses per conversion. Timing limits apply to individual pulses even with low average use, so the params budget is PD_SCK high time: about 2 µs per pulse against the 50 µs maximum (power-down above 60 µs). Measure on the bench. Button inputs go to ground with pull-ups. See wiring for rail isolation.

After initial tare press CAL with 1 kg, then CAL with an independent 2 kg check. Any reading beyond ±2 g of the check blocks teaching. Reset to recalibrate. Subsequent tare is limited to ±2 g from the initial empty tray baseline. DOUT must return high at clock 25. Missing ready for 600 ms resets the scale session.
