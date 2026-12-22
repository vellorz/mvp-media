"""walkstance.py (track M; J5 draft S20 f1477/f1489, row Q27: "both legs bend like rubber" at the passing pose).
Cause: walkrig's bob was centred on the standing height, so the body sank up to .24 HW below it and both legs had to fold.
MEASURED (Rick): stance legs straight 165-178 deg (#22), "nearly straight" (#12), and the bob is what a straight leg gives: the body
is low at the widest spread and high at passing (#22 'compass' bob .12-.14 HW; #07 .21-.25; #12 .06-.12).
Every walk frame (walkrig _wleg+-1 shown): the newest planted foot is the stance foot. Its knee angle must be >= STMIN.
  STANCE   planted leg bent below STMIN (150) deg
  BOBLOW   body more than LOWMAX (.14 HW) under its standing height over the stance foot
--fix keeps the stance leg between KMIN and KMAX of its length: it lifts/lowers _whole per frame (3-f smoothing), moves both hips the
same amount and rebuilds both knees. Feet are never touched. Run right after walkrig (before grips/contacts), then hipjoin --fix.
  python bpyrun.py -- X.blend walkstance.py OUT.json [--shots S20] [--fix OUT.blend]  env STMIN 150, LOWMAX .14, KMIN .975, KMAX 1.03
"""
import bpy, sys, os, re, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beancard
import numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix'); E = os.environ.get
STMIN, LOWMAX, KMIN, KMAX = float(E('STMIN', 150)), float(E('LOWMAX', .14)), float(E('KMIN', .975)), float(E('KMAX', 1.03))
LEGL, STILL = float(E('LEGL', 1.25)), float(E('STILL', .02))
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
def hw_of(c):
    face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
    return face.dimensions.x * 810 / 1024 if face else .43
def pts(o): return [o.matrix_world @ p.co.xyz for p in o.data.splines[0].points]
def knee_angle(p):      # hip, control, ankle -> angle at the point the curve passes through
    k = p[0] * .25 + p[1] * .5 + p[2] * .25; u, v = p[0] - k, p[2] - k
    return math.degrees(u.angle(v)) if u.length > 1e-6 and v.length > 1e-6 else 180.0
