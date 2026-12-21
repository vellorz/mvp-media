# j2_build.py (track B): J2 = S06-S09 river street (from mt_build.py v4; S05 kept); mt_build.py header follows:
# mt_build.py (track B, mock run Lisbon): builds the S05-S07 motion-test blend (frames from lead shotplan.json, take 2).
# Rig = the production rvk7 bean rig (S06_bookseller of rvk7r_day_v4c: whole/lean/ap/el/h3/b3/noodle arms, btop + blegs cards,
# d_<face> head cards, _SHW twins), appended once per character instance and re-textured to track C's kit_lisbon cards, so every
# downstream pass (M walkrig/walkarms/bodyfix/snapsoften/shouldergap/gripfix, C bl_facealive/bl_turnsync/seat, K camfollow,
# S lightlink/lightonchar) sees the rig it was written for. Sets: S's gate_GATE.blend (parented +100 m in Y) and street_RIVER.blend.
#   python mt_build.py RIG.blend GATE.blend RIVER.blend KITDIR SHOTPLAN.json WORDS.json OUT.blend
# KITDIR = charfix/kit_lisbon (face2cards/ + bodycards/). Writes OUT.blend + OUT.turnplan.json + OUT.holds/contacts json.
import re, bpy, sys, os, json, math
from mathutils import Vector, Matrix

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
RIG, GATE, RIVER, KIT, PLAN, WORDS, OUT = [os.path.abspath(x) for x in A[:7]]
SRC = 'S06_bookseller'; SRCKIND = 'teacher'
FACEDIR = os.path.join(KIT, 'face2cards'); BODYDIR = os.path.join(KIT, 'bodycards')

plan = json.load(open(PLAN)); plan = plan if isinstance(plan, list) else plan['shots']
SH = {s['id']: (int(s['f0']), int(s['f1'])) for s in plan if s['id'] in ('S05', 'S06', 'S07', 'S08', 'S09')}
words = json.load(open(WORDS))
def wf(w, after=0):
    """frame of the first spoken word starting with w at/after frame `after`"""
    for x in words:
        f = int(round(x['start'] * 30))
        if f >= after and x['word'].lower().strip('.,!?\'"').startswith(w): return f
    raise KeyError(w)
F0, F1 = SH['S05'][0], SH['S09'][1]   # J2 draft: S05 kept for continuity (J1 thread renders S05), J2 = S06-S09

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 30; sc.render.resolution_x, sc.render.resolution_y = 1440, 2560; sc.render.resolution_percentage = 100
sc.frame_start, sc.frame_end = F0, F1 - 1; sc.render.engine = 'CYCLES'
sc['shots'] = json.dumps({'S05': list(SH['S05']), 'S06': [SH['S06'][0], SH['S09'][1]]})   # passes see journey J2 (S06+S07, one camera) as shot S06
O = bpy.data.objects

# ---------------- sets ----------------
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
                o.parent = root; o.matrix_parent_inverse = Matrix.Identity(4)   # top-level: matrix_basis is its world transform
    return top, root, (dst.worlds[0] if dst.worlds else None)
gtop, groot, gworld = append_set(GATE, {'SET_GATE', 'LIGHTS', 'FX', 'FX_SRC', 'MARKS'}, 'GATE', (0, 100, 0))
rtop, rroot, rworld = append_set(RIVER, {'SET_STREET', 'LIGHTS', 'FX', 'FX_SRC', 'MARKS'}, 'RIVER', (0, 0, 0))
sc.world = rworld or gworld
bpy.context.view_layer.update()
for n in ('LL_chr_cards', 'LL_chr_only', 'LL_twins'):
    if n not in bpy.data.collections: sc.collection.children.link(bpy.data.collections.new(n))
    elif bpy.data.collections[n].name not in sc.collection.children: sc.collection.children.link(bpy.data.collections[n])

def key_hide(o, ranges, f_all=(F0 - 1, F1 + 1)):
    """visible (hide_render False) only inside [a,b) ranges; CONSTANT keys"""
    o.hide_render = True; o.keyframe_insert('hide_render', frame=f_all[0])
    for a, b in ranges:
        o.hide_render = False; o.keyframe_insert('hide_render', frame=a)
        o.hide_render = True; o.keyframe_insert('hide_render', frame=b)
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    o['vis'] = json.dumps([[a, b - 1] for a, b in ranges])
# per-shot light visibility: GATE lights only in S05, RIVER lights only in S06-S07
for top, rng in ((gtop, [SH['S05']]), (rtop, [(SH['S06'][0], SH['S09'][1])])):
    for o in list(top.all_objects):
        if isinstance(o, bpy.types.Object) and o.type == 'LIGHT': key_hide(o, rng)

