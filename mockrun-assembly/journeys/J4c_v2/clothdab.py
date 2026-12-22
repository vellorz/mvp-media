"""clothdab.py -- OUT.blend : where the cloth sits in the shop man's hand, from the moment he takes it out until it lands.
He holds it by its inner top corner, beside the forearm, not across it. While he wipes his brow (f1311-1331) it is bunched up at his temple, so both eyes stay visible.
Uses delta keys only, so the hold on the hand and the drop at f1338 are untouched. Run after j4c_act.py; a second run replaces the first."""
import bpy, sys
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]
HANG, DAB, SIZE = Vector((.066, 0, -.055)), Vector((.038, 0, .015)), .62          # metres to screen right and up, share of the full size
IN0, IN1, OUT0, OUT1, TAKE, DROP, LAND = 1306, 1311, 1331, 1336, 1297, 1338, 1350
sc = bpy.context.scene; c = bpy.data.objects['J4_cloth_S18']
def ease(a, b, f): t = min(1, max(0, (f - a) / (b - a))); return t * t * (3 - 2 * t)
for fc in list(c.animation_data.action.fcurves):
    if fc.data_path.startswith('delta_'): c.animation_data.action.fcurves.remove(fc)
c.delta_location, c.delta_scale = (0, 0, 0), (1, 1, 1); keys = {}
for f in range(TAKE, sc.frame_end + 1):
    sc.frame_set(f); bpy.context.view_layer.update()
    right = sc.camera.matrix_world.to_3x3() @ Vector((1, 0, 0)); right.z = 0; right.normalize()
    w = ease(IN0, IN1, f) * (1 - ease(OUT0, OUT1, f)); s = HANG.lerp(DAB, w); up = s.z * (1 - ease(DROP, LAND, f))
    space = (c.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world @ c.matrix_basis.inverted()).to_3x3()          # hand space while held, world space after the drop
    keys[f] = (space.inverted() @ (right * s.x + Vector((0, 0, up))), 1 + (SIZE - 1) * w)
for f, (v, k) in keys.items():
    c.delta_location = v; c.delta_scale = (k,) * 3
    c.keyframe_insert('delta_location', frame=f); c.keyframe_insert('delta_scale', frame=f)
for fc in c.animation_data.action.fcurves:
    if fc.data_path.startswith('delta_'):
        for p in fc.keyframe_points: p.interpolation = 'LINEAR' if p.co.x != DROP - 1 else 'CONSTANT'
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('CLOTHDAB_OK', len(keys), 'keys')
