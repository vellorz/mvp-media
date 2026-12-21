"""armfront.py (J1): an arm that works in front of the body must be drawn in front of it. When a hand is pulled toward the camera, the
elbow controls (_b3, _b3b) swing back behind the torso card and the arm vanishes, leaving a loose mitten. On the listed frames both
controls are moved along the view ray (same place on screen) to at least GAP m in front of the torso card.
  bpyrun.py -- X.blend armfront.py OUT.blend CHAR:SIDE:F0-F1 [...]"""
import bpy, sys, re
from mathutils import Vector
a = [x for x in sys.argv[1:] if not x.endswith('.py') and x != '--']; OUT = [x for x in a if x.endswith('.blend')][-1]
sc = bpy.context.scene; O = bpy.data.objects; GAP = .022; n = 0
for job in [x for x in a if re.fullmatch(r'\w+:-?1:\d+-\d+', x)]:
    ch, sd, r = job.split(':'); f0, f1 = map(int, r.split('-'))
    for f in range(f0, f1 + 1):
        sc.frame_set(f); C = sc.camera.matrix_world; o = C.translation; d = C.to_3x3() @ Vector((0, 0, -1))
        T = (O[ch + '_btop'].matrix_world.translation - o).dot(d)
        for k in ('_b3', '_b3b'):
            h = O[ch + k + sd]; w = h.matrix_world.translation.copy(); z = (w - o).dot(d)
            nw = o + (w - o) * ((T - GAP) / z) if z > T - GAP else w
            h.location = (h.parent.matrix_world @ h.matrix_parent_inverse).inverted() @ nw; n += nw is not w
            h.keyframe_insert('location', frame=f)
        for k in ('_b3', '_b3b'):
            for fc in O[ch + k + sd].animation_data.action.fcurves:
                if fc.data_path == 'location':
                    for kp in fc.keyframe_points:
                        if kp.co[0] == f: kp.interpolation = 'LINEAR'
print('ARMFRONT_OK', n, 'controls brought in front'); bpy.ops.wm.save_as_mainfile(filepath=OUT)
