# J1_build.py (journey J1, gate shots S01-S05, Lisbon mock run; built from track B's mt_build.py helpers).
# One camera journey (cam_S01, K plan nomqq7 e96ba38: all J1 shots on cam_S01), one set (S gate_GATE), cast = soldier x2
# (kit_cast2, rule 713 copies), monk (kit_lisbon). All roots are named S01_* so every pass sees one journey shot 'S01'.
#   S01 0-113   soldiers push the two gate leaves shut (slow swing, slam f46), soldier R walks to the lock, turns the big key,
#               pulls it out and pockets it (KEY_big from the set, held in the right mitten)
#   S02 113-272 monk alone at MARK_monk with a wooden spoon (left mitten); blink, lifts the spoon and looks at it; the soldiers
#               turn to profile and march off to +x; the set's notice flaps by itself
#   S03 272-347 No/No/No: hopeful -> sad -> stomach growl, right mitten pats the belly
#   S04 347-401 'But': spoon taps the head (f374), eyes light up, 3/4 -> front turn
#   S05 401-467 mt_build S05 (pat robe, pull recipe up, glance, tuck back)
# Gate leaves are swung OUTWARD (toward the street) here so the soldiers can push them shut from the street side
# (S built them to open inward; open_sign is negated). Hands that touch world things (leaf, lock) are listed in
# OUT.handworld.json and re-solved in world space after camfollow by handworld.py (J1_chain.sh).
#   python J1_build.py RIG.blend GATE.blend KITDIR SHOTPLAN.json WORDS.json OUT.blend      (KITDIR = merged kit_lisbon + kit_cast2)
import re, bpy, sys, os, json, math
from mathutils import Vector, Matrix, Euler

A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
RIG, GATE, KIT, PLAN, WORDS, OUT = [os.path.abspath(x) for x in A[:6]]
SRC = 'S06_bookseller'; SRCKIND = 'teacher'
FACEDIR = os.path.join(KIT, 'face2cards'); BODYDIR = os.path.join(KIT, 'bodycards')

plan = json.load(open(PLAN)); plan = plan if isinstance(plan, list) else plan['shots']
SH = {s['id']: (int(s['f0']), int(s['f1'])) for s in plan if s['id'] in ('S01', 'S02', 'S03', 'S04', 'S05')}
words = json.load(open(WORDS))
def wf(w, after=0):
    """frame of the first spoken word starting with w at/after frame `after`"""
    for x in words:
        f = int(round(x['start'] * 30))
        if f >= after and x['word'].lower().strip('.,!?\'"').startswith(w): return f
    raise KeyError(w)
F0, F1 = SH['S01'][0], SH['S05'][1]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 30; sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = 100
sc.frame_start, sc.frame_end = F0, F1 - 1; sc.render.engine = 'CYCLES'
sc['shots'] = json.dumps({'S01': [F0, F1]})   # one camera journey -> one shot key; every root is S01_*
O = bpy.data.objects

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
gtop, groot, gworld = append_set(GATE, {'SET_GATE', 'LIGHTS', 'FX', 'FX_SRC', 'MARKS'}, 'GATE', (0, 0, 0))
sc.world = gworld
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

def M(name): return O[name] if name in O else O[name + '.001']
def wloc(name): return M(name).matrix_world.translation.copy()

# ---------------- camera: one journey camera; rickframe + camfollow key it from the K plan ----------------
src = M('CAM_gate_wide_low'); cam = bpy.data.objects.new('cam_S01', src.data.copy()); sc.collection.objects.link(cam)
bpy.context.view_layer.update(); cam.matrix_world = src.matrix_world.copy()
CAM = {'S01': cam}
for k, (a, b) in SH.items():
    m = sc.timeline_markers.new(k, frame=a); m.camera = cam
sc.camera = cam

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

def kloc(o, f, v, interp='BEZIER'):
    o.location = v; o.keyframe_insert('location', frame=f)
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            if kp.co[0] == f: kp.interpolation = interp
def ease(u): return u * u * (3 - 2 * u)

