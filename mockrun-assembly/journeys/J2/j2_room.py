"""j2_room.py: put track S's furnished shop room (street_RIVER.blend, occupu >= b4a7a4a74) behind the J2 door (B11, Q85, L9).
  bpyrun.py -- X.blend j2_room.py street_RIVER.blend     replaces the bare shopin_* shell, adds room_* props, the cut_room opening and the room lamp."""
import bpy, sys
SRC = sys.argv[-1]; O = bpy.data.objects; root = O['SETROOT_RIVER']; wall = O['bld5_wall']
colS = next(c for c in O['shopin_floor'].users_collection); colL = next(c for c in O['ST_shopglow'].users_collection)
for o in [o for o in O if o.name.startswith(('shopin_', 'room_', 'cut_room', 'ST_roomlamp'))]: bpy.data.objects.remove(o, do_unlink=True)
had = {o.as_pointer() for o in O}
with bpy.data.libraries.load(SRC) as (a, b): b.objects = [n for n in a.objects if n.startswith(('shopin_', 'room_', 'cut_room', 'ST_roomlamp', 'sack'))]
new = [o for o in b.objects if o]; tmp = bpy.data.collections.new('TMP_ROOM'); bpy.context.scene.collection.children.link(tmp)
for o in new: tmp.objects.link(o); o.hide_viewport = False   # hidden objects get no world matrix
bpy.context.view_layer.update(); keep = []
for o in new:   # of the sacks only those inside the room; the street ones are already here
    p = o.matrix_world.translation; top = o
    while top.parent: top = top.parent
    q = top.matrix_basis.translation; inside = -1.5 < q.x < 3.7 and 2.9 < q.y < 6.1
    if inside: keep.append(o)
for o in keep:
    if o.parent is None:
        M = o.matrix_basis.copy(); o.parent = root; o.matrix_parent_inverse = root.matrix_world.inverted(); o.matrix_world = M
    (colL if o.type == 'LIGHT' else colS).objects.link(o); tmp.objects.unlink(o)
for o in [o for o in new if o not in keep]: bpy.data.objects.remove(o, do_unlink=True)
bpy.data.collections.remove(tmp)
cut = next(o for o in keep if o.name.startswith('cut_room')); cut.hide_render = True; cut.hide_viewport = False; cut.display_type = 'WIRE'
if not wall.modifiers.get('room'):
    m = wall.modifiers.new('room', 'BOOLEAN'); m.object = cut; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
O['room_entry'].location.z -= .020      # the shop man's step-out dips below the new threshold (contactcheck SINK f555-562)
for o in keep:                          # the loaf on the counter sat behind his head like a horn: other end of the counter
    if o.name == 'room_counterloaf': o.location.x += 2.0
print('ROOM_OK', len(keep), 'objects', [o.name for o in keep if o.name.startswith(('sack', 'ST_', 'cut'))], 'renamed', [o.name for o in keep if o.name.endswith('.001') and o.name[:-4] not in O][:5])
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
