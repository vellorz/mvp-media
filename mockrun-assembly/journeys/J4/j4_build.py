# j4_build.py (journey J4, track B swarm, Dec 21 2026): street queue S12-S18 + inserts S13/S15 (J4i) on S's street QUEUE set.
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
sc['shots'] = json.dumps({'S12': [F0, F1], 'S13': [SH['S13'][0], SH['S15'][1]]})   # one entry per camera journey (like mt_build)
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
        if o.type == 'MESH' and o.scale.x < 0: o.scale.x = -o.scale.x      # the rig mirrors its torso and leg cards: on a turned body coat and feet pointed away from the face
        if o.name == inst + '_body_blegs': o.location.y = 0.02               # legs behind the torso, so no thigh shows on the coat when he leans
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
        bpy.ops.mesh.primitive_cube_add(size=1, location=(sx, sy, 0.009)); r = bpy.context.object; r.name = f'{name}_rim{i}'
        r.scale = (0.018 if sx else 0.44, 0.30 if sx else 0.018, 0.010); bpy.ops.object.transform_apply(scale=True)
        r.data.materials.append(mat('J4_tray_rim', (0.28, 0.15, 0.06), 0.55)); r.parent = tr
    for o in [tr] + list(tr.children):
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    T = []
    for i, (x, y) in enumerate(((-0.12, -0.06), (0.0, -0.06), (0.12, -0.06), (-0.12, 0.06), (0.0, 0.06), (0.12, 0.06))):
        t = tart(f'{name}_tart{i}', col); t.parent = tr; t.location = (x, y, 0.009 + 0.012); T.append(t)      # 1 mm clear of the tray
    return tr, T
def hold(prop, hand, off, rot=(0, 0, 0)):
    c = prop.constraints.new('CHILD_OF'); c.target = hand; c.inverse_matrix = Matrix.Identity(4)
    prop.location = off; prop.rotation_euler = rot
    return c

CONTACTS = []
door = wloc('MARK_shopdoor'); Q = [wloc(f'MARK_queue_{i}') for i in range(12)]
print('MARKS door', tuple(door), 'queue0', tuple(Q[0]), 'queue9', tuple(Q[9]))
a12, b12 = SH['S12']; a13, b13 = SH['S13']; a14, b14 = SH['S14']; a15, b15 = SH['S15']; a16, b16 = SH['S16']; a17, b17 = SH['S17']; a18, b18 = SH['S18']
J4R = [(a12, b12), (a14, b14), (a16, b18)]           # main-camera frames (inserts excluded)

# positions (pavement in front of the shop; road below y ~0.4; door leaf at y 2.25)
P_MONK = G(door.x - 0.95, 1.86)              # left of the door, holding the tray out
P_SHOP = G(door.x + 0.15, 1.85)              # shop man on the threshold apron
P_BOY = G(P_MONK.x - 0.50, 1.28)           # boy stops at the tray

FM = ['neutral', 'eager', 'innocent', 'deadpan_tick', 'side_eye', 'smug', 'happy', 'proud', 'grin', 'blink', 'surprise', 'shock', 'cheesy_grin', 'worried', 'sad_tilt', 'startle', 'nervous']
FS = ['neutral', 'skeptical', 'hmm_curly', 'deadpan', 'deadpan_tick', 'smug_laugh', 'laugh', 'laugh_squeeze', 'shock', 'stunned', 'blink', 'surprise', 'wink', 'squint', 'closed_annoyed', 'side_eye']
FB = ['neutral', 'eager', 'determined', 'look_up', 'happy', 'content', 'squeeze', 'starstruck', 'fired_up', 'manic_grin', 'blink', 'surprise', 'open_smile', 'closed_O', 'beam_open', 'cheesy_grin']

# ---- monk (J4 main): at the door with the tray all journey ----
monk = add_char('S12_monk', 'monk', 'S12', P_MONK, FM)
show_char(monk, J4R)
turn_keys(monk, [(a12, 0), (a12 + 14, 0), (a12 + 17, 30), (a12 + 50, 30), (a12 + 53, 0), (a12 + 57, -30), (a14 - 1, -30), (a14, -15), (a14 + 4, -15), (a14 + 10, -40), (b14, -40), (a16, 0), (b18, 0)], 'A')
f_walk, f_past, f_look, f_burnt = wf('walked', a12), wf('past', a12), wf('look', a12), wf('burnt', a12)
f_sec, f_boy, f_bite, f_ran, f_fam = wf('second', a14 - 6), wf('boy', a14), wf('bite', a14), wf('ran', a15), wf('family', a16)
f_third, f_line, f_door, f_street, f_stop, f_laughing = wf('third', a17 - 6), wf('line', a17), wf('door', a17), wf('street', a17), wf('stopped', a18 - 6), wf('laughing', a18 - 6)
face_seq(monk, [(a12, 'eager'), (a12 + 17, 'cheesy_grin'), (a12 + 43, 'innocent'), (a12 + 50, 'worried'), (a12 + 60, 'sad_tilt'), (a14, 'eager'), (f_boy, 'happy'), (f_bite + 4, 'proud'),
                (a16, 'surprise'), (a16 + 20, 'grin'), (a17, 'happy'), (f_door, 'proud'), (a18, 'smug')], F1)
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
chalkboard('J4_sign_day1', ('SOLD', '0'), [(a12, b14)])
chalkboard('J4_sign_day2', ('SOLD', '1'), [(a15, b16)])
chalkboard('J4_sign_day3', ('SOLD', 'OUT'), [(a17, b18)])
for nm, (cx, cz, sx, sz) in {'top': (0, .43, 1.10, .07), 'bot': (0, -.43, 1.10, .07), 'l': (-.52, 0, .07, .80), 'r': (.52, 0, .07, .80)}.items():
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-1.62 + cx, 2.565, 1.98 + cz)); fr = bpy.context.object; fr.name = 'J4_sign_frame_' + nm
    fr.data.transform(__import__('mathutils').Matrix.Diagonal((sx, .066, sz, 1))); fr.data.materials.append(mat('J4_sign_wood', (0.30, 0.17, 0.08), 0.7))
    for c in list(fr.users_collection): c.objects.unlink(fr)
    qroot_col.objects.link(fr)
CONTACTS.append({'shot': 'S12', 'char': 'S12_monk', 'hand': 'h31', 'prop': tr12.name, 'grab': F0, 'release': F1 - 1, 'kind': 'hold'})
CONTACTS.append(dict(CONTACTS[-1], hand='h3-1'))
# small weight shifts so the monk never freezes (body joins: lean on the offer, settle)
wl = monk['objs']['S12_monk_lean']; w0 = wl.location.copy(); g = random.Random(1201); f = a14
# S12 acting: rises on his toes when she comes, holds the tray out to her with his whole body, follows her past, sinks
for f_, dx, dz in ((a12, 0, 0), (a12 + 8, 0, -.018), (a12 + 13, .01, .022), (a12 + 17, 0, 0), (a12 + 21, -.015, -.012), (a12 + 29, .040, -.006), (a12 + 40, .046, -.010), (a12 + 47, .036, -.004),
                   (a12 + 53, -.005, .006), (a12 + 60, -.040, 0), (a12 + 66, -.030, -.028), (b12 - 1, -.026, -.034)): kloc(wl, f_, w0 + Vector((dx, 0, dz)))