S01, S02, S03, S04, S05 = (SH[k] for k in ('S01', 'S02', 'S03', 'S04', 'S05'))
mk_monk = wloc('MARK_monk')
FACES_MONK = ['neutral', 'deadpan', 'deadpan_tick', 'blink', 'look_up', 'side_eye', 'sad', 'eager', 'worried', 'queasy', 'hmm_curly',
              'surprise', 'starstruck', 'grin', 'smug', 'happy', 'back', 'innocent']
FACES_SOL = ['angry_teeth', 'wince', 'smug_grin', 'stern', 'smug', 'determined', 'neutral', 'blink', 'back']
HINGE = {'R': Vector((1.6, 3.55, 0)), 'L': Vector((-1.6, 3.55, 0))}
LEAF = {'R': M('GATE_leafR'), 'L': M('GATE_leafL')}

# ---- gate swing (outward): theta(f) in deg, pushed at walking pace f3-40, shoved out of the hands, slams at f46, 2-deg bounce ----
# (linear while pushed: the walk passes even out the root speed, so an eased swing would cut through the soldiers)
SLAM = 46; PE = 40
def theta(f):
    if f <= 3: return 50.0
    if f <= 40: return 50.0 - 28.0 * (f - 3) / 37.0
    if f <= SLAM: u = (f - 40) / float(SLAM - 40); return 22.0 * (1 - u * u)
    if f <= 49: return 2.0 * math.sin(math.pi * (f - SLAM) / 6.0)
    return 0.0
for s, lf in LEAF.items():
    sign = -float(lf.get('open_sign', -1 if s == 'R' else 1))   # outward = -open_sign
    lf.animation_data_clear()
    for f in range(F0, 53):
        lf.rotation_euler.z = sign * math.radians(theta(f)); lf.keyframe_insert('rotation_euler', index=2, frame=f)
    for fc in lf.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
def leaf_pt(s, f, r, out):
    """world point on leaf s at radius r from the hinge, `out` m in front of its street-side face, at theta(f)"""
    t = math.radians(theta(f)); h = HINGE[s]
    if s == 'R': d = Vector((-math.cos(t), -math.sin(t), 0)); n = Vector((math.sin(t), -math.cos(t), 0))
    else: d = Vector((math.cos(t), -math.sin(t), 0)); n = Vector((-math.sin(t), -math.cos(t), 0))
    return h + d * r + n * (0.06 + out)

# ---- soldiers (rule 713: two copies of one outfit) ----
sR = add_char('S01_soldier', 'soldier', 'S01', (0, 0, 0), FACES_SOL, walker=True)
sL = add_char('S01_soldierL', 'soldier', 'S01', (0, 0, 0), FACES_SOL, walker=True)
PUSH_R = 1.10; BODY_OUT = 0.47; MR = 0.03
HANDWORLD = {}; CONTACTS = []
bpy.context.view_layer.update()
def gz(p): return ground(p.x, p.y)
for s, ch in (('R', sR), ('L', sL)):
    root = ch['root']
    for f in list(range(F0, PE, 3)) + [PE]:
        p = leaf_pt(s, f, PUSH_R, BODY_OUT - 0.06); p.z = gz(p); kloc(root, f, p, 'LINEAR')
    ch['end_push'] = p.copy()
# hand rest height -> push/key height (arm band)
sc.frame_set(PE); bpy.context.view_layer.update()
hR = sR['objs']['S01_soldier_h31']; hL = sL['objs']['S01_soldierL_h3-1']   # mirrored: the outer arm of each soldier pushes
hz_rest = hR.matrix_world.translation.z - sR['root'].matrix_world.translation.z
sh_z = sR['objs']['S01_soldier_ap1'].matrix_world.translation.z - sR['root'].matrix_world.translation.z   # shoulder pivot
PZ = sh_z - 0.11
print('SOLDIER hand rest z %.3f shoulder z %.3f push z %.3f' % (hz_rest, sh_z, PZ))
for s, ch, h in (('R', sR, hR), ('L', sL, hL)):
    wp = [[12, 'cur']]
    for f in range(18, PE + 1):
        p = leaf_pt(s, f, PUSH_R, MR + 0.004); p.z = ch['root'].location.z + PZ; wp.append([f, list(p)])
    wp += [[PE + 2, list(p + Vector((0, 0.04, 0)))], [SLAM + 1, list(p + Vector((0, 0.03, 0.01)))]] + ([[SLAM + 9, 'cur']] if s == 'L' else [[SLAM + 3, 'cur']])   # follow-through of the shove
    HANDWORLD.setdefault(h.name, []).append(wp)
    CONTACTS.append({'shot': 'S01', 'char': ch['inst'], 'hand': h.name.rsplit('_', 1)[1], 'prop': LEAF[s].name, 'grab': 18, 'release': PE, 'kind': 'push'})
