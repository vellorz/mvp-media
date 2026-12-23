"""reactmove.py (track M, owner Dec 21 22:32Z: "the belly laugh movement, there is no like movement at all"). A big reaction must be SEEN:
the whole torso and head rock and bounce, not a face change on a still body.
Rick (Q15, laughs in videos 01-18; mannerism catalogue 01/638, 05/130): 'ha' peaks 4-6 f apart, head and chest thrown back .24-.34 HW and held.
Per reaction window (contacts events of kind bellylaugh, scene["reactions"], or --win CHAR:F0-F1), head centre on screen relative to the feet, in HW:
  STILL    peak-to-peak travel of the head centre < TRAVEL HW (Rick .24-.34)
  NOBEAT   fewer than one 'ha' per 9 f: a beat = a reversal of at least BEAT HW (counted after taking out the slow lean)
  TINY     the travel is under SCR of the frame width on screen (a laugh nobody can see: move closer, see K's reactpush.py)
  python bpyrun.py -- X.blend reactmove.py OUT.json [--contacts C.json] [--win CHAR:F0-F1] [--fix OUT.blend] [--gain 1.0]
--fix adds the missing travel to the laugh that is there: torso thrown back and rocked on _lean, dipping toward the hips between peaks (it never
lifts off the legs), head follows 1 f later. Windows that already pass are left alone and nothing is saved when all pass. Runs on a finished blend, before armpose / hipjoin.   env TRAVEL .2 BEAT .05 SCR .02
"""
import bpy, sys, os, re, json, math, random
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
E = os.environ.get; TRAVEL, BEAT, SCR = float(E('TRAVEL', .2)), float(E('BEAT', .05)), float(E('SCR', .02))
FIX = arg('--fix'); GAIN = float(arg('--gain', 1)); O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
W = [tuple(x) for x in json.loads(sc.get('reactions', '[]'))]
if arg('--contacts'):
    ev = json.load(open(arg('--contacts'))); ev = ev.get('events', ev) if isinstance(ev, dict) else ev
    W += [(e['char'], e['f0'], e['f1']) for e in ev if e.get('kind') == 'bellylaugh']
if arg('--win'): c_, r_ = arg('--win').rsplit(':', 1); W.append((c_, *map(int, r_.split('-'))))
W = sorted({(c, int(x), int(y)) for c, x, y in W if O.get(c + '_lean')})
def head(c):
    return next((o for o in O[c].children_recursive if '_d_' in o.name and o.type == 'MESH' and '_SHW' not in o.name and not o.hide_render), None)
def centre(o): return sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8
def hw_of(c):
    o = next((o for o in O[c].children_recursive if '_d_' in o.name and o.type == 'MESH'), None); return o.dimensions.x * 810 / 1024 if o else .43
res = {'windows': [], 'faults': []}
for c, f0, f1 in W:
    P = {}; HW = hw_of(c); scr = 0
    for f in range(f0, f1 + 1):
        sc.frame_set(f); cam = next((O['cam_' + s] for s, (x, y) in shots.items() if x <= f < y and O.get('cam_' + s)), sc.camera); m = cam.matrix_world.to_3x3()
        h = O[c + '_hp'].matrix_world @ Vector((0, 0, .5 * HW / max(1e-6, O[c + '_hp'].matrix_world.to_scale().z)))          # head pivot + half a head: no card swaps in it
        d = h - O[c + '_whole'].matrix_world.translation; P[f] = (d.dot(m.col[0]) / HW, d.dot(m.col[1]) / HW)
        p = O[c].matrix_world.translation; r = m.col[0].normalized(); scr = max(scr, abs(w2c(sc, cam, p + r * HW).x - w2c(sc, cam, p).x))
    fr = sorted(P); xs, ys = [P[f][0] for f in fr], [P[f][1] for f in fr]
    travel = max(math.dist(P[f], P[g]) for f in fr for g in fr)
    def beats(v):
        k = 4; sm = [sum(v[max(0, i - k):i + k + 1]) / len(v[max(0, i - k):i + k + 1]) for i in range(len(v))]; u = [x - y for x, y in zip(v, sm)]
        n, ref, up = 0, u[0], None                       # reversals of at least BEAT
        for x in u:
            if up is None: up = x > ref if abs(x - ref) >= BEAT else None; ref = x if up is not None else ref
            elif (x > ref) == up and x != ref: ref = x
            elif abs(x - ref) >= BEAT: n += up; up = not up; ref = x
        return n
    nb = max(beats(xs), beats(ys)); need = (f1 - f0) / 9 * .6
    row = dict(ch=c, f0=f0, f1=f1, travel_hw=round(travel, 3), beats=nb, travel_screen=round(travel * scr, 4)); res['windows'].append(row)
    for k, bad, t in (('STILL', travel < TRAVEL, 'head travels %.2f HW, Rick .24-.34' % travel), ('NOBEAT', nb < need, "%d 'ha' beats in %d f" % (nb, f1 - f0)), ('TINY', travel * scr < SCR, '%.1f %% of the frame width' % (100 * travel * scr))):
        if bad: res['faults'].append(dict(kind=k, what=t, **row))
