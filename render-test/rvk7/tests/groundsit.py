# ground sit v2 (owner Dec 10 01:12Z + 01:26Z on Rick #10 24.1-25.0 "Bodies ... twitch."): the character SITS on the snow. Rick: the
# whole capsule torso is visible with its round bottom ON the ground; the legs start in two round HOLES inside the lower torso (~15 % up
# from its bottom), are round 3D TUBES that run out toward the lens over the ground, and end in feet that POINT UP (heel down, toe up).
# This test: hide the flat legs card, drop the root so the torso card's bottom row touches the floor, add two bevelled curve tubes
# (radius = drawn leg half-width) from hip holes just in front of the torso card, out along the ground toward the camera, foot up.
#   blender -b rvk7f_day.blend -P groundsit.py -- HANDS(x,z;x,z) CAM(dx,dy,dz,lookz,lens) OUT.blend
#   env TORSOROW (505 = torso card bottom row), HOLEUP .14 (m), HOLEX .065, LEGLEN .30, SPLAY .12, FOOT .09, LEGR .013 (tuned v2a-v2h vs #10)
#   RECIPE: groundsit.py -- "-0.05,0.30;0.05,0.30" "0.0,-0.95,0.85,0.25,35" OUT  (close, Rick #10 24.6); legs = flat-ink emission tubes
import bpy, sys, os, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]
hands = [tuple(map(float, p.split(','))) for p in a[0].split(';')]; cam = list(map(float, a[1].split(','))); OUT = a[2]
E = lambda k, d: float(os.environ.get(k, d))
TROW = E('TORSOROW', 505); CARDH = 1050.0; HOLEUP = E('HOLEUP', .14); HOLEX = E('HOLEX', .065); LEGLEN = E('LEGLEN', .30)
SPLAY = E('SPLAY', .12); FOOT = E('FOOT', .09); LEGR = E('LEGR', .013)
KNEES = E('KNEES', 0); KNEEZ = E('KNEEZ', .17)   # v3: KHOLE .06 (hip holes on the bottom curve), THIGH 18 deg min rise, Chaikin-rounded knee
BACK = E('BACK', 0)
# Dec 11 (faces/body thread ref Rick #24 t4.0 capboy kid, handoff/2026-12-11_body/rick24_t4_groundsit_kid.png): Rick's SECOND ground sit =
#   KNEES-UP: torso leans back ~25 deg (BACK=25, in-plane lean, + = screen right), one arm props straight down behind on the ground (pass that
#   hand as x,z with z ~0.02), legs leave from inside the round bottom, thigh rising to a knee KNEEZ above the floor, shin down to a FLAT foot.
#   KNEES=1 -> knees-up legs; KNEES=0 (default) -> #10 legs straight out, toes up.
#   RECIPE #24 (~80 % per body thread Dec 11, sheet handoff/2026-12-09_motion/groundsit_kneesup_vs_rick24.jpg): KNEES=1 BACK=-25 LEGSIDE=1 LEGLEN=.45 KNEEZ=.20 (v3: low hip holes KHOLE .06, THIGH 18, rounded knee)
#     groundsit.py -- "-0.24,0.02;0.20,0.23" "0.15,-1.5,0.55,0.35,35" OUT   (side -1 hand = prop arm, straight, mitten on the ground; side 1 rests by the knee)
#     v2 (body thread review): the bean torso mesh (<ch>_body) hangs off the ROOT, so BACK reparents it under _lean (head stays on the neck).
O = bpy.data.objects; sc = bpy.context.scene; F = 740; ch = 'S11_grandma'
def still(o):
    if o and o.animation_data: o.animation_data_clear()
    return o
sc.frame_set(F)
b = O[ch + '_body_blegs']; ws = [b.matrix_world @ Vector(c) for c in b.bound_box]
zmax = max(v.z for v in ws); zmin = min(v.z for v in ws); floor = O[ch].matrix_world.translation.z
tbot = zmax - TROW / CARDH * (zmax - zmin)                      # torso card bottom (same card frame as the legs card)
drop = tbot - floor - 0.005
camv = O['cam_S11'].matrix_world.translation - O[ch].matrix_world.translation; camv.z = 0; camv.normalize()
for tw in ('', '_SHW'):
    r = still(O.get(ch + tw))
    if not r: continue
    r.location.y -= 0.9; r.location.z -= drop
    for k in ('_whole', '_hp'): still(O.get(f'{ch}{k}{tw}'))
    ln = still(O.get(f'{ch}_lean{tw}'))
    if ln:
        bd = O.get(f'{ch}_body{tw}')   # bean torso mesh hangs off the ROOT, not _lean: without this the head leans and the torso stays (head off the neck)
        if BACK and bd and bd.parent != ln:
            sc.frame_set(F); mw = bd.matrix_world.copy(); still(bd); bd.parent = ln; bd.matrix_parent_inverse = ln.matrix_world.inverted(); bd.matrix_world = mw
        ln.rotation_euler = (0, math.radians(BACK), 0)
    bl = O.get(ch + '_body_blegs' + tw)
    if bl: still(bl); bl.hide_render = True; bl.hide_viewport = True
