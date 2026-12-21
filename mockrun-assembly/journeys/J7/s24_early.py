"""s24_early.py: bring the crash zoom on the tray forward (K note 2). Camera channels at frame f take the value of f+SH,
held on the tray until the original frame HOLD, then the shot's own end move plays.
  bpyrun.py -- X.blend s24_early.py OUT.blend [SHIFT HOLD FIRST]"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]; SH = int(a[1]) if len(a) > 1 else 18
HOLD = int(a[2]) if len(a) > 2 else 1870; F0 = int(a[3]) if len(a) > 3 else 1830
sc = bpy.context.scene; cam = sc.camera
P = [(cam, 'location'), (cam, 'rotation_euler'), (cam, 'delta_location'), (cam, 'delta_rotation_euler'), (cam.data, 'lens'), (cam.data, 'shift_x'), (cam.data, 'shift_y')]
V = {}
for f in range(F0, HOLD + 1):
    sc.frame_set(min(f + SH, HOLD)); V[f] = [(x[:] if hasattr(x, '__len__') else x) for x in (getattr(o, p) for o, p in P)]
for f, vs in V.items():
    for (o, p), v in zip(P, vs): setattr(o, p, v); o.keyframe_insert(p, frame=f)
sc.cycles.transparent_max_bounces = 48
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('EARLY_OK', SH, HOLD)
