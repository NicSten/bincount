# Continuous operation
All loads active at 3.3 V, full brightness, ten conversions per second. Estimated 162 mA or 0.5346 W. Gate gives 0.63 W including conversion, 0.17 A at 3.7 V. A protected 2 Ah cell at 80% usable supplies 5.92 Wh, or 9.41 h against 8 h. Below 68% usable capacity repeat the shift test. At a 550 mA start transient, 3 V cell and 85% efficiency need 712 mA. Require pack rated ≥1 A continuous and scope brownout at startup.

Use a 5 V Type-C sink with separate 5.1 kΩ Rd on each CC. Require a source advertising ≥500 mA. BQ24074 power path, 400 mA charge setting, 500 mA input cap, pack thermistor and protected 4.2 V termination. Charge with scale switched off. Five hours ideal plus taper, allow seven. At 3 V cell allow up to 0.8 W linear loss and test thermal regulation. [TI charger](https://www.ti.com/product/BQ24074) and [buck-boost](https://www.ti.com/product/TPS63070) are candidates pending schematic review. All currents are design allocations, pending test.

# Regulator rails (standard v2, 2026-12-17)
Each regulator is a `power.rails` line in params.yaml, checked by the gate against its datasheet limit.

|Rail|Worst case|Limit (source)|Use|
|---|---|---|---|
|TPS63070, cell side|712 mA start peak (210 mA continuous)|3050 mA min average input current limit, SLVSC58B §7.5|23%|
|DevKitC V4 AMS1117-3.3 (bench on USB)|182 mA, 0.35 W, Tj ≈ 72 °C at 40 °C ambient|800 mA, θJA 90 °C/W, 125 °C|23%|
|BQ24074 charge path|≤ 1.13 W (500 mA from 5.25 V to a 3.0 V cell), Tj ≈ 90 °C|1.5 A, θJA 44.5 °C/W, 125 °C|33%|

The TPS63070's 2 A output rating applies only with VIN or VOUT ≥ 4.5 V, so a 3.0 V cell to 3.3 V has no datasheet output rating; the input current limit is the nearest published bound and soft start limits input to about 1 A while PG is low. Scope the 3.3 V rail at start-up from a 3.0 V source. The pack's own discharge limit is still unknown: no pack is chosen, and the candidate pack page (Adafruit 2011) lists only a ~0.5 A standard discharge and no maximum, below the 712 mA start peak. The ≥1 A continuous pack requirement above stands; get the protection-circuit trip current in writing before buying.
