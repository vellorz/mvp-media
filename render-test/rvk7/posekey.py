# posekey (motion thread, Dec 15 2026, AI-clip pivot): POSES every keyframe with a held Rick pose. Only the keyframe stills reach the
# generator now, so the in-between Blender animation no longer matters; what matters is that each keyframe shows a pose Rick uses, with
# arms that READ (out of the torso silhouette, soft 30-90 deg elbow, mitten hands), and that two keyframes of one clip differ by one beat.
# Vocabulary = BODY_SPEC.md sec.2 (MEASURED presence in 16 Rick passages); Codex T173 replaces the numbers with the captured vocabulary.
#   lead (narration-named, LEADS env): one gesturing arm + the other at rest / on the hip; listeners: clasped at the belly, hand on hip,
#   down at the side, hand at chin; a hand that holds a prop card keeps its prop and is only lifted to waist/chest height (never the face).
# Continuity: per keyframe each character changes at most ONE arm vs the previous keyframe (leads change with p .8, listeners p .35);
# no silhouette three keyframes running. Seeded per character -> varied, not one pattern.
# Hand target + mids are keyed in WORLD space at the keyframe (+-HOLD f, constant) via each target's parent, in the camera plane from the
# shoulder (x outward from the body centre, y up, in head widths), with a small push toward the lens for poses in front of the body.
#   blender -b X.blend -P posekey.py -- KF_FRAMES.json OUT.blend   env SHOTS, LEADS "S04:customs,...", HOLD 2, SEED
# Then run keypose.py with KFFRAMES=KF_FRAMES.json (exact frames) to refresh kf_pose.json.
import bpy, sys, os, re, json, math, random, zlib
from mathutils import Vector
args = sys.argv[sys.argv.index('--') + 1:]; KFJ, OUT = args[0], args[1]
O = bpy.data.objects; sc = bpy.context.scene; E = os.environ.get
HOLD = int(E('HOLD', 2)); FRONT = float(E('FRONT', .35)); ELB = float(E('ELB', .93)); LEANMAX = float(E('LEANMAX', 4)); ARMW = float(E('ARMW', 1.5)); SHOTS = [s for s in E('SHOTS', '').split(',') if s]
LEADS = dict(x.split(':') for x in E('LEADS', 'S04:customs,S06:bookseller,S07:fisherman,S08:bookseller,S09:printer,S11:postman,S12:dad').split(',') if x)
# pose -> (hand x out, hand y up) from the shoulder in HW, elbow (x, y), open hand?, in front of body?
P = {
    'down':      ((.22, -1.00), (.20, -.50), False, False),
    'tuck':      ((-.22, -.72), (.14, -.42), False, True),    # walker's free arm: bent forearm in front of the belly (Rick #24/#07 walks: no backward arm)
    'hip':       ((.10, -.62), (.48, -.30), False, False),   # akimbo: hand on the hip, elbow well out
    'out_hip':   ((.62, -.55), (.30, -.42), True, False),    # hand out at hip height, palm open
    'palm_up':   ((.55, .08), (.38, -.40), True, False),    # raised palm-up at shoulder height
    'point':     ((.92, .12), (.46, -.05), False, False),
    'tada':      ((.62, .55), (.48, .02), True, False),
    'chin':      (None, (.30, -.55), False, True),            # hand under the chin
    'clasp':     ((-.30, -.70), (.30, -.48), False, True),
    'chest':     ((-.22, -.38), (.34, -.62), False, True),   # Rick #23: forearm across the chest, elbow sharply bent    # hands together at the belly
    'prop_waist': ((-.18, -.62), (.28, -.42), False, True),
    'prop_chest': ((-.12, -.30), (.32, -.40), False, True),
}
LEAD_G = ['palm_up', 'out_hip', 'point', 'palm_up', 'out_hip', 'chin', 'tada']
LEAD_R = ['hip', 'hip', 'down', 'chest']   # AG T174: Rick talkers anchor one bent elbow on the hip (#13 police, #23 tophat)
LIST = ['clasp', 'hip', 'down', 'chest', 'chin', 'hip', 'chest']

def hfc(o):
    ad = o.animation_data
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None
def vis(o, f):
    c = hfc(o); return (c.evaluate(f) < .5) if c else not o.hide_render
def kins(fc, f, v, interp):
    kp = fc.keyframe_points.insert(f, v, options={'REPLACE'})
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v)
    kp.interpolation = interp
def key_world(o, f, wp):
    sc.frame_set(f)
    pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else None
    loc = pm.inverted() @ wp if pm else wp
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    for i in range(3):
        fc = o.animation_data.action.fcurves.find('location', index=i) or o.animation_data.action.fcurves.new('location', index=i)
        kins(fc, f, loc[i], 'CONSTANT')
