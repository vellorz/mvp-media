"""hipsocket.py (J4, owner Dec 22 20:47Z, man in green 0:34: "the sockets from where the legs come out don't often stay consistent"): the top of a leg is ALWAYS behind the coat.
A walking leg is a round tube whose top end lay on the plane of the body card, half in front of it; its end showed as a black stub on the coat for some frames (S13 f1010-1024) and
vanished when the standing legs, which lie behind the coat, took over. Here the hip end of every walking leg goes BACK metres behind the body card, along the line of sight, so the picture
of the leg does not move.
  bpyrun.py -- X.blend hipsocket.py OUT.blend | x --check        SOCKET = a visible leg top nearer to the camera than the body card, per person and frame"""
import bpy, sys, re, numpy as np
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; CHECK = '--check' in A; BACK = .036; UP = .035      # J1: leg top also a little further up into the coat, its flat end peeped out at the edge when he leans (f411)
def hid(o):
    c = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
    return (lambda f: c.evaluate(f) > .5) if c else (lambda f, v=o.hide_render: v)
bad = {}; new = {}
P = {}
for r in [o for o in O if o.get('chr') == o.name]:
    T = [(o, hid(o)) for o in O if re.fullmatch(re.escape(r.name) + r'_btop(_y[+-]\d+)?', o.name)]
    W = [(o, hid(o)) for o in O if o.type == 'CURVE' and re.match(re.escape(r.name) + r'_(?:w|act)leg[+-]1(\.\d+)?$', o.name)]; C = [(o, hid(o)) for o in O if re.fullmatch(re.escape(r.name) + r'_body_blegs(_st\d+)?', o.name)]
    if T and (W or C): P[r.name] = (T, W, C)
for f in range(sc.frame_start, sc.frame_end + 1):
    sc.frame_set(f); cam = sc.camera.matrix_world.translation; dg = bpy.context.evaluated_depsgraph_get()
    for n, (T, W, C) in P.items():
        t = next((o for o, h in T if not h(f)), None)
        if not t: continue
        M = t.matrix_world; MI = M.inverted(); s = M.to_scale().y or 1; sg = -1 if (MI @ cam).y < 0 else 1      # camera side of the card
        cl = MI @ cam
        for o, h in W:
            if h(f): continue
            pts = [o.matrix_world @ Vector(p.co[:3]) for p in o.data.splines[0].points]; i = max((0, len(pts) - 1), key=lambda k: pts[k].z); q = MI @ pts[i]; y = -sg * q.y * s      # metres behind the card
            if y - o.data.bevel_depth < .002: bad.setdefault(n, set()).add(f)
            if not CHECK and y < BACK:
                q.z += UP / s; q.x *= .92; k = (-sg * BACK / s - cl.y) / (q.y - cl.y); w = o.matrix_world.inverted() @ (M @ (cl + (q - cl) * k)); new.setdefault(o.name, {})[f] = (i, w)
        for o, h in C:
            if h(f): continue
            y = max(-sg * (MI @ (o.matrix_world @ v.co)).y * s for v in o.data.vertices)
            if y < .002: bad.setdefault(n, set()).add(f)
for n, F in bad.items(): F = sorted(F); print('   SOCKET', n, len(F), 'frames f%d-%d leg tops in front of the coat' % (F[0], F[-1]))
if CHECK: print('HIPSOCKET', 'FAIL' if bad else 'OK', len(P), 'people', len(bad), 'with faults'); sys.exit(0)
for n, K in new.items():
    ac = O[n].data.animation_data.action; F0 = {}
    for f, (i, w) in K.items():
        for a in range(3):
            c = F0.setdefault((i, a), ac.fcurves.find('splines[0].points[%d].co' % i, index=a)); k = c.keyframe_points.insert(f, w[a], options={'FAST'}); k.interpolation = 'LINEAR'
    for c in F0.values(): c.update()
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('HIPSOCKET_OK', len(new), 'legs')
