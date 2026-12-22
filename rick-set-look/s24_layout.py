"""s24_layout.py: S24 table and back wall with nothing touching. Moves only things that lie or hang still; run it before the hands and the tray are posed.
  python(bpy) s24_layout.py IN.blend OUT.blend      or  import s24_layout; s24_layout.apply()
Safe to run twice (a second run changes nothing)."""
import bpy, sys, math
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
O = None                   # set in apply(): opening a file makes an older list stale
TABLE_X0 = 198.60          # new left end of the table: it no longer runs into the oven face and sill
TOP = .910


def _move(o, d):
    m = o.matrix_world.copy(); m.translation += Vector(d); o.matrix_world = m


def _size(o, k):
    """scale about its own origin"""
    m = o.matrix_world.copy(); t = m.translation.copy(); o.matrix_world = Matrix.Translation(t) @ Matrix.Scale(k, 4) @ Matrix.Translation(-t) @ m


def _tree(o):
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); t = BVHTree.FromPolygons([o.matrix_world @ v.co for v in me.vertices], [p.vertices[:] for p in me.polygons]); e.to_mesh_clear(); return t


def _low(o): return min((o.matrix_world @ v.co).z for v in o.data.vertices)


def _drop(o, on, step=.0005):
    """lower o until it is just clear of the objects in `on`"""
    T = [_tree(x) for x in on]
    for _ in range(600):
        _move(o, (0, 0, -step)); bpy.context.view_layer.update(); t = _tree(o)
        if any(t.overlap(x) for x in T): _move(o, (0, 0, step * 1.5)); bpy.context.view_layer.update(); return
    raise RuntimeError(o.name + ' never landed')


def table():
    t = O['S2_table_top']; inv = t.matrix_world.inverted(); xs = [(t.matrix_world @ v.co).x for v in t.data.vertices]; mid = (min(xs) + max(xs)) / 2
    d = TABLE_X0 - min(xs)
    if t.data.users > 1: t.data = t.data.copy()
    for v in t.data.vertices:
        w = t.matrix_world @ v.co
        if w.x < mid: v.co = inv @ (w + Vector((d, 0, 0)))
    for n in ('S2_table_leg', 'S2_table_leg.001'): _move(O[n], (d, 0, 0))
    for n, d in (('S2_sack', (0, .10, 0)), ('S2_sack.002', (-.085, .11, 0))):       # sacks stand clear of the table legs
        for q in (n, n.replace('sack', 'sack_neck'), n.replace('sack', 'sack_flour')): _move(O[q], d)
    for n in ('S2_paddle_blade', 'S2_paddle_handle'): _move(O[n], (0, -.13, 0))
    pin()
    # cooling tray on its own stand, beside the table's end; it sat inside the table top and against the rolling pin
    st, tr = O['S2_cool_stand'], O['S2_cool_tray']; _move(st, (-.21, -.09, 0)); _move(tr, (-.21, -.09, -.0140))
    # eggs: three lie in the bowl, two beside it
    bowl = O['S2_bowl.005']; c = bowl.matrix_world.translation.copy(); eggs = [O['S2_egg' + s] for s in ('', '.001', '.002', '.003', '.004')]; tab = O['S2_table_top']; done = []
    for i, e in enumerate(eggs):
        r = Matrix.Rotation(math.radians((25, 145, 265, 70, 20)[i]), 4, 'Z') @ Matrix.Rotation(math.radians((62, 58, 65, 90, 90)[i]), 4, 'X'); s = e.matrix_world.to_scale()
        if i < 3: a = math.radians(90 + 120 * i); p = (c.x + .031 * math.cos(a), c.y + .031 * math.sin(a), 1.02)
        else: p = ((c.x + .150, c.y + .010, 1.02), (c.x + .205, c.y - .052, 1.02))[i - 3]
        e.matrix_world = Matrix.Translation(p) @ r @ Matrix.Diagonal((*s, 1)); bpy.context.view_layer.update(); _drop(e, [bowl, tab] + done); done.append(e)