def M(name): return O[name] if name in O else O[name + '.001']
def wloc(name): return M(name).matrix_world.translation.copy()

# ---------------- cameras ----------------
def camera(n, from_cam, lens=None):
    src = M(from_cam); cd = src.data.copy(); c = bpy.data.objects.new(n, cd); sc.collection.objects.link(c)
    bpy.context.view_layer.update(); c.matrix_world = src.matrix_world.copy()
    if lens: cd.lens = lens
    return c
CAM = {'S05': camera('cam_S05', 'CAM_gate_medium'), 'S06': camera('cam_S06', 'CAM_wide_front'), 'S07': camera('cam_S07_unused', 'CAM_door_close')}
CAM['S08'] = CAM['S09'] = CAM['S06']   # J2 continues on one camera (whip join)   # rvk7 passes find cameras as cam_<shot>; K's journey cams map cam_J1->cam_S05, cam_J2->cam_S06 (camplan remap)
for k, (a, b) in SH.items():
    m = sc.timeline_markers.new(k, frame=a); m.camera = CAM[k]
sc.camera = CAM['S05']

# ---------------- characters ----------------
def rig_names():
    with bpy.data.libraries.load(RIG, link=False) as (src, dst): pass
    return [n for n in src.objects if n == SRC or n.startswith(SRC + '_') or n == 'CS_' + SRC + '_shadow']
RIGNAMES = rig_names()
SKIP = ('_books', 'PwideR', 'CS_')

def img(path):
    return bpy.data.images.load(path, check_existing=True)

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
                    for d in (BODYDIR, FACEDIR):
                        p = os.path.join(d, nb)
                        if os.path.exists(p): n.image = img(p); break
                    else: print('RETEX_MISS', o.name, nb)

def add_char(inst, kind, shot, loc, faces_used, walker=False):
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
    # drop prop-specific / pose cards we do not use
    for n, o in list(objs.items()):
        if any(t in n for t in SKIP) and not n.endswith('blegs'):
            bpy.data.objects.remove(o); del objs[n]
    for o in objs.values():
        o.animation_data_clear()
        for k in ('vis',):
            if k in o: del o[k]
        if o.type == 'MESH': retex(o, kind)
    root = objs[inst]; root.location = loc; root['chr'] = inst; root['kind'] = kind
    for c in root.constraints:
        if c.type == 'LOCKED_TRACK': c.target = CAM[shot]
    # head cards: keep one template, build one card per face key used (incl. back)
    tmpl = next(o for n, o in objs.items() if n.startswith(inst + '_d_') and not n.endswith('_SHW'))
    for n, o in list(objs.items()):
        if n.startswith(inst + '_d_') and o is not tmpl: bpy.data.objects.remove(o); del objs[n]
    tmpl.name = inst + '__tmpl_face'   # free its name so a new card of the same key is not suffixed .001
    F = {}
    for fk in faces_used:
        d = tmpl.copy(); d.data = tmpl.data.copy(); d.name = f'{inst}_d_{fk}'; col.objects.link(d)
        m = tmpl.material_slots[0].material.copy(); d.material_slots[0].material = m
        for nd in m.node_tree.nodes:
            if nd.type == 'TEX_IMAGE': nd.image = img(os.path.join(FACEDIR, f'{kind}_h_{fk}.png'))
        F[fk] = d
    bpy.data.objects.remove(tmpl)
    # walk legs: blegswk1/2 cards (walkrig replaces them with noodle legs on the walk window)
    legs = objs.get(inst + '_body_blegs')
    W = []
    if walker and legs:
        for i in (1, 2):
            w = legs.copy(); w.data = legs.data.copy(); w.name = f'{inst}_body_blegswk{i}'; col.objects.link(w)
            m = legs.material_slots[0].material.copy(); w.material_slots[0].material = m
            for nd in m.node_tree.nodes:
                if nd.type == 'TEX_IMAGE': nd.image = img(os.path.join(BODYDIR, f'{kind}_blegsw{i}.png'))
            W.append(w)
    for n in [n for n in objs if n.endswith('~W1')]:
        bpy.data.objects.remove(objs.pop(n))
    objs = {o.name: o for o in O if o.name.startswith(inst + '_') or o.name == inst}
    return dict(inst=inst, kind=kind, shot=shot, root=root, objs=objs, F=F, W=W, legs=legs)

