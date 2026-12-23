# j4c_build.py: S17-S18 only (version 2, Dec 22), cut from ../J4/j4_build.py. Set, time-lapse, tray and signs are the same; the people of the
# queue, their directions and places are new. Hand, body and face acting lives in j4c_act.py, which runs after the camera pass.
# Helpers copied from mt_build.py/j2_build.py (B, 9j1jvm). One camera per journey: cam_S12 = J4 (S12,S14,S16,S17,S18), cam_S13 = J4i
# (S13,S15). Characters are named by their camera shot (S12_* track cam_S12, S13_* track cam_S13), so every pass finds cam_<prefix>.
# Insert characters stand exactly where their J4 twins stand, so K's beat framing (one subject name per role) frames both.
# S17 (lead 19:45Z): ~20 f day -> dusk time-lapse from f1211 (sun down, sky ramp, haze, fill), then the 3 lanterns + post lamp pop on
# one by one (no fade to black). Lights/sky/FX values are the S set's own DAY and DUSK variants (street_QUEUE_DAY/DUSK.blend).
#   python j4_build.py RIG.blend QUEUE_DAY.blend QUEUE_DUSK.blend KITDIR SHOTPLAN.json WORDS.json OUT.blend
# KITDIR = merged kit (face2cards/ + bodycards/ of charfix kit_lisbon + kit_cast2 + kit_draft, symlinked). Writes OUT + turnplan + contacts.
import re, bpy, sys, os, json, math, random
from mathutils import Vector, Matrix

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
RIG, DAY, DUSK, KIT, PLAN, WORDS, OUT = [os.path.abspath(x) for x in A[:7]]
SRC = 'S06_bookseller'; SRCKIND = 'teacher'
FACEDIR = os.path.join(KIT, 'face2cards'); BODYDIR = os.path.join(KIT, 'bodycards')
SHOTS = ['S12', 'S13', 'S14', 'S15', 'S16', 'S17', 'S18']
plan = json.load(open(PLAN)); plan = plan if isinstance(plan, list) else plan['shots']
SH = {s['id']: (int(s['f0']), int(s['f1'])) for s in plan if s['id'] in SHOTS}
words = json.load(open(WORDS))
def wf(w, after=0):
    for x in words:
        f = int(round(x['start'] * 30))
        if f >= after and x['word'].lower().strip('.,!?\'"').startswith(w): return f
    raise KeyError(w)
F0, F1 = SH['S12'][0], SH['S18'][1]
INS = [SH['S13'], SH['S15']]                       # insert ranges on cam_S13
def in_ins(f): return any(a <= f < b for a, b in INS)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 30; sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = 100
sc.frame_start, sc.frame_end = F0, F1 - 1; sc.render.engine = 'CYCLES'
sc['shots'] = json.dumps({'S12': [SH['S17'][0], F1]})   # one entry per camera journey (like mt_build)
O = bpy.data.objects

# ---------------- set: DAY geometry + lights, DUSK lights/sky/FX blended in on S17 ----------------
def append_set(path, cols, tag, offset):
    with bpy.data.libraries.load(path, link=False) as (src, dst):
        dst.collections = [c for c in src.collections if c in cols]
        dst.worlds = list(src.worlds)[:1]
    root = bpy.data.objects.new('SETROOT_' + tag, None); sc.collection.objects.link(root); root.location = offset
    top = bpy.data.collections.new('SET_' + tag + '_ALL'); sc.collection.children.link(top)
    for c in dst.collections:
        if c is None: continue
        top.children.link(c)
        for o in c.all_objects:
            if o.parent is None and o is not root:
                o.parent = root; o.matrix_parent_inverse = Matrix.Identity(4)
    return top, root, (dst.worlds[0] if dst.worlds else None)
qtop, qroot, qworld = append_set(DAY, {'SET_STREET', 'LIGHTS', 'FX', 'FX_SRC', 'MARKS'}, 'QUEUE', (0, 0, 0))
sc.world = qworld
for n in ('LL_chr_cards', 'LL_chr_only', 'LL_twins'):
    if n not in bpy.data.collections: sc.collection.children.link(bpy.data.collections.new(n))
    elif bpy.data.collections[n].name not in sc.collection.children: sc.collection.children.link(bpy.data.collections[n])
bpy.context.view_layer.update()

def key_hide(o, ranges, f_all=(F0 - 1, F1 + 1)):
    if o.animation_data and o.animation_data.action:   # re-keying replaces the old visibility
        for fc in [fc for fc in o.animation_data.action.fcurves if fc.data_path == 'hide_render']: o.animation_data.action.fcurves.remove(fc)
    o.hide_render = True; o.keyframe_insert('hide_render', frame=f_all[0])
    for a, b in ranges:
        o.hide_render = False; o.keyframe_insert('hide_render', frame=a)
        o.hide_render = True; o.keyframe_insert('hide_render', frame=b)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == 'hide_render':
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    o['vis'] = json.dumps([[a, b - 1] for a, b in ranges])
def M(name): return O[name] if name in O else O[name + '.001']
def wloc(name): return M(name).matrix_world.translation.copy()

# --- time-lapse (S17): f TL0..TL1 sun/sky/fill/haze DAY -> DUSK; lanterns pop one by one after it ---
TL0 = SH['S17'][0]; TL1 = TL0 + 20
POPS = [TL1 - 4, TL1, TL1 + 4, TL1 + 8]           # lantern0, lantern1, lantern2, post lamp: quick Rick pops
with bpy.data.libraries.load(DUSK, link=False) as (src, dst):
    want = [n for n in src.objects if re.match(r'(ST_lantern\d_CHR|fx_lmotes\d(_src)?)$', n)]
    dst.objects = want
    dst.materials = [n for n in src.materials if n in ('st_flame_on', 'st_lanternglass_on')]
    dst.worlds = list(src.worlds)[:1]