for h_, base in ((mh, TRAY_R), (monk['objs']['S12_monk_h3-1'], TRAY_L)):      # the tray goes out with him
    for f_, d_ in ((a12, (0, 0, 0)), (a12 + 21, (0, 0, -.01)), (a12 + 29, (.06, -.02, .035)), (a12 + 44, (.06, -.02, .03)), (a12 + 53, (0, 0, .01)), (a12 + 66, (0, 0, -.035)), (b12 - 1, (0, 0, -.035)), (a14, (0, 0, 0))): kloc(h_, f_, base + Vector(d_))
while f < F1 - 2:
    if not (a14 <= f < a16): kloc(wl, f, w0 + 0.7 * Vector((g.uniform(-.016, .016), 0, g.uniform(-.010, .008))))
    f += g.randint(5, 8)

# ---- S12 (owner 0:32): three passers-by, each with a story of his own. All of them look at the TART, then at the road ahead; nobody stares at the wall ----
HANDLE_H = 0.165
def basket(name, col):
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.075, radius2=0.105, depth=0.11, location=(0, 0, 0)); b = bpy.context.object; b.name = name
    b.data.materials.append(mat('J4_wicker', (0.55, 0.33, 0.13), 0.8))
    cu = bpy.data.curves.new(name + '_handle', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0085; cu.bevel_resolution = 3      # tall bow, open at the top where her fist closes round it (owner 0:32: she held it by the fruit)
    for sx in (-1, 1):
        sp = cu.splines.new('POLY'); A_ = [math.radians(q) for q in range(0, 85, 6)]; sp.points.add(len(A_) - 1)
        for q, an in zip(sp.points, A_): q.co = (sx * .092 * math.cos(an), 0, .045 + HANDLE_H * math.sin(an), 1)
    h = bpy.data.objects.new(name + '_handle_c', cu); col.objects.link(h); bpy.context.view_layer.update()
    me_ = bpy.data.meshes.new_from_object(h.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(h)
    h = bpy.data.objects.new(name + '_handle', me_); bpy.context.scene.collection.objects.link(h); h.data.materials.clear(); h.data.materials.append(mat('J4_wicker_d', (0.36, 0.20, 0.08), 0.8)); h.parent = b
    for k, (dx, dy, r) in enumerate(((-.03, .01, .032), (.035, -.015, .030), (.0, .035, .028))):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=r, location=(dx, dy, .058)); q = bpy.context.object
        q.name = f'{name}_apple{k}'; q.data.materials.append(mat('J4_apple', (0.70, 0.10, 0.07), 0.4)); q.parent = b
    for o in [b] + list(b.children):
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    return b
EX = []
EXF = ['neutral', 'deadpan', 'side_eye', 'hmm_curly', 'look_up', 'blink', 'skeptical', 'closed_annoyed', 'annoyed', 'surprise', 'happy', 'queasy', 'sigh', 'content']
def passer(i, kind, y, moves, turns, faces, leans):
    """moves [(x0, x1, f0, f1)]: he stands still between them"""
    ch = add_char(f'S12_extra{i}', kind, 'S12', G(moves[0][0], y), EXF, walker=True); W = [(m[2], m[3]) for m in moves]
    vis = [(a12, b12)]; show_char(ch, vis, legs_ranges=legs_off(vis, W)); walk_cards(ch, W)
    for x0, x1, f0, f1 in moves: walk(ch, [G(x0, y), G(x1, y)], f0, f1, ease=False)
    turn_keys(ch, turns, 'B'); face_seq(ch, faces, b12)
    ho = ch['objs'][f'S12_extra{i}_h3-1']; kloc(ho, a12, Vector((-0.10, -0.06, 0.0))); kloc(ho, b12, Vector((-0.10, -0.06, 0.0)))
    le = ch['objs'][f'S12_extra{i}_lean']; l0 = le.location.copy()
    for f, dx, dz in leans: kloc(le, f, l0 + Vector((dx, 0, dz)))
    EX.append(ch); return ch
E_ = b12 - 1
# 1 the woman with the basket: slow walk, stops, leans in to the tart, one brow up, straightens, turns her head away, strides off
e1 = passer(1, 'extra1', 0.72, [(1.30, 0.02, a12, a12 + 26), (0.02, -1.75, a12 + 47, E_)],
    [(a12, -90), (a12 + 24, -90), (a12 + 27, -60), (a12 + 41, -60), (a12 + 44, -30), (a12 + 47, -90), (E_, -90)],
    [(a12, 'neutral'), (a12 + 20, 'surprise'), (a12 + 30, 'skeptical'), (a12 + 38, 'hmm_curly'), (a12 + 42, 'closed_annoyed'), (a12 + 54, 'closed_annoyed')],
    [(a12 + 25, 0, 0), (a12 + 28, .012, .006), (a12 + 34, -.060, -.016), (a12 + 39, -.056, -.014), (a12 + 43, .022, .014), (a12 + 47, 0, 0)])
bk = basket('J4_basket_S12', col12); hold(bk, e1['objs']['S12_extra1_h31'], (0.0, -0.10, -0.045 - HANDLE_H))      # the bow ends in her fist; palm.py swings it
for o in [bk] + list(bk.children): key_hide(o, [(a12, b12)])
CONTACTS.append({'shot': 'S12', 'char': 'S12_extra1', 'hand': 'h31', 'prop': 'J4_basket_S12_handle', 'grab': a12, 'release': b12 - 1, 'kind': 'hold'})
# 2 hands behind his back, strolls on without slowing, one glance at the tray on the way
e2 = passer(2, 'extra2', 0.46, [(2.80, -0.88, a12, E_)], [(a12, -90), (a12 + 40, -90), (a12 + 43, -60), (a12 + 58, -60), (a12 + 61, -90), (E_, -90)],
    [(a12, 'content'), (a12 + 42, 'side_eye'), (a12 + 51, 'queasy'), (a12 + 61, 'content')], [(a12, 0, 0)])
# 3 bent under a sack, a step slower; peers up, sniffs, the weight pulls him on
X3 = (-1.05, -3.60)      # he has just gone past the tray when the shot opens and leaves to the left (he was a slice at the right edge before)
e3 = passer(3, 'extra3', 0.92, [(*X3, a12, E_)], [(a12, -60), (E_, -60)],
    [(a12, 'side_eye'), (a12 + 10, 'sigh')], [(a12, -.045, -.030)] + [(a12 + k, -.045 - .010 * (k // 7 % 2), -.030 + .012 * (k // 7 % 2)) for k in range(7, 70, 7)])
src_ = O.get('sack.001') or O.get('sack')
sk = src_.copy(); sk.data = src_.data.copy(); sk.name = 'J4_sack_S12'; sk.animation_data_clear(); sk.parent = None; sk.constraints.clear(); col12.objects.link(sk)
bb = [Vector(c) for c in src_.bound_box]; mid = sum(bb, Vector()) / 8; hgt = max(c.z for c in bb) - min(c.z for c in bb)
sk.data.transform(Matrix.Scale(0.40 / hgt, 4) @ Matrix.Translation(-mid)); sk.scale = (1, 1, 1)
hold(sk, e3['objs']['S12_extra3_h31'], (0.13, 0.10, -0.10), (0, math.radians(-28), 0)); key_hide(sk, [(a12, b12)])       # neck of the sack in his fist, the weight on his back
h_ = e3['objs']['S12_extra3_h31']; kloc(h_, a12, Vector((0.12, -0.10, 0.30))); kloc(h_, b12, Vector((0.12, -0.10, 0.30)))
CONTACTS.append({'shot': 'S12', 'char': 'S12_extra3', 'hand': 'h31', 'prop': 'J4_sack_S12', 'grab': a12, 'release': b12 - 1, 'kind': 'hold'})
# detail: a hole in the sack leaves a trail of sugar along the whole street, right past the monk
gs = random.Random(1212); xs_ = 3.2; k = 0
while xs_ > X3[1] + .1:
    ln = gs.uniform(.10, .17); vs, fs = [], []; n_ = 12; yc = 1.02 + .03 * math.sin(xs_ * 5) + gs.uniform(-.01, .01); w_ = gs.uniform(.020, .038)
    for q in range(n_):
        an = 2 * math.pi * q / n_; rr = gs.uniform(.8, 1.15); vs.append((xs_ + rr * ln * .62 * math.cos(an), yc + rr * w_ * math.sin(an), 0))
    zg = G(xs_, yc).z; vs = [(x, y, zg + .002) for x, y, _ in vs] + [(xs_, yc, zg + .012)]; fs = [(q, (q + 1) % n_, n_) for q in range(n_)]
    for _ in range(5):      # loose grains beside it
        gx, gy, gr = xs_ + gs.uniform(-.09, .09), yc + gs.choice((-1, 1)) * gs.uniform(.045, .085), gs.uniform(.004, .008); b_ = len(vs)
        vs += [(gx - gr, gy - gr, zg + .002), (gx + gr, gy - gr, zg + .002), (gx, gy + gr, zg + .002), (gx, gy, zg + .002 + gr)]; fs += [(b_, b_ + 1, b_ + 3), (b_ + 1, b_ + 2, b_ + 3), (b_ + 2, b_, b_ + 3)]
    me_ = bpy.data.meshes.new(f'J4_sugar{k}'); me_.from_pydata(vs, [], fs); o = bpy.data.objects.new(f'J4_sugar{k}', me_); me_.materials.append(mat('J4_sugar', (.93, .91, .86), .9)); col12.objects.link(o)
    f_ = a12 + int(max(0, (X3[0] + .12 - xs_) / (X3[0] - X3[1]) * (E_ - a12)) + .99); key_hide(o, [(min(f_, b12 - 1), b12)]); xs_ -= ln * 1.05; k += 1
print('SUGAR', k)

# ---- shop man (J4 main): appears S17 at the door laughing, S18 face drops, cloth falls ----
shop = add_char('S12_shopman', 'shopman', 'S12', P_SHOP + Vector((0, 0, 0.018)), FS)   # soles were 0.05 HW in the doorstep (D30)
show_char(shop, [(a17, b18)])
turn_keys(shop, [(a17, 25), (a18 - 6, 25), (a18, 0), (b18, 0)], 'B')
face_seq(shop, [(a17, 'smug_laugh'), (a17 + 18, 'laugh'), (a17 + 40, 'laugh_squeeze'), (a17 + 60, 'laugh'), (a18, 'smug_laugh'),
                (f_stop - 2, 'shock'), (f_stop + 14, 'stunned'), (f_stop + 22, 'blink'), (f_stop + 25, 'stunned')], F1)
sh = shop['objs']['S12_shopman_h31']; sh0 = sh.location.copy()
kloc(sh, a17, sh0 + Vector((0.04, -0.04, 0.10))); kloc(sh, f_stop - 1, sh0 + Vector((0.04, -0.04, 0.10)))
kloc(sh, f_stop + 3, sh0 + Vector((0.07, -0.04, 0.20))); kloc(sh, b18, sh0 + Vector((0.06, -0.04, 0.16)))   # hand jerks up as the cloth drops
cloth = None
bpy.ops.mesh.primitive_plane_add(size=0.22); cloth = bpy.context.object; cloth.name = 'J4_cloth_S18'
cm = mat('J4_cloth', (0.92, 0.90, 0.84), 0.8); cloth.data.materials.append(cm)
n_ = cm.node_tree.nodes; ck = n_.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 6.0
ck.inputs['Color1'].default_value = (0.92, 0.90, 0.84, 1); ck.inputs['Color2'].default_value = (0.55, 0.12, 0.10, 1)
cm.node_tree.links.new(ck.outputs['Color'], n_['Principled BSDF'].inputs['Base Color'])
sd = cloth.modifiers.new('fold', 'SIMPLE_DEFORM'); sd.deform_method = 'BEND'; sd.angle = math.radians(70); sd.deform_axis = 'X'
for c in list(cloth.users_collection): c.objects.unlink(cloth)
col12.objects.link(cloth)
f_drop = f_stop + 3
cc = hold(cloth, sh, (0.0, 0.01, -0.09), (math.radians(90), 0, 0))
cc.influence = 1.0; cc.keyframe_insert('influence', frame=f_drop - 1); cc.influence = 0.0; cc.keyframe_insert('influence', frame=f_drop)
for fc in cloth.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
sc.frame_set(f_drop - 1); bpy.context.view_layer.update(); mw = cloth.matrix_world.copy()
p_rel = mw.translation.copy(); gz = ground(p_rel.x, p_rel.y)
# free fall from the hand position (world keys on frames >= f_drop; the constraint is off there)
for k, f in enumerate(range(f_drop, f_drop + 9)):
    t = k / 30.0; z = max(gz + 0.004, p_rel.z - 0.5 * 9.81 * t * t)
    cloth.location = Vector((p_rel.x + 0.02 * k, p_rel.y - 0.01 * k, z)); cloth.keyframe_insert('location', frame=f)
    cloth.rotation_euler = (math.radians(90 - min(90, 12 * k)), 0, math.radians(4 * k)); cloth.keyframe_insert('rotation_euler', frame=f)
    if z <= gz + 0.004:
        sd.angle = math.radians(5); sd.keyframe_insert('angle', frame=f); break
sd.angle = math.radians(70); sd.keyframe_insert('angle', frame=f_drop)
cloth.location = (0.0, 0.01, -0.09); cloth.keyframe_insert('location', frame=f_drop - 1)
cloth.rotation_euler = (math.radians(90), 0, 0); cloth.keyframe_insert('rotation_euler', frame=f_drop - 1)
key_hide(cloth, [(a17, b18)])
CONTACTS += [{'shot': 'S17', 'char': 'S12_shopman', 'hand': 'h31', 'prop': cloth.name, 'grab': a17, 'release': f_drop - 1, 'kind': 'hold'},
             {'shot': 'S18', 'char': 'S12_shopman', 'prop': cloth.name, 'kind': 'drop', 'f0': f_drop, 'land': f, 'surface': 'stone'}]
ws = shop['objs']['S12_shopman_lean']; s0 = ws.location.copy(); g = random.Random(1701); f = a17   # laugh bob (narract laugh_bob adds more)
while f < f_stop - 2:
    kloc(ws, f, s0 + 0.7 * Vector((g.uniform(-.014, .014), 0, g.uniform(-.004, .022)))); f += g.randint(4, 6)
kloc(ws, f_stop, s0 + 0.7 * Vector((0, 0, 0.03))); kloc(ws, f_stop + 6, s0)   # jolt upright on the face drop

# ---- S13 insert (cam_S13), owner 0:35: he steps out on the pavement, bends to the tray, NEAR hand takes a tart in one arc, eye level, "Burnt." at arm's length ----
shop13 = add_char('S13_shopman', 'shopman', 'S13', P_SHOP + Vector((-0.40, 0, 0)), FS, walker=True)
monk13 = add_char('S13_monk', 'monk', 'S13', P_MONK, FM)
sw13 = (a13 - 5, a13 + 13)      # already mid-step on the first frame
show_char(shop13, [(a13, b13)], legs_ranges=legs_off([(a13, b13)], [sw13])); show_char(monk13, [(a13, b13)]); walk_cards(shop13, [sw13])
r13 = shop13['root']; PS13 = r13.location.copy(); walk(shop13, [G(PS13.x + 0.80, PS13.y), G(PS13.x, PS13.y)], *sw13); kloc(r13, b13, PS13)
turn_keys(shop13, [(a13, -45), (a13 + 13, -45), (a13 + 16, -35), (b13, -35)], 'B')
turn_keys(monk13, [(a13, 0), (a13 + 6, 0), (a13 + 9, 30), (b13, 30)], 'A')
f_g13 = f_look + 11
ho13 = shop13['objs']['S13_shopman_h3-1']; kloc(ho13, a13, Vector((-0.10, -0.06, 0.0)))      # the idle hand hangs (the rig rests with it raised)
face_seq(shop13, [(a13, 'skeptical'), (f_look - 8, 'hmm_curly'), (f_g13 + 4, 'squint'), (f_g13 + 8, 'wink'), (f_burnt - 3, 'closed_annoyed'), (f_burnt, 'deadpan_tick'), (f_burnt + 10, 'deadpan')], b13)
face_seq(monk13, [(a13, 'eager'), (a13 + 12, 'cheesy_grin'), (f_g13 + 6, 'nervous'), (f_burnt + 2, 'startle'), (f_burnt + 10, 'worried')], b13)
col13 = bpy.data.collections['CHR_S13']
mh13 = both_hands(monk13, a13, b13)
for h_, base in ((mh13, TRAY_R), (monk13['objs']['S13_monk_h3-1'], TRAY_L)):       # he pushes the tray towards him
    for f_, d_ in ((a13, (0, 0, 0)), (f_look - 14, (0, 0, -.012)), (f_look - 5, (.07, -.02, .03)), (b13, (.07, -.02, .03))): kloc(h_, f_, base + Vector(d_))      # held out to the end: the tart goes back on it
wm13 = monk13['objs']['S13_monk_lean']; m13 = wm13.location.copy()
for f_, dx, dz in ((a13, 0, 0), (f_look - 14, -.012, -.010), (f_look - 5, .012, .010), (f_g13 + 2, .010, .004), (f_g13 + 7, -.020, .016), (f_g13 + 12, -.034, -.012), (f_burnt - 5, -.012, .014), (f_burnt + 1, .008, .012), (f_burnt + 6, -.034, .010), (f_burnt + 11, -.022, -.030), (b13, -.028, -.022)): kloc(wm13, f_, m13 + Vector((dx, 0, dz)))
tr13, T13 = tray('J4_tray_S13', col13); hold(tr13, mh13, TRAY_OFF)
for o in [tr13] + list(tr13.children_recursive): key_hide(o, [(a13, b13)])
CONTACTS.append({'shot': 'S13', 'char': 'S13_monk', 'hand': 'h31', 'prop': tr13.name, 'grab': a13, 'release': b13 - 1, 'kind': 'hold'})
CONTACTS.append(dict(CONTACTS[-1], hand='h3-1'))
wl13 = shop13['objs']['S13_shopman_lean']; w13 = wl13.location.copy()      # up a little first, then the bend from the hips with the reach, back up with the tart, chest back on the word
f_put = f_burnt + 13      # the tart lies on the tray again, 4 frames before the cut
for f_, dx, dz in ((a13, 0, 0), (a13 + 14, 0, 0), (a13 + 18, .010, .010), (a13 + 25, -.012, -.016), (f_look - 4, .008, .012), (f_g13 + 1, -.026, -.014), (f_g13 + 11, .006, .012), (f_burnt - 4, .016, .012), (f_burnt + 3, .004, -.006), (f_put, -.026, -.014), (b13, -.020, -.010)): kloc(wl13, f_, w13 + Vector((dx, 0, dz)))      # planted: a small bend from the hips (hipover.py keeps the hips over the feet), the arm does the work (owner 0:34)
CAM13_A = dict(target=(P_MONK + P_SHOP) * 0.5 + Vector((0, 0, 1.05)), dist=2.2, yaw=-15)

# ---- boy (J4 main): S14 walks up, tiptoe, takes a tart, bites; S16 runs off left, runs back with the family ----
BOYS = 0.80
boy = add_char('S12_boy', 'boyL', 'S12', G(P_BOY.x - 1.5, P_BOY.y), FB, walker=True, scale=BOYS)
bw1 = (a14 + 2, a14 + 22); run1 = (a16 + 3, a16 + 27); run2 = (a16 + 33, b16 - 3)
vis_boy = [(a14, b14), (a16, b18)]
show_char(boy, vis_boy, legs_ranges=legs_off(vis_boy, [bw1, run1, run2]))
walk_cards(boy, [bw1, run1, run2], step=3)   # ONE call: a second call re-keys the same cards and drops the first walk
rb = boy['root']
walk(boy, [G(P_BOY.x - 1.5, P_BOY.y), P_BOY + Vector((0.07, 0, 0)), P_BOY], *bw1, ease=False)
P_RUN_OFF = G(P_BOY.x - 1.35, 1.20); P_BACK0 = P_RUN_OFF.copy()   # skids to a stop by the family, turns, runs back
P_STOP = G(-1.54, 0.90)
kloc(rb, a15, P_BOY, 'CONSTANT'); kloc(rb, a16, P_BOY, 'LINEAR')
walk(boy, [P_BOY, P_RUN_OFF], *run1); kloc(rb, run2[0] - 1, P_BACK0, 'CONSTANT')
walk(boy, [P_BACK0, P_STOP + Vector((0.12, 0, 0)), P_STOP], *run2, ease=False)   # skid: overshoot 12 cm, settle
kloc(rb, b18, P_STOP)
turn_keys(boy, [(a14, 60), (b14, 60), (a16, -60), (run1[1], -60), (run1[1] + 3, -30), (run2[0] - 3, 30), (run2[0], 60), (b16 + 4, 60), (b16 + 8, 30), (b18, 30)], 'A')
face_seq(boy, [(a14, 'eager'), (bw1[1] - 2, 'surprise'), (bw1[1] + 4, 'look_up'), (bw1[1] + 7, 'determined'), (bw1[1] + 13, 'open_smile'), (a16, 'starstruck'), (run1[0] + 6, 'open_smile'), (run2[0], 'beam_open'),
               (b16, 'happy'), (a17, 'content'), (a18, 'surprise')], F1)
# he takes a tart, holds it up to his eyes and says "Burnt." at it (Q93)
hs13 = shop13['objs']['S13_shopman_h31']; hs0 = hs13.location.copy(); T13t = T13[2]      # h31 = the near arm while he is turned to the monk
sc.frame_set(f_g13); bpy.context.view_layer.update()
PS = (hs13.parent.matrix_world @ hs13.matrix_parent_inverse).inverted(); g13 = PS @ (T13t.matrix_world.translation + Vector((0, -0.02, 0.03))); up13 = Vector((-0.06, -0.16, 0.40))
print('S13_REACH', [round(v, 3) for v in g13])
[kloc(hs13, f_, hs0 + Vector(d_)) for f_, d_ in ((a13 - 5, (.10, 0, .02)), (a13, (-.11, 0, .03)), (a13 + 5, (.11, 0, .03)), (a13 + 10, (-.09, 0, .02)), (a13 + 15, (.03, 0, 0)))]; kloc(hs13, a13 + 19, hs0); kloc(hs13, f_look - 6, hs0); kloc(hs13, f_look - 1, hs0 + Vector((.03, 0, -.02))); kloc(hs13, f_g13, g13); kloc(hs13, f_g13 + 2, g13); kloc(hs13, f_g13 + 11, up13); kloc(hs13, f_burnt - 3, up13)
kloc(hs13, f_burnt + 4, up13)
kloc(hs13, f_put - 1, g13); kloc(hs13, b13, g13)      # straight arm back to the tray, planted
# the other hand comes from behind his back, knocks twice on the hard tart (black crumbs fall) and goes back behind him; brushing the apron with it as well tangled the two arms
f_tap = f_burnt - 6; H0 = Vector((0.03, 0.05, 0.16)); kn_, kb_ = Vector((-0.155, -0.17, 0.375)), Vector((-0.190, -0.17, 0.335))
kloc(ho13, a13 + 20, Vector((-0.10, -0.06, 0.0))); kloc(ho13, f_g13 - 3, H0)
for f_, v in ((f_tap - 5, H0), (f_tap - 2, kb_), (f_tap, kn_), (f_tap + 1, kb_), (f_tap + 3, kn_), (f_tap + 5, kb_), (f_tap + 9, H0), (b13, H0)): kloc(ho13, f_, v)
CONTACTS += [{'shot': 'S13', 'char': 'S13_shopman', 'hand': 'h3-1', 'prop': 'J4_tart_shopman', 'grab': f_tap, 'release': f_tap + 3, 'kind': 'tap', 'far': True}]
print('S13_TAP', f_tap, f_tap + 3, 'PUT', f_put)
for o in [T13t] + list(T13t.children_recursive): key_hide(o, [(a13, f_g13), (f_put, b13)])
ts13 = tart('J4_tart_shopman', col13); hold(ts13, hs13, (0.0, -0.02, 0.016))
for o in [ts13] + list(ts13.children_recursive): key_hide(o, [(f_g13, f_put)])
CONTACTS += [{'shot': 'S13', 'char': 'S13_shopman', 'hand': 'h31', 'prop': T13t.name, 'grab': f_g13, 'release': f_g13, 'kind': 'grab'},
             {'shot': 'S13', 'char': 'S13_shopman', 'hand': 'h31', 'prop': ts13.name, 'grab': f_g13, 'release': f_put - 1, 'kind': 'hold'},
             {'shot': 'S13', 'char': 'S13_shopman', 'hand': 'h31', 'prop': T13t.name, 'grab': f_put, 'release': f_put, 'kind': 'grab'}]
bfar = boy['objs']['S12_boy_h31']; bh0 = bfar.location.copy(); kloc(bfar, a14, bh0); kloc(bfar, b18, bh0)
bh = boy['objs']['S12_boy_h3-1']; BREST = bh.location.copy()      # facing right the NEAR hand is h3-1: it takes the tart, the far arm stays behind him (owner)
MOUTH = bh0 + Vector((-0.02, -0.11, 0.42))   # was .34: the first bite sat at his collar
f_reach, f_grab, f_mouth = bw1[1] + 4, bw1[1] + 9, b14 - 8
T_take = T12[0]                                         # front-left tart on the tray (nearest the boy)
sc.frame_set(f_grab); bpy.context.view_layer.update()
tw = T_take.matrix_world.translation.copy()
PM = (bh.parent.matrix_world @ bh.matrix_parent_inverse).inverted() if bh.parent else Matrix.Identity(4)
reach_loc = PM @ (tw + Vector((0, -0.03, 0.03)))
BH = Vector((-bh0.x, bh0.y, bh0.z)); kloc(bh, a14, BH); kloc(bh, f_reach - 4, BH); kloc(bh, f_grab, reach_loc); kloc(bh, f_grab + 2, reach_loc)
kloc(bh, f_mouth, MOUTH); kloc(bh, b14 + 1, MOUTH)
key_hide(T_take, [(a12, b12), (a14, f_grab)])
for o in T_take.children_recursive: key_hide(o, [(a12, b12), (a14, f_grab)])
tb = tart('J4_tart_boy', col12); hold(tb, bh, (0.05, -0.012, 0.018 / BOYS))
tbb = tart('J4_tart_boy_bitten', col12, bitten=True); hold(tbb, bh, (0.05, -0.012, 0.018 / BOYS))
f_bt = f_mouth + 3
for o in [tb] + list(tb.children_recursive): key_hide(o, [(f_grab, f_bt)])
for o in [tbb] + [c for c in tbb.children_recursive if not c.name.endswith('_bitecut')]: key_hide(o, [(f_bt, b14)])
CONTACTS += [{'shot': 'S14', 'char': 'S12_boy', 'hand': 'h3-1', 'prop': T_take.name, 'grab': f_grab, 'release': f_grab, 'kind': 'grab'},
             {'shot': 'S14', 'char': 'S12_boy', 'hand': 'h3-1', 'prop': tb.name, 'grab': f_grab, 'release': f_bt - 1, 'kind': 'hold'},
             {'shot': 'S14', 'char': 'S12_boy', 'prop': tbb.name, 'kind': 'bite', 'f0': f_bt, 'surface': 'pastry'},
             {'shot': 'S14', 'char': 'S12_boy', 'hand': 'h3-1', 'prop': tbb.name, 'grab': f_bt, 'release': b14 - 1, 'kind': 'hold'}]
# detail: he pays. A coin flips up from his far side, lands on edge where the tart was, spins and falls flat
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.026, depth=0.005, location=(0, 0, 0)); coin = bpy.context.object; coin.name = 'J4_coin'; coin.data.materials.append(mat('J4_coin', (0.85, 0.56, 0.12), 0.35))
for c in list(coin.users_collection): c.objects.unlink(coin)
col12.objects.link(coin); coin.parent = tr12; coin.rotation_mode = 'XYZ'; f_c = f_grab + 3; slot = Vector((-0.12, -0.075, 0)); st_ = Vector((-0.30, -0.10, -0.06))
for q in range(b14 - f_c + 1):
    if q <= 5: t = q / 5; lo_ = st_.lerp(slot + Vector((0, 0, .037)), t) + Vector((0, 0, .30 * 4 * t * (1 - t))); ro = (math.radians(90 + 150 * q), 0, .6)
    else:
        t = min(1, max(0, (q - 11) / 5)); a_ = math.radians(90) * (1 - t * t); lo_ = slot + Vector((0, 0, .010 + .0035 + .025 * math.sin(a_))); ro = (a_, 0, .6 + (q - 5) * 1.15)
    coin.location = lo_; coin.rotation_euler = ro; coin.keyframe_insert('location', frame=f_c + q); coin.keyframe_insert('rotation_euler', frame=f_c + q)
key_hide(coin, [(f_c, b14), (a16, b16)])
# tiptoe on 'second ... boy' is a narract cue (lead); the boy's whole body dips toward the tray on the grab
wb = boy['objs']['S12_boy_lean']; b0 = wb.location.copy()
for f_, dx, dz in ((a14, 0, 0), (bw1[1] - 3, -.012, 0), (bw1[1] + 1, .045, -.012), (bw1[1] + 5, -.010, -.030), (f_grab - 1, .040, .034), (f_grab + 2, .044, .036), (f_grab + 7, -.012, -.022), (f_mouth, .010, .012), (b14, .016, -.004)):
    kloc(wb, f_, b0 + Vector((dx, 0, dz)))       # skid, dip, up on his toes over the tray, back down with the loot, head goes to the tart
# the monk bends down to the child with the tray, comes up proud
for f_, dx, dz in ((a14 + 1, 0, 0), (bw1[1] - 4, .012, .012), (f_grab - 3, -.036, -.034), (f_grab + 3, -.038, -.034), (f_mouth, -.020, -.004), (b14, -.026, .012)): kloc(wl, f_, w0 + Vector((dx, 0, dz)))
for h_, base in ((mh, TRAY_R), (monk['objs']['S12_monk_h3-1'], TRAY_L)):
    for f_, d_ in ((a14 + 1, (0, 0, 0)), (bw1[1] - 4, (0, 0, .015)), (f_grab - 4, (-.05, -.02, -.055)), (f_grab + 3, (-.05, -.02, -.055)), (f_mouth, (0, 0, 0)), (a16, (0, 0, 0))): kloc(h_, f_, base + Vector(d_))

# ---- S15 insert (cam_S13): boy close front, slow chew, eyes go huge (crash zoom) ----
boy15 = add_char('S13_boy', 'boyL', 'S13', P_BOY, FB + ['squeeze', 'content'], scale=BOYS)
show_char(boy15, [(a15, b15)]); turn_keys(boy15, [(a15, 0), (b15, 0)], 'A')
f_eyes = a15 + 18
chew = [(a15, 'content')]
for k, f in enumerate(range(a15 + 2, f_eyes - 1, 4)): chew.append((f, 'squeeze' if k % 2 == 0 else 'content'))
chew += [(f_eyes - 1, 'surprise'), (f_eyes, 'starstruck')]
face_seq(boy15, chew, b15)
bh15 = boy15['objs']['S13_boy_h31']; b150 = bh15.location.copy(); up = b150 + Vector((-0.02, -0.11, 0.42))
for f_, d_ in ((0, (.22, 0, -.08)), (5, (.24, 0, -.15)), (10, (.27, 0, -.20)), (16, (.28, 0, -.18)), (20, (.29, 0, -.08)), (25, (.28, 0, -.13)), (29, (.28, 0, -.13))): kloc(bh15, a15 + f_, up + Vector(d_))      # the tart comes down after the bite: chewing mouth and big eyes stay uncovered (Q)
t15 = tart('J4_tart_S15', col13, bitten=True); hold(t15, bh15, (0.05, -0.012, 0.018 / BOYS))
for o in [t15] + [c for c in t15.children_recursive if not c.name.endswith('_bitecut')]: key_hide(o, [(a15, b15)])
CONTACTS.append({'shot': 'S15', 'char': 'S13_boy', 'hand': 'h31', 'prop': t15.name, 'grab': a15, 'release': b15 - 1, 'kind': 'hold'})
wb15 = boy15['objs']['S13_boy_lean']; w150 = wb15.location.copy()
for k, f in enumerate(range(a15, f_eyes, 4)): kloc(wb15, f, w150 + Vector((0, 0, -0.006 if k % 2 else 0.004)))   # chew bob
kloc(wb15, f_eyes, w150 + Vector((0, 0, 0.03))); kloc(wb15, f_eyes + 5, w150 + Vector((0, 0, 0.012)))           # snap up on the eyes

# ---- S16 family x5: the boy pulls his father by the hand, grandmother overtakes everyone with her stick in the air, mother behind, the two small ones last.
# End spots solved against the f1208 camera: adult heads one head apart, children (lower) in the gaps, grandmother first at the tray ----
def stick(name, col):
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.013, depth=0.66, location=(0, 0, 0)); st = bpy.context.object; st.name = name; st.data.materials.append(mat('J4_stick', (0.30, 0.16, 0.07), 0.6))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.026, location=(0, 0, 0.335)); k = bpy.context.object; k.name = name + '_knob'; k.data.materials.append(mat('J4_stick', (0.30, 0.16, 0.07), 0.6)); k.parent = st
    for o in (st, k):
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    return st
FAM = []; FF = ['neutral', 'eager', 'happy', 'surprise', 'open_smile', 'blink', 'content', 'determined', 'manic_grin', 'laugh', 'starstruck', 'beam_open', 'look_up', 'fired_up']
V2 = lambda x, y: Vector((x, y))
DAD = Vector((-0.50, 0.0, 0))
BP = [P_BACK0, P_STOP + Vector((0.12, 0, 0)), P_STOP]
famplan = [   # name, kind, scale, path, frames, faces while running / on arrival / settled, delay of the settle
    ('family1', 'mum', 1.0, [V2(-4.30, 0.94), V2(-3.0, 0.94), V2(-2.86, 0.98)], (run2[0] + 3, b16 - 2), ('surprise', 'eager', 'happy')),
    ('family2', 'dad', 1.0, [(p + DAD).to_2d() for p in BP], run2, ('surprise', 'blink', 'open_smile')),
    ('family3', 'gran', 1.0, [V2(-3.45, 0.50), V2(-1.75, 0.56), V2(-1.02, 0.98)], (run2[0] - 5, b16 - 8), ('determined', 'manic_grin', 'eager')),
    ('family4', 'kid1', 0.72, [V2(-3.55, 0.66), V2(-2.10, 0.70)], (run2[0] + 5, b16 - 1), ('open_smile', 'starstruck', 'happy')),
    ('family5', 'kid2', 0.72, [V2(-4.15, 0.62), V2(-2.96, 0.71)], (run2[0] + 7, b16 - 1), ('eager', 'look_up', 'open_smile'))]
for i, (nm, kind, s, path, rw, fc3) in enumerate(famplan):
    pts = [G(p.x, p.y) for p in path]; ps, pe = pts[0], pts[-1]
    ch = add_char(f'S12_{nm}', kind, 'S12', ps, FF, walker=True, scale=s)
    vis = [(a16, b18)]; show_char(ch, vis, legs_ranges=legs_off(vis, [rw])); walk_cards(ch, [rw], step=3)
    kloc(ch['root'], a16, ps, 'CONSTANT'); walk(ch, pts, *rw, ease=False); kloc(ch['root'], b18, pe)
    turn_keys(ch, [(a16, (60, 30, 60, 30, 60)[i]), (rw[0], 60), (rw[1] + 2, 60), (rw[1] + 5, (45, 30, 60, 30, 45)[i]), (b18, (45, 30, 60, 30, 45)[i])], 'B')
    face_seq(ch, [(a16, ('neutral', 'content', 'content', 'happy', 'neutral')[i]), (rw[0] - 6 - i, 'surprise'), (rw[0] + 2, fc3[0]), (rw[1] - 4, fc3[1]), (rw[1] + 8, fc3[2]), (a17 + 6 * i, 'content'), (a18 + 3 * i, 'surprise')], F1)
    FAM.append(ch)
# father's hand in the boy's hand while they run: one world point, both hands on it (both roots move in step, both cards face the camera)
fh, bb_ = FAM[1]['objs']['S12_family2_h3-1'], boy['objs']['S12_boy_h3-1']; fh0, bb0 = fh.location.copy(), BH.copy(); f_mid = (run2[0] + run2[1]) // 2
grip = bb0 + Vector((-0.10, -0.10, 0.10))
for f_, v in ((a16, bb0), (run2[0] - 5, bb0), (run2[0], grip), (run2[1] - 2, grip), (run2[1] + 6, bb0)): kloc(bb_, f_, v)
sc.frame_set(f_mid); bpy.context.view_layer.update()
fg = (fh.parent.matrix_world @ fh.matrix_parent_inverse).inverted() @ (bb_.matrix_world.translation + Vector((0, -0.01, 0)))
print('DAD_GRIP', [round(v, 3) for v in fg])
for f_, v in ((a16, fh0), (run2[0] - 5, fh0), (run2[0], fg), (run2[1] - 2, fg), (run2[1] + 5, Vector((-.03, -.13, .21))), (run2[1] + 9, Vector((-.04, -.13, .18))), (b16, Vector((-.03, -.13, .21))), (b18, Vector((-.03, -.13, .20)))): kloc(fh, f_, v)      # out of breath: near hand on his chest, far arm behind him (owner 0:40)
CONTACTS += [{'shot': 'S16', 'char': 'S12_family2', 'hand': 'h3-1', 'prop': 'S12_boy_h3-1_hand', 'grab': run2[0], 'release': run2[1] - 2, 'kind': 'hold'}]
# grandmother: stick up like a flag while she runs, then planted beside her
gh = FAM[2]['objs']['S12_family3_h3-1']; gh0 = gh.location.copy(); gw = famplan[2][4]; stk = stick('J4_stick_gran', col12)
hold(stk, gh, (0.0, -0.02, -0.20)); key_hide(stk, [(a16, b18)]); key_hide(stk.children[0], [(a16, b18)])
for f_, v in ((a16, gh0), (gw[0] - 4, gh0), (gw[0] + 2, gh0 + Vector((-.10, -.08, .36)))): kloc(gh, f_, v)
for k, f_ in enumerate(range(gw[0] + 6, gw[1] - 3, 4)): kloc(gh, f_, gh0 + Vector((-.10 + (.03 if k % 2 else -.03), -.08, .36 + (.05 if k % 2 else -.01))))
gset = Vector((-.13, -.10, .03)); kloc(gh, gw[1] + 3, gset); kloc(gh, b18, gset)      # carried in front of her, not across the boy's face
CONTACTS.append({'shot': 'S16', 'char': 'S12_family3', 'hand': 'h3-1', 'prop': 'J4_stick_gran', 'grab': a16, 'release': b18 - 1, 'kind': 'hold'})
# detail: they were in the middle of dinner: mother still has the ladle in her hand, father the napkin in his collar
def ladle(name, col):
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.009, depth=0.34, location=(0, 0, 0.13)); l = bpy.context.object; l.name = name; l.data.materials.append(mat('J4_ladle', (0.42, 0.42, 0.45), 0.35)); l.data.transform(Matrix.Translation((0, 0, .13))); l.location = (0, 0, 0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.052, location=(0, -0.012, 0.335)); b_ = bpy.context.object; b_.name = name + '_bowl'; b_.scale = (1, 1, .72); b_.data.materials.append(mat('J4_ladle', (0.42, 0.42, 0.45), 0.35)); b_.parent = l
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.040, depth=0.004, location=(0, -0.050, 0.342), rotation=(math.radians(70), 0, 0)); t = bpy.context.object; t.name = name + '_soup'; t.data.materials.append(mat('J4_soup', (0.72, 0.22, 0.06), 0.4)); t.parent = l
    for o in (l, b_, t):
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    return l
mw_ = FAM[0]['objs']['S12_family1_h3-1']; ldl = ladle('J4_ladle_mum', col12); hold(ldl, mw_, (0, -.03, 0), (0, math.radians(-12), 0)); kw0 = famplan[0][4]; mz = mw_.location.copy()
for o in [ldl] + list(ldl.children): key_hide(o, [(a16, b16)])
kloc(mw_, a16, Vector((-.22, -.10, .34))); [kloc(mw_, f_, Vector((-.26, -.10, .38 + (.05 if q % 2 else 0)))) for q, f_ in enumerate(range(kw0[0], kw0[1], 5))]; kloc(mw_, kw0[1] + 3, Vector((-.27, -.10, .42))); kloc(mw_, b18, Vector((-.27, -.10, .42)))      # up in the air, over the children's heads
CONTACTS.append({'shot': 'S16', 'char': 'S12_family1', 'hand': 'h3-1', 'prop': 'J4_ladle_mum', 'grab': a16, 'release': b16 - 1, 'kind': 'hold'})
# the girl runs with both arms up
k1 = FAM[3]['objs']; kw = famplan[3][4]
for hn, sx in (('h31', 1), ('h3-1', -1)):
    h_ = k1[f'S12_family4_{hn}']; z0 = h_.location.copy()
    for f_, v in ((a16, z0), (kw[0], z0), (kw[0] + 5, z0 + Vector((sx * .08, 0, .44))), (kw[1] - 2, z0 + Vector((sx * .10, 0, .42))), (kw[1] + 7, z0)): kloc(h_, f_, v)
