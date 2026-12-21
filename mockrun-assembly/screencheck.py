"""screencheck.py (track B, Dec 21): faults only visible through the camera, which the world-space gates pass.
  bpyrun.py -- X.blend screencheck.py PLAN.json CONTACTS.json OUT.json [first last]
LEGLEN   on-screen head-centre-to-foot height / head width more than 1.12x (or under 0.85x) that character's median
LEGFUSE  both walk legs drawn on top of each other (feet and hips < 0.12 head widths apart) for >= 4 f in a row
HEADLAP  two characters' heads overlap by more than 15 % of a head width
HANDHID  a contact frame where the hand sits behind the character's own head disc, so the touch cannot be seen
Bands are INFERRED (first use: J2 run 1). Read-only."""
import bpy, sys, json
from statistics import median
from bpy_extras.object_utils import world_to_camera_view as w2c
a = sys.argv; js = [x for x in a if x.endswith('.json')]; PLAN, CT, OUT = js[-3:]
sc = bpy.context.scene; O = bpy.data.objects; plan = json.load(open(PLAN)); CTS = json.load(open(CT))
rng = [int(x) for x in a if x.isdigit()]; F0, F1 = (rng + [sc.frame_start, sc.frame_end])[:2] if len(rng) >= 2 else (sc.frame_start, sc.frame_end)
W, H = sc.render.resolution_x, sc.render.resolution_y
roots = sorted({o.name.rsplit('_d_', 1)[0] for o in O if '_d_' in o.name and '_SHW' not in o.name})
heads = {r: [o for o in O if o.name.startswith(r + '_d_') and '_SHW' not in o.name] for r in roots}
legs = {r: [o for o in O if o.name.startswith((r + '_wleg', r + '_body_blegs')) and '_SHW' not in o.name] for r in roots}
hands = {}
def cam_at(f):
    for s in plan['shots']:
        if s['f0'] <= f < s['f1'] and O.get(s['cam']): return s['shot'], O[s['cam']]
    return None, None
def box(o, cam, dg):
    e = o.evaluated_get(dg)
    pts = [w2c(sc, cam, e.matrix_world @ v.co) for v in e.to_mesh().vertices]; e.to_mesh_clear()
    pts = [(p.x * W, p.y * H) for p in pts if p.z > 0]
    return pts
ext = lambda P: (min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P))
row, bad = {}, []
for f in range(F0, F1 + 1):
    shot, cam = cam_at(f)
    if not cam: continue
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); H_ = {}
    for r in roots:
        hv = [o for o in heads[r] if not o.hide_render]
        P = box(hv[0], cam, dg) if hv else []
        if not P: continue
        x0, x1, y0, y1 = ext(P); hw = x1 - x0; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if hw < 8 or not (-hw < cx < W + hw): continue
        H_[r] = (cx, cy, hw); lv = {}
        for o in legs[r]:
            if o.hide_render: continue
            Q = box(o, cam, dg)
            if Q: lv.setdefault('+' if 'wleg+' in o.name else '-' if 'wleg-' in o.name else 'b', []).extend(Q)
        if lv:
            E = {k: ext(v) for k, v in lv.items()}
            L = (cy - min(e[2] for e in E.values())) / hw
            fuse = False
            if '+' in lv and '-' in lv:
                end = lambda V, i: sum(p[0] for p in sorted(V, key=lambda p: p[1])[i]) / max(1, len(sorted(V, key=lambda p: p[1])[i]))
                lo, hi = slice(0, 6), slice(-6, None)
                fuse = max(abs(end(lv['+'], s) - end(lv['-'], s)) for s in (lo, hi)) < .12 * hw
            row.setdefault(r, []).append((f, shot, round(L, 3), fuse))
    R = sorted(H_)
    for i, r in enumerate(R):
        for q in R[i + 1:]:
            (ax, ay, aw), (bx, by, bw) = H_[r], H_[q]; d = ((ax - bx) ** 2 + (ay - by) ** 2) ** .5; lap = ((aw + bw) / 2 - d) / min(aw, bw)
            if lap > .15: bad.append({'kind': 'HEADLAP', 'shot': shot, 'f': f, 'who': r + '+' + q, 'v': round(lap, 2)})
    for c in CTS:
        g = c.get('grab')
        if g is None or not (g <= f <= min(c.get('release', g), g + 2)) or c.get('char') not in H_: continue
        h = O.get(c['char'] + '_' + c.get('hand', ''))
        if h is None: continue
        p = w2c(sc, cam, h.matrix_world.translation); cx, cy, hw = H_[c['char']]
        d = ((p.x * W - cx) ** 2 + (p.y * H - cy) ** 2) ** .5 / hw
        if d < .5: bad.append({'kind': 'HANDHID', 'shot': shot, 'f': f, 'who': c['char'] + ' ' + str(c.get('kind')), 'v': round(d, 2)})
for r, v in row.items():
    m = median(x[2] for x in v); run = 0
    for i, (f, shot, L, fuse) in enumerate(v):
        if not .85 < L / m < 1.12: bad.append({'kind': 'LEGLEN', 'shot': shot, 'f': f, 'who': r, 'v': round(L / m, 2)})
        run = run + 1 if fuse else 0
        if run >= 4: bad.append({'kind': 'LEGFUSE', 'shot': shot, 'f': f, 'who': r, 'v': run})
json.dump(bad, open(OUT, 'w'), indent=0); G = {}
for b in bad: G.setdefault((b['kind'], b['shot'], b['who']), []).append((b['f'], b['v']))
for k, v in sorted(G.items()): print('SCREEN', *k, 'frames', len(v), 'from', v[0][0], 'to', v[-1][0], 'worst', max(x[1] for x in v), 'least', min(x[1] for x in v))
print('SCREENCHECK', 'FAIL' if bad else 'PASS', 'faults', len(bad), 'frames', F0, F1, 'characters measured', len(row))