dusk_objs = {o.name.split('.')[0]: o for o in dst.objects if o}
duskmat = {m.name.split('.')[0]: m for m in dst.materials if m}
dworld = dst.worlds[0] if dst.worlds else None
lcol = next(c for c in qtop.children_recursive if c.name.startswith('LIGHTS'))
fxcol = next((c for c in qtop.children_recursive if c.name.startswith('FX') and not c.name.startswith('FX_SRC')), qtop)
for n, o in dusk_objs.items():
    (lcol if o.type == 'LIGHT' else fxcol).objects.link(o)
    if o.parent is None: o.parent = qroot; o.matrix_parent_inverse = Matrix.Identity(4)
def keyval(idb, path, f, v, index=-1, interp='LINEAR'):
    setattr(idb, path, v) if '[' not in path else None
    idb.keyframe_insert(path, frame=f, index=index)
    for fc in idb.animation_data.action.fcurves:
        if fc.data_path == path:
            for kp in fc.keyframe_points:
                if int(kp.co[0]) == f: kp.interpolation = interp
DAYL = {'ST_sun': (4.2, (1.0, 0.68, 0.38), (1.2858, 0.0, -1.1159)), 'ST_fill': (228.0, (0.7, 0.78, 1.0), None), 'ST_bounce': (57.0, None, None),
        'ST_shopfill': (10.0, None, None), 'ST_shopglow': (60.0, None, None)}
DUSKL = {'ST_sun': (1.2, (1.0, 0.55, 0.3), (1.4997, 0.0, -1.3135)), 'ST_fill': (210.0, (0.5, 0.55, 0.95), None), 'ST_bounce': (52.5, None, None),
         'ST_shopfill': (24.0, None, None), 'ST_shopglow': (160.0, None, None)}
for base in DAYL:
    for nm in (base, base + '_CHR'):
        L = O.get(nm)
        if L is None: continue
        for f, (e, c, r) in ((TL0, DAYL[base]), (TL1, DUSKL[base])):
            L.data.energy = e; keyval(L.data, 'energy', f, e)
            if c: L.data.color = c; keyval(L.data, 'color', f, c)
            if r: L.rotation_euler = r; keyval(L, 'rotation_euler', f, r)
for i, nm in enumerate(['ST_lantern0', 'ST_lantern1', 'ST_lantern2', 'ST_postlamp']):
    pf = POPS[i]
    for ln in (nm, nm + '_CHR'):
        L = O.get(ln)
        if L is None: continue
        full = 72.0 if 'post' in nm else 90.0
        for f, e in ((F0, 0.0), (pf - 1, 0.0), (pf, full * 1.35), (pf + 2, full)):   # pop with a 2-frame flare
            L.data.energy = e; keyval(L.data, 'energy', f, e, interp='CONSTANT' if f < pf else 'LINEAR')
        if ln.endswith('_CHR') and nm in O: O[nm]['chr_twin'] = ln
    # flame + glass: duplicate the lantern's own flame/pane meshes with the DUSK 'on' materials, swapped on the pop frame
    for part in [o for o in O if o.type == 'MESH' and re.match(re.escape(nm) + r'_(flame|pane)', o.name)]:
        onm = duskmat.get('st_flame_on' if '_flame' in part.name else 'st_lanternglass_on')
        if onm is None: continue
        on = part.copy(); on.data = part.data.copy(); on.name = part.name + '_on'
        for c in part.users_collection: c.objects.link(on)
        for s in on.material_slots: s.material = onm
        key_hide(part, [(F0 - 1, pf)]); key_hide(on, [(pf, F1 + 1)])
# sky: DAY world keeps its sky/cloud colour (Mix.001); a new mix fades to the DUSK ramp gradient (the 'Mix' node, unused on DAY)
W_ = sc.world; nt = W_.node_tree; N = nt.nodes
ramp = N['Color Ramp'].color_ramp
for el, (p, col) in zip(ramp.elements, [(0.0, (0.85, 0.42, 0.28, 1.0)), (1.0, (0.04, 0.05, 0.2, 1.0))]): el.color = col
mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.name = 'J4_tl_mix'
nt.links.new(N['Mix.001'].outputs[2], mx.inputs[6])
nt.links.new(N['Mix'].outputs[2], mx.inputs[7]); nt.links.new(mx.outputs[2], N['Background'].inputs['Color'])
for f, v in ((F0, 0.0), (TL0, 0.0), (TL1, 1.0)):
    mx.inputs[0].default_value = v; mx.inputs[0].keyframe_insert('default_value', frame=f)
hz = bpy.data.materials.get('st_haze')
if hz:
    vs = next((n for n in hz.node_tree.nodes if n.type == 'VOLUME_SCATTER'), None)
    if vs:
        for f, c, d in ((TL0, (0.8, 0.86, 0.95, 1.0), 0.006), (TL1, (0.75, 0.55, 0.6, 1.0), 0.008)):
            vs.inputs['Color'].default_value = c; vs.inputs['Color'].keyframe_insert('default_value', frame=f)
            vs.inputs['Density'].default_value = d; vs.inputs['Density'].keyframe_insert('default_value', frame=f)
# FX: day dust off, dusk lantern motes + window rays on once the lamps are lit
for o in [o for o in O if o.name.startswith('fx_dust') and not o.name.endswith('_src')]: key_hide(o, [(F0 - 1, TL1)])
for n, o in dusk_objs.items():
    if o.type != 'LIGHT' and not n.endswith('_src'): key_hide(o, [(POPS[0], F1 + 1)])
    elif n.endswith('_src'): o.hide_render = True
TIMELAPSE = dict(f0=TL0, f1=TL1, pops=POPS)

