"""kneefix.py (track M, Dec 22; owner: legs bend like rubber mid-step, S06 f510). Two causes in walkrig: the swinging foot was kicked .3-.5 HW up, so
the leg folded to ~95 deg, and the whole leg was one even arc instead of two straight-ish halves with a knee.
Rick by eye (24 f732-753 jogger, 34 f1910-1922 ladder soldiers): the swinging foot stays close to the ground, the bend is at mid leg and
mild (about 120-160 deg at passing), thigh and shin nearly straight.
  RUBBER   swing leg folded below SWMIN deg   LIFT  swing foot higher than LIFTMAX HW above the line between its two footprints (flat ground)
  SOFT     the leg curve has no knee (middle control weight < 1.8)
--fix: lift scaled to LIFT HW at most, toe hangs less, knee re-solved at the same leg length, curve weight KW so the bend sits at the knee.
Footprints and planted feet are not touched; leg tops go TOP HW further into the body, once. All walks of a character are done (also _wleg+1.001 ...). LAST leg step: after walkstance, legjoin, hipjoin.
  python bpyrun.py -- X.blend kneefix.py OUT.json [--fix OUT.blend]    env SWMIN 112 LIFTMAX .2 LIFT .13 KW 2.6
"""
import bpy, sys, os, re, json, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]; FIX = a[a.index('--fix') + 1] if '--fix' in a else None
E = os.environ.get; SWMIN, LIFTMAX, LIFT, KW, TOP = float(E('SWMIN', 112)), float(E('LIFTMAX', .2)), float(E('LIFT', .13)), float(E('KW', 2.6)), float(E('TOP', .05))
O = bpy.data.objects; sc = bpy.context.scene; res = {'faults': [], 'legs': {}}; work = []
def fcs(d): return [c for c in (d.animation_data.action.fcurves if d and d.animation_data and d.animation_data.action else [])]
def evalpts(o, f):
    out = []
    for i, p in enumerate(o.data.splines[0].points):
        v = list(p.co)
        for c in FC[o.name].get(i, []): v[c.array_index] = c.evaluate(f)
        out.append((o.matrix_world @ Vector(v[:3]), v[3]))
    return out
FC = {}
def index(o):
    d = {}
    for c in fcs(o.data):
        m = re.match(r'splines\[0\]\.points\[(\d+)\]\.co', c.data_path)
        if m: d.setdefault(int(m.group(1)), []).append(c)
    FC[o.name] = d
