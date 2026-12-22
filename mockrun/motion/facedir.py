"""facedir.py -- OUT.json [--contacts C.json] : face, coat front and toes of a turned body point the same way, on every frame (issue row 53, Dec 22).
Judged by what the camera sees, not by a scale: each painted card has a direction in its own drawing (faces @QR/@PR = right, @QL/@PL = left; coats _y+NNN = right, _y-NNN = left,
22 to 158 degrees; leg cards: which side of the ankle the toes stick out), and the card is mirrored on screen when its picture's left-to-right axis runs right-to-left for the camera.
A flip that another flip makes up for is therefore no fault. Walk legs: from heel to toe on screen.
  COATFLIP  the coat front points the other way than the face      TOESFLIP  the toes point the other way than the face, or than the coat when the face looks at us
A side-view coat (75 degrees or more) whose drawing is nearly its own mirror image shows no direction: counted under NOTE plain coat, never a fault. Feet that point outward or at us are neutral.
Needs MINRUN (4) frames in a row, so the frame where a body turns is free. A planned look over the shoulder: contacts event {"kind": "lookback", "char": .., "f0": .., "f1": ..}.
Limits set by eye on J1 and J4c; it cannot run on a Rick video (needs the 3D scene). Result line: FACEDIR OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr, beancard
MINRUN = int(os.environ.get('MINRUN', 4)); EDGE, PLAIN, _ART, _ASYM = .25, .1, {}, {}
def facing(name):
    m = re.search(r'@([A-Z]+)', name); t = m.group(1) if m else 'F'; return 1 if t.endswith('R') else -1 if t.endswith('L') else 0
def coat(name):
    m = re.search(r'_btop_y([+-]\d+)', name); y = int(m.group(1)) if m else 0; return int(np.sign(y)) if 22 <= abs(y) <= 158 else 0
def asym(o):
    """how much a coat's drawing differs from its own mirror image, 0 = the same (mean colour difference inside the outline)"""
    im = beancard.image_of(o)
    if im.name not in _ASYM:
        a = beancard.raw(im); A = a[:, :, 3] > .5; ys, xs = np.nonzero(A); b = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; h, w = b.shape[:2]; b = b[int(h * .05):int(h * .95), int(w * .12):int(w * .88)]; m = (b[:, :, 3] > .5) & (b[:, ::-1, 3] > .5)
        _ASYM[im.name] = float(np.abs(b - b[:, ::-1])[:, :, :3].mean(2)[m].mean()) if m.any() else 0.
    return _ASYM[im.name]
def toes(o, A):
    """direction of the painted toes: +1 both right, -1 both left, 0 outward or none"""
    n = beancard.image_of(o).name
    if n not in _ART:
        h, w = A.shape; r = []
        for a, b in ((0, w // 2), (w // 2, w)):
            s = A[:, a:b]; ys = np.nonzero(s.any(1))[0]
            if not len(ys): continue
            y0 = ys.min(); f = np.nonzero(s[y0:y0 + max(int(h * .025), 2)].any(0))[0]; an = np.nonzero(s[min(y0 + int(h * .07), ys.max())])[0]
            if len(an): d = (f.max() - an.max()) - (an.min() - f.min()); r.append(int(np.sign(d)) if abs(d) > .02 * w else 0)
        _ART[n] = int(np.sign(sum(r))) if r and abs(sum(r)) == len(r) else 0
    return _ART[n]
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; a = [x for x in a if not x.endswith('.blend')]; out = next(x for x in a if x.endswith('.json')); ev = rr.events(a[a.index('--contacts') + 1]) if '--contacts' in a else []
    sc = bpy.context.scene; S = rr.shots(); names = rr.people()[0]; bad, seen, turned, plain, splay = {}, 0, 0, {}, {}
    look = {(e['char'], f) for e in ev if e.get('kind') == 'lookback' for f in range(e['f0'], e['f1'] + 1)}
    parts = {n: [o for o in bpy.data.objects[n].children_recursive if o.type == 'MESH' and not o.name.endswith('_SHW') and re.search(r'_d_|_btop|_body_blegs', o.name)] for n in names}
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); cam = sc.camera; R = np.array(cam.matrix_world.to_3x3().col[0]); R = R / np.linalg.norm(R)
        for n in names:
            s0, s1 = S[n.split('_')[0]]
            if not s0 <= f <= s1: continue
            D = {}
            for o in parts[n]:
                if not rr.shown(o): continue
                k = 'face' if '_d_' in o.name else 'coat' if '_btop' in o.name else 'toes'; C = rr.Card(o); im = beancard.image_of(o)
                if C.A is None or im is None or (k == 'coat' and not rr.TORSO.search(o.name)): continue
                if k == 'face' and not rr.inframe(C.points(5), cam).any(): D = None; break
                u = np.array([[0, .5, 1.], [1, .5, 1.]]) @ C.V; d = C.M[:3, :3] @ (u[1] - u[0]); s = float(d @ R / np.linalg.norm(d)); v = facing(im.name) if k == 'face' else coat(im.name) if k == 'coat' else toes(o, C.A)
                if k == 'coat' and v and abs(int(im.name.split('_y')[-1][:4])) >= 75 and asym(o) < PLAIN: plain.setdefault((n, im.name), []).append(f); v = 0
                D[k] = (0 if abs(s) < EDGE else int(np.sign(s)) * v, im.name)
            if not D or 'face' not in D: continue
            L, kind = rr.feet(bpy.data.objects[n])
            if kind == 'walk':
                r = [float(np.array(q[3] - q[2]) @ R) / max((q[3] - q[2]).length, 1e-6) for q in L]; r = [0 if abs(x) < .35 else int(np.sign(x)) for x in r]; D['toes'] = (r[0] if r[0] == r[1] else 0, 'walk legs')
            seen += 1; face, body, toe = (D.get(k, (0, '-'))[0] for k in ('face', 'coat', 'toes')); turned += bool(face or body)
            if body and not toe and kind == 'card': splay.setdefault(n, []).append(f)
            if (n, f) in look: continue
            if face * body < 0: bad.setdefault(('COATFLIP', n, D['face'][1], D['coat'][1]), []).append(f)
            if toe * (face or body) < 0: bad.setdefault(('TOESFLIP', n, D['face'][1] if face else D['coat'][1], D['toes'][1]), []).append(f)
    by = {}
    for (k, n, x, y), F in bad.items(): by.setdefault((k, n), {}).update({f: (x, y) for f in F})
    rows = []
    for (k, n), F in sorted(by.items()):
        keep, run = [], []
        for f in sorted(F) + [10 ** 9]:
            if run and f != run[-1] + 1: keep += run if len(run) >= MINRUN else []; run = []
            run.append(f)
        if keep: rows.append(dict(kind=k, char=n, frames=keep, example=F[keep[0]]))
    for r in rows: print('  ', r['kind'], r['char'], rr.spans(r['frames']), '(%s against %s)' % r['example'])
    for (n, i), F in sorted(plain.items()): print('   NOTE plain coat', n, i, 'shows no direction', rr.spans(F))
    for n, F in sorted(splay.items()): print('   NOTE toes point outward or at us on a turned body', n, rr.spans(F))
    st = rr.finish('FACEDIR', rows, turned, '%d person-frames, %d turned, %d faults' % (seen, turned, len(rows)))
    json.dump(dict(state=st, faults=rows, seen=seen, turned=turned, asym=_ASYM, toes=_ART), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()
