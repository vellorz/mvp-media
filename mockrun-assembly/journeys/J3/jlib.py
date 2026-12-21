# jlib.py (track B journey swarm, interiors J3/J5/J6): helpers copied from mt_build.py (9j1jvm 0f084285) and generalised:
# the base file is S2's interior set (bakery.py SHOP) opened as-is (keeps S2 lights, world, FX, compositor), other sets are
# appended at an offset; characters = rig_bookseller rig re-textured to track C's kits (kit_lisbon + kit_draft merged dir).
import re, bpy, os, json, math
from mathutils import Vector, Matrix

SRC = 'S06_bookseller'; SRCKIND = 'teacher'
O = bpy.data.objects
G = dict(F0=0, F1=0, CAM={}, RIG=None, FACEDIR=None, BODYDIR=None, words=None)

def setup(base_blend, rig, kit, words, F0, F1):
    global O
    bpy.ops.wm.open_mainfile(filepath=base_blend); O = bpy.data.objects   # re-bind: datablock refs die on file load
    G.update(F0=F0, F1=F1, RIG=rig, FACEDIR=os.path.join(kit, 'face2cards'), BODYDIR=os.path.join(kit, 'bodycards'), words=json.load(open(words)))
    sc = bpy.context.scene
    sc.render.fps = 30; sc.render.resolution_x, sc.render.resolution_y = 1440, 2560; sc.render.resolution_percentage = 100
    sc.frame_start, sc.frame_end = F0, F1 - 1; sc.render.engine = 'CYCLES'
    for c in bpy.data.collections:   # set builder leaves helper collections hidden in the viewport: ray casts need them evaluated
        if c.name.startswith('S2_SET'): c.hide_viewport = False
    for n in ('LL_chr_cards', 'LL_chr_only', 'LL_twins'):
        if n not in bpy.data.collections: sc.collection.children.link(bpy.data.collections.new(n))
    return sc

def wf(w, after=0):
    for x in G['words']:
        f = int(round(x['start'] * 30))
        if f >= after and x['word'].lower().strip('.,!?\'"').startswith(w): return f
    raise KeyError(w)

def append_set(path, cols, tag, offset):
    sc = bpy.context.scene
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.collections = [c for c in src.collections if c in cols]
    root = bpy.data.objects.new('SETROOT_' + tag, None); sc.collection.objects.link(root); root.location = offset
    top = bpy.data.collections.new('SET_' + tag + '_ALL'); sc.collection.children.link(top)
    for c in dst.collections:
        if c is None: continue
        top.children.link(c)
        for o in c.all_objects:
            if o.parent is None and o is not root:
                o.parent = root; o.matrix_parent_inverse = Matrix.Identity(4)
    bpy.context.view_layer.update()
    return top, root

def key_hide(o, ranges, f_all=None):
    f_all = f_all or (G['F0'] - 1, G['F1'] + 1)
    o.hide_render = True; o.keyframe_insert('hide_render', frame=f_all[0])
    for a, b in ranges:
        o.hide_render = False; o.keyframe_insert('hide_render', frame=a)
        o.hide_render = True; o.keyframe_insert('hide_render', frame=b)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == 'hide_render':
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    o['vis'] = json.dumps([[a, b - 1] for a, b in ranges])

def M(name): return O[name] if name in O else O[name + '.001']
def wloc(name): bpy.context.view_layer.update(); return M(name).matrix_world.translation.copy()

def camera(n, from_cam, lens=None):
    sc = bpy.context.scene
    src = M(from_cam); cd = src.data.copy(); c = bpy.data.objects.new(n, cd); sc.collection.objects.link(c)
    bpy.context.view_layer.update(); c.matrix_world = src.matrix_world.copy()
    if lens: cd.lens = lens
    cd.dof.use_dof = False   # K owns focus; S2 stations carry DOF for stills only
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

