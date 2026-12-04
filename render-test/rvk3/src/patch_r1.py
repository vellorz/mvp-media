# patch the built rvk3 blend (b1): room N back window was cut at world x 1.9 (room() 'along' is world x) -> a 600 m wall through sets W/G/D.
# blender -b b1.blend -P patch_r1.py -- OUT.blend
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]
NX = 600
for o in bpy.data.objects:
    if o.name.startswith('r600_back_') and o.name not in ('r600_back_b',):
        o.location.x += NX
b = bpy.data.objects['r600_back_b']
def span(o, x0, x1):
    d = o.dimensions.copy(); o.location.x = (x0 + x1) / 2; o.dimensions = (x1 - x0, d.y, d.z)
a = b.copy(); a.data = b.data.copy(); a.name = 'r600_back_a'
for c in b.users_collection: c.objects.link(a)
span(b, NX + 2.6, NX + 3.5); span(a, NX - 3.5, NX + 1.2)
bpy.context.view_layer.update()
for o in (a, b): print('PATCH', o.name, [round(v, 2) for v in o.location], [round(v, 2) for v in o.dimensions])
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
print('PATCH_R1_OK')