S05, S06, S07 = SH['S05'], SH['S06'], SH['S07']
mark_gate = wloc('MARK_monk'); ws, we = wloc('MARK_walk_start'), wloc('MARK_walk_end'); door = wloc('MARK_shopdoor')
FACES_MONK = ['neutral', 'deadpan_tick', 'smug', 'side_eye', 'happy', 'determined', 'eager', 'proud', 'talkA', 'talkB', 'talkC', 'talkD', 'blink', 'back', 'innocent', 'grin']
FACES_SHOP = ['neutral', 'deadpan_tick', 'skeptical', 'surprise', 'smug', 'blink', 'hmm_curly', 'laugh', 'laugh_squeeze', 'cry_laugh']
def ground(x, y):
    """top surface under (x, y) by ray cast, skipping character cards/shadow twins (owner 22:23Z: feet sank into the pavement/step)"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); o_ = Vector((x, y, 0.6))
    for _ in range(12):
        hit, loc, nrm, idx, ob, mw_ = sc.ray_cast(dg, o_, Vector((0, 0, -1)))   # from knee height: never lands on bands, lintels or roofs
        if not hit: return 0.0
        cn = [c.name for c in ob.users_collection]
        if any(c.startswith(('CHR_', 'SHC_', 'FX')) for c in cn) or ob.name.startswith(('S0', 'S1', 'S2', 'recipe')) or nrm.z < 0.5:
            o_ = loc - Vector((0, 0, 0.002)); continue
        return loc.z
    return 0.0
m5 = add_char('S05_monk', 'monk', 'S05', (mark_gate.x, mark_gate.y, ground(mark_gate.x, mark_gate.y)), FACES_MONK)
_d6 = 1.10 * (SH['S06'][1] - (SH['S06'][0] + int(0.30 * (SH['S06'][1] - SH['S06'][0])) + 2)) / 30.0
m6 = add_char('S06_monk', 'monk', 'S06', (door.x - 0.62 - _d6, door.y - 0.48, ground(door.x - 0.62 - _d6, door.y - 0.48)), FACES_MONK, walker=True)   # walk stays on the pavement (one floor height for walkrig)
CAM['S06'].location.x = door.x - 0.62 - 0.6 * _d6   # base aim on the walk; K camfollow pans with it
# K 21:46Z: J2 base framing tighter, monk starts at ~0.22 of frame height (Rick median .34; walk push 45 % lands ~.35 at the door)
from bpy_extras.object_utils import world_to_camera_view as _w2c
def _frac(cam, ch):
    bpy.context.view_layer.update()
    zs = [ (o.matrix_world @ Vector(c)).z for o in O if o.name.startswith(ch + '_') and o.type == 'MESH' and not o.name.endswith('_SHW') for c in o.bound_box]
    r = O[ch].matrix_world.translation
    lo = _w2c(sc, cam, Vector((r.x, r.y, min(zs)))).y; hi = _w2c(sc, cam, Vector((r.x, r.y, max(zs)))).y
    return hi - lo, (O[ch].matrix_world.translation - cam.location).dot(cam.matrix_world.to_3x3() @ Vector((0, 0, -1)))
s7 = add_char('S06_shopman', 'shopman', 'S06', (door.x + 0.48, door.y + 0.84, 0.0), FACES_SHOP)   # starts INSIDE, behind the closed leaf

def show_char(ch, rng, legs_ranges=None):
    """every card of the character visible over rng; legs card except where the walk cards show"""
    for n, o in ch['objs'].items():
        if o.type in ('MESH', 'CURVE') and not n.startswith(ch['inst'] + '_d_') and o not in ch['W'] and not n.endswith('_SHW'):
            if n == ch['inst'] + '_body' or re.match(re.escape(ch['inst']) + r'_arm-?1_arm', n) or '_armsX' in n:
                key_hide(o, []); continue   # owner 21:51Z extra limbs: rig = _btop + _body_blegs + IK _n3 only (full _body card and FK arm cards stay hidden)
            if '_open' in n or n.endswith('_armS') or ('_h' in n and n.endswith('_hand') and '_h3' not in n): key_hide(o, []); continue
            key_hide(o, legs_ranges if (legs_ranges is not None and o is ch['legs']) else [rng])
        if n.endswith('_SHW'):
            twin = ch['objs'].get(n[:-4])
            if twin and twin.animation_data and twin.animation_data.action:
                o.animation_data_create(); o.animation_data.action = twin.animation_data.action
            else: key_hide(o, [])

def face_seq(ch, seq, end):
    """seq [(f, key)] -> one face card visible per frame"""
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

# ---- S05: monk pats robe, pulls the recipe halfway, glances both ways, tucks it back (hand contact on paper) ----
a, b = S05
show_char(m5, (a, b))
f_sec, f_rec, f_only, f_monks = wf('secret', a - 6), wf('recipe', a), wf('only', a), wf('monks', a)
face_seq(m5, [(a, 'deadpan_tick'), (f_sec, 'smug'), (f_rec, 'eager'), (f_only, 'side_eye'), (f_monks, 'smug')], b)
m5['root_ref'] = 'S05_monk'
h3 = m5['objs']['S05_monk_h31']; p0 = h3.location.copy()
pocket = p0 + Vector((-0.10, 0, -0.10))          # robe pocket (recipe tuck) ...
patp = pocket + Vector((0, 0, 0.08))             # pat 8 cm higher than the pocket: arm stays in the 1.0-1.25 HW band (v3e limbroot)
kloc(h3, a, p0); kloc(h3, a + 6, patp); kloc(h3, a + 9, patp + Vector((0, 0, 0.03))); kloc(h3, a + 12, patp)
kloc(h3, f_rec - 2, pocket); kloc(h3, f_rec + 8, pocket + Vector((0.02, -0.02, 0.18)))   # ... pull the paper up to the chest so it reads in hand (lead note 2)
kloc(h3, f_monks + 4, pocket + Vector((0.02, -0.02, 0.18))); kloc(h3, b - 6, pocket); kloc(h3, b, pocket)  # tuck back
# recipe paper: folded card held in the right mitten between grab (f_rec-2) and release (b-6)
pm = bpy.data.materials.new('recipe_paper'); pm.diffuse_color = (0.93, 0.88, 0.74, 1)
pm.use_nodes = True; pm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.93, 0.88, 0.74, 1)
bpy.ops.mesh.primitive_plane_add(size=0.14); paper = bpy.context.object; paper.name = 'recipe_S05'; paper.data.materials.append(pm)
paper.rotation_euler = (math.radians(90), 0, math.radians(8)); paper.scale = (0.7, 1.0, 1.0)
bpy.data.collections['CHR_S05'].objects.link(paper); sc.collection.objects.unlink(paper)
cpo = paper.constraints.new('CHILD_OF'); cpo.target = h3; cpo.inverse_matrix = Matrix.Identity(4)
paper.location = (0.0, 0.006, 0.05)   # sits just behind the mitten card (mitten overlaps it = grip read)
key_hide(paper, [(f_rec - 2, b - 5)])
# body joins the hand beats (fix 11) on _lean x0.7 (M footlock 07:31Z: shifts on _whole skate the feet): weight dips into the pat, rises and leans on the pull, settles on the tuck
wh = m5['objs']['S05_monk_lean']; w0 = wh.location.copy()
for f, d in ((a, (0, 0, 0)), (a + 5, (-0.015, 0, -0.025)), (a + 12, (0, 0, 0)), (f_rec - 2, (0.0, 0, -0.01)), (f_rec + 8, (0.02, 0, 0.02)),
             (f_only + 2, (-0.02, 0, 0.0)), (f_monks + 2, (0.02, 0, 0.005)), (b - 6, (0, 0, -0.02)), (b, (0, 0, -0.005))):
    kloc(wh, f, w0 + 0.7 * Vector(d))
CONTACTS = [{'shot': 'S05', 'char': 'S05_monk', 'hand': 'h31', 'prop': 'recipe_S05', 'grab': f_rec - 2, 'release': b - 6, 'kind': 'hold'},
            {'shot': 'S05', 'char': 'S05_monk', 'hand': 'h31', 'prop': 'S05_monk_btop', 'grab': a + 6, 'release': a + 12, 'kind': 'pat'}]

# ---- J2 = S06 + S07 on ONE camera (lead journeys, join_in S07 = move): one monk walks to the door and knocks ----
S08 = SH['S08']; S09 = SH['S09']; a, b = S06[0], S09[1]
tw = S06[0] + int(0.30 * (S06[1] - S06[0]))        # whole-character turn done by 30 % of S06
walk0, walk1 = tw + 2, S06[1]                      # walk ends at the door on the S06/S07 beat
show_char(m6, (a, b), legs_ranges=[(a, walk0), (walk1, b)])
for i, w in enumerate(m6['W']):                     # walk cards alternate every 5 f (walkrig re-draws the legs on ones)
    key_hide(w, [(f, min(f + 5, walk1)) for f in range(walk0 + 5 * i, walk1, 10)])
root6 = m6['root']; r0 = root6.location.copy(); rd = Vector((door.x - 0.23, door.y - 0.10, ground(door.x - 0.23, door.y - 0.10)))   # stops at the wall, left of the door leaf, in mitten reach
print('GROUND monk walk z %.3f -> %.3f, S05 monk z %.3f' % (r0.z, rd.z, m5['root'].location.z)); kloc(root6, a, r0); kloc(root6, walk0, r0, 'LINEAR'); kloc(root6, walk1, rd, 'LINEAR'); kloc(root6, b, rd)
f_kn, f_said, f_bake = wf('knocked', S07[0] - 4), wf('said', S07[0]), wf('bake', S07[0])
TURN = {'S06_monk': {'keys': [[a, 0], [tw - 9, 0], [tw - 6, 30], [tw - 3, 60], [tw, 90], [f_said - 6, 90], [f_said - 2, 45], [b, 45]], 'kind': 'A'},
        'S06_shopman': {'keys': [[S07[0], 0], [f_said - 12, 0], [f_said - 8, -30], [b, -30]], 'kind': 'B'}}
root6['yaw'] = 0.0
for f, y in TURN['S06_monk']['keys']: root6['yaw'] = float(y); root6.keyframe_insert('["yaw"]', frame=f)
# knocks: right mitten (h31) taps the door leaf 3x on the word, visible reach before and after
h7 = m6['objs']['S06_monk_h31']; q0 = h7.location.copy()
KN = [f_kn + 8, f_kn + 12, f_kn + 16]   # quick rap in the VO gap after 'knocked,' (A's knock mix f538/542/546)
# the hit point is ON the door leaf face (world), converted to the hand target's parent space at the first knock
leafK = M('shop_doorR'); bpy.context.view_layer.update()
lw = leafK.matrix_world.translation; dims = leafK.dimensions
KZ = 0.99                                     # knock height (v3e: 1.20 over-stretched the arm)
kx = lw.x - 0.5 * dims.x - 0.02   # J2 run 2: 11 cm lower and 10 cm right of v3e so the fist shows beside the chin instead of behind the head
# front face of whatever sits on the leaf at the knock spot (raised panels included), from world bounding boxes
fy = lw.y - 0.5 * dims.y
for o in bpy.data.objects:
    if o.type != 'MESH' or not (o.name.startswith('door_panel') or o.name.startswith('shop_door')): continue
    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
    if min(v.x for v in bb) - .02 <= kx <= max(v.x for v in bb) + .02 and min(v.z for v in bb) <= KZ <= max(v.z for v in bb):
        fy = min(fy, min(v.y for v in bb))
MR = 0.03                                            # mitten radius: the mitten edge touches the face, never sinks in
Pw = Vector((kx, fy - MR - 0.004, KZ)); Bw = Pw + Vector((0, -0.12, -0.02))   # pull back toward camera between knocks
sc.frame_set(KN[0]); bpy.context.view_layer.update()
PM = (h7.parent.matrix_world @ h7.matrix_parent_inverse).inverted()
hit = PM @ Pw; back = (PM @ Bw) - hit
kloc(h7, a, q0); kloc(h7, min(walk1 - 4, KN[0] - 9), q0); kloc(h7, KN[0] - 4, hit + back + Vector((0, 0, -0.04)))   # reach starts on the last steps
for k in KN:
    kloc(h7, k - 3, hit + back); kloc(h7, k, hit); kloc(h7, k + 1, hit); kloc(h7, k + 3, hit + back * 0.5)
kloc(h7, KN[-1] + 9, q0 + Vector((0.05, 0, 0.18))); kloc(h7, f_bake - 2, q0 + Vector((-0.10, 0, 0.30))); kloc(h7, f_bake + 14, q0 + Vector((-0.10, 0, 0.30))); kloc(h7, f_bake + 24, q0); kloc(h7, b, q0)   # BX2: hand to the chest on 'I can bake' (was raised by the temple, read as a knob), then down
# body joins each knock (fix 11): lean in on the hit, settle back; then small weight shifts so the monk never freezes
wh6 = m6['objs']['S06_monk_lean']; w60 = wh6.location.copy(); kloc(wh6, walk1, w60)
for k in KN:
    kloc(wh6, k - 3, w60 + 0.7 * Vector((-0.012, 0, 0.004))); kloc(wh6, k, w60 + 0.7 * Vector((0.018, 0, -0.008))); kloc(wh6, k + 4, w60)
import random as _r6; _g6 = _r6.Random(606); f = KN[-1] + 9
while f < b - 2:
    kloc(wh6, f, w60 + 0.7 * Vector((_g6.uniform(-.018, .018), 0, _g6.uniform(-.012, .010)))); f += _g6.randint(5, 8)
kloc(wh6, b, w60)
print('KNOCK hit world', tuple(round(x, 3) for x in Pw), 'local', tuple(round(x, 3) for x in hit))
CONTACTS += [{'shot': 'S07', 'char': 'S06_monk', 'hand': 'h31', 'prop': 'shop_doorR', 'grab': k, 'release': k + 1, 'kind': 'knock', 'world': list(Pw), 'world_back': list(Bw)} for k in KN]
# shop man: inside the doorway, opens the door leaf (hinge empty) and leans out
show_char(s7, (f_said - 12, S09[1]))   # = od - 2
f_laugh = wf('laughed', S08[0] - 6)
# lead note 7: listener reacts (not a startled O) until he laughs; laugh face held to the end (vox cue to 22.5 s)
face_seq(s7, [(f_said - 12, 'skeptical'), (f_said + 4, 'hmm_curly'), (f_bake, 'smug'), (f_laugh - 3, 'laugh'), (f_laugh + 14, 'laugh_squeeze'), (f_laugh + 30, 'cry_laugh'), (f_laugh + 48, 'laugh'), (wf('sweets', S09[0] - 4) - 3, 'skeptical'), (wf('nobody', S09[0]) - 2, 'smug')], S09[1])   # S09: narract point + headshake, C lipflap mouths
leaf = M('shop_doorR'); hx = float(leaf.get('door_hinge_x', leaf.matrix_world.translation.x + 0.4))
hinge = bpy.data.objects.new('shop_doorR_hinge', None); bpy.data.collections['CHR_S06'].objects.link(hinge)
hinge.location = (hx, leaf.matrix_world.translation.y, 0.0)
bpy.context.view_layer.update()
_lbb = [leaf.matrix_world @ Vector(c) for c in leaf.bound_box]; _lx0, _lx1 = min(v.x for v in _lbb), max(v.x for v in _lbb); _ly = leaf.matrix_world.translation.y
_swing = [leaf] + [o for o in O if o is not leaf and o.type == 'MESH' and o.parent is not None and o.name.split('.')[0] in ('door_panel', 'shop_knocker', 'door_knob', 'door_handle')
          and _lx0 - .01 <= o.matrix_world.translation.x <= _lx1 + .01 and abs(o.matrix_world.translation.y - _ly) < .15]
for _o in _swing:   # raised panels, knocker and handle on the right leaf swing WITH it (stills v2: they floated in the open doorway)
    mw = _o.matrix_world.copy(); _o.parent = hinge; _o.matrix_parent_inverse = hinge.matrix_world.inverted(); _o.matrix_world = mw
print('DOOR_SWING', [o.name for o in _swing])
od = f_said - 10
hinge.rotation_euler = (0, 0, 0); hinge.keyframe_insert('rotation_euler', frame=od)
hinge.rotation_euler = (0, 0, math.radians(-95)); hinge.keyframe_insert('rotation_euler', frame=od + 7)
s7h = s7['objs']['S06_shopman_h31']; sh0 = s7h.location.copy()
kloc(s7h, od - 4, sh0 + Vector((0.08, 0, 0.12))); kloc(s7h, od + 7, sh0 + Vector((0.12, 0, 0.14)))   # shorter reach (limbroot arm band 1.0-1.25 HW); kloc(s7h, od + 12, sh0)
CONTACTS += [{'shot': 'S07', 'char': 'S06_shopman', 'hand': 'h31', 'prop': 'shop_doorR', 'grab': od - 4, 'release': od + 9, 'kind': 'push'}]
ro7 = s7['root']; s0 = ro7.location.copy()
SM_STEP = 0.84   # J2 run 2: starts just clear of the leaf's swing and stops ON the threshold; the 1.40 m step off the sill stretched the walk legs (f562-566) and overlapped the heads. Was 1.40: lead 07:06Z: shop man half a step further forward when the door opens (was 1.10: small, behind the monk)
s0.z = ground(s0.x, s0.y); s1 = s0 + Vector((0, -SM_STEP, 0)); s1.z = ground(s1.x, s1.y)
SM_N = 18   # BX2 review: 10 f glide with legs spread read as sliding; 18 f with two up-and-over step bobs (Rick step ~9 f)
for _f in range(od + 8, od + 9 + SM_N):   # every frame grounded (interior floor -> threshold step), eased forward
    _u = (_f - od - 8) / float(SM_N); _u = _u * _u * (3 - 2 * _u); _p = s0.lerp(s1, _u); _p.z = max(ground(_p.x, _p.y), min(s0.z, s1.z))
    kloc(ro7, _f, _p, 'LINEAR')
print('GROUND shop man z %.3f -> %.3f' % (s0.z, s1.z))      # steps out into the doorway as the door opens (stays at the threshold)
# shop man never freezes after the door opens (Rick idle p90 6 f): small weight shifts on _whole every 5-8 f, seeded
import random as _r; _rg = _r.Random(707)
wh7 = s7['objs']['S06_shopman_lean']; w70 = wh7.location.copy(); f = od + 8
while f < f_laugh - 4:
    kloc(wh7, f, w70 + 0.7 * Vector((_rg.uniform(-.018, .018), 0, _rg.uniform(-.014, .010)))); f += _rg.randint(5, 8)
kloc(wh7, f_laugh - 4, w70)
# S08 belly laugh (owner 22:23Z + vox cue 20.1-21.7 s): head/upper body thrown back (lean lifts), whole body rocks,
# belly card shakes (x squash, decaying ~5 Hz), both hands come up then settle on the belly. Planar moves only (no 3D mesh rotation).
lean7 = s7['objs']['S06_shopman_lean']; l70 = lean7.location.copy(); bt7 = s7['objs']['S06_shopman_btop']; bs0 = bt7.scale.copy()
fb0, fb1 = int(round(20.1 * 30)), int(round(21.7 * 30))
# M 07:36Z: the rock is narract belly_laugh (whole-torso rock on _lean, peaks 4-6 f, head back); no _whole keys (feet planted), no belly scaling (Rick never scales the belly)
for sd in ('1', '-1'):
    hh = s7['objs'].get('S06_shopman_h3' + sd)
    if not hh: continue
    hz = hh.location.copy(); kloc(hh, f_laugh - 4, hz); kloc(hh, f_laugh + 3, hz + Vector((0, 0, 0.22)))
    kloc(hh, f_laugh + 12, hz + Vector((0, 0, 0.06))); kloc(hh, S08[1], hz + Vector((0, 0, 0.05)))   # hands drop onto the belly (S09 hands from narract point/headshake)
CONTACTS += [{'shot': 'S08', 'char': 'S06_shopman', 'kind': 'bellylaugh', 'f0': fb0, 'f1': fb1}]
# monk reacts to the laugh: grin, small shrug
face_seq(m6, [(a, 'determined'), (a + 6, 'eager'), (wf('walked', a), 'determined'), (wf('sugar', a), 'happy'),
              (f_kn - 2, 'determined'), (f_said + 6, 'eager'), (f_bake, 'proud'), (f_laugh + 6, 'innocent'), (f_laugh + 30, 'grin'), (S09[0] + 2, 'deadpan_tick'), (wf('nobody', S09[0]) + 4, 'side_eye')], b)   # S09 listener deadpan (Q16)

ts = bpy.data.objects.new('S07_twoshot', None); bpy.data.collections['CHR_S06'].objects.link(ts)
_mid = (rd + (s0 + Vector((0, -SM_STEP, 0)))) * 0.5
kloc(ts, 536, rd + Vector((0, 0, 1.0))); kloc(ts, 556, _mid + Vector((0, 0, 1.0))); kloc(ts, 580, _mid + Vector((0.03, 0, 1.0)))
# J2 base camera = Rick "pop" framing (K camera_plan framing block, INFERRED, warn-only): low (0.5 m), 20 mm, 35 deg off the
# facade on the side the monk walks toward, slight up-tilt, hero ~0.36 of frame height at the door (Rick median .38)
c6 = CAM['S06']; c6.data.lens = 20.0; YAW = math.radians(35); T = rd + Vector((0.15, 0, 0.85))
def _place(D):
    c6.location = Vector((T.x + D * math.sin(YAW), T.y - D * math.cos(YAW), 0.5))
    c6.rotation_mode = 'XYZ'; c6.rotation_euler = (T - c6.location).to_track_quat('-Z', 'Y').to_euler()
sc.frame_set(walk1 + 2); D = 3.0
for _ in range(6):
    _place(D); fh, _dd = _frac(c6, 'S06_monk'); D *= fh / 0.36
_place(D); sc.frame_set(walk0); fs_ = _frac(c6, 'S06_monk')[0]; sc.frame_set(walk1 + 2)
print('J2_FRAMING pop: cam %.2f m from the door, h 0.5 m, 20 mm, yaw 35; monk %.2f of frame at walk start -> %.2f at the door' % (D, fs_, _frac(c6, 'S06_monk')[0]))
# owner 04:21Z: the tie on top of each sack floated. Seat every sack tie on the sack under it (ray cast from its own bottom, 1 cm embed)
def _seat_ties():
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); n = 0
    for o in [o for o in O if o.type == 'MESH' and re.match(r'sack_tie', o.name)]:
        bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; z0 = min(v.z for v in bb)
        cx = sum(v.x for v in bb) / 8; cy = sum(v.y for v in bb) / 8
        hit = None; ob = None
        for dx, dy in ((0, 0), (.03, 0), (-.03, 0), (0, .03), (0, -.03), (.05, .05), (-.05, -.05)):   # sacks have an open neck: take the highest surface around it
            src = Vector((cx + dx, cy + dy, max(v.z for v in bb) + 1.0))
            for _ in range(6):
                ok, loc, nrm, i_, ob_, mw_ = sc.ray_cast(dg, src, Vector((0, 0, -1)))
                if not ok: break
                if ob_ is o: src = loc - Vector((0, 0, .001)); continue
                if hit is None or loc.z > hit.z: hit, ob = loc, ob_
                break
        if hit is not None and abs(z0 - (hit.z - 0.01)) > 0.003:
            d = z0 - (hit.z - 0.01); o.matrix_world.translation.z -= d; n += 1
            print('TIE_SEAT', o.name, 'moved %+.3f m onto' % -d, ob.name)
    return n
# M 04:42Z: sack.002 (+ its tie) sat in the monk's walk lane (he walked through it f491-498): move it out
for _n in ('sack.002', 'sack_tie.002'):
    if _n in O: O[_n].matrix_world.translation += Vector((-0.75, 0.30, 0.0))
_seat_ties()
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'; sc.view_settings.exposure = 0.0   # S sets' grade: AgX greys the white cards (pop report)
sc.cycles.samples = 16; sc.cycles.use_denoising = True   # R: rvk7 standard 16 spp + denoise (Blender default 4096 was left in v1)
# S07 marker shares the J2 camera (no cut on a 'move' join)
for m in sc.timeline_markers:
    if m.name in ('S07', 'S08', 'S09'): m.camera = CAM['S06']
bpy.data.objects.remove(CAM['S07'])

# one image datablock per file, named by its file (passes derive the card key from the image name)
byp = {}
for im in list(bpy.data.images):
    if not im.filepath: continue
    k = os.path.abspath(bpy.path.abspath(im.filepath))
    if k in byp: im.user_remap(byp[k]); bpy.data.images.remove(im)
    else: byp[k] = im
for k, im in byp.items():
    im.name = os.path.basename(k)
sc['holds'] = json.dumps({})
sc['mt_contacts'] = json.dumps(CONTACTS)
base = os.path.splitext(OUT)[0]
json.dump(TURN, open(base + '.turnplan.json', 'w'), indent=1)
json.dump(CONTACTS, open(base + '.contacts.json', 'w'), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=OUT)   # self-contained for the PC render queue
print('MT_BUILD_OK', OUT, 'frames', F0, F1, 'shots', SH)
