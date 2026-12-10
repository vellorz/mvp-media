# sneak / hunch step (Rick #25 17.8-18.6 "he sneaks out the gate"; G159): torso capsule leans ~20 deg INTO the travel direction, thin
# tube legs from the torso bottom: the support leg near-straight to the floor slightly behind, the other knee RAISED forward (thigh
# ~horizontal, shin hanging, toe down: tiptoe step), hands forward at chest height carrying the item. Test on the pilot rig (S11 grandma
# f740): rig lean, flat legs card hidden, 3D flat-ink tube legs from hip points read off the rotated torso card, root dropped so the
# support foot is on the floor.
#   blender -b rvk7f_day.blend -P sneak.py -- LEAN HANDS(fwd,z;fwd,z) CAM(dx,dy,dz,lookz,lens) OUT.blend
#   env HIPROW 490, HIPX 34 (px from centre), KNEEUP .10 (- = above the hip), KNEEFWD .20, SHIN .22, SHINBACK .08, SUPBEND .05, BACK .07, LEGR .013, PHASE (0 = left raised, 1 = right)
#   RECIPE (Rick #25 17.8): KNEEUP=-0.04 KNEEFWD=0.18 SHIN=0.25 sneak.py -- -18 "0.30,0.08;0.34,0.12" "0.0,-2.6,0.6,0.55,35" OUT
import bpy, sys, os, math
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]
LEAN = float(a[0]); hands = [tuple(map(float, p.split(','))) for p in a[1].split(';')]; cam = list(map(float, a[2].split(','))); OUT = a[3]
E = lambda k, d: float(os.environ.get(k, d))
HIPROW = E('HIPROW', 490); HIPX = E('HIPX', 34); KNEEUP = E('KNEEUP', .10); KNEEFWD = E('KNEEFWD', .20); SHIN = E('SHIN', .22)
BACK = E('BACK', .07); LEGR = E('LEGR', .013); PHASE = int(E('PHASE', 0))
O = bpy.data.objects; sc = bpy.context.scene; F = 740; ch = 'S11_grandma'
def still(o):
    if o and o.animation_data: o.animation_data_clear()
    return o
def notrans(o):   # freeze transforms only; hide_render keys (which drawing/card shows) must keep working
    ad = o.animation_data
    if ad and ad.action:
        for fc in [fc for fc in ad.action.fcurves if fc.data_path in ('location', 'rotation_euler', 'scale', 'rotation_quaternion')]: ad.action.fcurves.remove(fc)
for n in [o.name for o in O if o.name.startswith(ch) and o.animation_data]: notrans(O[n])
sc.frame_set(F)
camv = O['cam_S11'].matrix_world.translation - O[ch].matrix_world.translation; camv.z = 0; camv.normalize()
side = Vector((0, 0, 1)).cross(camv).normalized()
for tw in ('', '_SHW'):
    r = O.get(ch + tw)
    if not r: continue
    mw = r.matrix_world.copy(); r.constraints.clear(); r.matrix_world = mw; r.location.y -= E('YSHIFT', 1.6)
    ln = O.get(f'{ch}_lean{tw}')
    if ln: ln.rotation_euler.y = math.radians(LEAN)
    for bl in [o for o in O if o.name.startswith(ch + '_body_blegs') and o.name.endswith(tw if tw else 'legs') or (tw and o.name.startswith(ch + '_body_blegs') and o.name.endswith(tw))]:
        still(bl); bl.hide_render = True; bl.hide_viewport = True   # keyed hide_render would bring the flat legs card back
bpy.context.view_layer.update()
bt = O[ch + '_btop']; bb = [Vector(c) for c in bt.bound_box]
lo = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb))); hi = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
def card(px, row):   # card pixel -> world (card spans 800 x 1050 px over its local bbox in x and z)
    return bt.matrix_world @ Vector((lo.x + (px / 800.0) * (hi.x - lo.x), (lo.y + hi.y) / 2, hi.z - (row / 1050.0) * (hi.z - lo.z)))
top = card(400, 120); bot = card(400, HIPROW)
fwd = side if (top - bot).dot(side) > 0 else -side            # travel = the way the top leans
hips = [card(400 - HIPX, HIPROW), card(400 + HIPX, HIPROW)]
hips.sort(key=lambda p: p.dot(fwd))                             # hips[0] = back hip, hips[1] = front hip
floor = O[ch].matrix_world.translation.z
sup_len = 0.64
drop = min(h.z for h in hips) - floor - sup_len * 0.97
for tw in ('', '_SHW'):
    r = O.get(ch + tw)
    if r: r.location.z -= drop
bpy.context.view_layer.update()
hips = sorted([card(400 - HIPX, HIPROW), card(400 + HIPX, HIPROW)], key=lambda p: p.dot(fwd))
gz = floor
mat = bpy.data.materials.new('sneak_leg'); mat.use_nodes = True; nt = mat.node_tree
for n in list(nt.nodes): nt.nodes.remove(n)
em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (0.012, 0.012, 0.024, 1)
mo = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], mo.inputs[0])
coll = O[ch].users_collection[0]
def tube(name, pts):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = LEGR; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, v in zip(sp.points, pts): p.co = (v.x, v.y, v.z, 1)
    ob = bpy.data.objects.new(name, cu); ob.data.materials.append(mat); coll.objects.link(ob); return ob
raised = hips[1] if PHASE == 0 else hips[0]; support = hips[0] if PHASE == 0 else hips[1]
sf = support - fwd * BACK; sf.z = gz + LEGR                                     # support foot on the floor, a little behind
sk = support.lerp(sf, 0.5) + fwd * E('SUPBEND', .05)                                        # soft knee
tube(f'{ch}_snk_sup', [support + camv * 0.004, sk, sf, sf + fwd * 0.06])         # foot mitten forward along the floor
rk = raised + fwd * KNEEFWD; rk.z = raised.z - KNEEUP                           # knee raised forward
rf = rk - fwd * E('SHINBACK', .08); rf.z = rk.z - SHIN                                        # shin hangs, toe down
tube(f'{ch}_snk_rai', [raised + camv * 0.004, rk, rf, rf + fwd * 0.03 + Vector((0, 0, -0.03))])
sc.frame_set(F); gp = O[ch].matrix_world.translation.copy() + Vector((0, 0, drop))
for i, s in enumerate((-1, 1)):
    h = still(O.get(f'{ch}_h3{s}'))
    if not h: continue
    t = bot + fwd * hands[i][0] + Vector((0, 0, hands[i][1])) - camv * 0.04 * (1 if i else -1)
    h.matrix_world = Matrix.Translation(t) @ h.matrix_world.to_3x3().to_4x4()
    for nm, k in ((f'{ch}_b3{s}', 0.35), (f'{ch}_b3b{s}', 0.7)):
        b_ = still(O.get(nm))
        if b_: ap = O[f'{ch}_ap{s}'].matrix_world.translation; b_.matrix_world = Matrix.Translation(ap.lerp(t, k) + Vector((0, 0, -0.03)))
cm = O['cam_S11']; cm.animation_data_clear(); cm.constraints.clear()
look = gp + Vector((0, 0, cam[3]))
cm.location = gp + side * cam[0] + camv * (-cam[1]) + Vector((0, 0, cam[2])) if False else gp + Vector((cam[0], cam[1], cam[2]))
dv = look - cm.location; cm.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler(); cm.data.lens = cam[4]; cm.data.dof.use_dof = False
print('SNEAK drop %.3f fwd %s' % (drop, tuple(round(x, 2) for x in fwd)))
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SNEAK_OK', OUT)
