# prone peek (Rick #13 15.5 "The officer looks under the couch"): NOT a crouch card. The body lies prone AWAY from the lens, so from a
# floor-level camera it hides behind the head; the head rests just above the floor, tilted ~30 deg; one arm plants a hand on the floor
# beside the head. Test on the pilot rig (S11 grandma f740): pitch the whole root about its feet so the top falls toward the lens, re-stand
# the head card facing the lens with a roll, hand on the floor, floor-level camera.
#   blender -b rvk7f_day.blend -P prone.py -- PITCH ROLL HAND(side,fwd;side,fwd) CAM(dist,height,side,lens) OUT.blend
#   RECIPE (Rick #13 15.7): YSHIFT=1.6 prone.py -- 90 30 "-0.30,0.10;0.02,-0.30" "1.35,0.12,-0.25,24" OUT   (env HEADSINK .12 HW = card margin)
import bpy, sys, math
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]
PITCH, ROLL = float(a[0]), float(a[1]); hands = [tuple(map(float, p.split(','))) for p in a[2].split(';')]
cam = list(map(float, a[3].split(','))); OUT = a[4]
O = bpy.data.objects; sc = bpy.context.scene; F = 740; ch = 'S11_grandma'
def still(o):
    if o and o.animation_data: o.animation_data_clear()
    return o
sc.frame_set(F)
camv = O['cam_S11'].matrix_world.translation - O[ch].matrix_world.translation; camv.z = 0; camv.normalize()
side = Vector((0, 0, 1)).cross(camv).normalized()
def notrans(o):   # freeze transforms only; hide_render keys (which drawing/card shows) must keep working
    ad = o.animation_data
    if ad and ad.action:
        for fc in [fc for fc in ad.action.fcurves if fc.data_path in ('location', 'rotation_euler', 'scale', 'rotation_quaternion')]: ad.action.fcurves.remove(fc)
for n in [o.name for o in O if o.name.startswith(ch) and o.animation_data]: notrans(O[n])
sc.frame_set(F)
for tw in ('', '_SHW'):   # the root billboards to the camera (LOCKED_TRACK): bake it, then drop the constraint so the pitch holds
    r = O.get(ch + tw)
    if r: mw = r.matrix_world.copy(); r.constraints.clear(); r.matrix_world = mw
bpy.context.view_layer.update()
M0 = {tw: O[ch + '_hp' + tw].matrix_world.to_3x3().to_4x4() for tw in ('', '_SHW') if O.get(ch + '_hp' + tw)}
for tw in ('', '_SHW'):
    r = O.get(ch + tw)
    if not r: continue
    r.location.y -= float(__import__('os').environ.get('YSHIFT', 0.9)); r.location.x += float(__import__('os').environ.get('XSHIFT', 0))
    bpy.context.view_layer.update()
    piv = r.matrix_world.translation.copy()
    M = Matrix.Translation(piv) @ Matrix.Rotation(math.radians(PITCH), 4, side) @ Matrix.Translation(-piv)
    if (M.to_3x3() @ Vector((0, 0, 1))).dot(camv) < 0: M = Matrix.Translation(piv) @ Matrix.Rotation(math.radians(-PITCH), 4, side) @ Matrix.Translation(-piv)
    r.matrix_world = M @ r.matrix_world
bpy.context.view_layer.update()
# head: stand the card up again facing the lens, rolled; drop the whole body so the head bottom is just above the floor
d = next(c for c in O[ch].children_recursive if '_d_' in c.name and c.type == 'MESH' and not c.hide_render)
HW = d.dimensions.x
floor = O[ch].matrix_world.translation.z if False else 0.0
for tw in ('', '_SHW'):
    h = O.get(ch + '_hp' + tw)
    if not h: continue
    p = h.matrix_world.translation.copy()
    h.matrix_world = Matrix.Translation(p) @ Matrix.Rotation(math.radians(ROLL), 4, camv) @ M0[tw]
bpy.context.view_layer.update()
hz = O[ch + '_hp'].matrix_world.translation.z; flo = O[ch].matrix_world.translation.z
dz = min((d.matrix_world @ Vector(c)).z for c in d.bound_box)
def floorz(p):   # ground height under p (ray down, skipping the cast's own cards)
    dg = bpy.context.evaluated_depsgraph_get(); o = Vector((p.x, p.y, p.z + 3))
    while True:
        hit, loc, nor, idx, ob, mx = sc.ray_cast(dg, o, Vector((0, 0, -1)))
        if not hit: return 0.0
        if ob.name.startswith('S11_') or ob.hide_render: o = loc - Vector((0, 0, 0.002)); continue
        return loc.z
FZ = floorz(O[ch + '_hp'].matrix_world.translation)
lift = FZ + 0.03 - dz - float(__import__('os').environ.get('HEADSINK', 0.12)) * HW                    # head drawing's lowest point just above the floor under it
for tw in ('', '_SHW'):   # lift only the HEAD: the body stays flat on the floor behind it (edge-on to a floor camera = hidden, like #13)
    h = O.get(ch + '_hp' + tw)
    if h: h.matrix_world = Matrix.Translation((0, 0, lift)) @ h.matrix_world
bpy.context.view_layer.update(); hz = O[ch + '_hp'].matrix_world.translation.z
print('PRONE head z %.3f floor %.3f HW %.3f' % (hz, FZ, HW))
gp = O[ch + '_hp'].matrix_world.translation.copy()
hc = sum(((d.matrix_world @ Vector(c)) for c in d.bound_box), Vector()) / 8   # head card centre
for i, s in enumerate((-1, 1)):
    h = O.get(f'{ch}_h3{s}')
    if not h: continue
    for tw in ('', '_SHW'):   # shoulders tuck UNDER the head (the body lies flat behind it), so the arm comes down from under the chin
        ap = O.get(f'{ch}_ap{s}{tw}')
        if ap: ap.matrix_world = Matrix.Translation(hc + side * (s * 0.10 * HW) - Vector((0, 0, 0.28 * HW)) - camv * 0.02) @ ap.matrix_world.to_3x3().to_4x4()
    bpy.context.view_layer.update()
    t = gp + side * hands[i][0] + camv * hands[i][1]; t.z = floorz(t) + 0.03   # hand planted ON the floor beside the head
    h.matrix_world = Matrix.Translation(t) @ h.matrix_world.to_3x3().to_4x4()
    for nm, k in ((f'{ch}_b3{s}', 0.35), (f'{ch}_b3b{s}', 0.7)):
        bb = O.get(nm)
        if bb: ap = O[f'{ch}_ap{s}'].matrix_world.translation; bb.matrix_world = Matrix.Translation(ap.lerp(t, k) + Vector((0, 0, 0.03)))
cm = O['cam_S11']; cm.animation_data_clear(); cm.constraints.clear()
cpos = gp + camv * cam[0] + side * cam[2]; cpos.z = cam[1]
cm.location = cpos; dv = gp - cpos
cm.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler(); cm.data.lens = cam[3]; cm.data.dof.use_dof = False
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PRONE_OK', OUT)
