# j78_common.py (journeys J7/J8, Lisbon mock run): helpers copied from track B's mt_build.py (9j1jvm mockrun-assembly)
# and generalised: sets appended under a SETROOT (offset + yaw), character rig = rig_bookseller (S06_bookseller, kind teacher)
# re-textured to any kit kind, show/hide keys, face sequences, ground ray cast, image packing.
import re, bpy, os, json, math, random
from mathutils import Vector, Matrix, Euler

SRC = 'S06_bookseller'; SRCKIND = 'teacher'
G = dict(RIG=None, FACEDIR=None, BODYDIR=None, F0=0, F1=0, CAM={})
O = bpy.data.objects


def setup(rig, kit, f0, f1):
    G.update(RIG=rig, FACEDIR=os.path.join(kit, 'face2cards'), BODYDIR=os.path.join(kit, 'bodycards'), F0=f0, F1=f1)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = 30; sc.render.resolution_x, sc.render.resolution_y = 1440, 2560; sc.render.resolution_percentage = 100
    sc.frame_start, sc.frame_end = f0, f1 - 1; sc.render.engine = 'CYCLES'
    return sc


def append_set(path, cols, tag, offset, yaw_deg=0.0):
    sc = bpy.context.scene
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.collections = [c for c in src.collections if c in cols]
        dst.worlds = list(src.worlds)[:1]
    root = bpy.data.objects.new('SETROOT_' + tag, None); sc.collection.objects.link(root)
    root.location = offset; root.rotation_euler = (0, 0, math.radians(yaw_deg))
    top = bpy.data.collections.new('SET_' + tag + '_ALL'); sc.collection.children.link(top)
    for c in dst.collections:
        if c is None: continue
        top.children.link(c)
        for o in c.all_objects:
            if o.parent is None and o is not root:
                o.parent = root; o.matrix_parent_inverse = Matrix.Identity(4)
    bpy.context.view_layer.update()
    return top, root, (dst.worlds[0] if dst.worlds else None)


def key_hide(o, ranges, f_all=None):
    f_all = f_all or (G['F0'] - 1, G['F1'] + 1)
    o.hide_render = True; o.keyframe_insert('hide_render', frame=f_all[0])
    for a, b in ranges:
        o.hide_render = False; o.keyframe_insert('hide_render', frame=a)
        o.hide_render = True; o.keyframe_insert('hide_render', frame=b)
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    o['vis'] = json.dumps([[a, b - 1] for a, b in ranges])


def M(name):
    O = bpy.data.objects; return O[name] if name in O else O[name + '.001']
def wloc(name): return M(name).matrix_world.translation.copy()


def camera(n, from_cam=None, loc=None, target=None, lens=24.0):
    sc = bpy.context.scene
    if from_cam:
        src = M(from_cam); cd = src.data.copy(); c = bpy.data.objects.new(n, cd); sc.collection.objects.link(c)
        bpy.context.view_layer.update(); c.matrix_world = src.matrix_world.copy()
    else:
        cd = bpy.data.cameras.new(n); c = bpy.data.objects.new(n, cd); sc.collection.objects.link(c)
        c.location = loc; c.rotation_mode = 'XYZ'
        c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = lens; c.data.sensor_fit = 'AUTO'; c.data.dof.use_dof = False
    c.data.clip_start = 0.05; c.data.clip_end = 400
    return c


def rig_names():
    with bpy.data.libraries.load(G['RIG'], link=False) as (src, dst): pass
    return [n for n in src.objects if n == SRC or n.startswith(SRC + '_') or n == 'CS_' + SRC + '_shadow']


SKIP = ('_books', 'PwideR', 'CS_')


def img(path): return bpy.data.images.load(path, check_existing=True)


def retex(o, kind):
    for s in o.material_slots:
        m = s.material
        if not m or not m.use_nodes: continue
        m2 = m.copy(); s.material = m2
        for n in m2.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and n.image:
                base = os.path.basename(n.image.filepath or n.image.name).replace('~lkR', '').replace('~W1', '')
                if base.startswith(SRCKIND + '_'):
                    nb = kind + base[len(SRCKIND):]
                    for d in (G['BODYDIR'], G['FACEDIR']):
                        p = os.path.join(d, nb)
                        if os.path.exists(p): n.image = img(p); break
                    else: print('RETEX_MISS', o.name, nb)