# ---------------- cameras ----------------
def camera(n, from_cam, lens=None):
    src = M(from_cam); cd = src.data.copy(); c = bpy.data.objects.new(n, cd); sc.collection.objects.link(c)
    bpy.context.view_layer.update(); c.matrix_world = src.matrix_world.copy()
    if lens: cd.lens = lens
    return c
CAM = {'S12': camera('cam_S12', 'CAM_wide_front', 24), 'S13': camera('cam_S13', 'CAM_door_close', 28)}
SHOTCAM = {'S12': 'S12', 'S13': 'S13', 'S14': 'S12', 'S15': 'S13', 'S16': 'S12', 'S17': 'S12', 'S18': 'S12'}
for k in SHOTS:
    m = sc.timeline_markers.new(k, frame=SH[k][0]); m.camera = CAM[SHOTCAM[k]]
sc.camera = CAM['S12']

# ---------------- characters (rig = B's rig-only template, re-textured per kind from the merged kit) ----------------
def rig_names():
    with bpy.data.libraries.load(RIG, link=False) as (src, dst): pass
    return [n for n in src.objects if n == SRC or n.startswith(SRC + '_') or n == 'CS_' + SRC + '_shadow']
RIGNAMES = rig_names()
SKIP = ('_books', 'PwideR', 'CS_')
def img(path): return bpy.data.images.load(path, check_existing=True)
MISS = []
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
                    for p in [os.path.join(d, x) for x in (nb, nb.replace('blegsw', 'blegsW'), kind + '_blegs.png' if '_blegsw' in nb else nb) for d in (BODYDIR, FACEDIR)]:
                        if os.path.exists(p): n.image = img(p); break
                    else:
                        if '_d_' not in o.name and '_h_' not in nb: MISS.append((o.name, nb)); print('RETEX_MISS', o.name, nb)   # face template cards are rebuilt below
def face_file(kind, fk):
    for nm in (f'{kind}_h_{fk}.png', f'{kind}_h_{fk}@F.png'):
        if os.path.exists(os.path.join(FACEDIR, nm)): return os.path.join(FACEDIR, nm)
    for alt in ('neutral', 'content', 'smile', 'happy', 'deadpan'):
        for nm in (f'{kind}_h_{alt}.png', f'{kind}_h_{alt}@F.png'):
            if os.path.exists(os.path.join(FACEDIR, nm)): print('FACE_FALLBACK', kind, fk, '->', alt); return os.path.join(FACEDIR, nm)
    raise FileNotFoundError(kind + ' ' + fk)
def body_file(kind, nm):
    for n in (nm, nm.replace('blegsw', 'blegsW'), f'{kind}_blegs.png'):
        p = os.path.join(BODYDIR, n if n.startswith(kind) else kind + n)
        if os.path.exists(p): return p
    return os.path.join(BODYDIR, f'{kind}_blegs.png')

def add_char(inst, kind, shot, loc, faces_used, walker=False, scale=1.0):
    with bpy.data.libraries.load(RIG, link=False) as (src, dst):
        dst.objects = list(RIGNAMES)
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
        if o.type == 'MESH' and o.scale.x < 0: o.scale.x = -o.scale.x     # the rig template has mirrored torso and leg cards: on a turn, coat front and feet pointed the other way than the face
    root = objs[inst]; root.location = loc; root['chr'] = inst; root['kind'] = kind
    if scale != 1.0: root.scale = (scale, scale, scale)
    for c in root.constraints:
        if c.type == 'LOCKED_TRACK': c.target = CAM[shot]
    tmpl = next(o for n, o in objs.items() if n.startswith(inst + '_d_') and not n.endswith('_SHW'))
    for n, o in list(objs.items()):
        if n.startswith(inst + '_d_') and o is not tmpl: bpy.data.objects.remove(o); del objs[n]
    tmpl.name = inst + '__tmpl_face'
    F = {}
    for fk in faces_used:
        d = tmpl.copy(); d.data = tmpl.data.copy(); d.name = f'{inst}_d_{fk}'; col.objects.link(d)
        m = tmpl.material_slots[0].material.copy(); d.material_slots[0].material = m
        for nd in m.node_tree.nodes:
            if nd.type == 'TEX_IMAGE': nd.image = img(face_file(kind, fk))
        F[fk] = d
    bpy.data.objects.remove(tmpl)
    legs = objs.get(inst + '_body_blegs')
    W = []
    if walker and legs:
        for i in (1, 2):
            w = legs.copy(); w.data = legs.data.copy(); w.name = f'{inst}_body_blegswk{i}'; col.objects.link(w)
            m = legs.material_slots[0].material.copy(); w.material_slots[0].material = m
            for nd in m.node_tree.nodes:
                if nd.type == 'TEX_IMAGE': nd.image = img(body_file(kind, f'_blegsw{i}.png'))
            W.append(w)
    for n in [n for n in objs if n.endswith('~W1')]:
        bpy.data.objects.remove(objs.pop(n))
    objs = {o.name: o for o in O if o.name.startswith(inst + '_') or o.name == inst}
    return dict(inst=inst, kind=kind, shot=shot, root=root, objs=objs, F=F, W=W, legs=legs)

def low_set_bvh():
    """set surfaces below 0.7 m in the street strip as one BVH, taken once before any character exists (ground() is called per frame)"""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, P = [], []
    for o in qtop.all_objects:
        if o.type != 'MESH' or o.hide_render or o.name.startswith(('fx_', 'FX')) or any(c.name.startswith('FX') for c in o.users_collection): continue
        bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
        if min(v.z for v in bb) > 0.7 or max(v.x for v in bb) < -12 or min(v.x for v in bb) > 12 or max(v.y for v in bb) < -1.5 or min(v.y for v in bb) > 3: continue
        e = o.evaluated_get(dg); me = e.to_mesh(); b0 = len(V); mw = o.matrix_world
        V += [mw @ v.co for v in me.vertices]; P += [tuple(b0 + i for i in p.vertices) for p in me.polygons]; e.to_mesh_clear()
    print('GROUND_BVH', len(V), 'verts', len(P), 'faces'); return BVHTree.FromPolygons(V, P)
