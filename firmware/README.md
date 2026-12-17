# Can a stable sample predict a larger batch?
Regenerate from root with `python tools/headers.py`. In firmware/scale run

```sh
g++ -std=c++17 -O1 -Wall -Wextra -Werror -UNDEBUG -Isrc test_host/host_test.cpp -o /tmp/count-test && /tmp/count-test
pio run
pio run -t upload && pio device monitor
```

Build verified on ESP32 Arduino 2.0.17 with local official packages because registry access was denied. Equivalent local config points lib_dir to checked-out Adafruit SSD1306 2.5.13, GFX 1.11.11 and BusIO 1.16.2, omitting registry lib_deps. Normal registry resolution untested.

Expect SELF PASS for a synthetic 100-piece case, then raw codes at about 10 Hz. Fit empty tray before TARE. After settling, add exactly 1 kg and tap CAL. Replace it with an independent 2 kg standard and tap CAL again. If rejected, reset and start over. Remove it, check zero, place 25 identical parts and tap SAMPLE. Leave them and add more. Hold each tap for 0.3 s then release. Keys pressed during settling are ignored. TARE clears the sample. Calibration is volatile. Recalibrate after reset or ADC fault. Overload compares both first tare and current tare. Re-tare requires a verified span and return to within 2 g of initial zero. Never tare a loaded tray. A wrong reference can pass the broad slope check. Validate with independent masses. No hardware test performed.
