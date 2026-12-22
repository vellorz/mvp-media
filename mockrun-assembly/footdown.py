"""footdown.py: close small foot gaps left by kneefix (contactcheck FLOAT) and lift feet that dip into the floor (SINK). Run right after kneefix --fix.
  bpyrun.py -- X.blend footdown.py [MAXGAP m, default .06]
The lowest walking foot of each on-screen character is stretched down to the ground (hip fixed, foot moved fully), so the body does not jitter."""
import bpy, sys, os
from mathutils import Vector
MAXG = float(sys.argv[-1]) if sys.argv[-1].replace('.', '').isdigit() else .06
src = open(os.environ.get('CONTACTCHECK', '/home/user/w/40i0lc/rick-pop/contactcheck.py')).read()
sys.argv = ['x', '--']; exec(src[src.index('import'):src.index('fails=[]')] if src.index('import') < src.index('fails=[]') else '')
O = bpy.data.objects; n = 0; edits = []
for F in range(s.frame_start, s.frame_end + 1):
    s.frame_set(F); dg = bpy.context.evaluated_depsgraph_get()
    for r in roots:
        R = r.name
        if not onscreen(R): continue
        c = []
        for sd in ('+1', '-1'):
            w = O.get(R + '_wleg' + sd)
            if not w or w.hide_render: continue
            fw = O.get(R + '_wleg' + sd + 'F'); pts = [w.matrix_world @ Vector(p.co[:3]) for p in w.data.splines[0].points]
            if fw and not fw.hide_render: pts += [fw.matrix_world @ Vector(p.co[:3]) for p in fw.data.splines[0].points]
            lo = min(pts, key=lambda p: p.z); g = ground(dg, lo, R)
            if g: c.append((lo.z - g[0].z, sd))
        if c and .015 < min(c)[0] < MAXG: edits.append((F, R, min(c)[1], min(c)[0] - .004))
        for g_, sd in c:                                  # a sunk foot (contactcheck SINK) comes up, knee and hip stay
            if -MAXG < g_ < -.006: edits.append((F, R, sd, g_ - .002))
for F, R, sd, d in edits:
    s.frame_set(F)
    w = O[R + '_wleg' + sd]; P = [Vector(p.co[:3]) for p in w.data.splines[0].points]
    zs = [(w.matrix_world @ p).z for p in P]; hi, lo = max(zs), min(zs)
    for nm in (R + '_wleg' + sd, R + '_wleg' + sd + 'F'):
        o = O.get(nm)
        if not o or o.hide_render: continue
        inv = o.matrix_world.inverted()
        for i, p in enumerate(o.data.splines[0].points):
            q = o.matrix_world @ Vector(p.co[:3]); k = 1.0 if nm.endswith('F') else min(1, max(0, (hi - q.z) / (hi - lo)))
            v = inv @ (q - Vector((0, 0, d * k))); path = 'splines[0].points[%d].co' % i
            act = o.data.animation_data.action
            for ax in range(3):
                fc = act.fcurves.find(path, index=ax)
                if fc: fc.keyframe_points.insert(F, v[ax], options={'FAST'}).interpolation = 'LINEAR'
    n += 1; print('FOOTDOWN', R, sd, 'f', F, 'gap %.3f' % (d + .004))
for a in bpy.data.actions:
    for fc in a.fcurves: fc.update()
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('FOOTDOWN_OK', n)