BVH = low_set_bvh()
def ground(x, y):
    o_ = Vector((x, y, 0.6))                              # from knee height: never lands on bands, lintels or roofs
    for _ in range(12):
        loc, nrm, idx, d = BVH.ray_cast(o_, Vector((0, 0, -1)))
        if loc is None: return 0.0
        if abs(nrm.z) < 0.5: o_ = loc - Vector((0, 0, 0.002)); continue
        return loc.z
    return 0.0
def G(x, y): return Vector((x, y, ground(x, y)))

def show_char(ch, ranges, legs_ranges=None):
    rng = ranges if isinstance(ranges, list) else [ranges]
    for n, o in ch['objs'].items():
        if o.type in ('MESH', 'CURVE') and not n.startswith(ch['inst'] + '_d_') and o not in ch['W'] and not n.endswith('_SHW'):
            if n == ch['inst'] + '_body' or re.match(re.escape(ch['inst']) + r'_arm-?1_arm', n) or '_armsX' in n:
                key_hide(o, []); continue
            if '_open' in n or n.endswith('_armS') or ('_h' in n and n.endswith('_hand') and '_h3' not in n): key_hide(o, []); continue
            key_hide(o, legs_ranges if (legs_ranges is not None and o is ch['legs']) else rng)
    for n, o in ch['objs'].items():
        if n.endswith('_SHW'):
            twin = ch['objs'].get(n[:-4])
            if twin and twin.animation_data and twin.animation_data.action:
                o.animation_data_create(); o.animation_data.action = twin.animation_data.action
            else: key_hide(o, [])
    ch['vis'] = rng

def face_seq(ch, seq, end):
    seq = sorted(seq); runs = {}
    for i, (f, k) in enumerate(seq):
        b = seq[i + 1][0] if i + 1 < len(seq) else end
        runs.setdefault(k, []).append((f, b))
    vis = ch.get('vis', [(F0, F1)])
    def clip(rs): return [(max(a, va), min(b, vb)) for a, b in rs for va, vb in vis if min(b, vb) > max(a, va)]
    for k, o in ch['F'].items(): key_hide(o, clip(runs.get(k, [])))

def kloc(o, f, v, interp='BEZIER'):
    o.location = v; o.keyframe_insert('location', frame=f)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == 'location':
            for kp in fc.keyframe_points:
                if kp.co[0] == f: kp.interpolation = interp

TURN = {}
def turn_keys(ch, keys, kind='A'):
    """keys [(f, yaw_deg)]; whole-character 2D turns in <=30 deg steps >= 3 f apart (C turnsync)"""
    r = ch['root']; ks = []
    for f, y in sorted(keys):
        if ks and abs(y - ks[-1][1]) > 30 and f - ks[-1][0] >= 3:
            n = int(math.ceil(abs(y - ks[-1][1]) / 30.0)); f_prev, y_prev = ks[-1]
            for i in range(1, n):
                ff = max(f_prev + 3 * i, f - 3 * (n - i))
                if ff - ks[-1][0] >= 3 and f - ff >= 3: ks.append([ff, y_prev + (y - y_prev) * i / n])
        ks.append([f, y])
    r['yaw'] = 0.0
    for f, y in ks: r['yaw'] = float(y); r.keyframe_insert('["yaw"]', frame=f)
    TURN[ch['inst']] = {'keys': ks, 'kind': kind}

def walk(ch, path, f0, f1, ease=True):
    """root along straight points path [Vector] between f0..f1, grounded on every frame, LINEAR keys"""
    r = ch['root']; segs = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
    L = [ (b - a).length for a, b in segs ]; T = sum(L) or 1.0
    for f in range(f0, f1 + 1):
        u = (f - f0) / float(max(1, f1 - f0))
        if ease: u = u * u * (3 - 2 * u) if len(path) == 2 else u
        d = u * T; acc = 0.0
        for (a, b), l in zip(segs, L):
            if d <= acc + l or (a, b) == segs[-1]:
                t = 0 if l == 0 else min(1.0, (d - acc) / l); p = a.lerp(b, t); break
            acc += l
        p = Vector((p.x, p.y, ground(p.x, p.y))); kloc(r, f, p, 'LINEAR')

def walk_cards(ch, windows, step=5):
    for i, w in enumerate(ch['W']):
        rs = []
        for a, b in windows: rs += [(f, min(f + step, b)) for f in range(a + step * i, b, 2 * step)]
        key_hide(w, rs)
def legs_off(vis, windows):
    out = []
    for va, vb in vis:
        cur = va
        for a, b in sorted(windows):
            if b <= va or a >= vb: continue
            if a > cur: out.append((cur, a))
            cur = max(cur, b)
        if cur < vb: out.append((cur, vb))
    return out

