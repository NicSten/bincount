"""Check published navigation, regression results and generated interfaces."""
from params import ROOT,P
from pathlib import Path
import re,subprocess,sys,tempfile
from PIL import Image
for doc in ROOT.rglob('*.md'):
    if '.pio' in doc.parts: continue
    for target in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
        if '://' not in target: assert (doc.parent/target).exists(),target
for name in ['demo','lift']:
    im=Image.open(ROOT/f'assets/{name}.gif')
    assert im.n_frames>10
    for frame in range(im.n_frames):
        im.seek(frame)
        im.load()
for k,v in P['pins'].items():
    assert f'BC_{k} = {v};' in (ROOT/'firmware/scale/src/pins.h').read_text()
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'test'
    subprocess.run(['g++','-std=c++17','-O1','-Wall','-Wextra','-Werror','-UNDEBUG',str(ROOT/'firmware/scale/test_host/host_test.cpp'),'-o',str(exe)],check=True)
    subprocess.run([exe],check=True)
    csv=subprocess.check_output([sys.executable,str(ROOT/'sim/bincount_sim.py')],text=True)
    assert csv==(ROOT/'sim/results.csv').read_text()
print('Local links, animations, pins, C++ regressions and simulation CSV passed.')
