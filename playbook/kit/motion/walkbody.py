"""walkbody.py (track M, owner Dec 22 02:31Z): the whole body works on a walk.
PUSH ("the force should drive through the legs, so the legs should be braced behind them"): on a walk that overlaps a contact of kind "push" all
     footprints move BACK head widths behind the hips along the push, legs nearly straight, the body leans LEAN degrees into it.
     Check BRACE: middle of the two feet must be behind the hips on >= 80 % of the push frames.
SWING ("the arm floats in a fixed position. Make it move naturally as they walk"): a hand without a job swings against the leg of its own side.
     Check STIFFARM: free visible arm whose hand moves < MINSW head widths along the walk, over a walk of >= 14 frames.
Rick: walking arms may stay still (13 of 19 read); the owner asked for the swing here, so it is his call, size by eye.
Run after kneefix, before walkjoin and armpose (armpose keeps the swing: the windows go into scene["swing"]).
  python bpyrun.py -- X.blend walkbody.py CONTACTS.json OUT.json [--fix OUT.blend]     env BACK .55 LEAN 13 SWING .5 MINSW .2
"""
import bpy, sys, os, re, json, math
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]; CJ, OUTJ = a[:2]; FIX = a[a.index('--fix') + 1] if '--fix' in a else None
E = os.environ.get; BACK, LEAN, SW, MINSW = float(E('BACK', .55)), float(E('LEAN', 13)), float(E('SWING', .5)), float(E('MINSW', .2)); O = bpy.data.objects; sc = bpy.context.scene
ev = json.load(open(CJ)); ev = ev.get('events', ev) if isinstance(ev, dict) else ev; TORSO = re.compile(r'_btop(_y([+-]\d+))?$')
def ease(q): q = max(0., min(1., q)); return q * q * (3 - 2 * q)
def keys(o, path, i, d):
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
    fc = ad.action.fcurves.find(path, index=i); st = getattr(o, path)[i]; ed = {f: fc.evaluate(f) if fc and len(fc.keyframe_points) else st for f in (min(d) - 1, max(d) + 1)}; fc = fc or ad.action.fcurves.new(path, index=i)
    for f, v in {**ed, **d}.items(): k = fc.keyframe_points.insert(f, v, options={'FAST'}); k.interpolation = 'LINEAR'
    fc.update()
W = {}
for o in O:
    m = re.match(r'(.*)_wleg([+-]1)(\.\d+)?$', o.name)
    if m and o.type == 'CURVE': W.setdefault((m.group(1), m.group(3) or ''), {})[m.group(2)] = (o, O.get(m.group(1) + '_wleg' + m.group(2) + 'F' + (m.group(3) or '')))
