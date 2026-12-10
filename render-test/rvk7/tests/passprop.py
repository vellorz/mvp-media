# passprop (motion thread, Dec 10): Rick's prop PASS = a short toss, not a hand-to-hand handover.
# Rick #21 f446-457 (full res): the giver holds the open briefcase on one mitten; on the stressed word it leaves the hand, arcs
# across in 3 f with a ~40 deg tumble, and lands dead in the receiver's lap (no bounce, no reach by the receiver); money bills before
# it are flicked the same way one at a time. Guide: falls land dead, settle <= 3 f (l.886).
# This test bakes a 3D prop: held on the giver's hand -> 3-4 f arc (lift ARC m, tumble SPIN deg) -> rides the receiver's hand.
# The giver's hand-with-prop card is swapped for its empty hand card on the release frame.
#   blender -b X.blend -P passprop.py -- OUT.blend GIVER_HAND RECV_HAND F0 [HELD_CARD EMPTY_CARD]
#   env D 3 (flight frames), ARC .18, SPIN 40, LIFT .07 (prop centre above the hand), PROP (object name; default = new book stack),
#   F1/F2 (bake range; default the shot of F0 from scene['shots'])
import bpy, sys, os, json, math
from mathutils import Vector, Matrix, Euler
a = sys.argv[sys.argv.index('--') + 1:]
OUT, GH, RH, F0 = a[0], a[1], a[2], int(a[3])
HELD, EMPTY = (a[4], a[5]) if len(a) > 5 else (None, None)
E = lambda k, d: float(os.environ.get(k, d))
D = int(E('D', 3)); ARC = E('ARC', .18); SPIN = E('SPIN', 40); LIFT = E('LIFT', .07)
O = bpy.data.objects; sc = bpy.context.scene
F1, F2 = int(E('F1', 0)), int(E('F2', 0))
if not F2:
    for v in json.loads(sc['shots']).values() if isinstance(json.loads(sc['shots']), dict) else []:
        if isinstance(v, list) and v[0] <= F0 <= v[1]: F1, F2 = v
gh, rh = O[GH], O[RH]
coll = gh.users_collection[0]

def mk_stack():
    cols = [(.55, .08, .06), (.08, .25, .55), (.85, .62, .12)]
    root = bpy.data.objects.new('pass_prop', None); coll.objects.link(root)
    for i, c in enumerate(cols):
        me = bpy.data.meshes.new(f'pass_book{i}')
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(f'pass_book{i}', me); coll.objects.link(ob); ob.parent = root
        ob.scale = (.16 - .015 * i, .11, .035); ob.location = (.008 * (i % 2), 0, i * .037); ob.rotation_euler = (0, 0, .12 * (i - 1))
        m = bpy.data.materials.new(f'pass_book{i}'); m.use_nodes = True
        bs = m.node_tree.nodes.get('Principled BSDF'); bs.inputs['Base Color'].default_value = (*c, 1); bs.inputs['Roughness'].default_value = .6
        ob.data.materials.append(m)
    return root
p = O.get(os.environ.get('PROP', '')) or mk_stack()
p.animation_data_clear(); p.rotation_mode = 'XYZ'
W = {}
for f in range(F1, F2 + 1):
    sc.frame_set(f); W[f] = (gh.matrix_world.translation.copy(), rh.matrix_world.translation.copy())
up = Vector((0, 0, LIFT))
CATCH = os.environ.get('CATCH', 'chest')   # chest = Rick #23 f1346 two-hand carry at the chest; hand = rides the receiver's hand
RR = RH.rsplit('_hr3', 1)[0]; cam = O.get('cam_' + RR.split('_')[0])
def chest(f):
    sc.frame_set(f); a0, a1 = O[RR + '_ap-1'].matrix_world.translation, O[RR + '_ap1'].matrix_world.translation
    c = (a0 + a1) / 2 + Vector((0, 0, -E('CHESTDOWN', .16)))
    if cam: v = cam.matrix_world.translation - c; v.z = 0; c = c + v.normalized() * E('CHESTFWD', .10)
    return c, (a1 - a0).normalized()
if CATCH == 'chest':
    CH = {f: chest(f) for f in range(F0, F2 + 1)}
    W = {f: (W[f][0], CH[f][0] - Vector((0, 0, LIFT))) if f >= F0 else W[f] for f in W}
src = W[F0][0] + up; dst = W[min(F0 + D, F2)][1] + up
for f in range(F1, F2 + 1):
    if f <= F0: loc, rz = W[f][0] + up, 0.0
    elif f < F0 + D:
        t = (f - F0) / D; loc = src.lerp(dst, t) + Vector((0, 0, ARC * 4 * t * (1 - t))); rz = SPIN * t
    else: loc, rz = W[f][1] + up, 0.0   # lands dead and flat (Rick #21 f456-457), rides the receiver, no bounce
    p.location = loc; p.rotation_euler = (math.radians(rz * .35), math.radians(rz), 0)
    p.keyframe_insert('location', frame=f); p.keyframe_insert('rotation_euler', frame=f)
for fc in p.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
# receiver's hands grip the prop's sides from the landing frame (h3 targets keyed per frame; old keys after landing removed)
if CATCH == 'chest':
    L = F0 + D
    for sd in ('-1', '1'):
        h = O.get(RR + '_h3' + sd)
        if not h: continue
        if h.animation_data and h.animation_data.action:
            for fc in h.animation_data.action.fcurves:
                if fc.data_path == 'location':
                    for k in [k for k in fc.keyframe_points if k.co[0] >= L][::-1]: fc.keyframe_points.remove(k)
        for f in range(L, F2 + 1):
            sc.frame_set(f); c, ax = CH[f]
            wpos = c + up + ax * (float(sd) * E('GRIP', .10)) + Vector((0, 0, -.01))
            par = h.parent.matrix_world @ h.matrix_parent_inverse
            h.location = par.inverted() @ wpos
            h.keyframe_insert('location', frame=f)
            # noodle mid-handles: elbows hang below the shoulder->hand line so the arm wraps to the grip
            sh_ = O[RR + '_ap' + sd].matrix_world.translation
            for bn, t_, dz in (('_b3', .35, -.10), ('_b3b', .70, -.06)):
                bo = O.get(RR + bn + sd)
                if not bo: continue
                if bo.animation_data and bo.animation_data.action and f == L:
                    for fc in bo.animation_data.action.fcurves:
                        if fc.data_path == 'location':
                            for k in [k for k in fc.keyframe_points if k.co[0] >= L][::-1]: fc.keyframe_points.remove(k)
                pb = bo.parent.matrix_world @ bo.matrix_parent_inverse
                bo.location = pb.inverted() @ (sh_.lerp(wpos, t_) + Vector((0, 0, dz)) + ax * (float(sd) * .03))
                bo.keyframe_insert('location', frame=f)
        for fc in h.animation_data.action.fcurves:
            if fc.data_path == 'location':
                for k in fc.keyframe_points:
                    if k.co[0] >= L - 1: k.interpolation = 'CONSTANT'
# hand card swap on the release frame
if HELD and HELD in O and EMPTY in O:
    for nm, hide in ((HELD, True), (EMPTY, False)):
        for tw in ('', '_SHW'):
            ob = O.get(nm + tw)
            if not ob: continue
            ob.hide_render = not hide; k = ob.keyframe_insert('hide_render', frame=F0)
            ob.hide_render = hide; ob.keyframe_insert('hide_render', frame=F0 + 1)
print('PASSPROP_OK', p.name, 'F0', F0, 'D', D, 'range', F1, F2, 'dist %.2f' % (dst - src).length)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
