"""curbfeet.py -- OUT.json : every foot is fully up on the pavement or fully down on the street, on every frame, sways included (issue row 59; owner Dec 22 19:13Z, 0:41:
"some legs clip into the curb"). Ground = every shown mesh named curb, kerb, pavement, sidewalk, street, road, step, stair, floor, coping, cobble, quay, stage or ground.
  FOOTSUNK  a painted point of the lowest part of a leg lies more than SINK (1.5 cm) under the top of the ground above it
  FOOTCUT   the ground (within 8 cm of the foot) hides more than CUT (15 %) of it from the camera: the curb eats the foot in the picture
  STRADDLE  a standing person has one foot on the curb or pavement and one on the street (ground under the feet differs by more than 3 cm), without a contacts event
            {"kind": "stepup", "char", "f0", "f1"}      HALFON  one foot of a standing person hangs over an edge (more than 3 cm drop under it)
Needs 2 frames in a row. Set by eye on version 2; it cannot run on a Rick video. Result line: CURBFEET OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
SINK, CUT, GR = float(os.environ.get('SINK', .015)), float(os.environ.get('CUT', .15)), re.compile(r'curb|kerb|pavement|sidewalk|street|road|step|stair|floor|coping|cobble|quay_top|stage|ground|(^|_)(land|lawn|hill|cityfloor)(\.\d+)?$', re.I); _PX = {}
def footpts(c):
    """two feet as world points [heel..toe and the ankle above], from the leg card's own pixels or the walk legs"""
    out = []
    for o in bpy.data.objects:
        m = o.type == 'CURVE' and re.match(re.escape(c.name) + r'_wleg([+-]1)F(\.\d+)?$', o.name)
        if m and rr.shown(o):
            q = [o.matrix_world @ x.co.xyz for x in o.data.splines[0].points]; W = bpy.data.objects.get(o.name.replace('F', '', 1) if not m.group(2) else c.name + '_wleg' + m.group(1) + m.group(2)); kn = (W.matrix_world @ W.data.splines[0].points[-2 if len(W.data.splines[0].points) > 2 else 0].co.xyz) if W else q[0]
            out.append(np.array([list(q[0].lerp(q[-1], t)) for t in np.linspace(0, 1, 7)] + [list(q[0].lerp(kn, t)) for t in (.12, .25, .4, .55)]))
    if len(out) == 2: return out, 'walk'
    act, kind = [], rr.feet(c)[1]
    for sd in ('+1', '-1'):                                        # drawn legs of the acting engine
        F, W = bpy.data.objects.get(c.name + '_actfoot' + sd), bpy.data.objects.get(c.name + '_actleg' + sd)
        if F and W and rr.shown(F): q = [F.matrix_world @ x.co.xyz for x in F.data.splines[0].points]; kn = W.matrix_world @ W.data.splines[0].points[len(W.data.splines[0].points) // 2].co.xyz; act.append(np.array([list(q[0].lerp(q[-1], t)) for t in np.linspace(0, 1, 7)] + [list(q[0].lerp(kn, t)) for t in (.12, .25, .4, .55)]))
    if len(act) == 2: return act, kind
    for o in c.children_recursive:
        if o.type == 'MESH' and '_body_blegs' in o.name and not o.name.endswith('_SHW') and rr.shown(o):
            C = rr.Card(o)
            if C.A is None: continue
            im = rr.beancard.image_of(o).name
            if im not in _PX:
                h, w = C.A.shape; _PX[im] = []
                for a, b in ((0, w // 2), (w // 2, w)):
                    s = C.A[:, a:b]; ys = np.nonzero(s.any(1))[0]
                    if len(ys):
                        y0 = ys.min(); xs = np.nonzero(s[y0:y0 + max(int(h * .02), 2)].any(0))[0]; an = np.nonzero(s[min(y0 + int(h * .06), ys.max())])[0]
                        _PX[im].append(np.array([((x + a + .5) / w, (y0 + 1.5) / h, 1.) for x in np.linspace(xs.min(), xs.max(), 7)] + [((an.mean() + a + .5) / w, (y0 + h * k) / h, 1.) for k in (.03, .06, .1, .15)]))
            r = [(p @ C.V + rr.bent(o, p)) @ C.M[:3, :3].T + C.M[:3, 3] for p in _PX[im]]
            if len(r) == 2: return r, 'card'
    return None, None
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out = next(x for x in a if x.endswith('.json')); ev = rr.events(a[a.index('--contacts') + 1]) if '--contacts' in a else rr.events_in()
    sc = bpy.context.scene; sc.frame_set(sc.frame_start); S = rr.shots(); names = rr.people()[0]; bad, seen, up = {}, 0, {(e['char'], f) for e in ev if e.get('kind') == 'stepup' for f in range(e['f0'], e['f1'] + 1)}
    G = [(o, o.matrix_world.inverted()) for o in bpy.data.objects if o.type == 'MESH' and rr.ever(o) and GR.search(o.name) and not re.match(r'fx_|S\d\d_', o.name) and not o.name.endswith('_SHW') and rr.solid(o)]; G = [(o, I, *(lambda b: (b.min(0), b.max(0)))(np.array([list(o.matrix_world @ Vector(c)) for c in o.bound_box]))) for o, I in G]
    def top(p):
        """height of the highest ground whose top is at most 30 cm above the point, and its name"""
        best = (-9., '')
        for o, I, lo, hi in G:
            if lo[0] <= p[0] <= hi[0] and lo[1] <= p[1] <= hi[1] and lo[2] < p[2] + .3 and rr.shown(o):
                s = I @ Vector((p[0], p[1], p[2] + .3)); h = rr.solid(o).ray_cast(s, (I.to_3x3() @ Vector((0, 0, -1))).normalized())[0]
                if h is not None: best = max(best, ((o.matrix_world @ h).z, o.name))
        return best
    R = [o for o in bpy.data.objects if o.type == 'MESH' and len(o.data.vertices) > 4 and rr.ever(o) and not GR.search(o.name) and not re.match(r'fx_|S\d\d_', o.name) and not o.name.endswith('_SHW')]; RB = np.array([[(np.array(o.matrix_world) @ np.r_[c, 1])[:3] for c in o.bound_box] for o in R]).reshape(len(R), 8, 3); RB = np.stack([RB.min(1), RB.max(1)]) if R else np.zeros((2, 0, 3))
    def cut(eye, P, near):
        """which points the ground beside the foot hides; a point that a table or another prop hides as well is no fault of the ground"""
        c = rr.blocks(eye, P, near, .01)
        if c.mean() <= CUT: return c
        d = P.mean(0) - eye; d = np.where(abs(d) < 1e-9, 1e-9, d); t = (RB - eye) / d; lo, hi = t.min(0).max(1), t.max(0).min(1); L = [o for o, l, h in zip(R, lo, hi) if l <= h and h > 0 and l < .98 and rr.shown(o)]
        return c & ~rr.blocks(eye, P, [o for o in L if rr.solid(o)], .01)
    def hit(k, n, f, v, w=''): F = bad.setdefault((k, n), {}); F[f] = max(F.get(f, (0, '')), (v, w))
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); cam = sc.camera; eye = np.array(cam.matrix_world.translation)
        for n in names:
            s0, s1 = S[n.split('_')[0]]
            if not s0 <= f <= s1: continue
            F, kind = footpts(bpy.data.objects[n])
            if not F or not any(rr.inframe(x, cam).any() for x in F): continue
            seen += 1; lev = []
            for P in F:
                if not rr.inframe(P, cam).any(): continue
                T = [top(p) for p in P]; d = [t[0] - p[2] for t, p in zip(T, P)]; k = int(np.argmax(d)); z = [t[0] for t in T[:7] if t[0] > -9]
                if d[k] > SINK: hit('FOOTSUNK', n, f, d[k], T[k][1])
                P2 = P + (0, 0, .004); near = [x for x in G if rr.shown(x[0]) and (x[2] - .08 < P2.max(0)).all() and (x[3] + .08 > P2.min(0)).all()]; c = cut(eye, P2, [x[0] for x in near]) if near else np.zeros(1)
                if c.mean() > CUT: hit('FOOTCUT', n, f, float(c.mean()), ' '.join(x[0].name for x in near)[:40])
                if z:
                    lev.append(float(np.median(z)))
                    if kind == 'card' and max(z) - min(z) > .03: hit('HALFON', n, f, max(z) - min(z))
            if kind == 'card' and len(lev) == 2 and abs(lev[0] - lev[1]) > .03 and (n, f) not in up: hit('STRADDLE', n, f, abs(lev[0] - lev[1]))
    rows = []
    for (k, n), F in sorted(bad.items()):
        keep = [f for f in F if f - 1 in F or f + 1 in F]
        if keep: w = max(keep, key=lambda f: F[f][0]); rows.append(dict(kind=k, char=n, frames=sorted(keep), worst=round(float(F[w][0]), 3), at=w, on=F[w][1]))
    for r in rows: print('  ', r['kind'], r['char'], rr.spans(r['frames']), 'worst %.3f at f%d' % (r['worst'], r['at']), r['on'])
    st = rr.finish('CURBFEET', rows, seen if G else 0, '%d person-frames, %d ground pieces, %d faults' % (seen, len(G), len(rows))); json.dump(dict(state=st, faults=rows), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()
