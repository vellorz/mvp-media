"""clothdab.py -- OUT.blend : while the shop man wipes his brow (f1311-1331) the cloth is bunched up and sits at his temple, so both eyes stay visible.
Uses delta keys only, so the hold on the hand and the drop at f1338 are untouched. Run after j4c_act.py."""
import bpy, sys
from mathutils import Vector, Matrix
OUT = sys.argv[sys.argv.index('--') + 1]
SHIFT, SIZE = Vector((.05, 0, .02)), .62          # metres to screen right and up, share of the full size
IN0, IN1, OUT0, OUT1 = 1306, 1311, 1331, 1336
sc = bpy.context.scene; c = bpy.data.objects['J4_cloth_S18']
def shift_at(f):
    """the world shift written in the space the cloth's own location is in"""
    sc.frame_set(f); bpy.context.view_layer.update()
    d = c.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world @ c.matrix_basis.inverted()
    cam = sc.camera.matrix_world.to_3x3(); right = cam @ Vector((1, 0, 0)); right.z = 0; right.normalize()
    return d.to_3x3().inverted() @ (right * SHIFT.x + Vector((0, 0, 1)) * SHIFT.z)
want = {f: shift_at(f) for f in range(IN1, OUT0 + 1, 2)}
for f in (IN0, OUT1):
    c.delta_location = (0, 0, 0); c.delta_scale = (1, 1, 1)
    c.keyframe_insert('delta_location', frame=f); c.keyframe_insert('delta_scale', frame=f)
for f, v in want.items():
    c.delta_location = v; c.delta_scale = (SIZE,) * 3
    c.keyframe_insert('delta_location', frame=f); c.keyframe_insert('delta_scale', frame=f)
sc.frame_set(IN1); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('CLOTHDAB_OK', len(want), 'keys')