_RN = []
def add_char(inst, kind, shot, loc, faces_used, walker=False, scale=1.0):
    sc = bpy.context.scene
    if not _RN: _RN.extend(rig_names())
    with bpy.data.libraries.load(G['RIG'], link=False) as (src, dst):
        dst.objects = list(_RN)
    col = bpy.data.collections.get('CHR_' + shot) or bpy.data.collections.new('CHR_' + shot)
    shc = bpy.data.collections.get('SHC_' + shot) or bpy.data.collections.new('SHC_' + shot)
    for c in (col, shc):
        if c.name not in sc.collection.children: sc.collection.children.link(c)
    objs = {}
    for o in dst.objects:
        if o is None: continue
        base = o.name.split('.')[0] if o.name.rsplit('.', 1)[-1].isdigit() else o.name
        o.name = base.replace(SRC, inst)
        (shc if o.name.endswith('_SHW') else col).objects.link(o); objs[o.name] = o
    for n, o in list(objs.items()):
        if any(t in n for t in SKIP) and not n.endswith('blegs'):
            bpy.data.objects.remove(o); del objs[n]
    for o in objs.values():
        o.animation_data_clear()
        if 'vis' in o: del o['vis']
        if o.type == 'MESH': retex(o, kind)
    root = objs[inst]; root.location = loc; root['chr'] = inst; root['kind'] = kind
    if scale != 1.0: root.scale = (scale, scale, scale)
    for c in root.constraints:
        if c.type == 'LOCKED_TRACK': c.target = G['CAM'][shot]
    tmpl = next(o for n, o in objs.items() if n.startswith(inst + '_d_') and not n.endswith('_SHW'))
    for n, o in list(objs.items()):
        if n.startswith(inst + '_d_') and o is not tmpl: bpy.data.objects.remove(o); del objs[n]
    tmpl.name = inst + '__tmpl_face'
    F = {}
    for fk in faces_used:
        p = os.path.join(G['FACEDIR'], f'{kind}_h_{fk}.png')
        if not os.path.exists(p): print('FACE_MISS', kind, fk); continue
        d = tmpl.copy(); d.data = tmpl.data.copy(); d.name = f'{inst}_d_{fk}'; col.objects.link(d)
        m = tmpl.material_slots[0].material.copy(); d.material_slots[0].material = m
        for nd in m.node_tree.nodes:
            if nd.type == 'TEX_IMAGE': nd.image = img(p)
        F[fk] = d
    bpy.data.objects.remove(tmpl)
    legs = objs.get(inst + '_body_blegs')
    W = []
    if walker and legs:
        for i in (1, 2):
            w = legs.copy(); w.data = legs.data.copy(); w.name = f'{inst}_body_blegswk{i}'; col.objects.link(w)
            m = legs.material_slots[0].material.copy(); w.material_slots[0].material = m
            for nd in m.node_tree.nodes:
                if nd.type == 'TEX_IMAGE': nd.image = img(os.path.join(G['BODYDIR'], f'{kind}_blegsw{i}.png'))
            W.append(w)
    for n in [n for n in objs if n.endswith('~W1')]:
        bpy.data.objects.remove(objs.pop(n))
    objs = {o.name: o for o in bpy.data.objects if o.name.startswith(inst + '_') or o.name == inst}
    return dict(inst=inst, kind=kind, shot=shot, root=root, objs=objs, F=F, W=W, legs=legs)


def show_char(ch, rng, legs_ranges=None):
    for n, o in ch['objs'].items():
        if o.type in ('MESH', 'CURVE') and not n.startswith(ch['inst'] + '_d_') and o not in ch['W'] and not n.endswith('_SHW'):
            if n == ch['inst'] + '_body' or re.match(re.escape(ch['inst']) + r'_arm-?1_arm', n) or '_armsX' in n:
                key_hide(o, []); continue
            if '_open' in n or n.endswith('_armS') or ('_h' in n and n.endswith('_hand') and '_h3' not in n): key_hide(o, []); continue
            key_hide(o, legs_ranges if (legs_ranges is not None and o is ch['legs']) else [rng])
        if n.endswith('_SHW'):
            twin = ch['objs'].get(n[:-4])
            if twin and twin.animation_data and twin.animation_data.action:
                o.animation_data_create(); o.animation_data.action = twin.animation_data.action
            else: key_hide(o, [])


