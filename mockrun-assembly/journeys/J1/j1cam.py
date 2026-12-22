"""j1cam.py (J1): direct journey camera for S01-S05, used instead of rickframe + camfollow on this journey (camfollow's crash zooms
multiply over five shots on one camera: lens 24 -> 181 mm, 32 deg roll). Same beats as K's plan (nomqq7 e96ba38) and K's measured
Rick framing: level camera, 24 mm, yaw ~20, hero ~.41 of the frame, zooms land on a face or a prop, no roll, never a frozen hold.
Every key is an absolute pose: (frame, aim point, view height in m at the aim, yaw deg, ease into it: 'io' slow move | 'out' crash | 'cut' hard cut on this frame).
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
 (0,   Vector((0.0, 2.5, 1.62)), 6.3, 4, 'io'), (38, Vector((0.0, 2.7, 1.48)), 5.8, 5, 'io'), (59, Vector((0.02, 2.8, 1.20)), 4.6, 5, 'io'),
 (64, Vector((0.05, 2.8, 1.02)), 3.3, 5, 'out'), (69, Vector((0.08, 2.8, 1.02)), 3.2, 6, 'io'),
 (80, Vector((lock.x - .20, 3.2, lock.z + .06)), 1.55, 35, 'io'), (96, Vector((lock.x - .18, 3.2, lock.z + .06)), 1.35, 36, 'io'), (107, Vector((lock.x - .28, 3.1, lock.z + .08)), 1.8, 24, 'io'),      # the key goes in, turns; back off so his face turns to us
 # Owner 22:30Z: 15 s must not stay on one gate view. Hard cuts round the monk (track K, Rick: 6-11 backgrounds in the first 16 s, none > 7.25 s)
 (108, W(1.02, -50), 3.2, -50, 'cut'), (150, W(1.0, -48), 2.5, -48, 'io'),           # 'a monk was left in the street': houses and street behind him
 (153, Z(m, .95, .10), 3.7, -4, 'cut'), (158, Z(m, .95, .08), 3.6, -4, 'io'), (162, Z(m, .97, .0), 3.2, -2, 'io'), (174, Z(m, mf.z - m.z - .02, -.09), 1.85, -1, 'out'), (199, Z(m, mf.z - m.z - .02, -.09), 1.75, 0, 'io'),   # the spoon; both soldiers guard the gate behind him, faces to us
 (201, Vector((.85, 1.6, 2.7)), 8.6, 6, 'cut'), (260, Vector((1.05, 1.6, 2.5)), 7.8, 9, 'io'),   # 'closed every monastery': wide, sky over the wall, the soldiers march out
 # S03: No / No / No = three snap punch-ins from the town side (gate set d2a1abd7: hill town and sky); room top right for the thought bubbles
 (261, W(1.12, 62, .24), 2.9, 62, 'cut'), (272, W(1.12, 62, .22), 2.75, 62, 'io'),
 (276, W(1.14, 62, .15), 2.05, 62, 'out'), (300, W(1.16, 62, .16), 2.65, 62, 'io'), (305, W(1.14, 62, .12), 1.95, 62, 'out'), (323, W(1.18, 61, .08), 2.65, 61, 'io'),
 (328, W(1.14, 61, .14), 1.95, 61, 'out'), (347, W(1.13, 60, .14), 1.88, 60, 'io'),
 # S04: house side, creep to the head, snap on the spoon tap
 (348, W(.98, -38), 2.7, -38, 'cut'), (369, W(1.0, -37), 2.5, -37, 'io'), (375, W(mf.z - m.z, -37, mf.x - m.x), 2.05, -37, 'out'), (400, W(mf.z - m.z - .03, -35, mf.x - m.x), 1.98, -35, 'io'),
 # S05: town side: dive to the recipe, hold on it, ease up to face + chest for the tuck-back
 (401, W(.98, 54), 1.75, 54, 'cut'), (417, W(.98, 53, -.02), 1.55, 53, 'io'), (430, W(rec.z - m.z + .19, 52, rec.x - m.x - .06), 1.25, 52, 'io'), (447, W(rec.z - m.z + .19, 50, rec.x - m.x - .06), 1.18, 50, 'io'),
 (454, W(1.08, 49, -.05), 1.45, 49, 'io'), (467, W(1.05, 48, .06), 1.6, 48, 'io')]
def eio(u): return u * u * (3 - 2 * u)
def eout(u): return 1 - (1 - u) ** 3
for idb in (cam, cd): idb.animation_data_clear()
cam.delta_location = (0, 0, 0); cam.delta_rotation_euler = (0, 0, 0); cam.rotation_mode = 'XYZ'; cd.shift_x = cd.shift_y = 0; cd.dof.use_dof = False; cd.clip_start = 0.7   # dust specks at the lens (Q62); the nearest subject is 1.3 m away
SENS = cd.sensor_width if cd.sensor_fit in ('AUTO', 'HORIZONTAL') else cd.sensor_height   # AUTO on a portrait frame: sensor_width spans the height
VMIN = 2.0                                                                                # tighter than this = lens zoom, the camera stays put
f0, f1 = sc.frame_start, sc.frame_end + 1
for f in range(f0, f1 + 1):
    i = max(k for k in range(len(KEYS)) if KEYS[k][0] <= f); a = KEYS[i]; b = KEYS[min(i + 1, len(KEYS) - 1)]
    t = 0 if a is b or b[4] == 'cut' else (f - a[0]) / (b[0] - a[0]); u = eout(t) if b[4] == 'out' else eio(t)
    A = a[1].lerp(b[1], u); V = math.exp(math.log(a[2]) * (1 - u) + math.log(b[2]) * u); y = math.radians(a[3] * (1 - u) + b[3] * u)
    D = max(V, VMIN) * 24.0 / SENS
    cam.location = A + Vector((math.sin(y), -math.cos(y), 0)) * D; cam.rotation_euler = (math.radians(90), 0, y); cd.lens = SENS * D / V
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f); cd.keyframe_insert('lens', frame=f)
for idb in (cam, cd):
    for fc in idb.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('J1CAM_OK', len(KEYS), 'poses, monk face', tuple(round(x, 2) for x in mf), 'recipe', tuple(round(x, 2) for x in rec))