print('REACTMOVE %s %d reactions | faults %d' % ('NONE FOUND' if not W else 'FAIL' if res['faults'] else 'OK', len(W), len(res['faults'])))
for r in res['windows']: print('   window', r)
for x in res['faults']: print('  ', x['kind'], x['ch'], 'f%d-f%d' % (x['f0'], x['f1']), x['what'])
json.dump(res, open(OUTJ, 'w'), indent=1)
W = [w for w in W if any(x['kind'] != 'TINY' and (x['ch'], x['f0'], x['f1']) == w for x in res['faults'])]      # a laugh that already moves is left alone
if FIX and W:
    D = {}
    def add(o, p, i, f, v): D.setdefault((o.name, p, i), {}); D[(o.name, p, i)][f] = D[(o.name, p, i)].get(f, 0) + v
    for c, f0, f1 in W:
        rr = random.Random(c); lean, hp = O[c + '_lean'], O[c + '_hp']; HW = hw_of(c); sc.frame_set((f0 + f1) // 2)
        s_l = abs((lean.parent.matrix_world if lean.parent else lean.matrix_world).to_scale().z) or 1; s_h = abs(hp.parent.matrix_world.to_scale().z) or 1
        yaw = next((int(m.group(1)) for o in O[c].children_recursive for m in [re.search(r'_btop_y([+-]\d+)$', o.name)] if m and not o.hide_render), 0); sd = 1 if yaw >= 0 else -1    # thrown BACK = away from where he faces
        pk, t = [], f0 + 4
        while t < f1 - 3: pk.append(t); t += rr.randint(4, 6)
        def ha(f):
            v = 0.0
            for k in pk:
                d = f - k; v = max(v, (d + 2) / 2 if -2 <= d < 0 else 1 - d / 3 if 0 <= d <= 3 else 0)
            return v
        def env(f): u = min(1, max(0, (f - f0) / 4), max(0, (f1 - f) / 6)); return u * u * (3 - 2 * u)
        for f in range(f0, f1 + 1):
            w = env(f) * GAIN; h = ha(f); alt = 1 if sum(k <= f + 2 for k in pk) % 2 else -1
            dec = .7 + .3 * math.exp(-(f - f0) / 30)
            add(lean, 'rotation_euler', 1, f, -sd * w * (.07 + .10 * h * dec) + w * .025 * alt * h)      # thrown back, each 'ha' rocks further
            add(lean, 'location', 2, f, -w * .11 * HW / s_l * (1 - h) * dec)                             # sinks toward the hips between peaks
            add(hp, 'rotation_euler', 1, f, -sd * w * (.05 + .09 * ha(f - 1)))                           # head follows one frame later
    for (n, p, i), d in D.items():
        o = O[n]
        if not o.animation_data: o.animation_data_create()
        A = o.animation_data.action or bpy.data.actions.new(n + 'Action'); o.animation_data.action = A
        fc = A.fcurves.find(p, index=i); st = getattr(o, p)[i]; fr = sorted(d); base = {f: fc.evaluate(f) if fc and len(fc.keyframe_points) else st for f in range(fr[0] - 1, fr[-1] + 2)}
        fc = fc or A.fcurves.new(p, index=i)
        for f, b in base.items(): kp = fc.keyframe_points.insert(f, b + d.get(f, 0.0), options={'FAST'}); kp.interpolation = 'LINEAR'
        fc.update()
    sc['reactions'] = json.dumps([[r['ch'], r['f0'], r['f1']] for r in res['windows']]); sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('REACTMOVE_FIX_OK', FIX)
