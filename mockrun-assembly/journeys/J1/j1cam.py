"""j1cam.py (J1): direct journey camera for S01-S05, used instead of rickframe + camfollow on this journey (camfollow's crash zooms
multiply over five shots on one camera: lens 24 -> 181 mm, 32 deg roll). Same beats as K's plan (nomqq7 e96ba38) and K's measured
Rick framing: level camera, 24 mm, yaw ~20, hero ~.41 of the frame, zooms land on a face or a prop, no roll, never a frozen hold.
Every key is an absolute pose: (frame, aim point, view height in m at the aim, yaw deg, ease into it: 'io' slow move | 'out' crash).
  bpyrun.py -- X.blend j1cam.py OUT.blend"""
import bpy, sys, math
from mathutils import Vector
OUT = sys.argv[-1]; sc = bpy.context.scene; O = bpy.data.objects; cam = O['cam_S01']; cd = cam.data
def at(f): sc.frame_set(f); bpy.context.view_layer.update()
def pos(n, f): at(f); return O[n].matrix_world.translation.copy()
def face(ch, f):
    """centre of the head card on screen at f"""
    at(f); d = next(o for o in O if o.name.startswith(ch + '_d_') and o.type == 'MESH' and '_SHW' not in o.name and not o.hide_render)
    return sum((d.matrix_world @ Vector(c) for c in d.bound_box), Vector()) / 8
lock = O['MARK_lock'].matrix_world.translation.copy(); m = pos('S01_monk', 200); mf = face('S01_monk', 200); rec = pos('recipe_S05', 430)
def Z(p, z, dx=0.0): return Vector((p.x + dx, p.y, m.z + z))
def W(z, yaw, off=0.0): y = math.radians(yaw); return Vector((m.x + math.cos(y) * off, m.y + math.sin(y) * off, m.z + z))   # beside the monk by `off`, seen from a camera at this yaw
sR = pos('S01_soldier', 262)
KEYS = [
 # S01: both leaves and both soldiers, push with the swing, crash on the slam, then the key insert
 (0,   Vector((0.0, 2.5, 1.45)), 6.3, 4, 'io'), (38, Vector((0.0, 2.7, 1.18)), 4.7, 5, 'io'),
 (45,  Vector((0.02, 2.7, 1.15)), 4.55, 5, 'io'),  (51, Vector((0.06, 2.7, 1.10)), 3.75, 5, 'out'), (55, Vector((0.10, 2.7, 1.10)), 3.65, 5, 'io'),
 (68,  Vector((lock.x - .16, 3.25, lock.z + .12)), 1.65, 30, 'io'), (94, Vector((lock.x - .14, 3.25, lock.z + .10)), 1.35, 34, 'io'),
 # S02 (yaw near 0 so the left soldier's head is not hidden behind the monk's): pull back onto the monk, crash on the blink, open up and pan with the march, back to the monk
 (116, Z(m, .95, .16), 3.9, -6, 'io'), (158, Z(m, .95, .10), 3.55, -5, 'io'), (164, Z(m, .95, .03), 2.3, -1, 'out'), (196, Z(m, .97, .03), 2.15, 0, 'io'),
 (212, Z(m, .95, .55), 3.9, 5, 'io'), (250, Z(m, .95, .95), 4.2, 11, 'io'),
 # from here the camera has swung round to the monk's other side: wall, banner, tree and sky run away behind him (L5; the square-on gate filled 12 s and failed setmatch on colour)
 (272, W(1.0, 48), 2.75, 48, 'io'),
 # S03: No / No / No = three snap punch-ins; the last one keeps the belly pat in frame
 (276, W(1.12, 50), 2.0, 50, 'out'), (300, W(1.16, 52), 2.65, 52, 'io'), (305, W(1.12, 52), 1.88, 52, 'out'), (323, W(1.18, 54), 2.65, 54, 'io'),
 (328, W(1.14, 54), 1.88, 54, 'out'), (346, W(1.13, 55), 1.82, 55, 'io'),   # head room kept free for the thought bubbles
 # S04: open up, creep to the head, snap on the spoon tap
 (358, W(.98, 55), 2.3, 55, 'io'), (369, W(1.0, 55), 2.1, 55, 'io'), (375, W(mf.z - m.z, 55, mf.x - m.x), 1.35, 55, 'out'), (394, W(mf.z - m.z - .03, 53, mf.x - m.x), 1.27, 53, 'io'),
 # S05: the pocket: dive to the recipe, hold on it, ease up to face + chest for the tuck-back
 (406, W(.92, 51), 1.95, 51, 'io'), (411, W(.9, 50), 1.9, 50, 'io'), (424, W(rec.z - m.z + .19, 47, rec.x - m.x + .05), 1.25, 47, 'io'), (446, W(rec.z - m.z + .19, 45, rec.x - m.x + .05), 1.16, 45, 'io'),
 (460, W(.98, 44), 1.7, 44, 'io'), (467, W(.98, 43), 1.66, 43, 'io')]
def eio(u): return u * u * (3 - 2 * u)
def eout(u): return 1 - (1 - u) ** 3
for idb in (cam, cd): idb.animation_data_clear()
cam.delta_location = (0, 0, 0); cam.delta_rotation_euler = (0, 0, 0); cam.rotation_mode = 'XYZ'; cd.shift_x = cd.shift_y = 0; cd.dof.use_dof = False; cd.clip_start = 0.7   # dust specks at the lens (Q62); the nearest subject is 1.3 m away
SENS = cd.sensor_width if cd.sensor_fit in ('AUTO', 'HORIZONTAL') else cd.sensor_height   # AUTO on a portrait frame: sensor_width spans the height
VMIN = 2.0                                                                                # tighter than this = lens zoom, the camera stays put
f0, f1 = sc.frame_start, sc.frame_end + 1
for f in range(f0, f1 + 1):
    i = max(k for k in range(len(KEYS)) if KEYS[k][0] <= f); a = KEYS[i]; b = KEYS[min(i + 1, len(KEYS) - 1)]
    t = 0 if a is b else (f - a[0]) / (b[0] - a[0]); u = eout(t) if b[4] == 'out' else eio(t)
    A = a[1].lerp(b[1], u); V = math.exp(math.log(a[2]) * (1 - u) + math.log(b[2]) * u); y = math.radians(a[3] * (1 - u) + b[3] * u)
    D = max(V, VMIN) * 24.0 / SENS
    cam.location = A + Vector((math.sin(y), -math.cos(y), 0)) * D; cam.rotation_euler = (math.radians(90), 0, y); cd.lens = SENS * D / V
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f); cd.keyframe_insert('lens', frame=f)
for idb in (cam, cd):
    for fc in idb.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('J1CAM_OK', len(KEYS), 'poses, monk face', tuple(round(x, 2) for x in mf), 'recipe', tuple(round(x, 2) for x in rec))