def face_seq(ch, seq, end):
    seq = sorted(seq); runs = {}
    for i, (f, k) in enumerate(seq):
        b = seq[i + 1][0] if i + 1 < len(seq) else end
        runs.setdefault(k, []).append((f, b))
    for k, o in ch['F'].items(): key_hide(o, runs.get(k, []))


def kloc(o, f, v, interp='BEZIER'):
    o.location = v; o.keyframe_insert('location', frame=f)
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            if kp.co[0] == f: kp.interpolation = interp


def ground(x, y, z0=0.6):
    sc = bpy.context.scene
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); o_ = Vector((x, y, z0))
    for _ in range(12):
        hit, loc, nrm, idx, ob, mw_ = sc.ray_cast(dg, o_, Vector((0, 0, -1)))
        if not hit: return 0.0
        cn = [c.name for c in ob.users_collection]
        if any(c.startswith(('CHR_', 'SHC_', 'FX')) for c in cn) or ob.name.startswith(('S2', 'S1', 'recipe')) and False or nrm.z < 0.5 or ob.name.startswith(('S22_', 'S23_', 'S24_', 'S25_')):
            o_ = loc - Vector((0, 0, 0.002)); continue
        return loc.z
    return 0.0


def idle(ch, a, b, seed, amp=0.016):
    """weight shifts on _lean (x0.7, M footlock: never on _whole) + small hand drift, so nobody freezes (Rick idle p90 6 f)"""
    g = random.Random(seed)
    wh = ch['objs'][ch['inst'] + '_lean']; w0 = wh.location.copy(); f = a
    while f < b - 2:
        kloc(wh, f, w0 + 0.7 * Vector((g.uniform(-amp, amp), 0, g.uniform(-amp * .8, amp * .6)))); f += g.randint(5, 9)
    kloc(wh, b, w0)


def hand_drift(ch, hand, a, b, seed, amp=0.03, skip=()):
    g = random.Random(seed); h = ch['objs'][ch['inst'] + '_' + hand]; h0 = h.location.copy(); f = a
    while f < b - 2:
        if not any(s0 - 4 <= f <= s1 + 4 for s0, s1 in skip):
            kloc(h, f, h0 + Vector((g.uniform(-amp, amp), 0, g.uniform(-amp, amp))))
        f += g.randint(6, 11)
    kloc(h, b, h0)


def turnkeys(keys, kind='A'):
    return {'keys': [[int(f), float(y)] for f, y in keys], 'kind': kind}


def set_yaw(ch, keys):
    r = ch['root']; r['yaw'] = 0.0
    for f, y in keys: r['yaw'] = float(y); r.keyframe_insert('["yaw"]', frame=f)


def mat(name, rgb, rough=0.5, emit=0.0, metal=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit
    m.diffuse_color = (*rgb, 1)
    return m


def box(name, loc, size, m, coll, bevel=0.0, parent=None):
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); coll.objects.link(o); me.materials.append(m)
    if parent: o.parent = parent; o.matrix_parent_inverse = Matrix.Identity(4)
    o.location = loc
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 2; bv.limit_method = 'ANGLE'
    return o


def cyl(name, loc, r, d, m, coll, rot=(0, 0, 0), v=16, parent=None):
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r, depth=d); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); coll.objects.link(o); me.materials.append(m)
    if parent: o.parent = parent; o.matrix_parent_inverse = Matrix.Identity(4)
    o.location = loc; o.rotation_euler = rot
    return o


def finish(sc, out, contacts, turn, holds=None):
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
    sc.cycles.samples = 16; sc.cycles.use_denoising = True
    byp = {}
    for im in list(bpy.data.images):
        if not im.filepath: continue
        k = os.path.abspath(bpy.path.abspath(im.filepath))
        if k in byp: im.user_remap(byp[k]); bpy.data.images.remove(im)
        else: byp[k] = im
    for k, im in byp.items(): im.name = os.path.basename(k)
    sc['holds'] = json.dumps(holds or {})
    sc['mt_contacts'] = json.dumps(contacts)
    base = os.path.splitext(out)[0]
    json.dump(turn, open(base + '.turnplan.json', 'w'), indent=1)
    json.dump(contacts, open(base + '.contacts.json', 'w'), indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=out)
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=out)