def key_hide(o, f, hidden):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    fc = o.animation_data.action.fcurves.find('hide_render') or o.animation_data.action.fcurves.new('hide_render')
    kins(fc, f, 1.0 if hidden else 0.0, 'CONSTANT')

def run():
    kf = json.load(open(KFJ)); shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    for S, frames in sorted(kf.items()):
        if SHOTS and S not in SHOTS: continue
        cam = O.get('cam_' + S)
        if not cam: continue
        lead = S + '_' + LEADS.get(S, '')
        for r in [o for o in O if re.match(S + r'_[^_]+$', o.name) and o.type == 'EMPTY' and O.get(o.name + '_hp')]:
            ch = r.name; RN = random.Random(zlib.crc32((ch + E('SEED', '')).encode())); isl = ch == lead
            d = next((x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None)
            HW = d.dimensions.x * 810 / 1024 if d else .3
            cur = {}; hist = []; log = []; PK = {}
            for i, f in enumerate(frames):
                sc.frame_set(f)
                if any(o.name.startswith(ch + '_') and re.search(r'(_bodysit$|blegsS)', o.name) and vis(o, f) for o in O): log.append('%d:skip' % f); continue
                walker = any(o.name.startswith(ch + '_wleg') and vis(o, f) for o in O)   # AG T174 #3: walkers' free arms tuck at the side, no backward twigs
                R = cam.matrix_world.to_3x3(); cr = R @ Vector((1, 0, 0)); cu = R @ Vector((0, 1, 0)); cf = R @ Vector((0, 0, 1))   # cf points back to the lens
                C = (O.get(ch + '_lean') or r).matrix_world.translation
                props = {sd: [o.name.split('_hand_')[-1] for o in O if o.name.startswith(ch + '_h3' + sd + '_hand_') and o.type == 'MESH' and not o.name.endswith('_SHW')
                              and vis(o, f) and o.name.split('_hand_')[-1] not in ('open', 'point')] for sd in ('-1', '1')}
                # choose: one arm changes per keyframe
                want = dict(cur)
                if walker:
                    want = {sd: ('prop_waist' if props[sd] else 'tuck') for sd in ('-1', '1')}
                if not cur and not walker:
                    for sd in ('-1', '1'):
                        want[sd] = 'prop_waist' if props[sd] else RN.choice(LEAD_R if isl else LIST)
                    if want['-1'] == 'clasp' or want['1'] == 'clasp': want['-1'] = want['1'] = 'clasp'
                if not walker and i > 0 and RN.random() < (.8 if isl else .35):
                    sd = RN.choice(('-1', '1'))
                    if props[sd]: new = RN.choice(['prop_waist', 'prop_chest'])
                    elif isl: new = RN.choice(LEAD_G if cur.get('-1' if sd == '1' else '1') not in LEAD_G else LEAD_R)
                    else: new = RN.choice(LIST)
                    if new == 'clasp' or cur.get(sd) == 'clasp':   # clasp is a two-hand pose: both arms move together (counts as the one beat)
                        if new == 'clasp': want = {'-1': 'clasp', '1': 'clasp'}
                        else: want = {sd: new, ('-1' if sd == '1' else '1'): 'down'}
                    else: want[sd] = new
                    sig = tuple(sorted(want.items()))
                    if len(hist) >= 2 and hist[-1] == sig and hist[-2] == sig: want[sd] = RN.choice([p for p in (LEAD_G if isl else LIST) if p != want[sd] and p != 'clasp'])
                # AG T174: no symmetric arms (both down / both splayed / both up); a lead pairs a gesture with a hip anchor
                if not walker and want.get('-1') == want.get('1') and want.get('1') != 'clasp':
                    sd2 = RN.choice(('-1', '1'))
                    if not props[sd2]: want[sd2] = 'hip' if isl or want[sd2] != 'hip' else 'down'
                cur = want; hist.append(tuple(sorted(cur.items())))
                for sd in ('-1', '1'):
                    ap, h3, b3, b3b = (O.get(ch + n + sd) for n in ('_ap', '_h3', '_b3', '_b3b'))
                    if not (ap and h3): continue
                    s0 = ap.matrix_world.translation.copy()
                    out = 1.0 if (s0 - C).dot(cr) >= 0 else -1.0
                    hand, elb, opn, front = P[cur[sd]]
                    if hand is None:   # chin: under the face card centre, on the arm's own side
                        hpw = (d.matrix_world.translation if d else O[ch + '_hp'].matrix_world.translation)
                        hp_ = hpw - cu * (.42 * HW) + cr * out * (.10 * HW)
                    else:
                        hp_ = s0 + cr * (out * hand[0] * HW) + cu * (hand[1] * HW)
                    if cur[sd] == 'clasp':   # both hands meet just off the body centre line at belly height
                        hp_ = C + cu * ((s0 - C).dot(cu) - .70 * HW) + cr * (out * .07 * HW)
                    el = s0 + cr * (out * elb[0] * HW) + cu * (elb[1] * HW)
                    if cur[sd] == 'tuck':   # walker's free hand rests just in front of the belly near the centre line, elbow under the shoulder
                        hp_ = C + cu * ((s0 - C).dot(cu) - .68 * HW) + cr * (out * .12 * HW)
                        el = s0 + cu * (-.42 * HW) + cr * (out * .04 * HW)
                    if front: hp_ = hp_ + cf * (FRONT * HW); el = el + cf * (.5 * FRONT * HW)
                    for g in range(f - HOLD, f + HOLD + 1):
                        key_world(h3, g, hp_)
                        if b3: key_world(b3, g, s0.lerp(el, ELB))   # AG T174: crisp elbows, not rubber-hose C-arcs: both inner
                        if b3b: key_world(b3b, g, el.lerp(hp_, 1 - ELB))   # Bezier handles sit near the elbow
                    ho = O.get(ch + '_h3' + sd + '_hand_open'); hn = O.get(ch + '_h3' + sd + '_hand')
                    if ho and hn and not props[sd]:
                        for o, hidden in ((ho, not opn), (hn, opn)):
                            for tw in ('', '_SHW'):
                                oo = O.get(o.name + tw)
                                if oo: key_hide(oo, f - HOLD, hidden); key_hide(oo, f + HOLD + 1, hidden)
                ln = O.get(ch + '_lean')   # AG T174 / T147: Rick's standing talkers stay ~vertical (lean median 0): clamp roll at the key
                if ln:
                    sc.frame_set(f); r0 = ln.rotation_euler[1]; lim = math.radians(LEANMAX)
                    if abs(r0) > lim:
                        if not ln.animation_data: ln.animation_data_create()
                        if not ln.animation_data.action: ln.animation_data.action = bpy.data.actions.new(ln.name + 'Action')
                        fc = ln.animation_data.action.fcurves.find('rotation_euler', index=1) or ln.animation_data.action.fcurves.new('rotation_euler', index=1)
                        for g in range(f - HOLD, f + HOLD + 1): kins(fc, g, max(-lim, min(lim, r0)), 'CONSTANT')
                log.append('%d:%s/%s' % (f, cur['-1'], cur['1'])); PK[f] = [cur['-1'], cur['1']]
            pk = json.loads(sc.get('posekey', '{}')); pk[ch] = {str(f_): v for f_, v in PK.items()}; sc['posekey'] = json.dumps(pk)
            print('POSEKEY %s%s %s' % (ch, ' (lead)' if isl else '', ' '.join(log)))

def crispknee():   # AG T174 #1: Rick's walk legs bend at a crisp knee (two near-straight segments, #24 f745 / #07 f649), not a
    # rounded noodle: turn walkrig's quadratic legs (points hip, kc, ankle; curve passes the knee at its middle) into order-2
    # polylines through the knee itself = .5 kc + .25 (hip + ankle), on every key. CRISP=0 skips.
    n = 0
    for o in O:
        if o.type != 'CURVE' or not re.search(r'_wleg[+-]1$', o.name): continue
        if SHOTS and o.name.split('_')[0] not in SHOTS: continue
        sp = o.data.splines[0]
        if sp.order_u == 2 or len(sp.points) != 3: continue
        ad = o.data.animation_data; fcs = {}
        if ad and ad.action:
            for fc in ad.action.fcurves:
                m_ = re.match(r'splines\[0\]\.points\[(\d)\]\.co', fc.data_path)
                if m_: fcs[(int(m_.group(1)), fc.array_index)] = fc
        if (1, 0) in fcs:
            for ax in range(3):
                f1 = fcs[(1, ax)]; f0 = fcs.get((0, ax)); f2 = fcs.get((2, ax))
                for k in f1.keyframe_points:
                    t = k.co[0]; v0 = f0.evaluate(t) if f0 else sp.points[0].co[ax]; v2 = f2.evaluate(t) if f2 else sp.points[2].co[ax]
                    nv = .5 * k.co[1] + .25 * (v0 + v2); dv = nv - k.co[1]
                    k.co[1] = nv; k.handle_left[1] += dv; k.handle_right[1] += dv
        else:
            c = sp.points[1].co; c0 = sp.points[0].co; c2 = sp.points[2].co
            sp.points[1].co = tuple(.5 * c[i] + .25 * (c0[i] + c2[i]) for i in range(3)) + (1,)
        sp.order_u = 2; n += 1
    print('CRISPKNEE legs', n)
run()
if E('CRISP', '1') == '1': crispknee()
if ARMW != 1.0:   # keyframe-only look knob: Rick's arm ink reads ~1.5x our tube width in stills (INFERRED by eye vs Rick #23; Codex/AG to measure)
    for o in O:
        if o.type == 'CURVE' and re.search(r'_(n3|noodle)-?1$', o.name): o.data.bevel_depth *= ARMW
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('POSEKEY_OK', OUT)
