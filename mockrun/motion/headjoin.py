"""headjoin.py -- OUT.json : every head touches its body, on every frame, as the camera sees it (owner Dec 22 03:39Z: "the heads are not connected to the bodies").
The painted coat and the painted head are both laid on the picture. In the direction the head sits (coat middle -> head middle) it measures, in head widths (HW), how far the
top of the coat reaches in under the painted edge of the head. Below zero = background shows between them.
  LOOSEHEAD  the coat does not reach the head (less than MINJOIN, .02 HW)       THINJOIN  it does, but over a strip narrower than MINWIDE (.12 HW), so the head hangs on a point
  NOCOAT     a head is on screen with no coat card shown under it, or a coat with no head card
A person counts while part of the head and part of the coat top are in the picture. Limits by eye on the owner's after pictures and the posted draft; it cannot run on a Rick video.
Result line: HEADJOIN OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
MINJOIN, MINWIDE, _TOP = float(os.environ.get('MINJOIN', .02)), float(os.environ.get('MINWIDE', .12)), {}
def cols(C):
    """painted points of the coat: 60 columns, in each 40 steps down from its top edge"""
    k = (C.o.name, rr.beancard.image_of(C.o).name)
    if k not in _TOP:
        A = C.A; ys, xs = np.nonzero(A); h, w = A.shape; g = []; H = ys.max() - ys.min()
        for x in np.linspace(xs.min(), xs.max(), 60).astype(int):
            c = np.nonzero(A[:, x])[0]
            if len(c): g += [(x, y) for y in np.linspace(c.max(), max(c.max() - H * .6, c.min()), 40)]      # always 40, so a column is a row of the array
        _TOP[k] = np.c_[(np.array(g) + .5) / (w, h), np.ones(len(g))]
    return (_TOP[k] @ C.V) @ C.M[:3, :3].T + C.M[:3, 3]
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out = next(x for x in a if x.endswith('.json')); sc = bpy.context.scene; S = rr.shots(); names = rr.people()[0]; bad, low, seen = {}, {}, 0
    P = {n: [o for o in bpy.data.objects[n].children_recursive if o.type == 'MESH' and not o.name.endswith('_SHW') and ('_d_' in o.name or rr.TORSO.search(o.name))] for n in names}; HW = {n: rr.headw(bpy.data.objects[n]) for n in names}
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); cam = sc.camera; Q = np.array(cam.matrix_world.normalized().inverted()); eye = np.array(cam.matrix_world.translation)
        def scr(X): q = X @ Q[:3, :3].T + Q[:3, 3]; return q[:, :2] / -q[:, 2:3]
        for n in names:
            s0, s1 = S[n.split('_')[0]]
            if not s0 <= f <= s1 or bpy.data.objects[n].hide_render: continue
            L = [rr.Card(o) for o in P[n] if rr.shown(o)]; L = [c for c in L if c.A is not None]; heads = [c for c in L if '_d_' in c.o.name]; coats = [c for c in L if '_d_' not in c.o.name]
            if not heads and not coats: continue
            see = lambda c: rr.inframe(c.points(5), cam).any()
            if not heads or not coats:
                if any(see(c) for c in heads + coats): seen += 1; bad.setdefault((n, 'NOCOAT'), {})[f] = 0.
                continue
            hp = np.concatenate([c.points() for c in heads]); C = coats[0]; T = cols(C); ok = rr.inframe(T, cam)
            if not rr.inframe(hp, cam).any() or not ok[::40].any(): continue
            seen += 1; t = scr(T); mid = scr(hp).mean(0); up = mid - scr(C.points()).mean(0); up = up / np.linalg.norm(up); side = np.array([up[1], -up[0]])
            z = float(-(np.array(heads[0].o.matrix_world.translation) @ Q[2, :3] + Q[2, 3])); hw = HW[n] / z; in_ = np.zeros(len(T), bool)
            for h in heads: in_ |= h.hit(eye, T)[0]
            if in_.any():
                u, v = t @ up, t @ side; r = in_.reshape(-1, 40); c = r.any(1); wide = float(np.ptp(v[in_])) / hw; U = np.where(r, u.reshape(-1, 40), np.nan)[c]; join = float((np.nanmax(U, 1) - np.nanmin(U, 1)).max()) / hw + .001
            else:
                hd = np.concatenate([scr(h.points(41)) for h in heads]); e = t.reshape(-1, 40, 2)[:, 0]; d = np.sqrt(((e[:, None] - hd[None]) ** 2).sum(2)); join, wide = -float(d.min()) / hw, 0.
            low.setdefault(n, []).append((join, wide, f)); k = 'LOOSEHEAD' if join < MINJOIN else 'THINJOIN' if wide < MINWIDE else None
            if k: bad.setdefault((n, k), {})[f] = join if k == 'LOOSEHEAD' else wide
    rows = [dict(kind=k, char=n, frames=sorted(F), worst=round(min(F.values()), 3), at=min(F, key=F.get)) for (n, k), F in sorted(bad.items())]
    for r in rows: print('  ', r['kind'], r['char'], rr.spans(r['frames']), 'worst %.2f HW at f%d' % (r['worst'], r['at']))
    st = rr.finish('HEADJOIN', rows, seen, '%d people, %d person-frames, %d faults' % (len(low), seen, len(rows)))
    lo = {n: dict(join=round(min(x)[0], 3), at=min(x)[2], wide=round(min(y[1] for y in x), 3)) for n, x in low.items()}; json.dump(dict(state=st, faults=rows, lowest=lo), open(out, 'w'), indent=1); print('   smallest join:', ', '.join('%s %.2f/%.2f' % (n, v['join'], v['wide']) for n, v in sorted(lo.items(), key=lambda q: q[1]['join'])[:8])); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()
