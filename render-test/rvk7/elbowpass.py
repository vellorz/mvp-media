# elbowpass (motion thread, Dec 14; v7 audit gap #5 'straight-stick robotic limbs', Rick #04 f300-322 bent-elbow gesture): a raised or
# outstretched arm (shoulder->hand angle from hanging-down > A0..A1 deg) whose noodle mids lie on the straight shoulder-hand line gets a
# soft elbow: mids move toward a VISIBLE bend of SAG (.12) x arm length, in the camera plane, elbow DOWN (or OUTWARD from the body when the arm
# points straight up). Weight eases with the arm angle and with how straight the arm already is, so arms that already bend, hanging
# arms and the hand position are untouched (contact, props, points keep their hand). Probe on the pilot tail: 55 % of arm-frames were
# straight to <5 % of their length. Runs after gestphrase/propkeep/throwfix, before walkarms/handsmooth/headpass.
#   blender -b X.blend -P elbowpass.py -- OUT.blend     env ELBOW=0 off, SAG (.10), A0 (35), A1 (60), SHOTS (all)
import bpy, sys, os, re, json, math
from mathutils import Vector
from mathutils.geometry import intersect_point_line as ipl
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
SAG = float(os.environ.get('SAG', .12)); A0 = math.radians(float(os.environ.get('A0', 35))); A1 = math.radians(float(os.environ.get('A1', 60)))
ONLY = set(filter(None, os.environ.get('SHOTS', '').split(',')))
def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
if os.environ.get('ELBOW', '1') != '0':
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    done = set(); nk = 0; narms = 0
    for S, (a, b) in sorted(shots.items()):
        if ONLY and S not in ONLY: continue
        chars = [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O]
        arms = []
        for ch in chars:
            for sd in ('-1', '1'):
                h, ap, m1, m2 = (O.get(ch + n + sd) for n in ('_h3', '_ap', '_b3', '_b3b'))
                if not (h and ap and m1 and m2): continue
                acts = {o.animation_data.action.name for o in (m1, m2) if o.animation_data and o.animation_data.action}
                if acts & done: continue
                arms.append((ch, sd, h, ap, m1, m2, acts))
        if not arms: continue
        cam = O.get('cam_' + S) or sc.camera; new = {}
        if not cam: print('ELBOW', S, 'no camera: skip'); continue
        for f in range(a, b + 1):
            sc.frame_set(f)
            cm = cam.matrix_world; vd = (cm.to_3x3() @ Vector((0, 0, -1))).normalized()
            for ch, sd, h, ap, m1, m2, acts in arms:
                s0 = ap.matrix_world.translation.copy(); H = h.matrix_world.translation.copy(); dv = H - s0; L = dv.length
                if L < .08: continue
                th = math.acos(max(-1.0, min(1.0, -dv.z / L)))
                wa = ss((th - A0) / (A1 - A0))
                if wa <= 0: continue
                p1 = m1.matrix_world.translation.copy(); p2 = m2.matrix_world.translation.copy()
                perp = dv.cross(vd)
                if perp.length < 1e-5: continue
                perp.normalize()
                C = O[ch].matrix_world.translation
                if abs(perp.z) > .35:
                    if perp.z > 0: perp = -perp          # elbow hangs down
                elif (s0 + perp * .1 - C).length < (s0 - C).length: perp = -perp   # arm points up: elbow out from the body
                # how much the drawn arm already bends ON SCREEN toward perp (depth bends do not read: v7 audit 'stick limbs')
                off = .75 * ((p1 - ipl(p1, s0, H)[0]) + (p2 - ipl(p2, s0, H)[0])) / 2
                dev = off.dot(perp) / L
                w = wa * ss(1.0 - dev / SAG)
                if os.environ.get("EDBG") and f == int(os.environ["EDBG"]): print("EDBG", ch, sd, round(math.degrees(th)), round(dev, 3), round(w, 2), round(L, 3))
                if w < .02: continue
                # n3 is a 4-point endpoint NURBS (cubic Bezier): its middle = (P0 + 3 P1 + 3 P2 + P3) / 8, so mids offset k = SAG*L/.75
                # draw a VISIBLE sagitta of SAG x arm length (Rick #04 f300-322 soft elbow)
                k = SAG * L / .75
                t1 = s0 + dv * .33 + perp * k; t2 = s0 + dv * .67 + perp * k
                for o, p, t in ((m1, p1, t1), (m2, p2, t2)):
                    pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else None
                    wp = p.lerp(t, w)
                    new.setdefault(o.name, {})[f] = (pm.inverted() @ wp) if pm else wp
        for ch, sd, h, ap, m1, m2, acts in arms:
            if m1.name not in new: continue
            narms += 1; done |= acts; fr = sorted(new[m1.name])
            print('ELBOW', S, ch, sd, 'frames', len(fr), fr[0], '-', fr[-1])
            for o in (m1, m2):
                ad = o.animation_data or o.animation_data_create()
                if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
                fcs = [ad.action.fcurves.find('location', index=i) or ad.action.fcurves.new('location', index=i) for i in range(3)]
                # key the untouched neighbours too so the bend eases in/out instead of tweening across the shot
                ks = set(new[o.name]) | {f - 1 for f in new[o.name] if f - 1 >= a} | {f + 1 for f in new[o.name] if f + 1 <= b}
                base = {f: [fc.evaluate(f) for fc in fcs] for f in ks}
                for f in sorted(ks):
                    v = new[o.name].get(f, base[f])
                    for i, fc in enumerate(fcs):
                        kp = _kins(fc, f, v[i], options={'REPLACE', 'FAST'})
                        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, v[i])
                        kp.interpolation = 'LINEAR'; nk += 1
                for fc in fcs: fc.update()
    print('ELBOW arms', narms, 'keys', nk)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ELBOW_OK', OUT)
