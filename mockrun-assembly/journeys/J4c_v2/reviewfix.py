"""reviewfix.py -- OUT.blend : what the first review of S17-S18 version 2 asked for (Dec 22). Run after clothdab.py; it touches no character.
  door light   dark arms vanished against the dark green door in S18: a warm spot on the door, for the set only
  dusk pool    legs of the boy and the monk vanished in the dark ground at f1229-1243: a pool there that comes up as the sun goes down
  pool blend   the floor pools of S17 and S18 change over during the camera move, not in one frame at f1307
  zoom         S17 starts on the group and pushes in on the shop man counting the queue (lens and shift only, the camera and the cards stay where they are)
  board        S18 widens to the left until the SOLD OUT board is in the picture (final version)"""
import bpy, sys, math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene; O = bpy.data.objects
P1, P2 = O['LP_pool_S17'], O['LP_pool_S18']; setonly = P2.light_linking.receiver_collection
def ease(a, b, f): t = min(1, max(0, (f - a) / (b - a))); return t * t * (3 - 2 * t)
def spot(name, loc, aim, size, keys, soft=.6):
    d = bpy.data.lights.new(name, 'SPOT'); d.color = P2.data.color; d.spot_size = math.radians(size); d.spot_blend = 1; d.shadow_soft_size = soft; d.use_shadow = False
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(aim) - Vector(loc)).to_track_quat('-Z', 'Y'); o.light_linking.receiver_collection = setonly
    for f, w in keys: d.energy = w; d.keyframe_insert('energy', frame=f)
assert 'RF_door' not in O, 'reviewfix ran already'
spot('RF_door', (.1, .7, 2.6), (.1, 2.57, 1.15), 70, [(1246, 0), (1248, 170)])
sc.frame_set(1234); a, b = (O[n].matrix_world.translation for n in ('S12_boy', 'S12_monk')); m = (a + b) / 2
spot('RF_dusk', (m.x + .3, m.y - 1.1, 3.6), (m.x, m.y - .1, 0), 70, [(1222, 0), (1234, 150), (1244, 150), (1246, 0)])
for p, e in ((P1, (1, 0)), (P2, (0, 1))):
    for fc in list(p.animation_data.action.fcurves): p.animation_data.action.fcurves.remove(fc)
    p.hide_render = False; w = p.data.energy
    for f, k in zip((1298, 1316), e): p.data.energy = w * k; p.data.keyframe_insert('energy', frame=f)
c = O['cam_S12']; A, B = 1211, 1246; H = sc.render.resolution_y / sc.render.resolution_x; K = {}
def window(z, cu, cv): return c.data.lens * z, c.data.shift_x + (cu - .5) * z / H, c.data.shift_y - (cv - .5) * z      # z = how much closer, (cu, cv) = the point of the old picture that becomes the middle
for f in range(A, B + 1):
    sc.frame_set(f); s = O['S12_shopman'].matrix_world.translation; u = world_to_camera_view(sc, c, s + Vector((0, 0, .6))).x
    push, back = ease(1213, 1224, f), 1 - ease(1236, B, f)
    K[f] = window(1 + back * (.35 + .55 * push), .5 + back * ((.56 - .5) * (1 - push) + (u + .17 - .5) * push), .5 + back * (.06 - .02 * push))
for f in range(1317, 1357):          # S18: from the shop man alone out to him and the SOLD OUT board he stares at
    sc.frame_set(f); w = ease(1318, 1333, f); K[f] = window(1 + (.60 - 1) * w, .5 + (-.05 - .5) * w, .5 + (.40 - .5) * w)
for f, v in K.items():
    c.data.lens, c.data.shift_x, c.data.shift_y = v
    for p in ('lens', 'shift_x', 'shift_y'): c.data.keyframe_insert(p, frame=f)
sc.frame_set(1211); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('REVIEWFIX_OK', len(K), 'camera keys')