def ang(h, k, an): u, v = h - k, an - k; return math.degrees(u.angle(v)) if u.length > 1e-6 and v.length > 1e-6 else 180.0
for o in [o for o in O if o.type == 'CURVE' and re.search(r'_wleg[+-]1(\.\d+)?$', o.name)]:
    m = re.match(r'(.*)(_wleg[+-]1)(\.\d+)?$', o.name); fo = O.get(m.group(1) + m.group(2) + 'F' + (m.group(3) or '')); ch = m.group(1)
    if not fo or len(o.data.splines[0].points) != 3: continue
    index(o); index(fo); hide = next((c for c in fcs(o) if c.data_path == 'hide_render'), None)
    fr = sorted({int(round(k.co[0])) for c in FC[o.name].get(2, []) for k in c.keyframe_points}); fr = [f for f in fr if not hide or hide.evaluate(f) < .5]
    face = next((x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None)
    if len(fr) < 4 or not face: continue
    HW = face.dimensions.x * 810 / 1024; P = {f: evalpts(o, f) for f in fr}; Q = {f: evalpts(fo, f) for f in fr}
    kn = {f: (P[f][0][0] + P[f][2][0] + P[f][1][0] * (2 * P[f][1][1])) / (2 + 2 * P[f][1][1]) for f in fr}
    still = {f: all((P[f][2][0] - P[g][2][0]).length < .02 * HW for g in (f - 1, f + 1) if g in P) for f in fr}
    runs, run = [], []
    for f in fr:
        if not still[f] and (not run or f == run[-1] + 1): run.append(f)
        else:
            if run: runs.append(run)
            run = [] if still[f] else [f]
    if run: runs.append(run)
    row = dict(frames=len(fr), knee_min=180.0, lift_max=0.0, weight=round(sorted(P[f][1][1] for f in fr)[len(fr) // 2], 2)); new = {}
    seg = [(P[f][0][0] - kn[f]).length * 2 for r in runs for f in r]; L = sorted(seg)[len(seg) // 2] if seg else 0
    for r in runs:
        z0, z1 = P[max(fr[0], r[0] - 1) if r[0] - 1 in P else r[0]][2][0].z, P[r[-1] + 1 if r[-1] + 1 in P else r[-1]][2][0].z
        flat = abs(z1 - z0) < .06 * HW; line = {f: z0 + (z1 - z0) * (i + 1) / (len(r) + 1) for i, f in enumerate(r)}
        lift = max(P[f][2][0].z - line[f] for f in r) / HW; lo = min(ang(P[f][0][0], kn[f], P[f][2][0]) for f in r)
        row['knee_min'] = min(row['knee_min'], round(lo, 1))
        if flat: row['lift_max'] = max(row['lift_max'], round(lift, 3))
        k = min(1.0, (LIFT if flat else max(LIFT, abs(z1 - z0) / HW + .1)) / lift) if lift > 0 else 1.0
        for f in r: new[f] = (k, line[f])
    res['legs'][o.name] = row
    for kind, bad, t in (('RUBBER', row['knee_min'] < SWMIN, 'swing knee folds to %.0f deg (Rick about 120-160)' % row['knee_min']), ('LIFT', row['lift_max'] > LIFTMAX, 'swing foot %.2f HW up' % row['lift_max']), ('SOFT', row['weight'] < 1.8, 'no knee in the curve')):
        if bad: res['faults'].append(dict(kind=kind, leg=o.name, what=t))
    work.append((o, fo, fr, P, Q, kn, new, L, HW))
kinds = {}
for x in res['faults']: kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
print('KNEE %s %d walk legs | faults %s' % ('OK' if not kinds else 'FAIL', len(res['legs']), kinds))
for x in res['faults']:
    if x['kind'] != 'SOFT': print('  ', x['kind'], x['leg'], x['what'])
json.dump(res, open(OUTJ, 'w'), indent=1)
if FIX:
    for o, fo, fr, P, Q, kn, new, L, HW in work:
        iv, ivf = o.matrix_world.inverted(), fo.matrix_world.inverted()
        def put(ob, inv, i, f, p, w):
            q = ob.data.splines[0].points[i]; l = inv @ p; q.co = (l.x, l.y, l.z, w); q.keyframe_insert('co', frame=f)
        for f in fr:
            h, an, kk = P[f][0][0], P[f][2][0].copy(), kn[f]; heel, toe = Q[f][0][0].copy(), Q[f][1][0].copy(); mid0 = (h + an) * .5; fw = kk - mid0
            if f in new:
                k, zl = new[f]; dz = (an.z - zl) * (k - 1) if an.z > zl else 0.0; an.z += dz; heel.z += dz; toe.z = heel.z + (toe.z - heel.z) * .5 if toe.z < heel.z else toe.z + dz
                fl = Vector((toe.x - heel.x, toe.y - heel.y, 0)); full = (Q[f][1][0] - Q[f][0][0]).length          # foot bar keeps its length
                if fl.length > 1e-6: t_ = math.sqrt(max(0.0, full ** 2 - (toe.z - heel.z) ** 2)); toe.x, toe.y = heel.x + fl.x / fl.length * t_, heel.y + fl.y / fl.length * t_
                toe.z = max(toe.z, zl)
                v = an - h; d = v.length; mid = (h + an) * .5; vn = v.normalized(); fw = fw - vn * fw.dot(vn)
                bow = math.sqrt(max(0.0, (L / 2) ** 2 - (d / 2) ** 2)) if d < L else 0.0; bow = min(bow, d / 2 / math.tan(math.radians((SWMIN + 6) / 2)))      # never folded past Rick's range (leg reads a few % shorter)
                kk = mid + (fw.normalized() if fw.length > 1e-6 else Vector()) * max(bow, .02 * L)
                put(o, iv, 2, f, an, 1.0); put(fo, ivf, 0, f, heel, 1.0); put(fo, ivf, 1, f, toe, 1.0)
            h = h + (h - kk).normalized() * TOP * HW * (0 if P[f][1][1] > 1.8 else 1); put(o, iv, 0, f, h, 1.0)      # top tucked into the torso outline (a light slit showed under it)
            put(o, iv, 1, f, (kk * (2 + 2 * KW) - (h + an)) / (2 * KW), KW)
        o.data.splines[0].resolution_u = 24; o.data.resolution_u = 24
        for c in fcs(o.data) + fcs(fo.data):
            for k_ in c.keyframe_points: k_.interpolation = 'LINEAR'
            c.update()
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('KNEE_FIX_OK', FIX)
