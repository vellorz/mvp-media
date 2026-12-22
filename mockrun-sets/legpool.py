"""legpool.py IN.blend OUT.blend SHOT [watts=N] -- lift the floor behind dark legs in a night shot (draft fault 6).

Rick keeps ink legs dark at night and lets the lamplight on the floor and wall separate them. This adds one soft warm spot high
over the people of SHOT, the colour of the nearest lantern. It lights the set only, throws no shadow of its own and is on for that
shot alone. Run it before lightonchar_pass.py and shadowfix.py, or after them: it touches neither."""
import bpy, sys, math
from mathutils import Vector

a = [x for x in sys.argv[1:] if x != '--']; SRC, OUT, SHOT = a[:3]; W = float(next((x[6:] for x in a if x.startswith('watts=')), 180))
bpy.ops.wm.open_mainfile(filepath=SRC); sc = bpy.context.scene
ms = sorted(sc.timeline_markers, key=lambda m: m.frame); cut = next(m for m in ms if m.name.startswith(SHOT)); end = min([m.frame for m in ms if m.frame > cut.frame], default=sc.frame_end + 1)
sc.frame_set((cut.frame + end) // 2)
cards = list({o for c in bpy.data.collections if c.name.startswith(('CHR_', 'SHC_')) for o in c.all_objects if o.type in ('MESH', 'CURVE')})
cam = cut.camera or sc.camera
seen = [o.matrix_world.translation.copy() for o in bpy.data.objects if o.name + '_SHW' in bpy.data.objects and o.parent is None and any(not k.hide_render for k in o.children_recursive if k.type == 'MESH')]
from bpy_extras.object_utils import world_to_camera_view
seen = [p for p in seen if 0 < world_to_camera_view(sc, cam, p + Vector((0, 0, .5))).x < 1 and 0 < world_to_camera_view(sc, cam, p + Vector((0, 0, .5))).z < 6]
if not seen: print('LEGPOOL_FAIL nobody in', SHOT); sys.stdout.flush(); sys.exit(1)
mid = sum(seen, Vector()) / len(seen); lamps = [o for o in sc.objects if o.type == 'LIGHT' and o.data.type == 'POINT' and o.data.energy > 0 and not o.hide_render]
lamp = min(lamps, key=lambda o: (o.matrix_world.translation - mid).length)
d = bpy.data.lights.new('LP_pool_' + SHOT, 'SPOT'); d.color = lamp.data.color; d.energy = W; d.spot_size = math.radians(75); d.spot_blend = 1.0; d.shadow_soft_size = 0.6; d.use_shadow = False
o = bpy.data.objects.new(d.name, d); sc.collection.objects.link(o); o.location = Vector((mid.x + .4, mid.y - 1.2, 4.2)); o.rotation_mode = 'QUATERNION'
o.rotation_quaternion = (Vector((mid.x, mid.y - .1, 0)) - o.location).to_track_quat('-Z', 'Y')
c = bpy.data.collections.new('LP_set_' + SHOT)
for k in cards: c.objects.link(k)
for k in c.collection_objects: k.light_linking.link_state = 'EXCLUDE'
o.light_linking.receiver_collection = c
for f, h in ((sc.frame_start - 1, True), (cut.frame, False), (end, True)): o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
print('LEGPOOL_OK', SHOT, 'frames', cut.frame, end - 1, 'people', len(seen), 'colour from', lamp.name, 'W', W)
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); sys.stdout.flush()
