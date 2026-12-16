from pathlib import Path
import sys,yaml
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import render_stl as rt
from PIL import ImageDraw,ImageFont
rt.SS=1
view=yaml.safe_load((rt.ROOT/'cad/render.yaml').read_text())['views'][0]
frames=[]
for i in range(13):
    parts=rt.part_list(view)
    parts.append((rt.trimesh.creation.box(extents=(.01,.01,.01)).apply_translation((0,25,190)),parts[0][1]))
    for item,(mesh,_) in zip(view['parts'],parts):
        if item['stl'].endswith('tray.stl'): mesh.apply_translation((0,0,i*6))
    frame=rt.render(parts,25,-60,(640,480))
    ImageDraw.Draw(frame).text((24,18),'BINCOUNT    /    LIFT-OFF TRAY',font=ImageFont.truetype('DejaVuSans-Bold.ttf',17),fill='white')
    frames.append(frame)
frames[0].save(rt.ROOT/'assets/lift.gif',save_all=True,append_images=frames[1:]+frames[-2:0:-1],loop=0,duration=100)