rep, plan = [], []; shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
for (ch, suf), legs in sorted(W.items()):
    c = O.get(ch); o0 = legs['+1'][0]
    if not c or len(legs) != 2: continue
    fc = o0.animation_data.action.fcurves.find('hide_render') if o0.animation_data and o0.animation_data.action else None
    if not fc: continue
    F = [f for f in range(sc.frame_start, sc.frame_end + 1) if fc.evaluate(f) < .5]
    if len(F) < 6: continue
    face = next(x for x in c.children_recursive if '_d_' in x.name and x.type == 'MESH'); HW = face.dimensions.x * 810 / 1024; lean = O[ch + '_lean']; T = {}
    tor = [x for x in c.children_recursive if x.type == 'MESH' and TORSO.search(x.name)]
    for f in F:
        sc.frame_set(f); tv = next((x for x in tor if not x.hide_render), None); y = int(TORSO.search(tv.name).group(2) or 0) if tv else 0; cam = sc.camera
        T[f] = dict(root=c.matrix_world.translation.copy(), lean=lean.matrix_world.copy(), leg={s: ([o.matrix_world @ p.co.xyz for p in o.data.splines[0].points], [fo.matrix_world @ p.co.xyz for p in fo.data.splines[0].points]) for s, (o, fo) in legs.items()},
                    y=y, h={s: O['%s_h3%s' % (ch, s)].matrix_world.translation.copy() for s in ('1', '-1')}, vis={s: not O['%s_n3%s' % (ch, s)].hide_render for s in ('1', '-1')}, ap={s: O['%s_ap%s' % (ch, s)].matrix_world.translation.copy() for s in ('1', '-1')}, z=cam.matrix_world.to_3x3().col[2].normalized())
    dirs = {}
    for i, f in enumerate(F):
        g = T[F[min(i + 4, len(F) - 1)]]['root'] - T[F[max(i - 4, 0)]]['root']; g.z = 0; dirs[f] = g.normalized() if g.length > .01 else (dirs.get(F[i - 1]) if i else None)
    known = [f for f in F if dirs[f]]
    if not known: continue
    for f in F: dirs[f] = dirs[f] or dirs[min(known, key=lambda g: abs(g - f))]
    job = lambda s, f: any(e.get('char') == ch and 'grab' in e and e.get('hand') == 'h3' + s and e['grab'] - 6 <= f <= e['release'] + 8 for e in ev)
    push = [f for f in F if any(e.get('char') == ch and e.get('kind') == 'push' and e['grab'] - 6 <= f <= e['release'] + 2 for e in ev)]
    r = dict(walk=ch + suf, f=[F[0], F[-1]])
    if len(push) >= 8:
        behind = [(((T[f]['leg']['+1'][0][2] + T[f]['leg']['-1'][0][2]) / 2 - T[f]['root']).dot(dirs[f])) / HW for f in push]; ok = sum(v < 0 for v in behind) / len(behind); r['push_feet_ahead_hw'] = round(sum(behind) / len(behind), 2); r['BRACE'] = 'OK' if ok >= .8 else 'FAIL'
    for s in ('1', '-1'):
        free = [f for f in F if T[f]['vis'][s] and not job(s, f) and not (22 <= abs(T[f]['y']) <= 105 and s == ('1' if T[f]['y'] > 0 else '-1'))]
        if len(free) >= 14:
            v = [(T[f]['h'][s] - T[f]['ap'][s]).dot(dirs[f]) / HW for f in free]; l = [-(T[f]['leg']['+1' if s == '1' else '-1'][0][2] - T[f]['root']).dot(dirs[f]) / HW for f in free]
            mv, ml = sum(v) / len(v), sum(l) / len(l); b = sum((x - mv) * (y - ml) for x, y in zip(v, l)) / (sum((y - ml) ** 2 for y in l) + 1e-9); sw = b * (max(l) - min(l))      # only the part of the hand's path that goes against the leg counts, not a slow drift
            r['swing' + s] = round(sw, 2); r['STIFFARM' + s] = 'OK' if sw >= MINSW else 'FAIL'
    rep.append(r); plan.append((ch, suf, legs, F, T, dirs, HW, push, job))
