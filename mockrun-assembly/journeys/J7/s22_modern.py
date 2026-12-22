"""S22: the man in front photographs the tarts with a phone; the striped man wears a camera. After s22_arms.py."""
import bpy, sys, math
sys.path.insert(0, '/home/user/j78/code'); from armset import *
from mathutils import Matrix
a = sys.argv[sys.argv.index('--') + 1:]
LIKE = O['S22_tartbox_2']; C1 = 'S22_crowd_1'; C3 = 'S22_crowd_3'
def mat(n, rgb, e=.0, r=.4):
    m = bpy.data.materials.new('S22m_' + n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = r
    b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = e; return m
INK = mat('ink', (.012, .012, .015)); TEAL = mat('teal', (.10, .62, .62), .25); GREY = mat('grey', (.62, .07, .04), .25); LENS = mat('lens', (.25, .45, .75), .3); WHITE = mat('white', (1, 1, 1), 3)
def box(n, dx, dy, dz, m, loc=(0, 0, 0), par=None, bev=.0):
    me = bpy.data.meshes.new(n); import bmesh; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(dx, dy, dz), verts=bm.verts)
    if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co).y) > 1e-6], offset=bev, segments=4, affect='EDGES')
    bm.to_mesh(me); bm.free(); return fin(n, me, m, loc, par)
def disc(n, r, dy, m, loc, par):
    import bmesh; me = bpy.data.meshes.new(n); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=r, radius2=r, depth=dy)
    bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.pi / 2, 3, 'X')); bm.to_mesh(me); bm.free(); return fin(n, me, m, loc, par)
def fin(n, me, m, loc, par):
    o = bpy.data.objects.new(n, me); me.materials.append(m); twin(o, LIKE); o.location = loc
    if par: o.parent = par
    return o
def cam(f):
    m = [k for k in sorted(sc.timeline_markers, key=lambda k: k.frame) if k.frame <= f and k.camera]; return m[-1].camera if m else sc.camera
def basis(f, p):
    """x = screen right, y = away from the camera, z = up, at point p"""
    y = p - cam(f).matrix_world.translation; y.z *= .5; y.normalize(); x = y.cross(Vector((0, 0, 1))).normalized(); return Matrix((x, y, x.cross(y))).transposed()
def hide(o, f0, f1):
    for f, h in ((sc.frame_start - 1, True), (f0, False), (f1, True)):
        o.hide_render = o.hide_viewport = h; o.keyframe_insert('hide_render', frame=f); o.keyframe_insert('hide_viewport', frame=f)
    for c in o.animation_data.action.fcurves:
        for k in c.keyframe_points: k.interpolation = 'CONSTANT'
# --- phone: up in 8 frames, hold with a small sway, lean in, flash at 1612, down
UP, DN = 1587, 1626
L = O[C1 + '_lean']; AX = int(a[1]) if len(a) > 1 else 0; AMT = float(a[2]) if len(a) > 2 else 0.
for f in range(1585, 1650):
    k = e((f - 1597) / 9) * (1 - e((f - 1630) / 12)); d = [0, 0, 0]; d[AX] = AMT * k; L.delta_rotation_euler = d; L.keyframe_insert('delta_rotation_euler', frame=f)
def hand(f):
    s = O[C1 + '_ap1'].matrix_world.translation; B = basis(f, s); u = f - UP
    return s + B @ Vector((-.325, -.03, .10 + .008 * math.sin(u * .33) - .016 * max(0, 1 - abs(f - 1612) / 3)))
pose(C1, '1', hand, W(UP, 8, DN + 10, 10), .03)
P = box('S22_phone', .108, .012, .200, INK, bev=.016); box('S22_phone_back', .096, .004, .188, TEAL, (0, -.006, 0), P, .012)
box('S22_phone_cam', .040, .004, .062, INK, (.022, -.0095, .056), P, .012)
for z in (.071, .043): disc('S22_phone_lens%d' % (z * 1000), .010, .004, LENS, (.022, -.0125, z), P)
FL = disc('S22_phone_flash', .020, .003, WHITE, (-.012, -.014, .070), P)
P.rotation_mode = 'XYZ'
for f in range(1585, 1640):
    sc.frame_set(f); h = O[C1 + '_h31'].matrix_world.translation.copy(); B = basis(f, h)
    q = (B @ Matrix.Rotation(-.10, 3, 'Y')); P.location = h + q @ Vector((-.050, .012, .045)); P.rotation_euler = q.to_euler('XYZ', P.rotation_euler)
    P.keyframe_insert('location', frame=f); P.keyframe_insert('rotation_euler', frame=f)
for o in [P] + list(P.children): hide(o, UP, DN + 9)
FL.animation_data_clear(); hide(FL, 1612, 1615)
# --- camera on a neck strap for the striped man, riding on his chest
sc.frame_set(1590); LN = O[C3 + '_lean']; n = O[C3 + '_ap1'].matrix_world.translation.lerp(O[C3 + '_ap-1'].matrix_world.translation, .5); B = basis(1590, n)
K = box('S22_camera', .150, .03, .098, GREY, bev=.014)
box('S22_camera_top', .045, .028, .022, GREY, (0, 0, .057), K, .006); disc('S22_camera_ring', .037, .03, INK, (0, -.026, -.002), K); disc('S22_camera_glass', .024, .004, LENS, (0, -.043, -.002), K); box('S22_camera_dot', .016, .004, .010, WHITE, (-.042, -.016, .024), K)
for s in (-1, 1):
    st = box('S22_camera_strap%d' % s, .010, .004, .135, INK, (s * .040, -.002, .100), K); st.rotation_euler = (0, s * .10, 0)
M = Matrix.Translation(n + B @ Vector((0, -.05, -.125))) @ B.to_4x4(); K.parent = LN; K.matrix_parent_inverse = Matrix(); K.matrix_basis = LN.matrix_world.inverted() @ M
sc.frame_set(1590); h0 = O[C1 + '_head'].matrix_world.translation.copy(); sc.frame_set(1612); print('HEAD', AX, [round(x, 3) for x in basis(1612, h0).inverted() @ (O[C1 + '_head'].matrix_world.translation - h0)])
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('MODERN_OK')
