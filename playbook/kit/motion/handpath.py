"""handpath.py (track M, draft fault 14, Dec 22): one smooth reach for a hand and what it carries.
A turn of the body (card swap) moves a hand that hangs on it by up to .2 m in one frame, so the key jumped from the belly to the lock.
Between two frames the hand target now travels in the world on one eased path with a small lift, whatever the body does under it.
Rick's hand moves take 5-12 f (Q21): longer or shorter windows are reported. Run BEFORE armpose.
  python bpyrun.py -- X.blend handpath.py OUT.blend --move S01_soldier:h31:52-64[:LIFT_HW][,...]
"""
import bpy, sys
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]; O = bpy.data.objects; sc = bpy.context.scene
for m in a[a.index('--move') + 1].split(','):
    c, h, w, *l = m.split(':'); f0, f1 = map(int, w.split('-')); lift = float(l[0]) if l else .08; o = O['%s_%s' % (c, h)]
    if not 5 <= f1 - f0 <= 12: print('HANDPATH NOTE', m, 'is %d f, Rick 5-12' % (f1 - f0))
    face = next((x for x in O[c].children_recursive if '_d_' in x.name and x.type == 'MESH'), None); HW = face.dimensions.x * 810 / 1024 if face else .43
    sc.frame_set(f0); A = o.matrix_world.translation.copy(); sc.frame_set(f1); B = o.matrix_world.translation.copy(); K = {}; step = 0; prev = A
    for f in range(f0, f1 + 1):
        t = (f - f0) / (f1 - f0); q = t * t * (3 - 2 * t); sc.frame_set(f)
        P = A.lerp(B, q) + Vector((0, 0, lift * HW * 4 * q * (1 - q))); step = max(step, (P - prev).length); prev = P
        pm = (o.parent.matrix_world @ o.matrix_parent_inverse) if o.parent else None; K[f] = pm.inverted() @ P if pm else P
    A_ = o.animation_data.action
    for i in range(3):
        fc = A_.fcurves.find('location', index=i) or A_.fcurves.new('location', index=i)
        ed = {f: fc.evaluate(f) for f in (f0 - 1, f1 + 1)}
        for f, v in {**ed, **{f: K[f][i] for f in K}}.items(): kp = fc.keyframe_points.insert(f, v, options={'FAST'}); kp.interpolation = 'LINEAR'
        fc.update()
    print('HANDPATH', c, h, 'f%d-%d largest step %.2f HW' % (f0, f1, step / HW))
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT)
