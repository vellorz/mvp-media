# post_J5b.py: run after legfix.sh. Spreads the bakers so heads do not overlap at the stop beat, lifts baker 2's soles onto the floor.
import bpy, math
O = bpy.data.objects; sc = bpy.context.scene; cam = O['cam_S19']
def fc(o, p, i=0): return next(c for c in o.animation_data.action.fcurves if c.data_path == p and c.array_index == i)
def shift(c, d, f0=-1e9):
    for k in c.keyframe_points:
        if k.co.x >= f0: k.co.y += d; k.handle_left.y += d; k.handle_right.y += d
    c.update()
for n, dx in (('S20_baker1', -0.13), ('S20_baker2', -0.12), ('S20_baker3', -0.17)):
    shift(fc(O[n], 'location', 0), dx); W = [o for o in O if o.name.startswith(n) and o.parent is None and o.name != n]; [setattr(o.delta_location, 'x', o.delta_location.x + dx) for o in W]; print('LOOSE', n, len(W))   # walk legs are baked in world space
c = fc(O['S20_baker2_whole'], 'location', 2)   # he stands from f1492: one height, soles on the boards
import os
Z = float(os.environ.get('Z2', '-0.0075'))
for k in c.keyframe_points:
    if k.co.x >= 1492: k.co.y = k.handle_left.y = k.handle_right.y = Z
c.update()
rz = fc(cam, 'rotation_euler', 2)
for k in rz.keyframe_points:   # end pan a little further so the shop man sits right and all four heads fit
    if k.co.x >= 1455: u = min(1, (k.co.x - 1455) / 25.0); k.co.y += math.radians(0.0) * u * u * (3 - 2 * u)
rz.update()
# S20 box: one hand lifts the lid and holds it, the box tips toward us, the other hand slides the paper in; then he shuts it, takes the key, locks it.
from mathutils import Vector, Matrix
def sm(a, b, f): u = max(0.0, min(1.0, (f - a) / float(b - a))); return u * u * (3 - 2 * u)
sc.frame_set(1399); PV = O.new('S20_box_tip', None); sc.collection.objects.link(PV); PV.location = (0.20, 101.63, 0.77); bpy.context.view_layer.update()
box = O['S2_ironbox']; bb = [box.matrix_world @ Vector(v) for v in box.bound_box]
for o in [o for o in O if o.name.startswith('S2_ironbox') and not (o.parent and o.parent.name.startswith('S2_ironbox'))]:
    m = o.matrix_world.copy(); o.parent = PV; o.matrix_parent_inverse = Matrix.Identity(4); an = o.animation_data and o.animation_data.action; L = PV.matrix_world.inverted() @ m
    if an and any(c.data_path == 'location' for c in an.fcurves): print('ANIM?', o.name)
    o.location = L.to_translation()
    if not an: o.rotation_mode = 'XYZ'; o.rotation_euler = L.to_euler('XYZ'); o.scale = L.to_scale()
for f in range(1399, 1430): PV.rotation_euler.x = 0.38 * sm(1406, 1413, f) * (1 - sm(1422, 1427, f)); PV.keyframe_insert('rotation_euler', index=0, frame=f)
me = bpy.data.meshes.new('S20_box_inside'); x0, x1, y0, y1, zt = .045, .355, 101.655, 101.845, max(v.z for v in bb) + 0.002
me.from_pydata([(x0, y0, zt), (x1, y0, zt), (x1, y1, zt), (x0, y1, zt)], [], [(0, 1, 2, 3)]); ins = O.new('S20_box_inside', me); sc.collection.objects.link(ins); ins.parent = PV; ins.location = -PV.location
mt = bpy.data.materials.new('box_inside'); mt.use_nodes = True; n = mt.node_tree.nodes['Principled BSDF']; n.inputs['Base Color'].default_value = (0.012, 0.006, 0.004, 1); n.inputs['Roughness'].default_value = 1; me.materials.append(mt)
ins.hide_render = True; ins.keyframe_insert('hide_render', frame=1399); ins.hide_render = False; ins.keyframe_insert('hide_render', frame=1406); ins.hide_render = True; ins.keyframe_insert('hide_render', frame=1427)
sc.frame_set(1441); C = cam.matrix_world.translation.copy(); B = O['S20_key_bow'].matrix_world.translation.copy()
def los(P, y): return C.lerp(P, (y - C.y) / (P.y - C.y))   # the point at arm's depth that covers P on screen
def curve_len(p): return sum((a - b).length for a, b in zip(p, p[1:]))
S = 'S20_shopman_'; pap = O['recipe_S20']; pap.constraints.clear(); pap.animation_data_clear() if False else None
def flat(name, c, s):   # paper keeps its own light: it went grey in the shadow of the shop man
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes['Principled BSDF']; n.inputs['Base Color'].default_value = (*c, 1); n.inputs['Emission Color'].default_value = (*c, 1); n.inputs['Emission Strength'].default_value = s; n.inputs['Roughness'].default_value = 1; return m
V, F, M = [(-.07, -.07, 0), (.07, -.07, 0), (.07, .07, 0), (-.07, .07, 0)], [(0, 1, 2, 3)], [0]
for z in (.0012, -.0012):
    for i, (y_, x_) in enumerate(((.050, .030), (.026, .052), (.008, .046), (-.010, .052), (-.028, .040), (-.046, .050))):
        k0 = len(V); h_ = .006 if i == 0 else .0032; x_a = -.030 if i == 0 else -.052; V += [(x_a, y_ - h_, z), (x_, y_ - h_, z), (x_, y_ + h_, z), (x_a, y_ + h_, z)]; F.append((k0, k0 + 1, k0 + 2, k0 + 3)); M.append(1)
