# act_s20.py: "hid the recipe in a locked room where only a few bakers were allowed" f1399-1509.
# f1399 he lifts the lid, paper in the other hand | f1408-1452 his own view: paper in, lid shut, padlock hooked, snapped, key in, turned, out, tug
# f1452 his face: eyes left and right, key into the apron pocket | f1456 three bakers walk in, each his own way; a fourth hat is told to stop.
import bpy, math, os, sys
from mathutils import Vector, Matrix
from perf import *
from props2 import *
A, V0, V1, B = 1399, 1408, 1452, 1509
Y = 100.0
def lerp_keys(keys, f): return track(keys, f)
def key1(o, path, idx, vals):
    if o.animation_data and o.animation_data.action:
        c = o.animation_data.action.fcurves.find(path, index=idx)
        if c: o.animation_data.action.fcurves.remove(c)
    for f, v in sorted(vals.items()): getattr(o, path)[idx] = v; o.keyframe_insert(path, index=idx, frame=f)
    for k in o.animation_data.action.fcurves.find(path, index=idx).keyframe_points: k.interpolation = 'LINEAR'
def run():
    O = bpy.data.objects; sc = bpy.context.scene; cam = O['cam_S19']; import rick_props as P
    for c in O['S20_box_tip'].animation_data.action.fcurves: c.mute = True
    O['S20_box_tip'].animation_data_clear(); O['S20_box_tip'].rotation_euler = (0, 0, 0)
    P.install_box(); O = bpy.data.objects; fr = range(A, B)
    lid, hasp, sw, lb, ky = O['S2_ironbox_lid_pv'], O['BOX_hasp_pv'], O['BOX_lock_swing'], O['BOX_lock_body'], O['BOX_key']; grip, lgrip = O['BOX_KEY_GRIP'], O['BOX_LID_GRIP']
    T = lambda *k: {f: track(list(k), f) for f in fr}
    key1(lid, 'rotation_euler', 0, T((A, -.12), (1407, -1.25), (1419, -1.25), (1425, 0.0)))
    key1(hasp, 'rotation_euler', 0, T((A, -1.0), (1425, -1.0), (1429, 0.0)))
    base = sw.location.copy()   # the lock comes in from the left, tilted, short leg through the staple first, and settles on it
    off = [(1426, (-.17, -.05, -.02)), (1429, (-.050, -.012, .006)), (1432, (0.0, 0.0, 0.0))]
    for i in range(3): key1(sw, 'location', i, {f: base[i] + track(off, f)[i] for f in fr})
    jolt = lambda f: .10 * math.sin((f - 1435) * 1.5) * math.exp(-(f - 1435) / 2.) if f >= 1435 else 0
    tug = lambda f: -.50 * abs(math.sin(math.pi * (f - 1449) / 1.6)) if 1449 <= f < 1452 else 0       # two short pulls: it holds
    tip = [(1434.5, 0.0), (1436.4, -.92), (1439.6, -.92), (1441, -.62), (1443.6, -.62), (1444.8, -.92), (1447.6, -.92), (1449, -.08), (1454, 0.0)]
    key1(sw, 'rotation_euler', 0, {f: track(tip, f) + jolt(f) * .4 + tug(f) for f in fr})
    key1(sw, 'rotation_euler', 1, T((1426, .75), (1432, 0.0)))
    key1(lb, 'location', 2, {f: -.018 * (1 - sm((f - 1433.2) / 1.6)) for f in fr}); key1(lb, 'rotation_euler', 2, T((1426, .9), (1431, .55), (1433, 0.0)))
    # key: in from the right, lines up under the lock, slides in, quarter turn, back, out
    k0 = ky.location.copy(); path = [(1434, (.20, .12, -.05)), (1436.4, (.045, .035, .030)), (1437.4, (.004, .001, .049)), (1438.2, (0.0, 0.0, .046)), (1440, (0.0, 0.0, 0.0)), (1444.5, (0.0, 0.0, 0.0)), (1446.5, (0.0, 0.0, .047)), (1448, (.09, .02, .042)), (1449.5, (.26, .04, .03))]      # seat +z = down, out of the lock; +y = towards us
    for i in range(3): key1(ky, 'location', i, {f: k0[i] + track(path, f)[i] for f in fr})
    key1(ky, 'rotation_euler', 2, T((1440, 0.0), (1442.4, 1.57), (1443.4, 1.57), (1444.5, 0.0)))
    tree = lambda o: [o] + [x for c in o.children for x in tree(c)]
    for o in tree(sw):
        if o.type == 'MESH': o.animation_data_clear(); vis(o, (1426, B)) if not o.name.startswith('BOX_key') else vis(o, (1435, 1449))
    bm_ = O['BOX_lock_face'].data.materials[0].copy(); bm_.name = 'v2_brass_flat'; p_ = next(n for n in bm_.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p_.inputs['Metallic'].default_value = 0; p_.inputs['Roughness'].default_value = .9; L_ = bm_.node_tree.links; src = p_.inputs['Base Color'].links[0].from_socket; hs = bm_.node_tree.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value = .13; L_.new(src, hs.inputs['Color']); L_.new(hs.outputs[0], p_.inputs['Base Color']); L_.new(src, p_.inputs['Emission Color']); p_.inputs['Emission Strength'].default_value = .78
    for n in ('BOX_lock_face', 'S2_ironbox_padlock'):       # shiny brass flipped between yellow and orange as it tilted
        for q in O[n].material_slots: q.link = 'OBJECT'; q.material = bm_
    ks = O['BOX_key_seat']; kh = mesh('BOX_lock_keyhole', [flat('v2_keyhole', (.02, .015, .01))], lambda bm: box(bm, .0160, .0092, .0006, Matrix.Translation((.0034, 0, 0)))      # the real opening: round hole plus slot, 16 x 9.2 mm
                )
    kh.parent = lb; kh.matrix_parent_inverse = Matrix.Identity(4); kh.location = ks.location.copy(); kh.location.z = min((lb.matrix_world.inverted() @ m.matrix_world @ v.co).z for m in [x for x in O if x.name in ('BOX_lock_face', 'BOX_lock_pins')] for v in m.data.vertices) - .0004; vis(kh, (1426, B))
    for m in [o for o in O if o.name == 'S2_VAULT_motes']: vis(m, (A, V0), (V1, B))      # dust right at the lens reads as white dots in his own view
    # ---- camera ------------------------------------------------------------------------------------------------------------------
    camkeys(cam, [(1401, (.38, 98.6, 1.02), (.06, 101.4, 1.10), 47), (V0, (.36, 98.7, 1.04), (.08, 101.4, 1.12), 52)], 1401, V0, put, curves)
    camkeys(cam, [(V0, (.20, 101.10, 1.36), (.20, 101.72, .905), 29), (1419, (.20, 101.11, 1.35), (.20, 101.72, .905), 30), (1431, (.20, 101.13, 1.22), (.20, 101.605, .845), 44), (1438, (.20, 101.13, 1.20), (.20, 101.60, .842), 50), (V1, (.20, 101.14, 1.19), (.20, 101.60, .842), 54)], V0, V1, put, curves)
    camkeys(cam, [(V1, (.25, 99.0, 1.10), (-.08, 101.4, 1.10), 52), (1457, (.27, 98.95, 1.09), (-.10, 101.4, 1.08), 50), (1467, (.42, 98.6, 1.0), (-.66, 101.2, .86), 25), (1480, (.42, 98.6, 1.0), (-.78, 101.2, .84), 22.0), (B, (.42, 98.6, 1.0), (-.82, 101.2, .84), 21.5)], V1, B, put, curves)
    import s20cam; s20cam.apply()        # track K's closer view of the bakers
    for i in range(3):
        c = cam.animation_data.action.fcurves.find('delta_rotation_euler', index=i)
        if c: print('DELTA', i, [round(c.evaluate(f), 3) for f in (1399, 1401, 1403, 1405)])
    # ---- shop man ----------------------------------------------------------------------------------------------------------------
    pap = O['recipe_S20']; pap.animation_data_clear(); pap.constraints.clear()
    lidw = lambda f: lgrip.matrix_world @ Vector((.02, 0, 0))
    s = Perf('S20_shopman', 'shopman', A, V0, cam); s.show = [(A, V0)]
    s.set(x=[(A, -.10)], y=[(A, 101.40)], yaw=[(A, 0)], lean=[(A, 6), (1403, 2), (V0, -3)], hip=[(A, -.03), (1406, 0)], face=[(A, 'side_eye')], head=[(A, (.01, -.01, 4)), (1406, (0, 0, -2))])
    s.arm[1] = [(A, ('w', lidw, 'plane'))]; s.arm[-1] = [(A, ('at', -.075, .03)), (1406, ('at', -.05, .10))]; s.bake()
    q = Perf('S20_shopman', 'shopman', V0, V1, cam); q.show = []; q.set(x=[(V0, -.10)], y=[(V0, 101.40)]); q.bake()
    t = Perf('S20_shopman', 'shopman', V1, B, cam); C1, C2, C3 = 1471, 1485, 1497
    t.set(x=[(V1, -.10), (1460, -.10), (1468, -.15), (B, -.15)], y=[(V1, 101.40)], yaw=[(V1, 0), (1462, -45)],
          face=[(V1, 'smug+lookL'), (1455, 'smug+lookR'), (1459, 'smug_grin'), (1466, 'neutral'), (C1, 'content'), (1477, 'neutral'), (C2, 'content'), (1490, 'neutral'), (C3, 'smug_grin')],
          lean=[(V1, 3), (1454, -4), (1457, 5), (1461, -2), (1468, -5), (C1, 5), (1476, 0), (1483, -4), (C2 + 1, 6), (1491, 0), (1495, -4), (C3 + 1, 7), (1503, 2), (B, 0)], hip=[(V1, -.03), (1458, .0), (1463, -.02), (1469, .01), (C1, -.035), (1476, 0), (1483, .01), (C2, -.035), (1490, 0), (1495, .015), (C3, -.045), (1503, 0)],
          hx=[(V1, .01), (1455, -.02), (1459, .02), (1475, .025), (1488, -.015), (1500, .02)],
          head=[(V1, (0, 0, 0)), (1454, (-.02, 0, -5)), (1457, (.02, 0, 6)), (1461, (0, 0, 0)), (1468, (0, .006, 4)), (C1, (-.01, -.024, -9)), (1476, (0, .004, 2)), (1482, (0, .006, 4)), (C2, (-.01, -.024, -9)), (1490, (0, 0, 2)), (1494, (0, .008, 5)), (C3, (-.01, -.026, -10)), (1503, (.01, 0, 4)), (B, (.01, 0, 3))])
    t.feet = {1: [(1300, 1301, -.03, 101.40), (1464, 1468, -.09, 101.40)], -1: [(1300, 1301, -.15, 101.40), (1460, 1464, -.21, 101.40)]}
    cnt = lambda z: ('at', -.20, z - .10)      # counts them in on his fingers, towards the door: one, two, three
    t.arm[1] = [(V1, ('at', .13, .20)), (1454, ('at', .13, .20)), (1459, ('at', .035, .015), 5), (1462, ('hip',), 3), (1465, ('hip',)), (C1 - 1, cnt(.44), 5), (C1 + 3, cnt(.38), 3), (C2 - 4, cnt(.38)), (C2 - 1, cnt(.45), 3), (C2 + 3, cnt(.385), 3), (C3 - 4, cnt(.385)), (C3 - 1, cnt(.47), 3), (C3 + 4, cnt(.40), 4), (B, cnt(.41))]
    t.arm[-1] = [(V1, ('hip',))]; t.bake()
    ink = O['S20_shopman_n31'].data.materials[0]
    for i, (f0, an) in enumerate(((C1 - 2, -14), (C2 - 2, 8), (C3 - 2, 30))):
        g = mesh('S20_count%d' % i, [ink], lambda bm: cyl(bm, .0088, .060, Matrix.Rotation(math.radians(an), 4, 'Y') @ Matrix.Translation((0, 0, .046)) @ Matrix.Rotation(math.pi / 2, 4, 'Y'), seg=14)); vis(g, (f0, B))
        follow(g, f0, B, lambda f: Matrix.Translation(O['S20_shopman_h31'].matrix_world.translation) @ O['S20_shopman'].matrix_world.to_3x3().to_4x4() @ Matrix.Scale(min(1, .4 + .3 * (f - f0)), 4))
    # small key he pockets
    pk = mesh('S20_key_pocket', [O['BOX_key_m'].data.materials[0]], lambda bm: (cyl(bm, .006, .085, Matrix.Translation((.035, 0, 0))), box(bm, .016, .006, .026, Matrix.Translation((.066, 0, -.012))), [cyl(bm, .0055, .013, Matrix.Rotation(a * math.tau / 14, 4, 'Y') @ Matrix.Translation((0, 0, .018)), seg=8) for a in range(14)]))
    vis(pk, (V1, 1459)); kt = [(V1, 60), (1455, 60), (1459, -80)]
    follow(pk, V1, 1459, lambda f: Matrix.Translation(O['S20_shopman_h31'].matrix_world.translation) @ O['S20_shopman'].matrix_world.to_3x3().to_4x4() @ Matrix.Translation((0, .006 if f > 1457 else -.012, 0)) @ Matrix.Rotation(-math.radians(track(kt, f)), 4, 'Y') @ Matrix.Translation((.018, 0, 0)))
    # paper: chest hand first, then the left hand of his own view
    def papm(f):
        if f < V0: return Matrix.Translation(O['S20_shopman_h3-1'].matrix_world.translation) @ O['S20_shopman'].matrix_world.to_3x3().to_4x4() @ Matrix.Translation((.045, -.012 + .02, .062)) @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Scale(.95, 4)
        p = track([(V0, (.02, 101.55, .985)), (1411, (.10, 101.66, 1.07)), (1414, (.17, 101.735, 1.055)), (1419, (.17, 101.735, .865)), (1420, (.17, 101.735, .855))], f); r = track([(V0, 48), (1412, 62), (1416, 80)], f)
        return Matrix.Translation(p) @ Matrix.Rotation(math.radians(r), 4, 'X') @ Matrix.Rotation(math.radians(track([(V0, 14), (1414, 0)], f)), 4, 'Z') @ Matrix.Scale(1.05, 4)
    vis(pap, (A, 1426)); follow(pap, A, 1426, papm)
    pov(cam, lgrip, grip, pap)
    bakers(cam)
def pov(cam, lgrip, grip, pap):
    """his own two arms: ink arms from the bottom corners, a mitten with a thumb that closes round what it holds"""
    O = bpy.data.objects; sc = bpy.context.scene; ink = O['S20_shopman_n31'].data.materials[0]; lb = O['BOX_lock_body']; sw = O['BOX_lock_swing']; hasp = O['BOX_hasp_pv']
    lockL = lambda f: lb.matrix_world @ Vector((-.036, .004, -.066)); W = lambda *p: (lambda f: Vector(p))
    papL = lambda f: pap.matrix_world @ Vector((-.052, .030, .006)); lidR = lambda f: lgrip.matrix_world @ Vector((.035, .0, .004))
    haspR = lambda f: hasp.matrix_world @ Vector((.010, -.012, -.030)); lockB = lambda f: lb.matrix_world @ Vector((.034, -.004, -.104))
    keyR = lambda f: grip.matrix_world @ Vector((0, 0, .019))
    seq = {'L': [(V0, papL), (1416, papL, 1), (1419, W(.115, 101.60, 1.005), 2), (1423, W(.02, 101.45, .90), 4), (1426, lockL, 3), (V1, lockL, 1)],
           'R': [(V0, lidR), (1425, lidR, 1), (1427, haspR, 2), (1429, haspR, 1), (1432, lockB, 3), (1434, lockB, 1), (1436, keyR, 2), (V1, keyR, 1)]}
    pts = {}
    for f in range(V0, V1):
        sc.frame_set(f); M = cam.matrix_world.copy(); lens = cam.data.lens
        for sd, ks in seq.items():
            i = max(j for j, k in enumerate(ks) if k[0] <= f); p = ks[i][1](f)
            if i + 1 < len(ks):
                n = ks[i + 1]; d = n[2]; u = sm((f - n[0] + d) / float(d)); p = p.lerp(n[1](f), u); p = p + Vector((0, -.02, .02)) * math.sin(math.pi * u) if 0 < u < 1 and n[1] is not ks[i][1] else p
            sg = -1 if sd == 'L' else 1; dep = .30; S = M @ Vector((sg * (10.125 / lens * dep + .02), -(18 / lens * dep) * .80, -dep)); D = p - S
            c1 = S + D * .36 + M.to_3x3() @ Vector((sg * .035, -.012, 0)); c2 = S + D * .74 + M.to_3x3() @ Vector((sg * .022, -.006, 0)); pts[sd, f] = (S, c1, c2, p, M.to_quaternion())
    for sd in 'LR':
        n = 'S20_pov_arm' + sd; cu = bpy.data.curves.new(n, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0098; cu.bevel_resolution = 5; cu.use_fill_caps = True; cu.resolution_u = 14; sp = cu.splines.new('NURBS'); sp.points.add(3); sp.order_u = 4; sp.use_endpoint_u = True
        a = bpy.data.objects.new(n, cu); coll().objects.link(a); cu.materials.append(ink); vis(a, (V0, V1)); a.visible_shadow = True
        for f in range(V0, V1):
            for j in range(4): sp.points[j].co = (*pts[sd, f][j], 1); sp.points[j].keyframe_insert('co', frame=f)
        sg = -1 if sd == 'L' else 1
        def hand(bm):
            import bmesh as B_
            B_.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=1, matrix=Matrix.Diagonal((.0185, .0185, .016, 1)))
            B_.ops.create_uvsphere(bm, u_segments=18, v_segments=12, radius=1, matrix=Matrix.Translation((-sg * .014, .011, .005)) @ Matrix.Rotation(sg * math.radians(40), 4, 'Z') @ Matrix.Diagonal((.0075, .0160, .0075, 1)))
            for g in bm.faces: g.smooth = True
        h = mesh('S20_pov_hand' + sd, [ink], hand); vis(h, (V0, V1)); follow(h, V0, V1, lambda f: Matrix.Translation(pts[sd, f][3]) @ pts[sd, f][4].to_matrix().to_4x4())
def bakers(cam):
    O = bpy.data.objects; C = 1300
    # A: tall, struts in with a rolling pin on his shoulder, plants himself, fist on the hip
    a = Perf('S20_baker1', 'baker1', 1455, B, cam, 1.06, .95)
    a.set(x=[(1455, -1.50), (1475, -.68), (B, -.68)], y=[(1455, 100.95), (1475, 101.42)], yaw=[(1455, 45), (1477, 0)], lean=[(1455, -8), (1475, -9), (1479, 5), (1484, -3), (1496, -6), (B, -3)], hip=[(1475, 0), (1477, 0), (1480, -.108), (1483, .0)], hx=[(1480, 0), (1488, .02), (1502, -.015)],
          head=[(1455, (0, 0, 3)), (1475, (0, 0, 3)), (1479, (0, -.01, -3)), (1486, (0, 0, 4)), (1500, (-.01, 0, -5))], face=[(1455, 'smug'), (1478, 'proud'), (1492, 'side_eye')])
    a.walks = [(1453, 1475, 6, 1, {1: .125, -1: -.05})]; a.arm[-1] = [(1455, ('at', .06, .19)), (1477, ('at', -.15, .16), 3)]; a.arm[1] = [(1455, ('hang',)), (1482, ('hip',), 5)]; a.bake()
    pin = mesh('S20_rollpin', [flat('v2_pin', (.74, .49, .24)), flat('v2_pinend', (.45, .24, .10))], lambda bm: (cyl(bm, .040, .27, Matrix.Translation((.23, 0, 0)), seg=28), cyl(bm, .0125, .115, Matrix.Translation((.045, 0, 0)), mi=1), cyl(bm, .0125, .075, Matrix.Translation((.40, 0, 0)), mi=1)))
    vis(pin, (1455, B)); ang = [(1455, 142), (1475, 142), (1479, 98), (1488, 101), (B, 97)]
    follow(pin, 1455, B, lambda f: Matrix.Translation(O['S20_baker1_h3-1'].matrix_world.translation) @ O['S20_baker1'].matrix_world.to_3x3().to_4x4() @ Matrix.Translation((0, -.045, 0)) @ Matrix.Rotation(-math.radians(track(ang, f)), 4, 'Y') @ Matrix.Translation((-.03, 0, 0)))
    # B: round, quick short steps, wiping both hands on his apron all the way
    b = Perf('S20_baker2', 'baker2', 1468, B, cam, .94, 1.34)
    wob = [(f, (4 if i % 2 else -4)) for i, f in enumerate(range(1466, 1491, 6))] + [(1494, -2), (1501, 4), (B, 0)]
    b.set(x=[(1468, -1.62), (1489, -1.15), (B, -1.15)], y=[(1468, 100.95), (1489, 101.24)], yaw=[(1468, 45), (1491, 0)], lean=wob, hip=[(1468, -.015), (1489, -.015), (1492, -.05), (1497, -.01)], head=[(1468, (0, 0, -3)), (1492, (0, -.015, 5)), (1500, (.01, 0, -5))],
          face=[(1468, 'skeptical'), (1480, 'happy'), (1495, 'content')])
    b.walks = [(1465, 1489, 6, -1, {1: .035, -1: -.04})]; b.arm = {1: [(1468, ('hang',)), (1491, ('at', .07, .06), 2)] + [(1494 + 3 * i, ('at', .02 if i % 2 else .085, .10 if i % 2 else .03), 3) for i in range(5)], -1: [(1468, ('at', .05, .05))] + [(1470 + 3 * i, ('at', .015 if i % 2 else .085, .02 if i % 2 else .09), 3) for i in range(6)] + [(1491, ('at', -.05, .05), 2)] + [(1494 + 3 * i, ('at', -.085 if i % 2 else -.02, .03 if i % 2 else .10), 3) for i in range(5)]}; b.bake()
    # C: young, small, long careful steps, a tray of tarts high on one palm and his eyes on it
    c = Perf('S20_baker3', 'baker3', 1481, B, cam, .88, .92)
    c.set(x=[(1481, -1.98), (1501, -1.60), (B, -1.60)], y=[(1481, 100.72), (1501, 100.90), (B, 100.90)], yaw=[(1481, 45)], lean=[(1481, -5), (1490, 3), (1496, -5), (1501, 6), (1505, -2), (B, -2)], hip=[(1481, -.02), (1501, 0)], head=[(1481, (0, 0, -8)), (1498, (0, 0, -8)), (1504, (.01, 0, 3))], face=[(1481, 'nervous'), (1501, 'grin')])
    c.walks = [(1477, 1501, 11, 1, {1: .10, -1: -.09})]; c.arm[-1] = [(1481, ('at', .27, .36)), (1492, ('at', .28, .40)), (1501, ('at', .26, .35)), (B, ('at', .27, .37))]; c.bake()
    tray = mesh('S20_tray', [flat('v2_tray', (.10, .105, .12), rough=.5)], lambda bm: (box(bm, .30, .20, .010, Matrix.Translation((0, 0, .005)), bev=.003), box(bm, .31, .008, .022, Matrix.Translation((0, -.10, .012))), box(bm, .31, .008, .022, Matrix.Translation((0, .10, .012))), box(bm, .008, .20, .022, Matrix.Translation((-.152, 0, .012))), box(bm, .008, .20, .022, Matrix.Translation((.152, 0, .012)))))
    def tarts(bm):
        for i, (x, y) in enumerate([(-.095, -.045), (0, -.045), (.095, -.045), (-.095, .05), (0, .05), (.095, .05)]):
            T_ = Matrix.Translation((x, y, .026)); up = Matrix.Rotation(-math.pi / 2, 4, 'Y'); cyl(bm, .030, .032, T_ @ up, r2=.042); cyl(bm, .035, .004, Matrix.Translation((0, 0, .0165)) @ T_ @ up, mi=1)
            for q in range(4): cyl(bm, .0085 - .001 * q, .002, Matrix.Translation((.019 * math.cos(q * 1.7 + i), .019 * math.sin(q * 1.7 + i), .0195)) @ T_ @ up, seg=10, mi=2)
    tt = mesh('S20_tray_tarts', [flat('v2_crust', (.30, .125, .030)), flat('v2_custard', (.46, .215, .020)), flat('v2_burnt', (.012, .006, .004))], tarts)
    vis(tray, (1481, B)); vis(tt, (1481, B)); wb = lambda f: math.radians(3 * math.sin(f * .55))
    pm = lambda f: Matrix.Translation(O['S20_baker3_h3-1'].matrix_world.translation) @ O['S20_baker3'].matrix_world.to_3x3().to_4x4() @ Matrix.Translation((.0, .06, .030)) @ Matrix.Rotation(wb(f), 4, 'Y') @ Matrix.Rotation(math.radians(20), 4, 'X')
    follow(tray, 1481, B, pm); follow(tt, 1481, B, pm)