# soldier R: walks to the lock, key in, turn, out, pocket
# S's lock sits at 1.22 m, above the 1.1 m bean's head: lower lock plate + keyhole + mark to the soldier's shoulder
LOCKZ = PZ + sR['root'].location.z + 0.02
dz_ = LOCKZ - wloc('MARK_lock').z
for n_ in ('GATE_lockplate', 'GATE_keyhole', 'MARK_lock'): M(n_).location += Vector((-0.40, 0, dz_))   # also 40 cm away from the jamb (Q: the post hid the hole from the side): the close-up sees ring, shaft and hole from yaw 36   # leaf children: z is unchanged by the leaf's z swing
bpy.context.view_layer.update(); print('LOCK lowered to z %.3f' % LOCKZ)
lock = wloc('MARK_lock'); KSC = 1.5; KEYLEN = 0.17 * KSC   # 'big key'
rootR = sR['root']; rl = Vector((lock.x - 0.30, lock.y - KEYLEN - 0.22, 0)); rl.z = gz(rl)
kloc(rootR, 52, sR['end_push'], 'LINEAR'); kloc(rootR, 62, rl, 'LINEAR')
kloc(sL['root'], 52, sL['end_push'])
GRIP = Vector((0, -KEYLEN - 0.03, -0.045))   # mitten on the lower half of the bow: it still holds the ring while the key turns (Q57)
DEEP = Vector((0, 0.075, 0))                 # the bit goes right through the plate (Q56)
hand_in = lock + GRIP
KI, KT0, KT1, KO = 70, 73, 85, 95; KS0, KS1, KS2 = 50, 56, 59
def atR(f, dx, dy, dz): p_ = sR['end_push'].lerp(rl, max(0, min(1, (f - 52) / 10.0))); return list(Vector((p_.x + dx, p_.y + dy, rootR_z + PZ + dz)))
rootR_z = sR['end_push'].z
# draft fault 14: the key comes up from behind his back, is shown to us side-on, then travels to the lock on one path
wpk = [[SLAM + 3, 'cur'], [KS0, atR(KS0, 0.10, 0.10, -0.12)], [KS1, atR(KS1, 0.30, -0.16, 0.06)], [KS2, atR(KS2, 0.30, -0.16, 0.07)], [67, list(hand_in + Vector((0, -0.07, 0.01)))], [KI, list(hand_in)], [KT0, list(hand_in + DEEP)], [KO - 4, list(hand_in + DEEP)], [KO - 1, list(hand_in)],
       [KO + 3, list(hand_in + Vector((0, -0.14, 0)))], [104, 'cur']]
HANDWORLD.setdefault(hR.name, []).append(wpk)
key = M('KEY_big'); key.animation_data_clear()
for c in list(key.constraints): key.constraints.remove(c)
key.parent = None; key.matrix_parent_inverse = Matrix.Identity(4)
cko = key.constraints.new('CHILD_OF'); cko.target = hR; cko.use_rotation_x = cko.use_rotation_y = cko.use_rotation_z = False
cko.use_scale_x = cko.use_scale_y = cko.use_scale_z = False; cko.inverse_matrix = Matrix.Identity(4)
key.scale = tuple(KSC * v for v in key.scale); key.rotation_mode = 'XYZ'; key.location = -GRIP   # bit end ahead of the mitten, bow in the mitten
key.rotation_euler = (math.radians(90), math.radians(90), 0)   # half a turn in the lock: ring upright (in the mitten) before and after
key.location = -GRIP
KVIS = (50, S02[1])   # taken out while the slam dust hides it, then he keeps it: hangs from the mitten on guard and on the march (Q67: it popped in and out)
# held up (bit on top, flat side to us) -> pointing at the lock -> hanging from the mitten, all turning about the mitten
def kpose(th, ph): return Matrix.Rotation(math.radians(ph), 3, 'Z') @ Matrix.Rotation(math.radians(th), 3, 'X')
def kset(f, q, ry):
    global eu
    eu = (q.to_matrix() @ Euler((math.radians(90), math.radians(ry), 0)).to_matrix()).to_euler('XYZ', eu)
    key.rotation_euler = eu; key.keyframe_insert('rotation_euler', frame=f); key.location = q.to_matrix() @ -GRIP; key.keyframe_insert('location', frame=f)