def add_char(inst, kind, cam, loc, faces_used, walker=False):
    sc = bpy.context.scene; shot = inst.split('_')[0]
    with bpy.data.libraries.load(G['RIG'], link=False) as (src, dst):
        dst.objects = list(rig_names())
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
    for c in root.constraints:
        if c.type == 'LOCKED_TRACK': c.target = cam
    tmpl = next(o for n, o in objs.items() if n.startswith(inst + '_d_') and not n.endswith('_SHW'))
    for n, o in list(objs.items()):
        if n.startswith(inst + '_d_') and o is not tmpl: bpy.data.objects.remove(o); del objs[n]
    tmpl.name = inst + '__tmpl_face'
    F = {}
    for fk in faces_used:
        p = os.path.join(G['FACEDIR'], f'{kind}_h_{fk}.png')
        if not os.path.exists(p): print('FACE_MISS', inst, fk); continue
        d = tmpl.copy(); d.data = tmpl.data.copy(); d.name = f'{inst}_d_{fk}'; col.objects.link(d)
        m = tmpl.material_slots[0].material.copy(); d.material_slots[0].material = m
        for nd in m.node_tree.nodes:
            if nd.type == 'TEX_IMAGE': nd.image = img(p)
        F[fk] = d
    bpy.data.objects.remove(tmpl)
    legs = objs.get(inst + '_body_blegs'); W = []
    if walker and legs:
        for i in (1, 2):
            w = legs.copy(); w.data = legs.data.copy(); w.name = f'{inst}_body_blegswk{i}'; col.objects.link(w)
            m = legs.material_slots[0].material.copy(); w.material_slots[0].material = m
            for nd in m.node_tree.nodes:
                if nd.type == 'TEX_IMAGE': nd.image = img(os.path.join(G['BODYDIR'], f'{kind}_blegsw{i}.png'))
            W.append(w)
    for n in [n for n in objs if n.endswith('~W1')]:
        bpy.data.objects.remove(objs.pop(n))
    objs = {o.name: o for o in O if o.name.startswith(inst + '_') or o.name == inst}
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
    miss = [k for k in runs if k not in ch['F']]   # thin kits (208 faces) lack some keys: fall back to neutral, never a blank head
    for k in miss:
        fb = 'neutral' if 'neutral' in ch['F'] else next(iter(ch['F'])); runs.setdefault(fb, []).extend(runs.pop(k)); print('FACE_FALLBACK', ch['inst'], k, '->', fb)
    for k, o in ch['F'].items(): key_hide(o, sorted(runs.get(k, [])))

def kloc(o, f, v, interp='BEZIER', path='location'):
    setattr(o, path, v); o.keyframe_insert(path, frame=f)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path != path: continue
        for kp in fc.keyframe_points:
            if kp.co[0] == f: kp.interpolation = interp

def ground(x, y):
    sc = bpy.context.scene; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); o_ = Vector((x, y, 0.6))
    for _ in range(12):
        hit, loc, nrm, idx, ob, mw_ = sc.ray_cast(dg, o_, Vector((0, 0, -1)))
        if not hit: return 0.0
        cn = [c.name for c in ob.users_collection]
        if any(c.startswith(('CHR_', 'SHC_', 'FX')) for c in cn) or ob.name.startswith(('S0', 'S1', 'S2_bigoven', 'recipe')) or nrm.z < 0.5:
            o_ = loc - Vector((0, 0, 0.002)); continue
        return loc.z
    return 0.0

def hand_world_to_local(h, Pw, f):
    """world point -> h's location space at frame f (rig parents follow the camera-locked root)"""
    sc = bpy.context.scene; sc.frame_set(f); bpy.context.view_layer.update()
    PM = (h.parent.matrix_world @ h.matrix_parent_inverse).inverted()
    return PM @ Pw

def hold(prop, hand, rng, off=(0.0, 0.006, 0.04)):
    """prop rides in the mitten over rng (CHILD_OF identity, like mt_build's recipe); visible only over rng"""
    c = prop.constraints.new('CHILD_OF'); c.target = hand; c.inverse_matrix = Matrix.Identity(4)
    prop.parent = None; prop.location = off; key_hide(prop, [rng])

def idle(ch, f0, f1, seed, amp=(.018, .012)):
    import random
    g = random.Random(seed); wh = ch['objs'][ch['inst'] + '_lean']; w0 = wh.location.copy(); f = f0
    while f < f1 - 2:
        kloc(wh, f, w0 + 0.7 * Vector((g.uniform(-amp[0], amp[0]), 0, g.uniform(-amp[1], amp[1] * .8)))); f += g.randint(5, 8)
    kloc(wh, f1, w0)

def mat(name, rgb, rough=0.5, metal=0.0, emit=None):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*emit[0], 1); b.inputs['Emission Strength'].default_value = emit[1]
    m.diffuse_color = (*rgb, 1); return m