# arrivals land with the whole body: forward, back, settle; each a different size
for i, (dx, dz) in enumerate(((.035, -.012), (.060, -.030), (.045, -.030), (.030, .030), (.050, .012))):
    le = FAM[i]['objs'][f'S12_family{i + 1}_lean']; l0 = le.location.copy(); rw = famplan[i][4]
    for f_, a_, b_ in ((a16, 0, 0), (rw[0] - 4, -.4, .5), (rw[0] + 3, .9, 0), (rw[1], 1, 1), (rw[1] + 5, -.5, -.4), (rw[1] + 11, 0, 0)): kloc(le, f_, l0 + Vector((dx * a_, 0, dz * b_)))

# ---- runaway barrel (plan E3): it lies on its side by the kerb; the mother clips it with her hip and it rolls out of the picture the other way ----
sb = O['barrel']; cx, cy = sb.matrix_world.translation.x, sb.matrix_world.translation.y
grp = [o for o in O if o.type == 'MESH' and re.match(r'(barrel|hoop)', o.name) and (o.matrix_world.translation.xy - Vector((cx, cy))).length < 0.12]
pv = [o.matrix_world @ Vector(c) for o in grp for c in o.bound_box]; lo = Vector([min(q[k] for q in pv) for k in range(3)]); hi = Vector([max(q[k] for q in pv) for k in range(3)])
BSC = 0.78; ctr = (lo + hi) / 2; RAD = max(hi.x - lo.x, hi.y - lo.y) / 2 * BSC; x0b, yb = -3.42, 1.24
brl = bpy.data.objects.new('J4_barrel_roll', None); setcol = sb.users_collection[0]; setcol.objects.link(brl)
for o in grp:
    d = o.copy(); d.data = o.data; d.name = 'J4_barrelroll_' + o.name; d.parent = None; d.animation_data_clear(); setcol.objects.link(d)
    d.matrix_world = Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Scale(BSC, 4) @ Matrix.Translation(-ctr) @ o.matrix_world      # axis along y, centre on the empty
    mb = d.matrix_basis.copy(); d.parent = brl; d.matrix_parent_inverse = Matrix.Identity(4); d.matrix_basis = mb; d.hide_render = d.hide_viewport = True      # final version: gone. Father started inside it and his feet showed through (0:39)