eu = key.rotation_euler.copy(); QS, QL, QH = kpose(75, 90).to_quaternion(), kpose(0, 0).to_quaternion(), kpose(-90, 90).to_quaternion()
for f in range(KS0, KS2 + 1): kset(f, QS, 90)
for f in range(KS2 + 1, 68): kset(f, QS.slerp(QL, ease((f - KS2) / float(67 - KS2))), 90)
for f in range(68, KT1 + 1): kset(f, QL, 90 + 180 * ease(max(0.0, (f - KT0) / float(KT1 - KT0))))
for f in range(KT1 + 1, KO + 3): kset(f, QL, 270)
for f in range(KO + 3, KO + 14): kset(f, QL.slerp(QH, ease((f - KO - 3) / 10.0)), 270)
key_hide(key, [KVIS])
bowk = next(c for c in key.children if c.name.startswith('KEY_bow')); bowk.rotation_euler = (math.radians(90), 0, 0)   # S's ring lay across the shaft (a valve wheel): turn it into the key's plane
brass = bpy.data.materials.new('key_brass'); brass.use_nodes = True; _b = brass.node_tree.nodes['Principled BSDF']
_b.inputs['Base Color'].default_value = (0.80, 0.48, 0.08, 1); _b.inputs['Metallic'].default_value = 0.35; _b.inputs['Roughness'].default_value = 0.35
for o_ in [key] + list(key.children): o_.data = o_.data.copy(); o_.data.materials.clear(); o_.data.materials.append(brass)
for ch_ in M('KEY_big').children: key_hide(ch_, [KVIS])
CONTACTS.append({'shot': 'S01', 'char': 'S01_soldier', 'hand': 'h31', 'prop': 'KEY_big', 'grab': KVIS[0], 'release': KVIS[1] - 1, 'kind': 'hold'})
# S02 march-off: turn to profile, step down off the threshold in front of the jamb, bench and pots, then along the street to +x
MW0, MW1 = 195, S02[1]; SPEED = 1.25 / 30.0
for ch, p0, way in ((sR, rl, [Vector((2.3, 1.45, 0)), Vector((9, 1.30, 0))]), (sL, sL['end_push'], [Vector((1.3, 1.65, 0)), Vector((9, 1.45, 0))])):
    r = ch['root']; pts = [Vector((p0.x, p0.y, 0))] + way
    for f in range(MW0, MW1 + 1, 3):
        d = (f - MW0) * SPEED; q = pts[-1]
        for i in range(len(pts) - 1):
            L_ = (pts[i + 1] - pts[i]).length
            if d <= L_: q = pts[i].lerp(pts[i + 1], d / L_); break
            d -= L_
        q = q.copy(); q.z = gz(q); kloc(r, f, q, 'LINEAR')
legsR = [(F0, 3), (PE + 1, 52), (62, MW0)]; legsL = [(F0, 3), (PE + 1, MW0)]
WALKS = {'S01_soldier': [(3, PE + 1), (52, 62), (MW0, S02[1])], 'S01_soldierL': [(3, PE + 1), (MW0, S02[1])]}
for ch, lr in ((sR, legsR), (sL, legsL)):
    show_char(ch, (F0, S02[1]), legs_ranges=lr)
    for i, w in enumerate(ch['W']):
        rr = []
        for w0, w1 in WALKS[ch['inst']]:
            rr += [(f, min(f + 5, w1)) for f in range(w0 + 5 * i, w1, 10)]
        key_hide(w, rr)
    push = [(F0, 'angry_teeth'), (22, 'wince')] if ch is sR else [(F0, 'wince'), (18, 'angry_teeth')]   # straining faces from frame 0: the hook had no face for 3.8 s (L4)
    face_seq(ch, push + [(SLAM + 2, 'smug_grin'), (64, 'smug'), (KT1, 'smug_grin'), (108, 'stern'), (180, 'blink'), (184, 'determined')], S02[1])
