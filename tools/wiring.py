from params import ROOT,P
import subprocess
p=P['pins']
out=ROOT/'docs/wiring/bench'
graph=f'''digraph Bench {{
rankdir=LR; bgcolor="#101f2c"; pad=0.35; nodesep=0.4;
node [shape=box style="filled,rounded" fillcolor="#dcebee" fontname="DejaVu Sans" margin=0.18];
edge [fontname="DejaVu Sans" fontsize=11 color="#69dfc0" fontcolor="white"];
usb [label="USB-C • 5 V"]; charger [label="Charger + NTC"]; pack [label="Protected 1S"]; reg [label="Switch + 3V3"];
m [label="ESP32 DevKitC"]; a [label="HX711 • RATE low"]; b [label="10 kg bridge"];
o [label="SSD1306 • 0x3C"]; keys [label="TARE / SAMPLE / CAL\nNO to GND"];
usb -> charger; pack -> charger [dir=both]; charger -> reg [label="SYS"];
reg -> m [label="3V3"]; reg -> a; reg -> o;
a -> m [label="DOUT  {p['DATA_PIN']}"]; m -> a [label="SCK  {p['CLOCK_PIN']}"];
a -> b [label="E+ / E−"]; b -> a [label="A+ / A−"];
m -> o [label="SDA {p['SDA_PIN']}   SCL {p['SCL_PIN']}"];
keys -> m [label="{p['TARE']} / {p['SAMPLE_PIN']} / {p['CAL']}"];
g [label="Common ground on all modules • disconnect external rail for USB flashing" fillcolor="#ffbd62"];
}}'''
for fmt in ['svg','png']:
    subprocess.run(['dot','-T'+fmt,'-o',str(out.with_suffix('.'+fmt))],input=graph.encode(),check=True)