def tart_fix():
    """S2's tart cups are upside down (wide end on the tray) and their shader spots never show: turn the cup meshes over, widen the
    custard and put real black spots on every top ('black spots on top' is the line)."""
    import random
    tops = [o for o in bpy.data.objects if o.type == 'MESH' and 'tart' in o.name and '_top' in o.name or o.name.startswith('tarttop')]
    cups = {o.data for o in bpy.data.objects if o.type == 'MESH' and ('tart_cup' in o.name or o.name.startswith(('tartcup', 'tart_S')))}
    for me in cups:
        zs = [v.co.z for v in me.vertices]; c = (min(zs) + max(zs)) / 2
        me.transform(Matrix.Translation((0, 0, c)) @ Matrix.Rotation(math.pi, 4, 'X') @ Matrix.Translation((0, 0, -c)))
    for me in {o.data for o in tops}: me.transform(Matrix.Diagonal((1.18, 1.18, 1, 1)))
    g = random.Random(11); ms = []
    for v in range(4):   # four different scorch patterns: irregular blotches with a brown rim, some joined, some tiny
        V, F, MI = [], [], []; pts = []
        for i in range(15):
            for _ in range(40):
                q, d = g.uniform(0, 6.28), .027 * g.random() ** .5; r = g.choice((.0022, .003, .0042, .0055, .0075))
                if all(((d * math.cos(q) - x) ** 2 + (d * math.sin(q) - y) ** 2) ** .5 > .55 * (r + r2) for x, y, r2 in pts) and d + r < .031: pts.append((d * math.cos(q), d * math.sin(q), r)); break
        for x, y, r in pts:
            a1, a2, a3, st = g.uniform(0, 6.28), g.uniform(0, 6.28), g.uniform(0, 6.28), g.uniform(.6, 1.0); n = 18
            for k, z, m in ((1.38, .0012, 1), (1.0, .0017, 0)):
                b0 = len(V)
                for i in range(n):
                    t = 2 * math.pi * i / n; w = r * k * (1 + .22 * math.sin(2 * t + a1) + .16 * math.sin(3 * t + a2) + .10 * math.sin(5 * t + a3)); u, h_ = w * math.cos(t), w * st * math.sin(t)
                    V.append((x + u * math.cos(a1) - h_ * math.sin(a1), y + u * math.sin(a1) + h_ * math.cos(a1), z + .00002 * len(F) / 10))
                F.append(tuple(range(b0, b0 + n))); MI.append(m)
        me = bpy.data.meshes.new('tart_spots%d' % v); me.from_pydata(V, [], F); me.materials.append(mat('tart_burnt', (.018, .008, .004), 1.0)); me.materials.append(mat('tart_scorch', (.22, .075, .016), 1.0))
        for p, m in zip(me.polygons, MI): p.material_index = m
        ms.append(me)
    for o in tops:
        s = bpy.data.objects.new('tartspots_' + o.name, g.choice(ms)); (o.users_collection or [bpy.context.scene.collection])[0].objects.link(s)
        s.parent = o; s.matrix_parent_inverse = Matrix.Identity(4); s.rotation_euler.z = g.uniform(0, 6.28); s.hide_render = o.hide_render
        if o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render'):
            s['vis'] = o.get('vis', '[]'); rng = [[a, b + 1] for a, b in json.loads(s['vis'])]; key_hide(s, rng)
    print('TART_FIX cups', len(cups), 'tops', len(tops))

def finish(sc, OUT, TURN, CONTACTS, shots, journey_cam):
    sc['shots'] = json.dumps(shots); sc.camera = journey_cam; tart_fix()
    tt = bpy.data.materials.get('S2_tart_top')   # story prop 'black spots on top': S2's spot threshold (.175) is below its own noise floor, no spot ever showed
    if tt:
        for n in tt.node_tree.nodes:
            if n.type == 'MATH' and n.operation == 'LESS_THAN': n.inputs[1].default_value = 0.36
            if n.type == 'TEX_VORONOI': n.inputs['Scale'].default_value = 34.0
    for c in bpy.data.objects:
        if c.type == 'CAMERA' and c.name.startswith('S2_CAM_'): bpy.data.objects.remove(c)
    ff = O.get('S2_FX_FACE')
    if ff and 'follow_cam' in ff.constraints: ff.constraints['follow_cam'].target = journey_cam
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
    sc.cycles.samples = 16; sc.cycles.use_denoising = True
    byp = {}
    for im in list(bpy.data.images):
        if not im.filepath: continue
        k = os.path.realpath(bpy.path.abspath(im.filepath))
        if k in byp: im.user_remap(byp[k]); bpy.data.images.remove(im)
        else: byp[k] = im
    for k, im in byp.items(): im.name = os.path.basename(bpy.path.abspath(im.filepath))
    sc['holds'] = json.dumps({}); sc['mt_contacts'] = json.dumps(CONTACTS)
    base = os.path.splitext(OUT)[0]
    json.dump(TURN, open(base + '.turnplan.json', 'w'), indent=1)
    json.dump(CONTACTS, open(base + '.contacts.json', 'w'), indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=OUT)
    print('BUILD_OK', OUT, shots)