def pin():
    """rolling pin: light wood with two turned handles (it was a dark log), clear of the table's end and the empty tins"""
    p = O['S2_rollingpin']; m = p.matrix_world; ws = [m @ v.co for v in p.data.vertices]; c = sum(ws, Vector()) / len(ws)
    far = max(ws, key=lambda w: (w - c).length); ax = Vector((far.x - c.x, 0, 0)); end = [w for w in ws if (w.x - c.x) * ax.x > 0]; e1 = sum(end, Vector()) / len(end); d = (e1 - c); d.z = 0; L = d.length; d.normalize(); r = max(w.z for w in ws) - c.z
    k = .90; to = Vector((198.895, c.y - .015, TOP + r + .0015)); p.matrix_world = Matrix.Translation(to) @ Matrix.Scale(k, 4, d) @ Matrix.Translation(-c) @ m
    wood = bpy.data.materials.get('rp_spoon'); L *= k
    if wood: p.data = p.data.copy(); p.data.materials.clear(); p.data.materials.append(wood)
    prof = [(.30, 0), (.30, .010), (.40, .016), (.47, .034), (.45, .050), (.30, .060), (.02, .062)]; seg = 20       # radius as a share of the pin's, distance from its end
    for i, s in enumerate((1, -1)):
        q = (d * s).to_track_quat('Z', 'Y').to_matrix().to_4x4(); vs = [(r * a * math.cos(t * math.tau / seg), r * a * math.sin(t * math.tau / seg), h) for a, h in prof for t in range(seg)]
        fs = [(j * seg + t, j * seg + (t + 1) % seg, (j + 1) * seg + (t + 1) % seg, (j + 1) * seg + t) for j in range(len(prof) - 1) for t in range(seg)] + [tuple(range((len(prof) - 1) * seg, len(prof) * seg))]
        me = bpy.data.meshes.new('S2_rollingpin_grip%d' % i); me.from_pydata(vs, [], fs); [setattr(f, 'use_smooth', True) for f in me.polygons]; me.materials.append(wood or p.data.materials[0])
        o = bpy.data.objects.new(me.name, me); [cc.objects.link(o) for cc in p.users_collection]; o.matrix_world = Matrix.Translation(to + d * s * (L + .0005)) @ q


def wall():
    # spoon case: a little smaller, in the middle of the free wall between the shelves and the pans
    root = O['S24_spooncase'] if 'S24_spooncase' in O else O['SPOONCASE']; fr = O['SPOONCASE_frame']; bb = [fr.matrix_world @ Vector(v) for v in fr.bound_box]
    k = .46 / (max(p.x for p in bb) - min(p.x for p in bb)); c = Vector(((max(p.x for p in bb) + min(p.x for p in bb)) / 2, root.matrix_world.translation.y, (max(p.z for p in bb) + min(p.z for p in bb)) / 2))
    root.matrix_world = Matrix.Translation(Vector((199.215, c.y, 2.10))) @ Matrix.Scale(k, 4) @ Matrix.Translation(-c) @ root.matrix_world
    # copper pans: each clear of the next by about half a pan
    rail = O['S2_pan_rail']; x0 = 199.70; rail.matrix_world = Matrix.Translation((x0 + .64, rail.matrix_world.translation.y, rail.matrix_world.translation.z)) @ Matrix.Diagonal((1.28, 1, 1, 1)) @ Matrix.Translation(-rail.matrix_world.translation) @ rail.matrix_world
    kk = .78; x = x0 + .05; bpy.context.view_layer.update()
    for i in range(4):
        s = '' if not i else '.%03d' % i; p, h = O['S2_copperpan' + s], O['S2_pan_hook' + s]
        b = [p.matrix_world @ Vector(v) for v in p.bound_box]; w = (max(v.x for v in b) - min(v.x for v in b)) * kk; top = max(v.z for v in b); ox = p.matrix_world.translation.x
        t = Vector((ox, p.matrix_world.translation.y, top)); p.matrix_world = Matrix.Translation((x + w / 2, t.y, t.z)) @ Matrix.Scale(kk, 4) @ Matrix.Translation(-t) @ p.matrix_world
        _move(h, (x + w / 2 - h.matrix_world.translation.x, 0, 0)); x += w + .095
    # centre shelf moves with the pans, its sugar loaves stand further apart
    mid = x0 + .64; sh = O['S2_centre_shelf']; _move(sh, (mid - sh.matrix_world.translation.x, 0, 0))
    for i, n in enumerate(('.008', '.009', '.010')):
        for q in ('S2_sugarcone', 'S2_sugarcone_wrap'): o = O[q + n]; _move(o, (mid + (i - 1) * .285 - o.matrix_world.translation.x, 0, 0))


def apply():
    global O; O = bpy.data.objects; sc = bpy.context.scene
    if sc.get('s24_layout'): print('S24_LAYOUT already in'); return
    sc.frame_set(1799); bpy.context.view_layer.update(); table(); wall(); sc['s24_layout'] = 1; bpy.context.view_layer.update(); print('S24_LAYOUT ok')


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x.endswith('.blend')]; bpy.ops.wm.open_mainfile(filepath=a[0]); apply(); bpy.ops.wm.save_as_mainfile(filepath=a[1], compress=True)
