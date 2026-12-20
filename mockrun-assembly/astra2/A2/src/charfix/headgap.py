"""Head-gap check (owner Dec 19 23:05: "some of the heads are floating above the bodies"). FAIL on any frame where a
visible head drawing's disc bottom is more than HS_MAX head widths ABOVE the visible torso card's top opaque row.
Same SEAT metric as production headseat.py (gap-audit/kit/face2/headseat.py, pilot seat -0.078 HW), but needs no
_hp/_ap rig, so it runs on toy blends, kit blends and turnaround sheets alike.
  python3.11 bl.sh X.blend checks/headgap.py [--out report.json]     (blend mode, every frame of the scene)
  python3 checks/headgap.py --sheet turnaround_meta.json               (sheet mode: gaps the sheet builder measured)"""
import sys, os, json, re
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import seat
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
outp = argv[argv.index('--out') + 1] if '--out' in argv else None


def sheet_mode(p):
    m = json.load(open(p)); bad = [t for t in m['tiles'] if t['gap_hw'] > seat.HS_MAX]
    print('headgap', 'PASS' if not bad else 'FAIL', len(m['tiles']), 'tiles, worst gap %.3f HW' % max(t['gap_hw'] for t in m['tiles']), bad[:3])
    return not bad


def blend_mode():
    import bpy, numpy as np
    sc = bpy.context.scene; O = bpy.data.objects
    _a = {}

    def img_of(o):
        for s in o.material_slots:
            for nd in (s.material.node_tree.nodes if s.material and s.material.node_tree else []):
                if nd.type == 'TEX_IMAGE' and nd.image: return nd.image

    def rows(o):
        im = img_of(o)
        if im.name not in _a:
            W, H = im.size; a = np.array(im.pixels[:], np.float32).reshape(H, W, 4)[..., 3]   # row 0 = bottom
            c = a[:, int(W * .47):int(W * .53)].max(1) > .5; r = np.nonzero(c)[0]
            _a[im.name] = (r.min() / H, r.max() / H) if len(r) else (None, None)
        return _a[im.name]

    def vis(o):
        while o:
            if o.hide_render: return False
            o = o.parent
        return True

    def zspan(o):
        zs = [(o.matrix_world @ v.co).z for v in o.data.vertices]; xs = [(o.matrix_world @ v.co).x for v in o.data.vertices]
        return min(zs), max(zs), max(xs) - min(xs)

    roots = [o for o in O if o.type == 'EMPTY' and re.match(r'S\d+_', o.name)]
    res, worst = [], {}
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f)
        for r in roots:
            ch = r.name.split('_', 1)[1]
            kids = [o for o in O if o.type == 'MESH' and o.name.startswith(r.name + '_') or (o.type == 'MESH' and o.parent == r)]
            heads = [o for o in kids if ('_d_' in o.name or '_h_back' in o.name) and not o.name.endswith('_SHW') and vis(o)]
            tors = [o for o in kids if 'btop' in o.name and not o.name.endswith('_SHW') and vis(o)]
            if not heads or not tors: continue
            h, t = heads[0], tors[0]
            hz0, hz1, hw_card = zspan(h); tz0, tz1, _ = zspan(t)
            hb, _ = rows(h); _, tt = rows(t)
            head_bottom = hz0 + hb * (hz1 - hz0); torso_top = tz0 + tt * (tz1 - tz0)
            HW = hw_card * seat.DISC_W_PX / 1024
            g = (head_bottom - torso_top) / HW
            res.append((f, ch, round(g, 3)))
            if ch not in worst or g > worst[ch][1]: worst[ch] = (f, round(g, 3))
    bad = [x for x in res if x[2] > seat.HS_MAX]
    rep = {'frames_checked': len(res), 'fail': len(bad), 'worst': worst, 'first_fails': bad[:10],
           'rule': 'gap (head disc bottom - torso top) <= %.2f HW; seat target %.3f HW' % (seat.HS_MAX, seat.HS_TARGET),
           'result': 'PASS' if res and not bad else 'FAIL'}
    if outp: json.dump(rep, open(outp, 'w'), indent=1)
    print('headgap', rep['result'], len(res), 'char-frames, worst', worst, 'fails', len(bad))
    return rep['result'] == 'PASS'


if __name__ == '__main__':
    ok = sheet_mode(argv[argv.index('--sheet') + 1]) if '--sheet' in argv else blend_mode()
    sys.exit(0 if ok else 1)