bad = [r for r in rep if 'FAIL' in r.values()]
print('WALKBODY', 'FAIL' if bad else 'OK' if rep else 'NO WALKS', len(rep), 'walks')
for r in rep: print('  ', r)
json.dump(rep, open(OUTJ, 'w'), indent=1)
if FIX:
    swing = json.loads(sc.get('swing', '[]'))
    for (ch, suf, legs, F, T, dirs, HW, push, job), r in zip(plan, rep):
        lean = O[ch + '_lean']
        if push and r.get('BRACE') == 'FAIL':
            off = BACK + max(0., r['push_feet_ahead_hw']); rot = {}
            for f in F:
                sc.frame_set(f); d = dirs[f]; k = ease((f - F[0] + 1) / 6) * ease((F[-1] - f + 1) / 5); z = T[f]['z']; x = d - z * d.dot(z); ax = Vector((0, 0, 1)).cross(x).normalized(); R_ = Matrix.Rotation(math.radians(LEAN) * k, 3, ax)
                M = lean.matrix_world.copy(); N = Matrix.LocRotScale(M.translation, (R_ @ M.to_3x3()).to_quaternion(), M.to_scale()); loc = (lean.parent.matrix_world @ lean.matrix_parent_inverse).inverted() @ N; rot[f] = loc.to_euler('XYZ', lean.rotation_euler)
                for s, (o, fo) in legs.items():
                    p, q = T[f]['leg'][s]; hip, an, toe = p[0], p[2] - d * off * HW, q[1] - d * off * HW; heel = q[0] - d * off * HW; v = an - hip; L = 1.27 * HW
                    if v.length > L: sh = v.length - L; an = an + d * min(sh * 1.4, .3 * HW) if (hip - an).dot(d) > 0 else an; heel += an - (p[2] - d * off * HW); toe += an - (p[2] - d * off * HW); v = an - hip
                    n = v.normalized(); fw = d - n * d.dot(n); fw = fw.normalized() if fw.length > 1e-5 else d; bow = min(math.sqrt(max(0., (1.2 * HW / 2) ** 2 - (v.length / 2) ** 2)), .11 * HW); kn = (hip + an) / 2 + fw * bow; w = o.data.splines[0].points[1].co.w; kc = (kn * (2 + 2 * w) - (hip + an)) / (2 * w)
                    for ob, i, P, ww in ((o, 1, kc, w), (o, 2, an, 1.), (fo, 0, heel, 1.), (fo, 1, toe, 1.)): l = ob.matrix_world.inverted() @ P; t = ob.data.splines[0].points[i]; t.co = (l.x, l.y, l.z, ww); t.keyframe_insert('co', frame=f)
            for i in range(3): keys(lean, 'rotation_euler', i, {f: rot[f][i] for f in F})
            print('WALKBODY_FIX', ch + suf, 'push: feet %.2f HW back, lean %d deg' % (off, LEAN))
        for s in ('1', '-1'):
            if r.get('STIFFARM' + s) != 'FAIL': continue
            fr = [f for f in F if not job(s, f)]; D = {}; h = O['%s_h3%s' % (ch, s)]; bs = [O['%s_%s%s' % (ch, n, s)] for n in ('b3', 'b3b')]; am = {}
            for f in fr: am[f] = max(-1., min(1., (T[f]['leg']['+1' if s == '1' else '-1'][0][2] - T[f]['root']).dot(dirs[f]) / (.42 * HW)))
            sm = {f: sum(am[g] * math.exp(-(g - f) ** 2 / 6) for g in range(f - 5, f + 6) if g in am) / sum(math.exp(-(g - f) ** 2 / 6) for g in range(f - 5, f + 6) if g in am) for f in fr}
            rl = {f: (T[f]['h'][s] - T[f]['ap'][s]).dot(dirs[f]) for f in fr}; base = {f: sum(rl[g] * math.exp(-(g - f) ** 2 / 288) for g in fr) / sum(math.exp(-(g - f) ** 2 / 288) for g in fr) for f in fr}      # old wobble out, swing in
            for f in fr:
                sc.frame_set(f); k = ease(min(f - fr[0] + 1, fr[-1] - f + 1) / 5); q = -sm[f] * SW * HW * k; dw = dirs[f] * (q + (base[f] - rl[f]) * k) + Vector((0, 0, .35 * q * q / HW))
                for o, w in ((h, 1.), (bs[1], .6), (bs[0], .25)):
                    pm = (o.parent.matrix_world @ o.matrix_parent_inverse).to_3x3().inverted(); l = o.location + pm @ (dw * w)
                    for i in range(3): D.setdefault((o, i), {})[f] = l[i]
            for (o, i), d in D.items(): keys(o, 'location', i, d)
            swing.append([ch, s, fr[0], fr[-1]]); print('WALKBODY_FIX', ch + suf, 'arm', s, 'swings on f%d-%d' % (fr[0], fr[-1]))
    sc['swing'] = json.dumps(swing); sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX)