# they push the leaves shut with their backs, faces to us; R turns to the lock (still 3/4), then both guard the gate facing us until the march
TURN = {'S01_soldier': {'keys': [[F0, -30], [SLAM + 4, -30], [SLAM + 7, 0], [SLAM + 10, 30], [98, 30], [101, 0], [104, -30], [183, -30], [186, 0], [189, 30], [192, 60], [195, 90], [S02[1], 90]], 'kind': 'A'},
        'S01_soldierL': {'keys': [[F0, 30], [187, 30], [190, 60], [193, 90], [S02[1], 90]], 'kind': 'A'}}

# ---- monk: S02-S05 at MARK_monk; wooden spoon in the LEFT mitten throughout ----
mo = add_char('S01_monk', 'monk', 'S01', (mk_monk.x, mk_monk.y, ground(mk_monk.x, mk_monk.y)), FACES_MONK)
MON = 97   # on set while the S02 pull-back starts (behind the camera), so he enters the frame instead of popping in
show_char(mo, (MON, F1))
hS = mo['objs']['S01_monk_h3-1']; hP = mo['objs']['S01_monk_h31']; s0 = hS.location.copy(); p0 = hP.location.copy()
# spoon: handle + bowl, origin at the grip, built upright (bowl up)
wood = bpy.data.materials.new('spoon_wood'); wood.use_nodes = True
wood.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.42, 0.24, 0.10, 1)
wood.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.7
bpy.ops.mesh.primitive_cylinder_add(radius=0.011, depth=0.24, location=(0, 0, 0.07)); hnd = bpy.context.object
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0.215), segments=16, ring_count=8); bwl = bpy.context.object
bwl.scale = (0.034, 0.012, 0.05); bpy.ops.object.transform_apply(scale=True)
hnd.scale = (1, 1, 1)
for o_ in (hnd, bwl): o_.select_set(True)
bpy.context.view_layer.objects.active = hnd; bpy.ops.object.join(); spoon = bpy.context.object; spoon.name = 'spoon_S01'
spoon.data.materials.clear(); spoon.data.materials.append(wood); bpy.ops.object.shade_smooth()
for c in list(spoon.users_collection): c.objects.unlink(spoon)
bpy.data.collections['CHR_S01'].objects.link(spoon)
SPS = 1.44; spoon.scale = (SPS,) * 3   # row K24: 1.8 x bigger, it is what the line is about
cs_ = spoon.constraints.new('CHILD_OF'); cs_.target = hS; cs_.use_rotation_x = cs_.use_rotation_y = cs_.use_rotation_z = False
cs_.use_scale_x = cs_.use_scale_y = cs_.use_scale_z = False; cs_.inverse_matrix = Matrix.Identity(4)
spoon.location = (0, -0.012, 0.0); spoon.rotation_mode = 'XYZ'
def srot(f, deg): spoon.rotation_euler = (0, math.radians(deg), 0); spoon.keyframe_insert('rotation_euler', frame=f)
key_hide(spoon, [(MON, F1)])
CONTACTS.append({'shot': 'S01', 'char': 'S01_monk', 'hand': 'h3-1', 'prop': 'spoon_S01', 'grab': S02[0], 'release': F1 - 1, 'kind': 'hold'})
# S02: spoon lift on 'wooden spoon', look at it, lower when the soldiers leave
f_wood = wf('wooden', S02[0]); f_cty = wf('country', S02[0])
kloc(hS, S02[0], s0); srot(S02[0], 20); srot(150, 20); srot(160, 6); srot(168, -6); srot(178, 8); srot(184, -4); srot(192, 6); srot(203, 20); kloc(hS, f_cty + 26, s0)
CONTACTS.append({'shot': 'S01', 'char': 'S01_monk', 'hand': 'h3-1', 'prop': 'spoon_S01', 'grab': 154, 'release': 198, 'kind': 'show', 'present': True})
# S03: belly pat with the right mitten on the third No (stomach growl)
n3 = wf('no', wf('bed', S03[0])); n1 = wf('no', S03[0] - 2); n2 = wf('no', n1 + 5)
belly = p0 + Vector((-0.10, 0, 0.09))   # on the stomach, not at the hem
kloc(hP, S02[0], p0); kloc(hP, n1 - 4, p0)
for f, d in ((n1 + 3, (.08, 0, .12)), (n1 + 10, (.08, 0, .11)), (n1 + 18, (0, 0, 0)), (n2 - 3, (0, 0, 0)), (n2 + 3, (.05, 0, .20)), (n2 + 8, (.06, 0, .18)), (n2 + 13, (0, 0, -.01))):   # Q73: No 1 = shrug, No 2 = hand thrown up and dropped, No 3 = belly
    kloc(hP, f, p0 + Vector(d))