def mat(name, rgb, rough=0.6, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    m.diffuse_color = (*rgb, 1); return m
def tart(name, col, bitten=False):
    """pastel de nata: flared puff-pastry cup + custard top with dark caramel blisters (~7 cm)"""
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.032, radius2=0.038, depth=0.022, location=(0, 0, 0)); p = bpy.context.object
    p.name = name; p.data.materials.append(mat('J4_pastry', (0.80, 0.55, 0.24), 0.7))
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.031, depth=0.004, location=(0, 0, 0.011)); t = bpy.context.object
    t.name = name + '_top'; t.data.materials.append(mat('J4_custard', (0.98, 0.78, 0.30), 0.5))
    for i, (dx, dy, r) in enumerate(((0.008, 0.004, 0.009), (-0.010, -0.006, 0.007), (0.002, -0.014, 0.006))):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r, depth=0.002, location=(dx, dy, 0.0135)); s = bpy.context.object
        s.name = f'{name}_blister{i}'; s.data.materials.append(mat('J4_caramel', (0.32, 0.16, 0.05), 0.5)); s.parent = t
    t.parent = p
    if bitten:   # bite: a wedge missing on the camera side, made with a boolean on both parts
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.022, depth=0.08, location=(0.0, -0.040, 0.0)); cut = bpy.context.object
        cut.name = name + '_bitecut'; cut.hide_render = True; cut.display_type = 'WIRE'; cut.parent = p
        for o in (p, t):
            md = o.modifiers.new('bite', 'BOOLEAN'); md.object = cut; md.solver = 'EXACT'; md.operation = 'DIFFERENCE'
        for s in t.children:
            md = s.modifiers.new('bite', 'BOOLEAN'); md.object = cut; md.solver = 'EXACT'; md.operation = 'DIFFERENCE'
    for o in [p] + list(p.children_recursive):
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    return p
def tray(name, col):
    bpy.ops.mesh.primitive_cube_add(size=1); tr = bpy.context.object; tr.name = name
    tr.scale = (0.40, 0.26, 0.018); bpy.ops.object.transform_apply(scale=True)
    tr.data.materials.append(mat('J4_tray_wood', (0.36, 0.20, 0.09), 0.55))
    for i, (sx, sy) in enumerate(((0.21, 0), (-0.21, 0), (0, 0.14), (0, -0.14))):   # raised rim (1 cm proud, never flush)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(sx, sy, 0.016)); r = bpy.context.object; r.name = f'{name}_rim{i}'
        r.scale = (0.018 if sx else 0.44, 0.30 if sx else 0.018, 0.014); bpy.ops.object.transform_apply(scale=True)
        r.data.materials.append(mat('J4_tray_rim', (0.28, 0.15, 0.06), 0.55)); r.parent = tr
    for o in [tr] + list(tr.children):
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    T = []
    for i, (x, y) in enumerate(((-0.12, -0.06), (0.0, -0.06), (0.12, -0.06), (-0.12, 0.06), (0.0, 0.06), (0.12, 0.06))):
        t = tart(f'{name}_tart{i}', col); t.parent = tr; t.location = (x, y, 0.009 + 0.011); T.append(t)
    return tr, T
def hold(prop, hand, off, rot=(0, 0, 0)):
    c = prop.constraints.new('CHILD_OF'); c.target = hand; c.inverse_matrix = Matrix.Identity(4)
    prop.location = off; prop.rotation_euler = rot
    return c

CONTACTS = []
door = wloc('MARK_shopdoor'); Q = [wloc(f'MARK_queue_{i}') for i in range(12)]
print('MARKS door', tuple(door), 'queue0', tuple(Q[0]), 'queue9', tuple(Q[9]))
a12, b12 = SH['S12']; a13, b13 = SH['S13']; a14, b14 = SH['S14']; a15, b15 = SH['S15']; a16, b16 = SH['S16']; a17, b17 = SH['S17']; a18, b18 = SH['S18']
J4R = [(a17, b18)]

# positions (pavement in front of the shop; road below y ~0.4; door leaf at y 2.25)
P_MONK = G(door.x - 0.95, 1.86)              # left of the door, holding the tray out
P_SHOP = G(door.x - 0.10, 1.85)              # shop man on the threshold apron
P_BOY = G(P_MONK.x - 0.50, P_MONK.y - 0.30)           # boy stops at the tray

FM = ['happy', 'grin', 'proud', 'smug', 'blink', 'neutral']
FM_all = ['neutral', 'eager', 'innocent', 'deadpan_tick', 'side_eye', 'smug', 'happy', 'proud', 'grin', 'blink', 'surprise', 'shock']
FS = ['neutral', 'skeptical', 'hmm_curly', 'deadpan', 'deadpan_tick', 'smug_laugh', 'laugh', 'laugh_squeeze', 'shock', 'stunned', 'blink', 'surprise']
FB = ['neutral', 'eager', 'determined', 'look_up', 'happy', 'content', 'squeeze', 'starstruck', 'fired_up', 'manic_grin', 'blink', 'surprise']

# ---- monk (J4 main): at the door with the tray all journey ----
monk = add_char('S12_monk', 'monk', 'S12', P_MONK, FM)
show_char(monk, J4R)
turn_keys(monk, [(a17, 15), (b18, 15)], 'A')
f_walk, f_past, f_look, f_burnt = wf('walked', a12), wf('past', a12), wf('look', a12), wf('burnt', a12)
f_sec, f_boy, f_bite, f_ran, f_fam = wf('second', a14 - 6), wf('boy', a14), wf('bite', a14), wf('ran', a15), wf('family', a16)
f_third, f_line, f_door, f_street, f_stop, f_laughing = wf('third', a17 - 6), wf('line', a17), wf('door', a17), wf('street', a17), wf('stopped', a18 - 6), wf('laughing', a18 - 6)
face_seq(monk, [(a17, 'happy'), (1228, 'grin'), (f_door, 'proud'), (f_street, 'happy'), (a18, 'smug')], F1)
mh = monk['objs']['S12_monk_h31']; mh0 = mh.location.copy()
TRAY_R, TRAY_L, TRAY_OFF = Vector((0.21, -0.10, 0.08)), Vector((-0.21, -0.10, 0.08)), (-0.21, -0.05, 0.0)   # both hands on the tray ends (Q89), tray centred before the belly
def both_hands(ch, f0, f1):
    a, b_ = ch['objs'][ch['root'].name + '_h31'], ch['objs'][ch['root'].name + '_h3-1']
    for f in (f0, f1): kloc(a, f, TRAY_R); kloc(b_, f, TRAY_L)
    return a
