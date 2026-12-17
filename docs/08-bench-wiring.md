# First power
![Bench nets](wiring/bench.png)

|Block|Bench|Product and consequence|
|---|---|---|
|CPU|38-pin ESP32 DevKitC V4 WROOM|WROOM-32E on PCB removes USB bridge and LED load|
|Sensor|External direct 3.3 V HX711 board, 10 kg full bridge|Same gain on PCB, shorter analog path changes noise|
|UI|128×64 SSD1306 module, three NO switches|Panel and capped buttons change pull-ups and feel|
|Supply|Current-limited 3.3 V first|Protected pack and switched buck-boost add ripple|

|GPIO|Net|Destination|Reason|
|---|---|---|---|
|32|DATA|HX711 DOUT|Input with pull-up capability|
|33|CLOCK|HX711 PD_SCK|Output with no boot strap|
|21/22|SDA/SCL|OLED at 0x3C|Default I²C pair|
|25/26/27|Tare/sample/cal|Separate momentary contacts to ground|Internal pull-ups, digital only|

[DevKitC reference](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/hw-reference/esp32/get-started-devkitc.html). Avoid straps 0/2/5/12/15, flash 6–11, PSRAM options 16/17, serial 1/3 and input-only 34–39. No ADC2 reads or radio. Pull DATA up externally with 10 kΩ to detect a missing converter. Use one effective 2.2 kΩ pair to 3.3 V on I²C. At 100 pF expect ~186 ns rise. See docs/03 for 27% display use and the HX711 per-pulse budget (about 2 µs high of 50 µs; 250 pulses/s average). Verify SCK high 0.2–50 µs with scope.

1. Disconnect battery and USB. Check shorts, polarity and module jumpers. Tie all grounds together. Power off between changes. Flash via board USB alone with external 3V3 disconnected. Look for SELF PASS at 115200.
2. Disconnect USB. Test regulator separately at 3.3 V, then feed DevKit 3V3 with 0.6 A limit. Verify no reset and no heating. Use receive-only 3.3 V UART adapter with common ground for logs.
3. Connect OLED, check ACK and rise time. Verify fixed 3.3 V on HX711 AVDD/DVDD and bridge E+, E− grounded. Avoid breakout regulators requiring 5 V. RATE low. Match bridge wires by datasheet, never color.
4. Confirm A± near 1.65 V common mode, within AVDD−1.3 V and AGND+1.2 V bounds. Expect +0.33 mV differential change per kg. Swap A± with power off if negative. Verify 25 clocks per read and about 215,000 added codes per kg.
5. Follow firmware instructions and repeat with real lots. Only then qualify charger and battery per docs/04.