kloc(hP, n3 + 2, p0); kloc(hP, n3 + 7, belly); kloc(hP, n3 + 10, belly + Vector((0, 0, 0.03)))
kloc(hP, n3 + 13, belly); kloc(hP, n3 + 16, belly + Vector((0, 0, 0.03))); kloc(hP, n3 + 19, belly); kloc(hP, S04[0] + 4, p0)
CONTACTS.append({'shot': 'S01', 'char': 'S01_monk', 'hand': 'h31', 'prop': 'S01_monk_btop', 'grab': n3 + 7, 'release': n3 + 19, 'kind': 'pat'})
# S04: spoon taps the head on the crash (f374), eyes light up, 3/4 -> front
TAP = 374
TAP2 = TAP + 6
kloc(hS, S04[0] + 6, s0); srot(S04[0] + 6, 20); srot(TAP - 6, 2); kloc(hS, S04[1] - 4, s0)
for t_ in (TAP, TAP2): srot(t_, 42); srot(t_ + 1, 42); srot(t_ + 3, 18)
srot(S04[1] - 4, 20); kloc(hS, F1, s0); srot(F1, 20)
# hand path from the head card (world, solved after the camera): bowl edge lands on the upper left of the head
HIT, OFF = ['head', 'S01_monk', -0.307, -0.122], ['head', 'S01_monk', -0.42, -0.19]   # bowl of the 1.44 spoon at 42 deg lands on the same spot
SHOW = ['head', 'S01_monk', -0.36, -0.17]; HANDWORLD.setdefault(hS.name, []).append([[150, 'cur'], [160, SHOW], [168, ['head', 'S01_monk', -0.36, -0.13]], [178, SHOW], [184, ['head', 'S01_monk', -0.36, -0.12]], [192, SHOW], [203, 'cur']])   # K24: whole spoon beside his face on 'nothing but a wooden spoon'
HANDWORLD['__faces_camera__'] = ['spoon_S01']   # tilt it in the picture plane whatever side the camera is on
HANDWORLD.setdefault(hS.name, []).append([[TAP - 13, 'cur'], [TAP - 5, OFF], [TAP, HIT], [TAP + 1, HIT], [TAP + 3, OFF], [TAP2, HIT], [TAP2 + 1, HIT], [TAP2 + 4, OFF], [TAP2 + 14, 'cur']])
CONTACTS.append({'shot': 'S01', 'char': 'S01_monk', 'hand': 'h3-1', 'prop': 'S01_monk_head', 'grab': TAP - 5, 'release': TAP2 + 4, 'kind': 'tap', 'present': True})
face_seq(mo, [(MON, 'deadpan'), (158, 'blink'), (163, 'deadpan_tick'), (f_wood, 'side_eye'), (f_cty, 'deadpan'),
              (wf('monastery', f_cty), 'side_eye'), (wf('so', f_cty), 'sad'),
              (S03[0], 'worried'), (wf('home', S03[0]) + 1, 'look_up'), (n2 - 5, 'sad'), (wf('bed', S03[0]) + 1, 'eager'), (n3 - 1, 'worried'), (wf('soup', S03[0]) + 1, 'starstruck'), (347, 'queasy'),   # hope while the thought bubble is up, sags when it bursts (bubbles.py)
              (S04[0] + 4, 'sad'), (S04[0] + 9, 'hmm_curly'), (TAP, 'surprise'), (TAP + 6, 'starstruck'), (TAP + 16, 'grin'),
              (S05[0], 'deadpan_tick'), (wf('secret', S05[0] - 6), 'smug'), (wf('recipe', S05[0]), 'eager'),
              (wf('only', S05[0]), 'side_eye'), (wf('monks', S05[0]), 'smug')], F1)