sc.frame_set(F)
gp = O[ch].matrix_world.translation.copy() + Vector((0, 0, drop))   # floor point under the sitter
side = Vector((0, 0, 1)).cross(camv).normalized()
bt = O[ch + '_btop'].matrix_world.translation
front = gp + camv * (max(0.0, (bt - gp).dot(camv)) + 0.004)
mat = bpy.data.materials.new('gsit_leg'); mat.use_nodes = True; nt = mat.node_tree   # flat ink like Rick's legs: no shading highlight
for n in list(nt.nodes): nt.nodes.remove(n)
em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (0.012, 0.012, 0.024, 1); em.inputs['Strength'].default_value = 1.0
mo = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], mo.inputs[0])
coll = O[ch].users_collection[0]
for s in (-1, 1):
    hole = front + side * (s * HOLEX) + Vector((0, 0, HOLEUP))
    out = (camv + side * (s * SPLAY)).normalized()
    if KNEES and E('LEGSIDE', 1):   # Rick #24: legs run out to SCREEN SIDE (+ = right), slightly toward the lens; the torso leans back the other way (BACK < 0)
        sg = 1 if E('LEGSIDE', 1) > 0 else -1; out = (side * sg + camv * 0.35 + side * sg * 0).normalized()
    heel = hole + out * LEGLEN; heel.z = gp.z + LEGR
    toe = heel + out * 0.015 + Vector((0, 0, FOOT))
    if KNEES:   # Rick #24: knee up, shin down, flat foot forward
        hole = hole + Vector((0, 0, E('KHOLE', .06) - HOLEUP))   # v3 (body thread): thighs leave LOW, at the front of the round bottom
        knee = hole + out * (0.55 * LEGLEN); knee.z = max(gp.z + KNEEZ, hole.z + math.tan(math.radians(E('THIGH', 18))) * 0.55 * LEGLEN)
        heel = hole + out * (0.80 * LEGLEN); heel.z = gp.z + LEGR
        toe = heel + out * FOOT; toe.z = gp.z + LEGR
        P3 = [hole, knee, heel]
        for _ in range(2):   # Chaikin: rounded knee like walk16 (ends kept)
            Q = [P3[0]]
            for p0, p1 in zip(P3, P3[1:]): Q += [p0.lerp(p1, .25), p0.lerp(p1, .75)]
            P3 = Q[:1] + Q[2:-1] + [P3[-1]]
        pts_ = P3 + [toe]
    else: pts_ = [hole, heel, toe]
    cu = bpy.data.curves.new(f'gsit_leg{s}', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = LEGR; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); pts = pts_; sp.points.add(len(pts) - 1)
    for p, v in zip(sp.points, pts): p.co = (v.x, v.y, v.z, 1)
    ob = bpy.data.objects.new(f'{ch}_gsitleg{s}', cu); ob.data.materials.append(mat); coll.objects.link(ob)
for i, s in enumerate((-1, 1)):
    h = still(O.get(f'{ch}_h3{s}'))
    if not h: continue
    t = gp + Vector((hands[i][0], -0.06, hands[i][1])); h.location = h.parent.matrix_world.inverted() @ t
    for nm, k in ((f'{ch}_b3{s}', 0.35), (f'{ch}_b3b{s}', 0.7)):
        bb = still(O.get(nm))
        if bb: ap = O[f'{ch}_ap{s}'].matrix_world.translation; bb.location = bb.parent.matrix_world.inverted() @ (ap.lerp(t, k) + (Vector((0, 0, -0.03)) if hands[i][1] > 0.06 else Vector()))   # a prop arm (hand on the ground) stays STRAIGHT
cm = O['cam_S11']; cm.animation_data_clear(); cm.constraints.clear()
look = gp + Vector((0, 0, cam[3]))
cm.location = gp + Vector(cam[:3]); dv = look - cm.location
cm.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler(); cm.data.lens = cam[4]; cm.data.dof.use_dof = False
print('GROUNDSIT drop %.3f tbot %.3f' % (drop, tbot))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('GROUNDSIT_OK', OUT)
