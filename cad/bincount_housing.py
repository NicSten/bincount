"""BinCount housing, carrier and part envelopes from design/params.yaml.

    python cad/bincount_housing.py     # build, collision-check, export STEP/STL, write cad/render.yaml

build() returns (objs, feats): objs are the exported solids, feats are the construction
features (shell cavity, lid-post and board-mount bosses, lid cuts, tray lip) that
cad/measure_fits.py measures the fit spaces from.
"""
import sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'tools'))
from params import ROOT, P
import cadquery as cq
import yaml

p = P['mechanical']
parts = p['parts']
w, r = p['wall'], p['radius']


def box(d, radius=0):
    a, b, c, x, y, z = d
    obj = cq.Workplane('XY').box(a, b, c, centered=(True, True, False))
    if radius:
        obj = obj.edges('|Z').fillet(radius)
    return obj.translate((x, y, z))


def cavity(name):
    a, b, c, x, y, z = parts[name]
    return box([a - 2 * w, b - 2 * w, c, x, y, z + w], r - w)


def tub(name):
    return box(parts[name], r).cut(cavity(name))


def drill(obj, xs):
    return obj.cut(cq.Workplane('XY').pushPoints([(x, parts['beam'][4]) for x in xs]).circle(p['hole_r']).extrude(80))


def keys(gap=0, xs=None):
    xs = p['keys'] if xs is None else xs
    return (cq.Workplane('XY').pushPoints([(x, parts['board'][4]) for x in xs])
            .circle(p['key_r'] + gap).extrude(16).translate((0, 0, 22)))


def tubes(points, radius, z, height):
    return cq.Workplane('XY').pushPoints([tuple(pt) for pt in points]).circle(radius).extrude(height).translate((0, 0, z))


def build():
    def shell():
        return drill(tub('shell').cut(box(p['cuts']['socket'])), p['bolt_x'][:2])

    def lid():
        obj = box(parts['lid'], r)
        for k in ('screen', 'riser'):
            obj = obj.cut(box(p['cuts'][k]))
        return obj.cut(keys(1))

    objs = {k: box(v) for k, v in parts.items()}
    # The USB-C receptacle is soldered to the PCB: the board envelope gives up the receptacle's
    # volume so the two don't collide, and measure_fits.py checks the receptacle lands on the PCB.
    objs['board'] = objs['board'].cut(box(parts['socket']))
    objs.update(shell=shell(), lid=lid(), keys=keys(), tray=tub('tray'))
    for name, xs in [('beam', p['bolt_x']), ('plate', p['bolt_x'][2:]), ('anchor', p['bolt_x'][:2]), ('riser', p['bolt_x'][2:])]:
        objs[name] = drill(objs[name], xs)
    radius, pilot, bore = p['bosses']
    feats = {}
    for kind, member in [('posts', 'lid'), ('mounts', 'board')]:
        z = parts[member][-1]
        points = p[kind]
        feats[kind] = tubes(points, radius, w, z - w)
        objs['shell'] = objs['shell'].union(feats[kind]).cut(tubes(points, pilot, w, z - w))
        objs[member] = objs[member].cut(tubes(points, bore, z, parts[member][2]))
    a, b, c, x, y, z = p['lip']
    objs['tray'] = objs['tray'].union(box([a + 2 * w, b + 2 * w, c, x, y, z], r - w).cut(box(p['lip'])))
    feats.update(cavity=cavity('shell'), lip_inner=box(p['lip']),
                 key_hole=keys(1, p['keys'][:1]), key=keys(0, p['keys'][:1]),
                 **{f'cut_{k}': box(v) for k, v in p['cuts'].items()})
    return objs, feats


def main():
    objs, _ = build()
    for i, j in itertools.combinations(objs, 2):
        overlap = objs[i].intersect(objs[j]).val().Volume()
        assert overlap < 1e-5, (i, j, overlap)
    assembly = cq.Assembly()
    views = []
    for k, o in objs.items():
        assert o.val().isValid()
        assembly.add(o, name=k)
        for ext in ['step', 'stl']:
            cq.exporters.export(o, str(ROOT / f'cad/out/{k}.{ext}'))
        print(k, round(o.val().Volume() / 1000, 1), 'cc')
    assembly.save(str(ROOT / 'cad/out/bincount.step'))
    colors = {'shell': [.14, .21, .29], 'lid': [.22, .32, .4], 'tray': [.8, .87, .89], 'keys': [1, .53, .12], 'screen': [.02, .08, .1],
              'board': [.07, .5, .38], 'battery': [.16, .18, .23], 'beam': [.92, .6, .22]}
    for title, az, el, omit in [('assembly', -62, 36, []), ('interior', 113, 60, ['tray', 'lid', 'plate']), ('front', -90, 55, [])]:
        views.append(dict(out=f'assets/{title}.png', size=[960, 720], elev=el, azim=az, zoom=.86, title='BINCOUNT   /   ' + title.upper(),
                          subtitle='DEFT WORKS DESIGNS     •     CONCEPT 01',
                          parts=[dict(stl=f'cad/out/{k}.stl', color=colors.get(k, [.65, .7, .76])) for k in objs if k not in omit]))
    (ROOT / 'cad/render.yaml').write_text(yaml.safe_dump(dict(views=views)))


if __name__ == '__main__':
    main()