mr_ = FAM[0]['root']; xc_ = next(c for c in mr_.animation_data.action.fcurves if c.data_path == 'location' and c.array_index == 0)
f_hit = next(f for f in range(a16, b16) if xc_.evaluate(f) > x0b - 0.14)      # the frame her hip reaches it, read from her real path
brl.location = (x0b, yb, RAD + ground(x0b, yb)); brl.rotation_euler = (0, 0, 0)
for f in range(a16, b16 + 1):
    t = max(0, f - f_hit); dx = -(0.115 * t - 0.0010 * t * t); hop = 0.05 * math.sin(math.pi * t / 7) if 0 < t < 7 else (0.02 * math.sin(math.pi * (t - 7) / 5) if 7 < t < 12 else 0)
    brl.location = (x0b + dx, yb, RAD + ground(x0b, yb) + hop); brl.rotation_euler = (0, dx / RAD, math.radians(5 * math.sin(t * .6)) if t else 0)
    brl.keyframe_insert('location', frame=f); brl.keyframe_insert('rotation_euler', frame=f)
print('BARREL', len(grp), 'r', round(RAD, 3), 'hit', f_hit, 'height', round((hi.z - lo.z) * BSC, 2))

# ---- S17 crowd copies x10 in the queue (one teal cardigan body, 6 heads cycled; rule 713) ----
CROWD = []
NCROWD = 0 if os.environ.get('J4_NOCROWD') else 10     # parts a and b do not show the queue: 3 min less to build
qt = bpy.data.objects.new('queue_tracker', None); col12.objects.link(qt)
for i in range(NCROWD):
    kind = f'crowd{i % 6 + 1}'; p = G(Q[i].x, Q[i].y)
    ch = add_char(f'S12_crowd{i + 1}', kind, 'S12', p, ['neutral', 'content', 'happy', 'smile', 'eager', 'side_eye', 'blink', 'back'])
    show_char(ch, [(a17, b18)])
    y = -75 if i % 2 == 0 else -60                     # facing the door down the line, 3/4 so faces read
    turn_keys(ch, [(a17, y), (b18, y)], 'B')
    hf = ('happy', 'neutral', 'smile', 'eager', 'side_eye', 'happy', 'neutral')[i % 7]; hf2 = ('smile', 'eager', 'happy', 'neutral', 'happy')[i % 5]
    sq = [(a17, hf)]
    g = random.Random(1700 + i); f = a17 + g.randint(6, 30)
    while f < b18 - 4: sq += [(f, 'blink'), (f + 3, hf2 if len(sq) % 4 == 1 else hf)]; f += g.randint(40, 70)
    face_seq(ch, sq, F1); CROWD.append(ch)
for f, i in ((a17, 0), (a17 + 5, 0), (b17 - 5, 9), (b17, 9), (b18, 9)):
    kloc(qt, f, Q[i] + Vector((0, 0, 0.9)))
qt['note'] = 'K S17 follow subject: crane pull-back along the queue (queue_0 -> queue_9)'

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
aim(c13, CAM13_A['target'], 2.2, -12, 1.05, a13)
aim(c13, P_BOY + Vector((0, 0, 0.95 * BOYS)), 1.15, 0, 0.75, a15)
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
