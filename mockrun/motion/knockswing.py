"""knockswing.py (track M, draft fault "the knocking arm barely moves", Dec 22). The knock moved the fist .04 head widths; nobody sees that.
Contacts of kind "knock" ({char, hand, grab, world}) give the hits. On each hit the fist is ON the hit point; between hits it swings back
SWING head widths toward the body and RISE up, fast forward and slower back; a bigger wind-up comes 5 f before the first hit; it leaves over 8 f.
Swing size is set by eye, not measured on Rick; the hits stay on the sound frames. Checks first:
  WEAK  the fist travels less than MIN head widths on screen between two hits      OFF  the fist is not at the hit point on a hit frame
  python bpyrun.py -- X.blend knockswing.py CONTACTS.json OUT.json [--fix OUT.blend]   env SWING .38 RISE .14 MIN .2       Run BEFORE armpose.
"""
import bpy, sys, os, json
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; CJ, OUTJ = a[:2]; FIX = a[a.index('--fix') + 1] if '--fix' in a else None
E = os.environ.get; SW, RI, MIN = float(E('SWING', .38)), float(E('RISE', .14)), float(E('MIN', .2)); O = bpy.data.objects; sc = bpy.context.scene
ev = json.load(open(CJ)); ev = ev.get('events', ev) if isinstance(ev, dict) else ev; G = {}
for e in ev:
    if e.get('kind') == 'knock': G.setdefault((e['char'], e['hand'], e['shot']), []).append((e['grab'], e.get('world')))
rep = []
for (c, h, S), hits in G.items():
    hits.sort(); o = O['%s_%s' % (c, h)]; cam = O.get('cam_' + S) or sc.camera; face = next(x for x in O[c].children_recursive if '_d_' in x.name and x.type == 'MESH'); HW = face.dimensions.x * 810 / 1024
    fr = [f for f, _ in hits]; pos = {}
    for f in range(fr[0] - 6, fr[-1] + 10):
        sc.frame_set(f); m = (O.get('cam_' + S) or sc.camera).matrix_world.to_3x3(); R, U = m.col[0].normalized(), m.col[1].normalized(); L = O[c + '_lean'].matrix_world.translation.copy(); pos[f] = (o.matrix_world.translation.copy(), R, U, L)
    scr = lambda f, p: Vector((p.dot(pos[f][1]), p.dot(pos[f][2])))
    tr = [max((scr(p, pos[f][0]) - scr(p, pos[p][0])).length for f in range(p, q + 1)) / HW for p, q in zip(fr, fr[1:])]
    off = [round((scr(f, pos[f][0]) - scr(f, Vector(w))).length / HW, 2) for f, w in hits if w]
    r = dict(char=c, hits=fr, travel_hw=[round(t, 2) for t in tr], off_hw=off, result='FAIL' if (tr and min(tr) < MIN) or (off and max(off) > .25) else 'OK'); rep.append(r); print('  KNOCK', r)
    if FIX:
        W = {f: Vector(w) if w else pos[f][0].copy() for f, w in hits}; K = {}
        def back(f, w, k): _, R, U, L = pos[f]; s = 1 if (w - L).dot(R) > 0 else -1; return w - R * s * SW * HW * k + U * RI * HW * k
        for f in range(fr[0] - 6, fr[0]):                       # wind-up: out of the old place, back 1.3 swings at 3 f before the hit
            t = f - fr[0]; b = back(f, W[fr[0]], 1.3); q = max(0, min(1, (t + 7) / 4)); K[f] = pos[f][0].lerp(b, q * q * (3 - 2 * q)) if t <= -3 else b.lerp(W[fr[0]], ((t + 3) / 3) ** 1.6)
        for p, q_ in zip(fr, fr[1:]):
            n = q_ - p
            for f in range(p, q_):
                t = (f - p) / n; k = (t / .55) ** .7 if t < .55 else 1 - ((t - .55) / .45) ** 1.6; K[f] = back(f, W[p].lerp(W[q_], t), max(0, k))
        z = fr[-1]; K[z] = W[z]
        for f in range(z + 1, z + 10): t = (f - z) / 9; t = t * t * (3 - 2 * t); K[f] = W[z].lerp(pos[f][0], t) if f in pos else None
        act = o.animation_data.action; loc = {}
        for f, P in K.items():
            sc.frame_set(f); pm = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None; loc[f] = pm.inverted() @ P if pm else P
        for i in range(3):
            fc = act.fcurves.find('location', index=i) or act.fcurves.new('location', index=i); ed = {f: fc.evaluate(f) for f in (min(K) - 1, max(K) + 1)}
            for f, v in {**ed, **{f: loc[f][i] for f in loc}}.items(): kp = fc.keyframe_points.insert(f, v, options={'FAST'}); kp.interpolation = 'LINEAR'
            fc.update()
bad = sum(r['result'] == 'FAIL' for r in rep); print('KNOCKSWING', 'FAIL' if bad else 'OK' if rep else 'NO KNOCKS', len(rep)); json.dump(rep, open(OUTJ, 'w'), indent=1)
if FIX: sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX)
