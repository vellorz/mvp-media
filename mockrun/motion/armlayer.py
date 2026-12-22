"""armlayer.py (owner Dec 22 02:31Z, points 1, 32, 35, 40, 41): far arm < body < near arm, on every frame, as the camera sees it.
Sends a camera ray through every ring of both arm tubes and every painted patch of the hands and asks the visible torso card: is it painted
there, and is it in front of the arm or behind it? So it sees what the picture shows, not what the object names or keys promise.
Angled body (22-158 degrees):
  FAROVER  part of the far arm is drawn on top of the body
  FARSHOW  the far arm sticks out past the body although its hand has no job (contact or planned move)
  NEARHID  part of the near arm is hidden by the body
Any view:
  CLIP     one arm is partly in front of the body and partly behind it on the same frame (front and back views; when angled the rows above say it)
  FLIP     an arm jumps from in front of the body to behind it, or back, while the body card stays the same
  NOARM    an arm that must show is not drawn at all: the near arm of an angled body, or either arm in a front view
A push does not excuse the far arm unless its contact says "far": true (owner: the pushing soldiers' far arms "should be hidden").
MIN = share of an arm that counts (.06: a sliver of ink at the shoulder is not a fault); a fault needs HOLD frames in total. Set by eye, not by Rick.
  python bpyrun.py -- X.blend armlayer.py OUT.json [--contacts C.json] [--shots S01,...]     env MIN .06 HOLD 2 REACH 5 REL 6
"""
import bpy, sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as R
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
MIN, HOLD, REACH, REL = (float(os.environ.get(k, d)) for k, d in (('MIN', .06), ('HOLD', 2), ('REACH', 5), ('REL', 6)))
ONLY = set(filter(None, (arg('--shots') or '').split(','))); O = bpy.data.objects; sc = bpy.context.scene
JOB = R.jobs(R.events(arg('--contacts')))
def job(c, s, f): return any(g - REACH <= f <= r + REL and (k != 'push' or e.get('far')) for g, r, k, e in JOB.get((c, s), []))
def inframe(P, cam):
    """which points are inside the picture"""
    M = np.array(cam.matrix_world.normalized().inverted()); p = P @ M[:3, :3].T + M[:3, 3]; fr = np.array([v[:] for v in cam.data.view_frame(scene=sc)]); z = -p[:, 2]; k = np.abs(fr[:, :2]).max(0) / abs(fr[0, 2])
    return (z > 0) & (np.abs(p[:, 0]) < k[0] * z) & (np.abs(p[:, 1]) < k[1] * z)
def layers(card, C, P, cam):
    """share of the arm's visible points that lie over the body (front), behind it (hid) and beside it (out)"""
    P = P[inframe(P, cam)]
    if len(P) < 5: return 'OFFSCREEN'
    on, behind = card.hit(C, P); return (float((on & (behind >= 0)).mean()), float((on & (behind < 0)).mean()), float((~on).mean()))
T = {}; seen = 0
for S, (f0, f1) in sorted(R.shots().items()):
    if ONLY and S not in ONLY: continue
    cs = [(c, [o for o in c.children_recursive if o.type == 'MESH' and R.TORSO.search(o.name)], {s: (O.get(f'{c.name}_n3{s}'), [m for m in (O[f'{c.name}_h3{s}'].children_recursive if O.get(f'{c.name}_h3{s}') else []) if m.type == 'MESH' and '_hand' in m.name and not m.name.endswith('_SHW')]) for s in ('1', '-1')}) for c in R.chars(S)]
    cs = [x for x in cs if any(x[2][s][0] for s in x[2])]
    for f in range(f0, f1):
        sc.frame_set(f); cam = sc.camera or O['cam_' + S]; C = np.array(cam.matrix_world.translation); dg = bpy.context.evaluated_depsgraph_get()
        for c, tor, arms in cs:
            tv = [o for o in tor if R.shown(o)]
            if c.hide_render or not tv: continue
            card = R.Card(tv[0]); y = int(R.TORSO.search(tv[0].name).group(2) or 0)
            if not inframe(card.points(), cam).any(): continue
            row = T.setdefault(c.name, {}).setdefault(f, dict(view=tv[0].name, yaw=y)); seen += 1
            for s, (n3, hs) in arms.items():
                if n3 is None or not R.shown(n3): row[s] = None; continue
                t = R.tube(n3, dg)
                if t is None: row[s] = 'NOTUBE'; continue
                # on every ring: the point nearest the camera, and the two points at the edges of the drawn line
                d = np.linalg.norm(t - C, axis=2); ax = t.mean(1); al = np.gradient(ax, axis=0); sd = np.cross(al, ax - C); sd /= np.linalg.norm(sd, axis=1)[:, None] + 1e-9; q = ((t - ax[:, None]) * sd[:, None]).sum(2); i = np.arange(len(t))
                P = np.concatenate([t[i, d.argmin(1)], t[i, q.argmax(1)], t[i, q.argmin(1)]]); hv = [h for h in hs if R.shown(h)]
                row[s] = layers(card, C, P, cam); row['h' + s] = layers(card, C, R.Card(hv[0]).points(), cam) if hv else None
F = {}
def add(k, c, s, f): F.setdefault((k, c, s), []).append(f)
for c, rows in T.items():
    prev = {}
    for f, r in sorted(rows.items()):
        y = r['yaw']; ang = 22 <= abs(y) <= 158; far = ('1' if y > 0 else '-1') if ang else None
        for s in ('1', '-1'):
            v = r[s]
            if v is None:
                if s != far: add('NOARM', c, s, f)
                prev.pop(s, None); continue
            if v in ('NOTUBE', 'OFFSCREEN'): prev.pop(s, None); continue
            h = r.get('h' + s); h = (0, 0, 0) if h in (None, 'OFFSCREEN') else h; over, hid, out = (max(x, y_) for x, y_ in zip(v, h))
            if s == far:
                if over >= MIN: add('FAROVER', c, s, f)
                if out >= MIN and not job(c, s, f): add('FARSHOW', c, s, f)
            elif ang and hid >= MIN: add('NEARHID', c, s, f)
            elif not ang and v[0] >= MIN and v[1] >= MIN: add('CLIP', c, s, f)
            st = 1 if v[0] - v[1] >= .15 else -1 if v[1] - v[0] >= .15 else 0; p = prev.get(s)
            if p and st and p[1] == -st and p[2] == r['view'] and f - p[0] <= 3: add('FLIP', c, s, f)
            if st: prev[s] = (f, st, r['view'])
F = {k: v for k, v in F.items() if len(v) >= (1 if k[0] == 'FLIP' else HOLD)}
no = sorted({c for c, rows in T.items() for r in rows.values() if 'NOTUBE' in r.values()})
print('ARMLAYER', 'NOT TESTED' if not seen else 'FAIL' if F or no else 'OK', '%d people, %d person-frames, %d faults' % (len(T), seen, len(F)), ('| arm tube not readable: %s' % no) if no else '')
for (k, c, s), L in sorted(F.items(), key=lambda x: (x[0][1], x[1][0])): print('  ', k, c, 'arm', s, '%d frames' % len(L), R.spans(L))
json.dump(dict(faults=[dict(kind=k, char=c, arm=s, frames=L) for (k, c, s), L in F.items()], rows=T), open(OUTJ, 'w'))
sys.stdout.flush(); os._exit(0)      # pip bpy crashes while shutting down after reading curve meshes; the results are written by now
