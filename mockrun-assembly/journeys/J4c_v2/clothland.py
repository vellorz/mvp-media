"""clothland.py IN OUT -- the cloth lies down on the pavement, 10 cm further from the kerb than before (f1344-1356; its edge was 36 mm inside the kerb stone)."""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); o = bpy.data.objects['J4_cloth_S18']; s = bpy.context.scene; v = {}
print('PAR', o.parent and o.parent.name)
for f in range(1343, 1357):
    s.frame_set(f); v[f] = o.matrix_world.copy()
for f, m in v.items():
    t = min(1, (f - 1343) / 9); m.translation.y += .10 * t; m.translation.z += .012 * t; s.frame_set(f); w = o.matrix_world.copy(); d = o.delta_location.copy()
    p = o.parent.matrix_world.to_3x3() if o.parent else None; q = m.translation - w.translation
    if o.parent: q = (p @ o.matrix_parent_inverse.to_3x3()).inverted() @ q
    o.delta_location = d + q; o.keyframe_insert('delta_location', frame=f)
s.frame_set(1356); print('MOVED', [round(x, 3) for x in o.matrix_world.translation], [round(x, 3) for x in v[1356].translation]); bpy.ops.wm.save_as_mainfile(filepath=a[1])