res = {'faults': [], 'rows': {}}; plan = {}
for S, (s0, s1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    for c in [o for o in O if o.type == 'EMPTY' and o.name.split('_')[0] == S and O.get(o.name + '_whole')]:
      # every walk of the character: the 2nd is _wleg+1.001, the 3rd .002 (exact names missed them)
      for suf in sorted({m.group(1) or '' for m in (re.match(re.escape(c.name) + r'_wleg\+1(\.\d+)?$', o.name) for o in O) if m}):
        W = O.get(c.name + '_whole'); L_ = {q: O.get(c.name + '_wleg' + q + suf) for q in ('+1', '-1')}; bt = O.get(c.name + '_btop')
        if not all(L_.values()) or not bt: continue
        HW = hw_of(c); B, _ = beancard.bean(bt, HW)
        if B is None: continue
        zs = [v.co.z for v in bt.data.vertices]; hemz = min(zs) + (max(zs) - min(zs)) * np.nonzero(B.any(1))[0].min() / B.shape[0]
        T = {}
        for f in range(s0, s1 + 1):
            sc.frame_set(f)
            if any(o.hide_render for o in L_.values()): continue
            T[f] = dict(p={q: pts(o) for q, o in L_.items()}, root=c.matrix_world.translation.copy(),
                        stand=(bt.matrix_world @ Vector((0, 0, hemz))).z - W.matrix_world.translation.z)
        if len(T) < 4: continue
        F = sorted(T); L = max(LEGL * HW, 1.02 * (float(np.median([T[f]['stand'] for f in F])) + .05 * HW))
        still = {q: {f: all((T[f]['p'][q][2] - T[g]['p'][q][2]).length < STILL * HW for g in (f - 1, f + 1) if g in T) for f in F} for q in L_}
        td = Vector((0, 0, 0)); bent = []; low = []; dz = {}
        for i, f in enumerate(F):
            cand = [q for q in L_ if still[q][f]]
            if not cand: cand = [min(L_, key=lambda q: T[f]['p'][q][2].z)]
            g = T[F[min(i + 2, len(F) - 1)]]['root'] - T[F[max(i - 2, 0)]]['root']; g.z = 0
            if g.length > 1e-4: td = g.normalized()
            T[f]['td'] = td.copy()
            q = max(cand, key=lambda q: T[f]['p'][q][2].dot(td)); T[f]['st'] = q      # newest planted foot = the one ahead
            h, k, an = T[f]['p'][q]; dx = math.hypot(h.x - an.x, h.y - an.y)
            ang = knee_angle(T[f]['p'][q]); T[f]['ang'] = ang; H = h.z - an.z
            lo = math.sqrt(max((.8 * L) ** 2, (KMIN * L) ** 2 - dx * dx)); hi = math.sqrt(max((.8 * L) ** 2, (KMAX * L) ** 2 - dx * dx))
            if ang < STMIN: bent.append((f, round(ang)))
            if L - H > LOWMAX * HW + (L - lo): low.append((f, round((L - H) / HW, 2)))
            dz[f] = min(max(H, lo), hi) - H
        sm = {f: float(np.mean([dz[g] for g in range(f - 1, f + 2) if g in dz])) for f in F}
        zz = [T[f]['root'].z for f in F]
        res['rows'][c.name + suf] = dict(walk_f=len(F), leg_hw=round(L / HW, 2), stance_min=round(min(T[f]['ang'] for f in F)), bent=len(bent), low=len(low),
                                   max_shift_hw=round(max(abs(v) for v in sm.values()) / HW, 3))
        if bent: res['faults'].append(dict(kind='STANCE', ch=c.name + suf, what='planted leg bent in %d of %d walk frames (f%d-f%d, worst %d deg; Rick 165-178)' % (len(bent), len(F), bent[0][0], bent[-1][0], min(x[1] for x in bent))))
        if low: res['faults'].append(dict(kind='BOBLOW', ch=c.name + suf, what='body sinks in %d walk frames (f%d-f%d)' % (len(low), low[0][0], low[-1][0])))
        if bent or low: plan[(c.name, suf)] = (T, sm, L, HW)
print('WALKSTANCE %s %d walkers | faults %d' % ('OK' if not res['faults'] else 'FAIL', len(res['rows']), len(res['faults'])))
for x in res['faults']: print('  ', x['kind'], x['ch'], x['what'])
json.dump(res, open(OUTJ, 'w'), indent=1)
if FIX:
    for (cn, suf), (T, sm, L, HW) in plan.items():
        W = O[cn + '_whole']; ws = W.parent.matrix_world.to_scale().z if W.parent else 1.0
        if not W.animation_data: W.animation_data_create()
        A = W.animation_data.action or bpy.data.actions.new(W.name + 'Action'); W.animation_data.action = A
        fc = A.fcurves.find('location', index=2); F = sorted(T); ev = range(F[0] - 1, F[-1] + 2)
        base = {f: fc.evaluate(f) if fc and len(fc.keyframe_points) else W.location.z for f in ev}
        fc = fc or A.fcurves.new('location', index=2)
        for f in ev: fc.keyframe_points.insert(f, base[f] + sm.get(f, 0.0) / ws, options={'FAST'}).interpolation = 'LINEAR'
        fc.update()
        for f in F:
            for q in ('+1', '-1'):
                o = O[cn + '_wleg' + q + suf]; h, k, an = T[f]['p'][q]; h = h + Vector((0, 0, sm[f])); td = T[f]['td']
                v = an - h; d = v.length; mid = h + v * .5; vn = v.normalized(); fw = td - vn * td.dot(vn)
                fw = fw.normalized() if fw.length > 1e-5 else td
                Lq = min(L, d / .985) if q == T[f]['st'] else L      # the planted leg stays >= 160 deg (the noodle gives a few %)
                bow = math.sqrt(max(0.0, (Lq / 2) ** 2 - (d / 2) ** 2)) if d < Lq else 0.0
                kn = mid + fw * max(bow, .03 * L); kc = kn * 2 - (h + an) * .5
                iv = o.matrix_world.inverted()
                for i, P in ((0, h), (1, kc)):
                    p = o.data.splines[0].points[i]; l = iv @ P; p.co = (l.x, l.y, l.z, 1); p.keyframe_insert('co', frame=f)
        print('WALKSTANCE_FIX', cn + suf, 'body height follows the straight stance leg, max shift %.3f HW on %d frames' % (max(abs(v) for v in sm.values()) / HW, len(F)))
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('WALKSTANCE_FIX_OK', FIX)