both_hands(monk, F0, F1)
col12 = bpy.data.collections['CHR_S12']
tr12, T12 = tray('J4_tray_S12', col12); hold(tr12, mh, TRAY_OFF)
key_hide(tr12, J4R)
for t in T12:
    for o in [t] + list(t.children_recursive): key_hide(o, J4R)
# ---- running object (IDEA_PASS): chalkboard on the wall left of the door counts the days: SOLD 0, SOLD 1, SOLD OUT ----
def chalkboard(name, lines, ranges, x=-1.62, y=2.598, z=1.98, w=0.98, h=0.80, d=0.045):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    W_, H_ = 980, 800; g_ = random.Random(name); im = Image.new('RGB', (W_, H_), (38, 46, 42)); sm = Image.new('L', (W_, H_), 0); ds = ImageDraw.Draw(sm)
    for _ in range(26):          # wiped chalk clouds
        cx, cy = g_.randint(0, W_), g_.randint(0, H_); ds.ellipse([cx - 170, cy - 60, cx + 170, cy + 60], fill=g_.randint(8, 30))
    im.paste((150, 155, 148), mask=sm.filter(ImageFilter.GaussianBlur(45)))
    tx = Image.new('L', (W_, H_), 0); F_ = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    for k, t in enumerate(lines):      # hand-set letters: each one a little turned and shifted
        ft = ImageFont.truetype(F_, 300); ws = [ft.getlength(c) for c in t]; xp = (W_ - sum(ws) - 12 * (len(t) - 1)) / 2; yc = H_ * (0.29 + 0.42 * k)
        for c, wc in zip(t, ws):
            L_ = Image.new('L', (420, 420), 0); ImageDraw.Draw(L_).text((210, 210), c, font=ft, fill=255, anchor='mm')
            L_ = L_.rotate(g_.uniform(-6, 6), resample=Image.BICUBIC); tx.paste(255, (int(xp + wc / 2 - 210), int(yc - 210 + g_.randint(-12, 12))), L_); xp += wc + 12
    grain = Image.effect_noise((W_, H_), 70).point(lambda v: 255 if v > 92 else 150)
    from PIL import ImageChops
    im.paste((244, 240, 226), mask=ImageChops.multiply(tx, grain).filter(ImageFilter.GaussianBlur(0.8)))
    pth = os.path.join(os.path.dirname(OUT), name + '.png'); im.save(pth); img = bpy.data.images.load(pth); img.pack()
    m = mat(name + '_chalk', (0.03, 0.04, 0.035), 0.95); nt = m.node_tree; ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img; bs = nt.nodes['Principled BSDF']
    nt.links.new(ti.outputs['Color'], bs.inputs['Base Color']); nt.links.new(ti.outputs['Color'], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 0.22   # still readable at dusk
    me = bpy.data.meshes.new(name); yf = y - d
    me.from_pydata([(x - w / 2, yf, z - h / 2), (x + w / 2, yf, z - h / 2), (x + w / 2, yf, z + h / 2), (x - w / 2, yf, z + h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    o = bpy.data.objects.new(name, me); me.materials.append(m); qroot_col.objects.link(o); key_hide(o, ranges); return o
qroot_col = bpy.data.objects['S12_monk'].users_collection[0] if 'S12_monk' in bpy.data.objects else bpy.context.scene.collection
qroot_col = next((c for c in bpy.data.collections if any(o.name.startswith('bld5_wall') for o in c.objects)), qroot_col)    # same collection (and light links) as the wall
chalkboard('J4_sign_day3', ('SOLD', 'OUT'), [(a17, b18)])
for nm, (cx, cz, sx, sz) in {'top': (0, .43, 1.10, .07), 'bot': (0, -.43, 1.10, .07), 'l': (-.52, 0, .07, .80), 'r': (.52, 0, .07, .80)}.items():
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-1.62 + cx, 2.565, 1.98 + cz)); fr = bpy.context.object; fr.name = 'J4_sign_frame_' + nm
    fr.data.transform(__import__('mathutils').Matrix.Diagonal((sx, .066, sz, 1))); fr.data.materials.append(mat('J4_sign_wood', (0.30, 0.17, 0.08), 0.7))
    for c in list(fr.users_collection): c.objects.unlink(fr)
    qroot_col.objects.link(fr)
CONTACTS.append({'shot': 'S12', 'char': 'S12_monk', 'hand': 'h31', 'prop': tr12.name, 'grab': F0, 'release': F1 - 1, 'kind': 'hold'})
CONTACTS.append(dict(CONTACTS[-1], hand='h3-1'))
# ---- shop man: S17 counts the line, S18 stops laughing ----
shop = add_char('S12_shopman', 'shopman', 'S12', P_SHOP + Vector((0, 0, 0.018)), ['laugh', 'smug_laugh', 'talk_o', 'talk_D', 'surprise', 'grin', 'grin_closed_teeth', 'stuck_grin', 'laugh_gone', 'nervous', 'oh', 'stunned', 'blink', 'look_up', 'worried', 'neutral'])
show_char(shop, [(a17, b18)])
turn_keys(shop, [(a17, 40), (1285, 40), (1295, 0), (1325, 0), (1331, -35), (b18, -35)], 'B')      # f1331: he turns to the SOLD OUT board
face_seq(shop, [(a17, 'laugh'), (1222, 'talk_o'), (1228, 'smug_laugh'), (1236, 'talk_D'), (1242, 'smug_laugh'), (1250, 'talk_o'), (1256, 'laugh'),
                (1264, 'talk_D'), (1270, 'surprise'), (1282, 'blink'), (1285, 'grin'), (1312, 'grin_closed_teeth'), (1322, 'stuck_grin'),
                (f_stop, 'oh'), (1339, 'laugh_gone'), (1346, 'blink'), (1349, 'worried')], F1)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=8, y_subdivisions=8, size=0.16); cloth = bpy.context.object; cloth.name = 'J4_cloth_S18'
cm = mat('J4_cloth', (0.92, 0.90, 0.84), 0.8); cloth.data.materials.append(cm)
n_ = cm.node_tree.nodes; ck = n_.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 6.0
ck.inputs['Color1'].default_value = (0.92, 0.90, 0.84, 1); ck.inputs['Color2'].default_value = (0.55, 0.12, 0.10, 1)
cm.node_tree.links.new(ck.outputs['Color'], n_['Principled BSDF'].inputs['Base Color'])
for c in list(cloth.users_collection): c.objects.unlink(cloth)
col12.objects.link(cloth); hold(cloth, shop['objs']['S12_shopman_h31'], (0.0, 0.004, -0.045), (math.radians(90), 0, 0)); key_hide(cloth, [(1297, b18)])
CONTACTS.append({'shot': 'S18', 'char': 'S12_shopman', 'hand': 'h31', 'prop': cloth.name, 'grab': 1297, 'release': 1337, 'kind': 'hold'})

# ---- boy: third day, he is back for more ----
BOYS = 0.80
boy = add_char('S12_boy', 'boyL', 'S12', G(P_MONK.x - 0.85, 1.30), ['happy', 'content', 'squeeze', 'best_ever', 'grin', 'blink'], scale=BOYS)
show_char(boy, [(a17, b18)]); turn_keys(boy, [(a17, 30), (b18, 30)], 'A')
face_seq(boy, [(a17, 'content'), (1217, 'squeeze'), (1221, 'content'), (1225, 'squeeze'), (1229, 'happy'), (1258, 'content'), (1264, 'squeeze'), (1270, 'best_ever')], F1)
bh = boy['objs']['S12_boy_h3-1']
tbb = tart('J4_tart_boy_bitten', col12, bitten=True); hold(tbb, bh, (0.0, -0.012, 0.035 / BOYS))
for o in [tbb] + [c for c in tbb.children_recursive if not c.name.endswith('_bitecut')]: key_hide(o, [(a17, b18)])
CONTACTS.append({'shot': 'S17', 'char': 'S12_boy', 'hand': 'h3-1', 'prop': tbb.name, 'grab': a17, 'release': b18 - 1, 'kind': 'hold'})

# ---- the line. One row per person: place, [(frame, yaw)], [(frame, face)]. Outfit and head come from queuecast.CAST (bl_queue.py) ----
#   yaw < 0 looks to the door (screen left), > 0 down the street, 180 = his back to us. Only the first one looks at the monk (owner).
# the line stands on the street: the cards face the camera, so a foot reaches up to .2 m towards the kerb (it starts at y 1.52). Nobody nearer than y 1.27 (owner Dec 22: legs clipped into the kerb)
# Everybody wants a tart, so everybody looks to the door and nobody leaves the line or takes a step (owner Dec 23 00:24Z). Copied from Rick's own line, video 10 f1178-1208
# (motion/staging/LINES_AND_CROWDS.md): one file on a gentle curve, all turned 3/4 to the front, feet planted, the same thing in every hand, fed-up faces, the camera glides along.
# The first one stands on the doorstep of the open door; the line goes out the door, over the kerb and down the street.
QUEUE = [
 ((0.86, 1.85), [(a17, -40)], [(a17, 'eager'), (1230, 'blink'), (1233, 'eager'), (1262, 'happy'), (1300, 'neutral')]),        # next in line: happy, coin ready
 ((1.40, 1.92), [(a17, -20)], [(a17, 'neutral'), (1240, 'annoyed'), (1275, 'blink'), (1278, 'annoyed')]),                      # has waited long enough
 ((1.75, 1.27), [(a17, -35)], [(a17, 'neutral'), (1262, 'side_eye'), (1288, 'skeptical')]),                                   # leans his head out to see how long it takes
 ((2.40, 1.20), [(a17, -30)], [(a17, 'neutral'), (1264, 'look_down'), (1284, 'neutral')]),                                    # checks that his coin is still there
 ((3.12, 1.10), [(a17, -45)], [(a17, 'neutral'), (1282, 'closed_O'), (1296, 'neutral')]),                                     # tired, yawns
 ((3.90, 1.05), [(a17, -20)], [(a17, 'look_down'), (1290, 'neutral')]),                                                      # counts his coins
 ((4.90, 1.05), [(a17, -35)], [(a17, 'skeptical'), (1270, 'blink'), (1273, 'skeptical')]),
 ((6.55, 1.27), [(a17, -30)], [(a17, 'neutral'), (1240, 'blink'), (1243, 'neutral')])]
KINDS = ['crowd1', 'crowd2', 'crowd3', 'crowd4', 'crowd5', 'crowd6', 'crowd1', 'crowd2']   # body cards; bl_queue.py swaps head and outfit
for i, ((x, y), ys, fs) in enumerate(QUEUE):
    ch = add_char(f'S12_crowd{i + 1}', KINDS[i], 'S12', G(x, y), sorted({k for _, k in fs}) + ['back', 'blink'])
    show_char(ch, [(a17, b18)]); turn_keys(ch, ys + [(b18, ys[-1][1])], 'B'); face_seq(ch, fs, F1)
# the sixth counts his money: three coins on the open palm
coin = None
for k, (dx, dz) in enumerate(((-0.036, 0.036), (0.0, 0.044), (0.036, 0.036))):
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.016, depth=0.007); c_ = bpy.context.object; c_.name = f'J4_coin{k}'
    c_.data.materials.append(mat('J4_gold', (0.90, 0.62, 0.12), 0.35))
    for c in list(c_.users_collection): c.objects.unlink(c_)
    col12.objects.link(c_); hold(c_, bpy.data.objects['S12_crowd6_h3-1'], (dx, -0.012, dz), (math.radians(70), 0, math.radians(20 * k - 20))); key_hide(c_, [(a17, b18)])
    CONTACTS.append({'shot': 'S17', 'char': 'S12_crowd6', 'hand': 'h3-1', 'prop': c_.name, 'grab': a17, 'release': b18 - 1, 'kind': 'hold'})
