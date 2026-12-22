# props2.py: small prop helpers for the v2 acting (flat colours, keyed world matrices, visibility ranges)
import bpy, bmesh, math
from mathutils import Vector, Matrix
def flat(name, c, e=0.0, rough=.8):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes['Principled BSDF']; n.inputs['Base Color'].default_value = (*c, 1); n.inputs['Roughness'].default_value = rough
    if e: n.inputs['Emission Color'].default_value = (*c, 1); n.inputs['Emission Strength'].default_value = e
    return m
def coll(name='PROPS_J5'): return bpy.data.collections[name]
def mesh(name, mats, fn):
    bm = bmesh.new(); fn(bm); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); coll().objects.link(o)
    for m in mats: me.materials.append(m)
    return o
def cyl(bm, r, L, M=Matrix(), seg=20, r2=None, mi=0, cap=None):
    """cylinder along x, centred; caps can take another material"""
    n0 = len(bm.faces); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=L, matrix=M @ Matrix.Rotation(math.pi / 2, 4, 'Y')); bm.faces.ensure_lookup_table()
    for f in bm.faces[n0:]: f.material_index = cap if cap is not None and len(f.verts) > 4 else mi; f.smooth = len(f.verts) == 4
def box(bm, sx, sy, sz, M=Matrix(), mi=0, bev=0.0):
    n0 = len(bm.faces); r = bmesh.ops.create_cube(bm, size=1, matrix=M @ Matrix.Diagonal((sx, sy, sz, 1)))
    if bev: bmesh.ops.bevel(bm, geom=list({e for v in r['verts'] for e in v.link_edges}), offset=bev, segments=2, affect='EDGES')
    bm.faces.ensure_lookup_table()
    for f in bm.faces[n0:]: f.material_index = mi
def vis(o, *rng):
    keys = [(1300, True)]
    for a, b in rng: keys += [(a, False), (b, True)]
    for f, h in keys: o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
    for k in o.animation_data.action.fcurves.find('hide_render').keyframe_points: k.interpolation = 'CONSTANT'
def follow(o, a, b, fn):
    """key o's world matrix from fn(frame); run after the bodies are baked"""
    o.rotation_mode = 'QUATERNION'; sc = bpy.context.scene; prev = None
    for f in range(a, b):
        sc.frame_set(f); l, q, z = fn(f).decompose()
        if prev and prev.dot(q) < 0: q.negate()
        prev = q; o.location, o.rotation_quaternion, o.scale = l, q, z
        for p in ('location', 'rotation_quaternion', 'scale'): o.keyframe_insert(p, frame=f)
    for c in o.animation_data.action.fcurves:
        for k in c.keyframe_points:
            if c.data_path != 'hide_render': k.interpolation = 'LINEAR'
def text(name, s, size, mat, M):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = s; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = .002; cu.offset = size * .025; cu.space_line = .95; t = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(t); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
    o = bpy.data.objects.new(name, me); me.materials.clear(); me.materials.append(mat); coll().objects.link(o); o.matrix_world = M; return o
def camkeys(cam, keys, a, b, put, curves):
    """keys: [(frame, (x, y, z), (aim x, y, z), lens)] eased"""
    from perf import track
    V = {}
    for f in range(a, b):
        p = Vector(track([(k[0], k[1]) for k in keys], f)); t = Vector(track([(k[0], k[2]) for k in keys], f)); e = (t - p).to_track_quat('-Z', 'Y').to_euler('XYZ')
        V[f] = (*p, *e, track([(k[0], k[3]) for k in keys], f))
    for i, c in enumerate(curves(cam, 'location', 3)): put(c, {f: v[i] for f, v in V.items()}, a, b)
    for i, c in enumerate(curves(cam, 'rotation_euler', 3)): put(c, {f: v[3 + i] for f, v in V.items()}, a, b)
    put(curves(cam.data, 'lens', 1)[0], {f: v[6] for f, v in V.items()}, a, b)