TURN['S01_monk'] = {'keys': [[S02[0], 30], [TAP + 2, 30], [TAP + 5, 15], [TAP + 8, 0], [F1, 0]], 'kind': 'A'}
# S05 (mt_build): pat robe, pull the recipe up to the chest, glance, tuck back (right mitten)
a, b = S05
f_sec, f_rec, f_only, f_monks = wf('secret', a - 6), wf('recipe', a), wf('only', a), wf('monks', a)
pocket = p0 + Vector((-0.10, -0.05, 0.03)); patp = pocket + Vector((0, 0, 0.04))   # above the hem: at -0.10 the paper came out from under the robe
kloc(hP, a, p0); kloc(hP, a + 6, patp); kloc(hP, a + 9, patp + Vector((0, 0, 0.03))); kloc(hP, a + 12, patp)
kloc(hP, f_rec - 2, pocket); kloc(hP, f_rec + 8, pocket + Vector((0.02, -0.02, 0.10)))
kloc(hP, f_monks + 4, pocket + Vector((0.02, -0.02, 0.10))); kloc(hP, b - 6, pocket); kloc(hP, b, pocket)
pm = bpy.data.materials.new('recipe_paper'); pm.use_nodes = True
from PIL import Image, ImageDraw
def recipe_png(path):
    im = Image.new('RGB', (420, 600), (226, 204, 156)); d = ImageDraw.Draw(im); ink = (70, 44, 32); r_ = __import__('random').Random(5)
    d.rectangle((6, 6, 413, 593), outline=(150, 112, 70), width=10)
    d.ellipse((120, 60, 300, 130), fill=(236, 170, 50), outline=ink, width=9); d.polygon([(122, 98), (298, 98), (268, 190), (152, 190)], fill=(196, 122, 48)); d.line([(122, 98), (152, 190), (268, 190), (298, 98)], fill=ink, width=9)
    for x in (165, 195, 225, 255): d.line((x, 125, 180 + (x - 165) * .7, 186), fill=ink, width=5)
    for i in range(8):
        y = 245 + i * 40; x = 50
        while x < (360 if i % 3 != 2 else 240): w_ = r_.randint(28, 70); d.line((x, y, min(x + w_, 370), y + r_.randint(-3, 3)), fill=ink, width=9); x += w_ + 20
    im.save(path); return path
ti = pm.node_tree.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(recipe_png(os.path.splitext(OUT)[0] + '_recipe.png'))
uvn = pm.node_tree.nodes.new('ShaderNodeTexCoord'); mpn = pm.node_tree.nodes.new('ShaderNodeMapping'); pm.node_tree.links.new(uvn.outputs['UV'], mpn.inputs['Vector']); pm.node_tree.links.new(mpn.outputs['Vector'], ti.inputs['Vector'])
pm.node_tree.links.new(ti.outputs['Color'], pm.node_tree.nodes['Principled BSDF'].inputs['Base Color']); pm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.9
bpy.ops.mesh.primitive_plane_add(size=0.20); paper = bpy.context.object; paper.name = 'recipe_S05'; paper.data.materials.append(pm)
paper.rotation_euler = (math.radians(90), 0, math.radians(8)); paper.scale = (0.7, 1.0, 1.0)
bpy.data.collections['CHR_S01'].objects.link(paper); sc.collection.objects.unlink(paper)
cpo = paper.constraints.new('CHILD_OF'); cpo.target = hP; cpo.inverse_matrix = Matrix.Identity(4)
paper.location = (0.0, 0.006, 0.075)
key_hide(paper, [(f_rec - 2, b - 5)])
for f, s_ in ((f_rec - 2, .05), (f_rec + 6, 1.0), (b - 13, 1.0), (b - 6, .05)):   # slides up out of the pocket and back in (Q: it popped into the hand in one frame)
    paper.scale = (0.7, s_, 1.0); paper.keyframe_insert('scale', frame=f)
    paper.location = (0.0, 0.006, -0.025 + 0.1 * s_); paper.keyframe_insert('location', frame=f)
    # only the part that is out of the pocket shows, top edge first, never squashed (Q61, Q71)
    mpn.inputs['Scale'].default_value = (1, s_, 1); mpn.inputs['Scale'].keyframe_insert('default_value', frame=f)
    mpn.inputs['Location'].default_value = (0, 1 - s_, 0); mpn.inputs['Location'].keyframe_insert('default_value', frame=f)