# everybody holds the same thing, as in Rick's line: the coin for the tart
for k, n in enumerate((1, 2, 3, 4, 5, 7), 3):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.034, depth=0.010); c_ = bpy.context.object; c_.name = f'J4_coin{k}'
    c_.data.materials.append(mat('J4_gold', (0.90, 0.62, 0.12), 0.35))
    for c in list(c_.users_collection): c.objects.unlink(c_)
    col12.objects.link(c_); hold(c_, bpy.data.objects[f'S12_crowd{n}_h31'], (-0.014, -0.012, 0.050), (math.radians(80), 0, math.radians(-15))); key_hide(c_, [(a17, b18)])
    CONTACTS.append({'shot': 'S17', 'char': f'S12_crowd{n}', 'hand': 'h31', 'prop': c_.name, 'grab': a17, 'release': b18 - 1, 'kind': 'hold'})
# the right leaf of the shop door stands open, into the lit shop
leaf = M('shop_doorR'); bpy.context.view_layer.update(); bb = [leaf.matrix_world @ Vector(c) for c in leaf.bound_box]; x0, x1, ly = min(v.x for v in bb), max(v.x for v in bb), leaf.matrix_world.translation.y
hinge = bpy.data.objects.new('shop_doorR_hinge', None); leaf.users_collection[0].objects.link(hinge); hinge.location = (x1, ly, 0); bpy.context.view_layer.update()
swing = [leaf] + [o for o in bpy.data.objects if o is not leaf and o.type == 'MESH' and o.name.split('.')[0] in ('door_panel', 'door_mould', 'shop_knocker', 'shop_pullR', 'shop_ring') and x0 - .01 <= o.matrix_world.translation.x <= x1 + .01 and abs(o.matrix_world.translation.y - ly) < .15]
MW = {o: o.matrix_world.copy() for o in swing}
for o in swing: o.parent = hinge; o.matrix_parent_inverse = hinge.matrix_world.inverted(); o.matrix_world = MW[o]
hinge.rotation_euler.z = math.radians(-95); print('DOOR_OPEN', x0, x1, len(swing))
qt = bpy.data.objects.new('queue_tracker', None); col12.objects.link(qt)
for f, i in ((a17, 0), (a17 + 5, 0), (b17 - 5, 7), (b18, 7)): kloc(qt, f, G(*QUEUE[i][0]) + Vector((0, 0, 0.9)))

