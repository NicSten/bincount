"""Measure every fit space in design/params.yaml from the CadQuery model.

    python cad/measure_fits.py      # writes cad/out/fits.json; exits 1 if params.yaml disagrees

Two kinds of space, both from bounding boxes of the solids and features in bincount_housing.build():
  side   part centred between two bounds (walls, bosses, neighbours, the edges of a cut).
         space = part + 2 x the smaller of the two measured side gaps, so an off-centre part
         is judged by its tight side (the gate assumes a centred part).
  stack  part seated on a surface (gravity / bosses): space = seat-to-cover distance
         = part + gap below + gap above.
Also checks that the USB-C receptacle sits on the PCB (audit 2026-12-17, finding 2).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bincount_housing import build, P, ROOT  # noqa: E402

AX = {'X': 0, 'Y': 1, 'Z': 2}
EPS = 1e-6


def bb(wp):
    b = wp.val().BoundingBox()
    return [(b.xmin, b.xmax), (b.ymin, b.ymax), (b.zmin, b.zmax)]


def each(wp):
    """Bounding box of every separate solid in a feature (e.g. each of the four bosses)."""
    out = []
    for so in wp.solids().vals():
        b = so.BoundingBox()
        out.append([(b.xmin, b.xmax), (b.ymin, b.ymax), (b.zmin, b.zmax)])
    return out


def centred(box, size, axis):
    """Interval of width `size` centred on box along axis (a datasheet part inside a CAD envelope)."""
    out = [list(i) for i in box]
    c = (box[axis][0] + box[axis][1]) / 2
    out[axis] = [c - size / 2, c + size / 2]
    return out


def overlaps(a, b, axis):
    return all(a[k][0] < b[k][1] - EPS and b[k][0] < a[k][1] - EPS for k in range(3) if k != axis)


def gaps(part, axis, obstacles=(), bounds=None):
    """(gap below, gap above) along axis to the nearest obstacle and to an enclosing bound box."""
    lo, hi = [], []
    if bounds is not None:
        lo.append(part[axis][0] - bounds[axis][0])
        hi.append(bounds[axis][1] - part[axis][1])
    for name, o in obstacles:
        if not overlaps(part, o, axis):
            continue
        if o[axis][1] <= part[axis][0] + EPS:
            lo.append(part[axis][0] - o[axis][1])
        elif o[axis][0] >= part[axis][1] - EPS:
            hi.append(o[axis][0] - part[axis][1])
        else:
            raise AssertionError(f'{name} overlaps the part along {axis}')
    return min(lo), min(hi)


def main():
    objs, feats = build()
    B = {k: bb(v) for k, v in {**objs, **feats}.items()}
    lid_z = P['mechanical']['parts']['lid'][5]
    cav = [list(i) for i in B['cavity']]
    cav[2][1] = lid_z  # cavity is closed by the lid underside
    deck = B['lid']
    neighbours = lambda *skip: [(k, B[k]) for k in objs if k not in skip and k not in ('shell', 'lid', 'tray', 'plate')]
    posts = [(f'post {i}', x) for i, x in enumerate(each(feats['posts']))]
    mounts = [(f'mount {i}', x) for i, x in enumerate(each(feats['mounts']))]
    on_board = ('board', 'socket', 'screen', 'keys')
    on_beam = ('beam', 'anchor', 'riser')
    fits = {f['name']: f for f in P['fits']}

    def side(name, part, axis, obstacles=(), bounds=None, basis=''):
        a = AX[name.split()[-1]]
        lo, hi = gaps(part, a, obstacles, bounds)
        size = part[a][1] - part[a][0]
        return dict(space_mm=round(size + 2 * min(lo, hi), 3), gap_lo=round(lo, 3), gap_hi=round(hi, 3), mode='side', basis=basis)

    def stack(name, part, obstacles=(), bounds=None, basis=''):
        lo, hi = gaps(part, 2, obstacles, bounds)
        size = part[2][1] - part[2][0]
        return dict(space_mm=round(size + lo + hi, 3), gap_lo=round(lo, 3), gap_hi=round(hi, 3), mode='stack', basis=basis)

    def opening(name, part_bb, cut, basis):
        a = AX[name.split()[-1]]
        part = centred(part_bb, fits[name]['part_mm'], a)
        lo, hi = part[a][0] - cut[a][0], cut[a][1] - part[a][1]
        return dict(space_mm=round(fits[name]['part_mm'] + 2 * min(lo, hi), 3), gap_lo=round(lo, 3), gap_hi=round(hi, 3), mode='side', basis=basis)

    board_obs = neighbours(*on_board) + posts
    m = {}
    for n in ('PCB X', 'PCB Y'):
        m[n] = side(n, B['board'], AX[n[-1]], board_obs, cav, 'board envelope vs lid-post bosses (X) / inner front wall and anchor (Y)')
    m['PCB Z'] = stack('PCB Z', B['board'], board_obs + mounts, cav, 'board-mount boss tops to lid underside')
    bat_obs = neighbours('battery') + posts
    for n in ('battery X', 'battery Y'):
        m[n] = side(n, B['battery'], AX[n[-1]], bat_obs, cav, 'pack envelope vs lid-post bosses (X) / beam and rear wall (Y)')
    m['battery Z'] = stack('battery Z', B['battery'], bat_obs, cav, 'shell floor to lid underside')
    beam_obs = neighbours(*on_beam) + posts
    for n in ('beam X', 'beam Y', 'beam Z'):
        m[n] = side(n, B['beam'], AX[n[-1]], beam_obs, cav, 'beam envelope vs side walls (X), pack (Y), floor and lid underside (Z); anchor and riser bolted to it excluded')
    for n in ('USB X', 'USB Z'):
        m[n] = opening(n, B['socket'], B['cut_socket'], 'front-wall aperture cuts.socket, centred on the receptacle')
    for n in ('display active X', 'display active Y'):
        m[n] = opening(n, B['screen'], B['cut_screen'], 'lid window cuts.screen, centred on the screen module')
    for n in ('riser X', 'riser Y'):
        m[n] = side(n, B['riser'], AX[n[-1]], [], B['cut_riser'], 'lid clearance hole cuts.riser around the riser')
    m['key X'] = side('key X', B['key'], 0, [], B['key_hole'], 'lid key hole (key_r + 1 mm) around the key cap')
    for n in ('tray seat X', 'tray seat Y'):
        m[n] = side(n, B['plate'], AX[n[-1]], [], B['lip_inner'], 'tray skirt inner edge (lip) around the carrier plate')
    front = [('key holes', B['key_hole']), ('screen window', B['cut_screen'])]
    tray_xy = [list(B['tray'][0]), list(B['tray'][1]), [deck[2][1], deck[2][1] + 1]]  # tray footprint projected onto the deck
    for n in ('tray on deck X', 'tray on deck Y'):
        obs = [(k, [list(v[0]), list(v[1]), [deck[2][1], deck[2][1] + 1]]) for k, v in front]
        m[n] = side(n, tray_xy, AX[n[-1]], obs, deck, 'lid deck edges and the key/screen openings the tray must not cover')

    # USB-C receptacle must land on the PCB, front face at the inner wall
    s, b = B['socket'], B['board']
    on_pcb = min(s[1][1], b[1][1]) - max(s[1][0], b[1][0])
    usb = dict(receptacle_len_mm=round(s[1][1] - s[1][0], 3), on_pcb_mm=round(on_pcb, 3),
               front_to_inner_wall_mm=round(s[1][0] - cav[1][0], 3), board_to_inner_wall_mm=round(b[1][0] - cav[1][0], 3))

    bad = []
    for n, f in fits.items():
        if n not in m:
            bad.append(f'{n}: no CAD measurement')
            continue
        if abs(float(f['space_mm']) - m[n]['space_mm']) > 0.01:
            bad.append(f"{n}: params.yaml space_mm {f['space_mm']} but CAD gives {m[n]['space_mm']}")
    if on_pcb < 0.6 * usb['receptacle_len_mm']:
        bad.append(f'USB-C receptacle has only {on_pcb:.1f} mm on the PCB')
    out = dict(fits={n: m[n] for n in sorted(m)}, usb_receptacle=usb)
    (ROOT / 'cad/out/fits.json').write_text(json.dumps(out, indent=1, sort_keys=True) + '\n')
    for n in sorted(m):
        print(f"{n:18s} space {m[n]['space_mm']:8.3f}  gaps {m[n]['gap_lo']:7.3f} / {m[n]['gap_hi']:7.3f}  {m[n]['mode']}")
    print('USB-C', usb)
    for x in bad:
        print('MISMATCH', x)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
