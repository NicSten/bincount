# BinCount · A counting scale for workshop inventory

**Deft Works Designs concept** · Bench firmware and digital prototype. No hardware measurements yet. Product references are for comparison only.

![Tare an empty tray, teach 25 washers and fill to 100](assets/demo.gif)

*Simulated 4 g washers at ten conversions per second.* [Watch the MP4](assets/demo.mp4)

## Count a bin in one pour

After calibration, tare the empty tray, place <!-- dw:p:scale.sample -->25<!-- /dw --> matching pieces on it and press **Sample**. Leave those pieces in place and add the rest. The ESP32 displays the estimated count alongside net grams. An oversized bridge leaves room for the tray and support plate at the full 5 kg payload.

| | BinCount target | Basic weight-only workflow |
|---|---|---|
|Result|Pieces and grams|Grams|
|Conversion|Learn from 25 parts|Calculate average manually|
|Unstable load|Hide count while settling|Operator judges readiness|
|Transfer|Lift off the tray|Tare a separate container|

**The lot matters.** For batches of 100 pieces averaging <!-- dw:p:scale.nominal_g -->4 g<!-- /dw -->, the simulation returned exact counts in all <!-- dw:p:scale.trials -->10,000<!-- /dw --> trials at 0.5% mass variation. At 2% variation that fell to 83.95%. These runs assume an ideal bridge; load-cell repeatability above about 0.18 g RMS breaks the 95% target (see [second audit](docs/10-design-audit.md)). Separate mixed lots and verify against hand counts.

![Predicted exact counts by part variation](assets/accuracy.png)

**<!-- dw:retail -->$98<!-- /dw --> direct target** at 1,000 units. Estimated BOM <!-- dw:bom_total -->$38.50<!-- /dw -->, landed <!-- dw:landed -->$43.12<!-- /dw -->, <!-- dw:quoted_pct -->0%<!-- /dw --> supplier quoted. Conventional retail distribution needs another $10.78 reduction in landed cost. [Cost breakdown](bom/summary.md)

## Hardware

![Tray removal rendered from CAD](assets/lift.gif)

[Assembly STEP](cad/out/bincount.step) · [Individual solids and meshes](cad/out) · [Inside the case](assets/interior.png) · [Front view](assets/front.png)

![Bench wiring](docs/wiring/bench.png)

## Design record

00. [Funding summary](docs/00-one-pager.md)
01. [Client brief](docs/01-client-brief.md)
02. [Acceptance tests](docs/02-requirements.md)
03. [Signal path](docs/03-system-design.md)
04. [Power](docs/04-power-budget.md)
05. [Costs](docs/05-bom-and-cost.md)
06. [Risks](docs/06-risks-and-open-questions.md)
07. [Research and sourcing gaps](docs/07-market-research.md)
08. [Bench wiring](docs/08-bench-wiring.md)
09. [Mechanics](docs/09-housings.md)
10. [Independent audit and fixes](docs/10-design-audit.md)

[Simulation](sim/README.md) · [Firmware and calibration](firmware/README.md) · [Parameters](design/params.yaml) · [Stage log](STATUS.md)

## Reproduce

Use Python 3.12, DejaVu fonts, Graphviz, FFmpeg, g++ and PlatformIO. From the repository root in a virtual environment run

```sh
python -m pip install -r requirements.txt
python tools/gate_check.py
python sim/bincount_sim.py
python sim/error.py
python sim/media.py
python cad/bincount_housing.py
python cad/measure_fits.py
python tools/render_stl.py
python cad/lift.py
python tools/wiring.py
python tools/headers.py
cd firmware/scale
g++ -std=c++17 -O1 -Wall -Wextra -Werror -UNDEBUG -Isrc test_host/host_test.cpp -o /tmp/count-test && /tmp/count-test
pio run
```

Host tests, target compilation with locally staged dependencies, simulated trials and nominal CAD interference checks passed. No parts ordered. Before fabrication confirm the beam drawing and eccentric load rating. Then test noise, blind counts, charging and runtime on the bench.
