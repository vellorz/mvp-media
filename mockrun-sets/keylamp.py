"""keylamp.py IN.blend OUT.blend SHOT [watts=85] [side=left] [up=2.05] -- give a shot whose people no lamp reaches one of its own.

S23: the vault lantern stands behind the strong box, so the baker at the door had no light side, no shade side and no floor shadow and
read as a flat white cut-out (draft fault 8). This hangs one warm lamp just out of the picture, on the camera's side of the main
character and off to one side, lighting set and people alike, for that shot only. Then run lightonchar_pass.py and shadowfix.py: both
pick it up as the key (its name ends in _CHR)."""
import bpy, sys, math
from mathutils import Vector
a = [x for x in sys.argv[1:] if x != '--']; opt = dict(x.split('=') for x in a[3:]); bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; SHOT = a[2]
ms = sorted(sc.timeline_markers, key=lambda m: m.frame); cut = next(m for m in ms if m.name.startswith(SHOT)); end = min([m.frame for m in ms if m.frame > cut.frame], default=sc.frame_end + 1); sc.frame_set((cut.frame + end) // 2)
who = [o for o in bpy.data.objects if o.parent is None and o.name.startswith(SHOT + '_') and o.name + '_SHW' in bpy.data.objects]; cam = cut.camera or sc.camera
p = min((o.matrix_world.translation for o in who), key=lambda q: (q - cam.matrix_world.translation).length).copy(); c = cam.matrix_world.translation; f = Vector((c.x - p.x, c.y - p.y, 0)).normalized(); right = Vector((-f.y, f.x, 0))
s = -1 if opt.get('side', 'left') == 'left' else 1
d = bpy.data.lights.new(SHOT + '_lamp_CHR', 'POINT'); d.energy = float(opt.get('watts', 85)); d.color = (1.0, 0.74, 0.44); d.shadow_soft_size = 0.05
o = bpy.data.objects.new(d.name, d); sc.collection.objects.link(o); o.location = Vector((p.x, p.y, 0)) + f * 0.9 + right * s * 1.1 + Vector((0, 0, float(opt.get('up', 2.05))))
for k, h in ((sc.frame_start - 1, True), (cut.frame, False), (end, True)): o.hide_render = h; o.keyframe_insert('hide_render', frame=k)
for l in sc.objects:                                                                 # a fill mirrored in the varnish was the bright square on the door
    if l.type == 'LIGHT' and l.data.type == 'AREA': l.visible_glossy = False
print('KEYLAMP_OK', SHOT, [round(x, 2) for x in o.location], 'for', [x.name for x in who]); bpy.ops.wm.save_as_mainfile(filepath=a[1], compress=True); sys.stdout.flush()
