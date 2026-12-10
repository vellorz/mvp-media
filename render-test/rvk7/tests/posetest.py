# pre-posed deep pose test on the pilot rig (S11 grandma, frame 740): swap the legs card, lean, drop, head counter-tilt, hands, close camera
#   blender -b rvk7f_day.blend -P posetest.py -- LEGS.png LEAN DROP HEADK HANDS(x,z;x,z) CAM(dx,dy,dz,lookz,lens) OUT.blend
import bpy, sys, math
#   HUNCH (Rick #25 sneak, #03 shout, G159 tool work; ~65 %, judgement): python3 mkpose.py blegs.png g_hunchM.png hunch -20 (DROP 0.057)
#     then posetest.py -- g_hunchM.png -20 0.057 0.5 "0.12,0.58;0.26,0.62" "0.05,-2.0,0.65,0.55,35"  (hands in front at the belly, toward the lean).
#     The card lean SIGN here matched the rig lean (check the knees bend UNDER the torso lean on a still; flip the sign if they bow the other way).
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
legs, lean, drop, headk = a[0], float(a[1]), float(a[2]), float(a[3])
hands = [tuple(map(float, p.split(','))) for p in a[4].split(';')]; cam = list(map(float, a[5].split(','))); OUT = a[6]
O = bpy.data.objects; sc = bpy.context.scene; F = 740; ch = 'S11_grandma'
def still(o):
    if o and o.animation_data: o.animation_data_clear()
    return o
for tw in ('', '_SHW'):
    r = O.get(ch + tw)
    if not r: continue
    r.location.y -= 0.9; r.location.z -= drop
    still(O.get(f'{ch}_lean{tw}')) and setattr(O[f'{ch}_lean{tw}'].rotation_euler, 'y', math.radians(lean))
    hp = still(O.get(f'{ch}_hp{tw}'))
    if hp: hp.rotation_euler.y = math.radians(-headk * lean)
im = bpy.data.images.load(legs)
b = O[ch + '_body_blegs']
for s in b.material_slots:
    m = s.material.copy(); s.link = 'OBJECT'; s.material = m
    for n in m.node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.image = im
sc.frame_set(F); gp = O[ch].matrix_world.translation.copy() + Vector((0, 0, drop))   # floor point under the character
for i, s in enumerate((-1, 1)):
    h = still(O.get(f'{ch}_h3{s}'))
    if not h: continue
    t = gp + Vector((hands[i][0], -0.06, hands[i][1])); h.location = h.parent.matrix_world.inverted() @ t
    for nm, k in ((f'{ch}_b3{s}', 0.35), (f'{ch}_b3b{s}', 0.7)):
        bb = still(O.get(nm))
        if bb: ap = O[f'{ch}_ap{s}'].matrix_world.translation; bb.location = bb.parent.matrix_world.inverted() @ (ap.lerp(t, k) + Vector((0, 0, -0.03)))
c = O['cam_S11']; c.animation_data_clear(); c.constraints.clear()
look = gp + Vector((0, 0, cam[3]))
if len(cam) > 5 and cam[5] > 0:   # frame on the head (Rick #13: the head leads, the body recedes behind it)
    sc.frame_set(F); look = O[ch + '_hp'].matrix_world.translation.copy() + Vector((0.12 if cam[5] == 1 else -0.12, 0, -0.10)); gp = Vector((look.x, gp.y, gp.z))
c.location = gp + Vector(cam[:3]); dv = look - c.location
c.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler(); c.data.lens = cam[4]; c.data.dof.use_dof = False
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('POSETEST_OK', OUT)