# ---- cam_S13 builder poses for the inserts (rickframe skips inserts; beats may re-pose) ----
def aim(cam, target, dist, yaw_deg, h, f, lens=28, interp='CONSTANT'):
    a_ = math.radians(yaw_deg); cam.data.lens = lens
    cam.location = Vector((target.x + dist * math.sin(a_), target.y - dist * math.cos(a_), h))
    cam.rotation_mode = 'XYZ'; cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
    for idb, pth in ((cam, 'location'), (cam, 'rotation_euler'), (cam.data, 'lens')):
        idb.keyframe_insert(pth, frame=f)
        for fc in idb.animation_data.action.fcurves:
            if fc.data_path == pth:
                for kp in fc.keyframe_points:
                    if int(kp.co[0]) == f: kp.interpolation = interp
c13 = CAM['S13']
aim(c13, P_BOY + Vector((0, 0, 0.8)), 1.15, 0, 0.75, a15)
CAM['S12'].location = P_MONK + Vector((1.2, -5.0, 1.1))

# shop window: at 3/4 angles the clear glass mirrored the dark side of the canal and hid the goods (Q91): keep only a faint reflection
gm = bpy.data.materials.get('st_glass_clear')
if gm:
    for n in gm.node_tree.nodes:
        if n.type == 'MIX_SHADER':
            for l in list(n.inputs[0].links): gm.node_tree.links.remove(l)
            n.inputs[0].default_value = 0.05
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'; sc.view_settings.exposure = 0.0
sc.cycles.samples = 8; sc.cycles.use_denoising = True   # DRAFT 8 spp (owner Dec 21: low-sample full draft)

byp = {}
for im in list(bpy.data.images):
    if not im.filepath: continue
    k = os.path.abspath(bpy.path.abspath(im.filepath))
    if k in byp: im.user_remap(byp[k]); bpy.data.images.remove(im)
    else: byp[k] = im
for k, im in byp.items(): im.name = os.path.basename(k)
sc['holds'] = json.dumps({}); sc['mt_contacts'] = json.dumps(CONTACTS); sc['j4_timelapse'] = json.dumps(TIMELAPSE)
base = os.path.splitext(OUT)[0]
json.dump(TURN, open(base + '.turnplan.json', 'w'), indent=1)
json.dump(CONTACTS, open(base + '.contacts.json', 'w'), indent=1)
json.dump({'retex_miss': MISS, 'timelapse': TIMELAPSE}, open(base + '.buildinfo.json', 'w'), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('J4_BUILD_OK', OUT, 'frames', F0, F1, 'shots', SH, 'retex_miss', len(MISS))
