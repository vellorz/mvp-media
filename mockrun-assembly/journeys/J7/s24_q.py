"""s24_q.py (review Q104, Q106): hide the middle baker's legs behind the table (only one foot showed under it) and give his head a small fill light of its own.
  bpyrun.py -- X.blend s24_q.py OUT.blend [WATTS]"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; W = float(a[1]) if len(a) > 1 else 9.0
C = 'S24_baker1'   # the middle baker
for n in (C + '_body_blegs', C + '_body_blegs_SHW'):
    o = bpy.data.objects[n]
    if o.animation_data and o.animation_data.action:
        for fc in list(o.animation_data.action.fcurves):
            if fc.data_path in ('hide_render', 'hide_viewport'): o.animation_data.action.fcurves.remove(fc)
    o.hide_render = True
ld = bpy.data.lights.new('S24_baker1_fill', 'AREA'); ld.energy = W; ld.size = .8; ld.color = (1, .95, .88); ld.use_shadow = False
L = bpy.data.objects.new('S24_baker1_fill', ld); bpy.context.scene.collection.objects.link(L)
from mathutils import Vector
L.location = (199.3, 2.0, 1.45); L.rotation_euler = (Vector(bpy.data.objects[C + '_head'].matrix_world.translation) - Vector(L.location)).to_track_quat('-Z', 'Y').to_euler()
c = bpy.data.collections.new('S24_only_baker1'); L.light_linking.receiver_collection = c
for o in bpy.data.objects:
    if o.type == 'MESH' and (o.name == C + '_head' or o.name.startswith((C + '_d_', C + '_btop'))) and not o.name.endswith('_SHW'): c.objects.link(o)
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('S24Q_OK', W, len(c.objects))
