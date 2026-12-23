# cupfix.py IN OUT : last step for S10/S11 (verifier 00:02Z). S10: pressed dough = a hollow with a rim, custard = a flat top that rises in it. S11: less light on the oven tray, bigger burn marks on the tarts.
import bpy, sys, math, bmesh
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); O = bpy.data.objects; sc = bpy.context.scene
PRESS = (809, 817, 825); FILL = {2: 863, 1: 867, 0: 871}; F0, C11 = 749, 888
def lathe(name, prof, mat, n=48):
    bm = bmesh.new(); rings = [[bm.verts.new((r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z)) for k in range(n)] for r, z in prof]
    for p, q in zip(rings, rings[1:]):
        for k in range(n): bm.faces.new((p[k], p[(k + 1) % n], q[(k + 1) % n], q[k]))
    bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = len(p.vertices) == 4
    me.materials.append(mat); return me
def vis(o, spans):
    if o.animation_data and o.animation_data.action:
        for fc in list(o.animation_data.action.fcurves):
            if fc.data_path in ('hide_render', 'hide_viewport'): o.animation_data.action.fcurves.remove(fc)
    fs = {F0 - 1: True}
    for x, y in spans: fs[x] = False; fs[y] = True
    for f, h in sorted(fs.items()):
        for p in ('hide_render', 'hide_viewport'): setattr(o, p, h); o.keyframe_insert(p, frame=f)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path.startswith('hide'): [setattr(k, 'interpolation', 'CONSTANT') for k in fc.keyframe_points]
ZB = .938   # world height of the hollow's floor; the tin's rim is at .969, r .048
SH = [(.0470, .962), (.0500, .969), (.0498, .975), (.0470, .979), (.0435, .979), (.0405, .975), (.0365, .957), (.0315, .943), (.0260, ZB)]
def fresh(o, me, z):
    x, y = [round(v, 5) for v in o.matrix_world.translation][:2]; o.parent = None; o.animation_data_clear(); o.constraints.clear(); o.data = me; o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1); o.location = (x, y, z)
sc.frame_set(840)
for i, b in enumerate(PRESS):
    f = FILL[i]; d = O['S10_tin%d_dough' % i]; fresh(d, lathe('hollow%d' % i, [(r, z - ZB) for r, z in SH], bpy.data.materials['S2_dough']), ZB)
    for g, k in ((b + 1, .76), (b + 2, .84), (b + 4, 1.08), (b + 6, 1.)): d.scale = (1, 1, k); d.keyframe_insert('scale', frame=g)
    vis(d, [(b + 1, C11)]); vis(O['S10_doughball%d' % i], [(F0, b + 1)])
    c = O['S10_tin%d_cream' % i]; fresh(c, lathe('custard%d' % i, [(1., -.004), (1., -.001), (.96, 0.), (.5, .0005)], bpy.data.materials['S2_cream_bowl']), ZB)
    for g, z, r in ((f, .943, .0325), (f + 1, .952, .0358), (f + 2, .962, .0385), (f + 3, .969, .0402), (f + 5, .970, .0405)):
        c.location.z = z; c.scale = (r, r, 1); c.keyframe_insert('location', frame=g); c.keyframe_insert('scale', frame=g)
    vis(c, [(f, C11)]); q = O['S10_pour%d' % i]; q.location.z -= .026; q.scale.z = 1.5
# ---- S11: the tarts must show "black spots on top"
def excl(l, objs):
    c = l.light_linking.receiver_collection
    if not c: c = l.light_linking.receiver_collection = bpy.data.collections.new('noburn_' + l.name)
    for o in objs:
        if o.name not in c.objects: c.objects.link(o)
    for o, k in zip(c.objects, c.collection_objects):
        if o in objs: k.light_linking.link_state = 'EXCLUDE'
tray = [O['S2_oven_tray']] + list(O['S2_oven_tray'].children_recursive); tarts = [o for o in tray if 'tart' in o.name]
excl(O['S11_glow'], tray); excl(O['S2_oven_fire_CHR'], tray)
def darker(name, k):
    m = bpy.data.materials[name].copy(); m.name = name + '_oven'; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type == 'BSDF_PRINCIPLED':
            s = n.inputs['Base Color']; x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[7].default_value = (*k, 1)
            if s.is_linked: nt.links.new(s.links[0].from_socket, x.inputs[6])
            else: x.inputs[6].default_value = s.default_value
            nt.links.new(x.outputs[2], s)
    return m
for i in range(3): O['S10_tin%d_cream' % i].data.materials[0] = CUST = globals().get('CUST') or darker('S2_cream_bowl', (.95, .78, .42))
mt, mp = darker('S2_tart_top', (.80, .66, .45)), darker('S2_pastry', (.75, .62, .48))
for o in tarts:
    if o.name.startswith('tartspots'):
        o.data = o.data.copy(); bm = bmesh.new(); bm.from_mesh(o.data); seen = set()
        for v in bm.verts:
            if v in seen: continue
            st, isl = [v], []; seen.add(v)
            while st:
                w = st.pop(); isl.append(w)
                for e in w.link_edges:
                    u = e.other_vert(w)
                    if u not in seen: seen.add(u); st.append(u)
            cx, cy = sum(w.co.x for w in isl) / len(isl), sum(w.co.y for w in isl) / len(isl)
            for w in isl:
                w.co.x = cx + (w.co.x - cx) * 1.55; w.co.y = cy + (w.co.y - cy) * 1.55; r = math.hypot(w.co.x, w.co.y)
                if r > .0345: w.co.x *= .0345 / r; w.co.y *= .0345 / r
        bm.to_mesh(o.data); bm.free()
    else: o.data = o.data.copy() if o.data.users > 1 else o.data; o.data.materials[0] = mt if '_top' in o.name else mp
print('CUPFIX', len(tarts)); bpy.ops.wm.save_as_mainfile(filepath=a[1], compress=True)
