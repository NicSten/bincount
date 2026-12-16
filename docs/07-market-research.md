# Market and measurement notes • 2026-12-15

|Reference|Workflow|Price evidence|
|---|---|---|
|[Uline counting scales](https://www.uline.com/)|Industrial count station candidate|Unverified|
|[Adam Equipment](https://adamequipment.com/) Cruiser counting family|Compare average piece weight and sample entry|Unverified|
|[Escali](https://escali.com/) Primo family|Kitchen weight baseline, manual conversion|Unverified|

Supplier access restricted. These are research leads. No competitor prices used. Inference about industrial premiums includes a stiff platform for corner loads, individual calibration labor and additional readouts for unit mass. Preserve stiffness and calibration. Use one OLED and a fixed teach quantity to reduce controls. Benchmark time and errors against hand counting before adding presets.

A bridge strains under load. Dividing its differential voltage by excitation rejects common supply variation. [HX711 datasheet, tables 2 and 3](https://github.com/sparkfun/HX711-Load-Cell-Amplifier/blob/master/datasheets/hx711F_EN.pdf) checked today gives 24 bits, gain 128, 10 SPS and typical 50 nV RMS at slow rate. At assumed 1 mV/V and 3.3 V, 330 nV/g gives about 0.15 g RMS before averaging. Board and bridge noise require measurement.

Quote leads for [sensor](https://www.sparkfun.com/), [display](https://www.adafruit.com/product/326) and [pack](https://www.adafruit.com/product/2011) require volume RFQs. Neither availability nor equivalent dimensions confirmed.