# the spoon arm joins in (Q: it held one bent pose through all of S05)
kloc(hS, a + 4, s0); kloc(hS, f_only, s0 + Vector((-0.02, 0, 0.05))); kloc(hS, f_only + 9, s0 + Vector((-0.02, 0, 0.045))); kloc(hS, f_monks + 6, s0 + Vector((0.02, 0, -0.03)))
srot(a + 4, 20); srot(f_only, 34); srot(f_only + 9, 30); srot(f_monks + 6, 8)
CONTACTS += [{'shot': 'S01', 'char': 'S01_monk', 'hand': 'h31', 'prop': 'recipe_S05', 'grab': f_rec - 2, 'release': b - 6, 'kind': 'hold'},
             {'shot': 'S01', 'char': 'S01_monk', 'hand': 'h31', 'prop': 'S01_monk_btop', 'grab': a + 6, 'release': a + 12, 'kind': 'pat'}]
# body joins the hand beats on _lean x0.7 (fix 11); small seeded weight shifts so the monk never freezes
wh = mo['objs']['S01_monk_lean']; w0 = wh.location.copy()
beats = [(S02[0], (0, 0, 0)), (f_wood + 2, (0.015, 0, 0.015)), (f_cty + 26, (0, 0, 0)), (n1 - 3, (0, 0, 0.01)), (n1 + 3, (0.045, 0, -0.045)), (n1 + 12, (0.03, 0, -0.01)), (n2 - 3, (0.01, 0, 0.01)), (n2 + 3, (-0.045, 0, -0.04)), (n2 + 13, (-0.03, 0, -0.01)), (n3 + 8, (0, 0, -0.065)), (n3 + 20, (0, 0, 0)),
         (TAP, (0.01, 0, -0.02)), (TAP + 6, (-0.01, 0, 0.025)), (TAP + 14, (0, 0, 0)),
         (a + 5, (-0.015, 0, -0.025)), (a + 12, (0, 0, 0)), (f_rec - 2, (0.0, 0, -0.01)), (f_rec + 8, (0.02, 0, 0.02)),
         (f_only + 2, (-0.02, 0, 0.0)), (f_monks + 2, (0.02, 0, 0.005)), (b - 6, (0, 0, -0.02)), (b, (0, 0, -0.005))]
for f, d in beats: kloc(wh, f, w0 + 0.7 * Vector(d))
for ch in (sR, sL):   # soldiers: lean into the push, settle after the slam
    lw = ch['objs'][ch['inst'] + '_lean']; l0 = lw.location.copy()
    for f, d in ((F0, (0, 0, 0)), (20, (0, 0, -0.01)), (40, (0, 0, -0.02)), (SLAM, (0, 0, -0.03)), (SLAM + 6, (0, 0, 0)), (S02[1], (0, 0, 0))):
        kloc(lw, f, l0 + 0.7 * Vector(d))
_seat_ties()
if 'fx_slamdust' in O:   # the camera passes through its cards on the way to the lock: thin it out before that (Q68: cut off in one frame)
    key_hide(O['fx_slamdust'], [(SLAM - 2, 57)])   # gone before the camera leaves for the lock: near the lens the cards turned into a black smear (G36)
    mr = next(n for n in O['fx_slamdust_src'].material_slots[0].material.node_tree.nodes if n.type == 'MAP_RANGE').inputs['To Max']; v0 = mr.default_value
    for f in range(49, 57): mr.default_value = v0 * (1 - ease((f - 49) / 7.0)); mr.keyframe_insert('default_value', frame=f)
if 'fx_leaves' in O: key_hide(O['fx_leaves'], [(F0, TAP - 2)])   # gone during the snap zoom: one drifted over his face (Q72)
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'; sc.view_settings.exposure = 0.0
sc.cycles.samples = 8; sc.cycles.use_denoising = True   # DRAFT spec 8 spp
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
json.dump(HANDWORLD, open(base + '.handworld.json', 'w'), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=OUT)   # self-contained (chain copies the blend)
print('J1_BUILD_OK', OUT, 'frames', F0, F1, 'shots', SH)
