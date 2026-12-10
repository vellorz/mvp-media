# ground sit (owner Dec 10 01:12Z on Rick #10: "his legs come out fully, as if seated, simply protruded onto the terrain in front of him").
# RECIPE (Rick #10 ground sit): groundsit.py -- "-0.10,0.16;0.10,0.16" "0.05,-1.25,0.45,0.25,35" OUT  (LEGK .6, camera low at ~0.45 m so the legs foreshorten)
# Replaces the mkpose 'kneel' reading. The character SITS on the ground: root drops so the hips touch the floor, and the straight legs
# card (<ch>_body_blegs + _SHW) is laid flat on the ground about the hip line, feet toward the lens, so the legs run out over the terrain.
#   blender -b rvk7f_day.blend -P groundsit.py -- HANDS(x,z;x,z) CAM(dx,dy,dz,lookz,lens) OUT.blend   [env HIPROW 360, CARDH 1050, LIFT .02, LEGK .6 = leg length on the ground]
import bpy, sys, os, math
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]
hands = [tuple(map(float, p.split(','))) for p in a[0].split(';')]; cam = list(map(float, a[1].split(','))); OUT = a[2]
HIPROW = float(os.environ.get('HIPROW', 360)); CARDH = float(os.environ.get('CARDH', 1050)); LIFT = float(os.environ.get('LIFT', 0.02)); LEGK = float(os.environ.get('LEGK', 0.6))
O = bpy.data.objects; sc = bpy.context.scene; F = 740; ch = 'S11_grandma'
def still(o):
    if o and o.animation_data: o.animation_data_clear()
    return o
sc.frame_set(F)
b = O[ch + '_body_blegs']
ws = [b.matrix_world @ Vector(c) for c in b.bound_box]; zmax = max(v.z for v in ws); zmin = min(v.z for v in ws)
floor = O[ch].matrix_world.translation.z
hipz = zmax - HIPROW / CARDH * (zmax - zmin); drop = hipz - floor - LIFT
camdir = (O['cam_S11'].matrix_world.translation - O[ch].matrix_world.translation); camdir.z = 0; camdir.normalize()
for tw in ('', '_SHW'):
    r = still(O.get(ch + tw))
    if not r: continue
    r.location.y -= 0.9; r.location.z -= drop
    for k in ('_lean', '_hp', '_whole'): still(O.get(f'{ch}{k}{tw}'))
sc.frame_set(F)
for tw in ('', '_SHW'):
    bl = O.get(ch + '_body_blegs' + tw)
    if not bl: continue
    still(bl); sc.frame_set(F)
    ws = [bl.matrix_world @ Vector(c) for c in bl.bound_box]; zx = max(v.z for v in ws); zn = min(v.z for v in ws)
    cx = sum(v.x for v in ws) / 8; cy = sum(v.y for v in ws) / 8
    piv = Vector((cx, cy, zx - HIPROW / CARDH * (zx - zn)))
    ax = Vector((0, 0, 1)).cross(camdir).normalized()          # hinge = hip line; rotating the feet toward the lens
    ang = math.radians(90)
    for s in (1, -1):
        R = Matrix.Translation(piv) @ Matrix.Rotation(s * ang, 4, ax) @ Matrix.Translation(-piv)
        foot = R @ Vector((cx, cy, zn))
        if (foot - piv).dot(camdir) > 0: break
    K = Matrix.Translation(piv) @ Matrix.Scale(LEGK, 4, Vector((0, 0, 1))) @ Matrix.Translation(-piv)   # Rick's legs out front read short
    bl.matrix_world = R @ K @ bl.matrix_world
sc.frame_set(F); gp = O[ch].matrix_world.translation.copy() + Vector((0, 0, drop))   # floor point under the sitter
for i, s in enumerate((-1, 1)):
    h = still(O.get(f'{ch}_h3{s}'))
    if not h: continue
    t = gp + Vector((hands[i][0], -0.06, hands[i][1])); h.location = h.parent.matrix_world.inverted() @ t
    for nm, k in ((f'{ch}_b3{s}', 0.35), (f'{ch}_b3b{s}', 0.7)):
        bb = still(O.get(nm))
        if bb: ap = O[f'{ch}_ap{s}'].matrix_world.translation; bb.location = bb.parent.matrix_world.inverted() @ (ap.lerp(t, k) + Vector((0, 0, -0.03)))
c = O['cam_S11']; c.animation_data_clear(); c.constraints.clear()
look = gp + Vector((0, 0, cam[3]))
c.location = gp + Vector(cam[:3]); dv = look - c.location
c.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler(); c.data.lens = cam[4]; c.data.dof.use_dof = False
print('GROUNDSIT drop %.3f hipz %.3f' % (drop, hipz))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('GROUNDSIT_OK', OUT)
