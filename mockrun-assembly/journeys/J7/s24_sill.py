"""S24, after s24cam: the oven sill's corner came up through the tilted tray from f1852; it sinks 4.5 cm behind the tray."""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; o = bpy.data.objects['S2_oven_sill']
for i, f in enumerate(range(1849, 1857)):
    u = i / 7; o.delta_location = (0, 0, -.045 * u * u * (3 - 2 * u)); o.keyframe_insert('delta_location', frame=f)
bpy.ops.wm.save_as_mainfile(filepath=a[0])
bpy.context.scene.frame_set(1866); print('SILL_OK', o.matrix_world.translation.z, [c.name for c in o.children], o.dimensions[:])