pm = bpy.data.meshes.new('recipe_sheet'); pm.from_pydata(V, [], F); pm.materials.append(flat('recipe_cream', (.86, .72, .46), .45)); pm.materials.append(flat('recipe_ink', (.10, .04, .02), 0)); [setattr(p, 'material_index', m) for p, m in zip(pm.polygons, M)]; pap.data = pm
# he leans back while the lid goes up so the box and the recipe stay in view, and leans in again to shut it (the motion chain leaned him over the box)
lf = fc(O[S + 'lean'], 'rotation_euler', 1); ln = [(1399, 3.0), (1404, 1.0), (1412, -5.5), (1420, -3.5), (1423, -3.0), (1427, 3.5), (1432, 1.5), (1438, 4.0), (1452, None)]
orig = {f: lf.evaluate(f) for f in range(1399, 1456)}
def lean_at(f):
    k = max(i for i, (a_, _) in enumerate(ln) if a_ <= f); k = min(k, len(ln) - 2); (fa, va), (fb_, vb) = ln[k], ln[k + 1]
    va = math.radians(va); vb = orig[f] if vb is None else math.radians(vb); return va + (vb - va) * sm(fa, fb_, f)
nv = {f: lean_at(f) for f in range(1399, 1453)}
for f, v in nv.items(): lf.keyframe_points.insert(f, v).interpolation = 'LINEAR'
lf.update()
base = {}; rec = []
for f in range(1399, 1456): sc.frame_set(f); base[f] = {n: O[S + n].matrix_world.translation.copy() for n in ('h31', 'h3-1', 'ap1', 'ap-1')}
for f in range(1399, 1456):
    sc.frame_set(f); bpy.context.view_layer.update(); lean = O[S + 'lean'].matrix_world.copy(); y = base[f]['h31'].y; b = base[f]; pv = O['S2_ironbox_lid_pv'].matrix_world
    lip = los(pv @ Vector((0.04, -0.262, 0.02)), y - 0.01); pocket = lean @ Vector((0.17, -0.03, 0.02)); t = sm(1438, 1443, f)
    key = los(B, y) + Vector((-0.012 - 0.010 * t, 0, 0.012 - 0.022 * t))
    R = b['h31'].lerp(lip, sm(1399, 1405, f)).lerp(pocket, sm(1427, 1432, f)).lerp(key, sm(1432, 1437, f)).lerp(b['h31'], sm(1446, 1453, f))
    chest = lean @ Vector((0.0, -0.05, 0.20)); over = los(Vector((0.20, 101.73, 1.10)), y - 0.03); slot = los(Vector((0.20, 101.73, 0.99)), y - 0.03)
    Lh = chest.lerp(over, sm(1405, 1412, f)).lerp(slot, sm(1413, 1420, f)).lerp(b['h3-1'], sm(1422, 1430, f))
    for side, H in (('1', R), ('-1', Lh)):
        A = b['ap' + side]; D = H - A; sag = 0.0
        for _ in range(60):   # keep the drawn arm the same length: bend it more when the hand is near
            q1, q2 = A + D * .33 + Vector((0, 0, -sag)), A + D * .67 + Vector((0, 0, -sag * .9))
            if curve_len([A, q1, q2, H]) >= 0.43: break
            sag += 0.004
        w = sm(1399, 1400, f) if side == '1' else 1.0; w *= 1 - sm(1450, 1455, f) if side == '1' else 1 - sm(1424, 1430, f)
        iv = lean.inverted()
        for nm, P, ww in (('h3' + side, H, 1.0), ('b3' + side, q1, w), ('b3b' + side, q2, w)): o = O[S + nm]; rec.append((o, f, o.location.lerp(iv @ P, ww) if nm[0] == 'b' else iv @ P))
    if f in (1405, 1411, 1416, 1420, 1437): print('ARM', f, round((R - b['ap1']).length, 3), round((Lh - b['ap-1']).length, 3))
    d = sm(1408, 1412, f); yp = (Lh.y - 0.01) + d * (101.73 - Lh.y + 0.01); P = C + ((Lh + Vector((0, 0, -0.055))) - C) * ((yp - C.y) / (Lh.y - C.y)); P.z -= 0.10 * sm(1419, 1423, f)
    if f <= 1426:
        pap.location = P; pap.keyframe_insert('location', frame=f); k = (yp - C.y) / (Lh.y - C.y); k *= 1.25; pap.scale = (0.75 * k, k, k); pap.keyframe_insert('scale', frame=f)
for o, f, v in rec: o.location = v; o.keyframe_insert('location', frame=f)
lx = fc(cam, 'location', 0)
for k in lx.keyframe_points:
    if k.co.x < 1399: k.co.y += 0.06; k.handle_left.y += 0.06; k.handle_right.y += 0.06
lx.update()
for n in ('S2_vault_table_leg', 'S2_vault_table_leg.001'):   # stood right behind his legs and read as extra legs
    m = O[n].matrix_world.copy(); m.translation.x += 0.31; O[n].matrix_world = m
# S19 starts wide so the baker wheeling the oven in is whole on screen, then pushes in slowly
lc = cam.data.animation_data.action.fcurves.find('lens')
for f in range(1357, 1399): u = (f - 1357) / 41.0; lc.keyframe_points.insert(f, 14.9 + 0.6 * u * u * (3 - 2 * u)).interpolation = 'LINEAR'
lc.update()
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath); print('POST_J5b OK')
