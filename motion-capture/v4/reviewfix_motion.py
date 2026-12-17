# reviewfix_motion.py (capture thread, Dec 16, owner v2 review): motion fixes that make hands and held props move as ONE thing,
# the Rick way (grip -> snap 4-6 f -> hold), run on an rvk7r/rvk7n blend AFTER all motion/set passes (after restage/restpost).
#   blender -b X.blend -P reviewfix_motion.py -- OUT.blend        env FIX=S09,S10,S17,S26,S15 (default all present)
# S09 lever (owner 18 s "pull not cohesive"): the knob swung down 552-560 while the printer's hand stayed in the air (up to .52 m off).
#     -> lever retimed Rick-style: grip, snap down 550->554 (cubic-out), hold to 560, snap up 560->563; printer h3-1 keyed ON the knob
#        every frame 538-562 (grip offset kept).
# S10 paper (owner 21 s "paper glitches into appearance"): the journal popped onto the press bed at 618 and, during the camera
#     pull-back 639-650, flipped from flat to upright in mid-air before the hand reached it (hand 17-28 cm away).
#     -> 613-618 the sheet slides out from the press (cubic-out, 5 f), the printer's hand goes onto the sheet's edge 630-639 (grip),
#        and from 639 the sheet rides the hand (rigid grip offset) while it snaps up to the held pose by 648 (Rick lift 6 f), so it is
#        never unheld in the air.
# Books (S17, S26: owner 38 s / 53 s "hands through the book"): see fix_books(): pushes the open book forward along the camera ray
#     until no mitten / arm-noodle sample point is behind its front face, keeps grips on the book edge.
import bpy, sys, os, json, math, re
from mathutils import Vector, Matrix, Quaternion
sc = bpy.context.scene; O = bpy.data.objects; E = os.environ.get
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = A[0] if A else None
FIX = [s for s in E('FIX', 'S09,S10,S15,S17,S26').split(',') if s]
LOG = []

def cubic_out(t): t = max(0., min(1., t)); return 1 - (1 - t) ** 3

def key_world_loc(o, f, wp):
    sc.frame_set(f)
    M = o.matrix_world.copy(); M.translation = wp
    o.matrix_world = M
    o.keyframe_insert('location', frame=f)

def key_world_mat(o, f, M):
    sc.frame_set(f)
    o.matrix_world = M
    o.keyframe_insert('location', frame=f)
    rm = o.rotation_mode
    if rm == 'QUATERNION': o.keyframe_insert('rotation_quaternion', frame=f)
    else: o.keyframe_insert('rotation_euler', frame=f)

def clear_keys(o, f0, f1, paths=('location', 'rotation_euler', 'rotation_quaternion')):
    ad = o.animation_data
    if not ad or not ad.action: return
    for fc in ad.action.fcurves:
        if fc.data_path in paths:
            for k in [k for k in fc.keyframe_points if f0 <= k.co[0] <= f1][::-1]: fc.keyframe_points.remove(k)

def sort_keys(o):
    ad = o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = 'LINEAR' if k.interpolation == 'BEZIER' else k.interpolation
            fc.update()

def register_snaps(spans):
    """sc['snaphold'] = {character: [snap frames]} (snaphold.py / beatpose.reg format; clipgate exempts JUMP at s-1..s+2).
    Keys may be object names (S09_printer_h3-1) or characters; spans [a, b] are expanded to every frame a..b."""
    cur = sc.get('snaphold')
    try: d = json.loads(cur) if isinstance(cur, str) else (dict(cur) if cur else {})
    except Exception: d = {}
    for k in list(d):                                  # repair any older [a, b] entries
        d[k] = sorted({int(x) for v in d[k] for x in (range(int(v[0]), int(v[1]) + 1) if isinstance(v, (list, tuple)) else [v])})
    for k, v in spans.items():
        m = re.match(r'(S\d+[a-z]?_[A-Za-z0-9]+)', k); ch = m.group(1) if m else k
        fr = {int(x) for sp in v for x in (range(int(sp[0]), int(sp[1]) + 1) if isinstance(sp, (list, tuple)) else [sp])}
        d[ch] = sorted(set(d.get(ch, [])) | fr)
    sc['snaphold'] = json.dumps(d)

def wp(o, f): sc.frame_set(f); return o.matrix_world.translation.copy()
def wm(o, f): sc.frame_set(f); return o.matrix_world.copy()

# ---------------- S09 lever ----------------
def fix_s09():
    pv, kn, h = O.get('G_leverpivot'), O.get('G_leverknob'), O.get('S09_printer_h3-1')
    if not (pv and kn and h): LOG.append('S09 skip (objects missing)'); return
    fcs = [fc for fc in pv.animation_data.action.fcurves if fc.data_path == 'rotation_euler']
    ang = max(abs(k.co[1]) for fc in fcs for k in fc.keyframe_points)
    axis = max(fcs, key=lambda fc: max(abs(k.co[1]) for k in fc.keyframe_points))
    sgn = 1 if max(k.co[1] for k in axis.keyframe_points) >= ang - 1e-6 else -1
    axis.update(); pin_sorted(h, 530, 588)
    for k in list(axis.keyframe_points)[::-1]:
        if 545 <= k.co[0] <= 570: axis.keyframe_points.remove(k)
    # Rick lever (AG T199): pull in 2 f, hold 6-10 f, release in 2-4 f, on ones, no smear
    # T206 (Rick #35 18.4-20.1 s vs our 18 s): ~5 f smooth pull, 6 f hold
    for f, v in ((550, 0.), (551, .10), (552, .35), (553, .65), (554, .90), (555, 1.), (561, 1.), (562, .60), (563, .20), (564, 0.)):
        set_key(axis, f, sgn * ang * v)
    axis.update()
    # hand rides the knob: grip offset measured where the hand first reaches it
    g0 = 540
    off = wp(h, g0) - wp(kn, g0)
    path = [(f, wp(kn, f) + off) for f in range(g0, 565)]
    clear_keys(h, g0, 564, ('location',))
    for f, p in path: key_world_loc(h, f, p)
    sort_keys(h)
    register_snaps({'S09_printer_h3-1': [[550, 555], [561, 564]]})
    LOG.append('S09 lever retimed 550-555 pull / hold 6 f / 561-564 release, hand keyed on knob 540-562 (offset %.3f m)' % off.length)

# ---------------- S10 paper ----------------
def fix_s10():
    j, h = O.get('G_journal'), O.get('S10_printer_h3-1')
    if not (j and h): LOG.append('S10 skip (objects missing)'); return
    pin_sorted(j, 582, 696); pin_sorted(h, 582, 696)
    bed = wm(j, 618); held = wm(j, 651)
    # (1) Rick machine output (AG T199): the whole rigid sheet slides out of the slot lip over ~10 f (SLIDE_F), never a pop-in
    SF = int(E('SLIDE_F', 10)); a0 = 618 - SF
    start = wp(j, a0 - 1)
    s_from = bed.translation + (start - bed.translation).normalized() * .35
    clear_keys(j, a0, 650)
    for f in range(a0, 619):
        M = bed.copy(); M.translation = s_from.lerp(bed.translation, cubic_out((f - a0) / SF)); key_world_mat(j, f, M)
    for f in range(619, 639): key_world_mat(j, f, bed)          # lies on the bed (insert)
    # (2) hand onto the sheet edge 630 -> 634 (snap), grip until 639
    # mitten over the sheet's NEAR EDGE (Rick hands_props_ink: never on the page face): the hand's side of the sheet, local x = +-half
    hl = bed.inverted() @ wp(h, 630); hx = .15 * (1 if hl.x >= 0 else -1)
    if j.type == 'MESH':
        bb = [Vector(b) for b in j.bound_box]; hx = (max(b.x for b in bb) if hl.x >= 0 else min(b.x for b in bb))
        hy = max(min(b.y for b in bb) * .6, min(max(b.y for b in bb) * .6, hl.y))
    else: hy = 0.
    near = bed @ Vector((hx, hy, 0.)); near.z = bed.translation.z + .01
    h0 = wp(h, 629)
    clear_keys(h, 630, 647, ('location',))
    for f in range(630, 640): key_world_loc(h, f, h0.lerp(near, cubic_out((f - 629) / 4)))
    hend = wp(h, 648)
    # (3) lift: hand snaps from the bed grip to its held position 639 -> 648; sheet follows it, rotating flat -> upright
    qa, qb = bed.to_quaternion(), held.to_quaternion()
    LF = int(E('LIFT_F', 3))                       # Rick: hand snap 2 f + short pull; the lift reads as a snap, not a 9 f slide
    for f in range(639, 649):
        t = cubic_out(min(1., (f - 639) / LF))
        hp = near.lerp(hend, t); key_world_loc(h, f, hp)
        rel_a = bed.translation - near; rel_b = held.translation - hend
        loc = hp + rel_a.lerp(rel_b, t)
        M = Matrix.Translation(loc) @ qa.slerp(qb, t).to_matrix().to_4x4() @ Matrix.Diagonal(bed.to_scale().to_4d())
        key_world_mat(j, f, M)
    for f in (649, 650): key_world_mat(j, f, held)
    sort_keys(h); sort_keys(j)
    o31 = O.get('S10_printer_h31')                     # free hand: 17 cm one-frame out-and-back spike at 678 (clipgate JUMP)
    if o31:
        pin_sorted(o31, 582, 696)
        for f in range(660, 694):
            p0, p1, p2 = wp(o31, f), wp(o31, f + 1), wp(o31, f + 2)
            if (p1 - p0).length > .10 and (p2 - p1).length > .10 and (p2 - p0).length < .5 * (p1 - p0).length:
                key_world_loc(o31, f + 1, p0.lerp(p2, .5)); sort_keys(o31)   # one-frame out-and-back spike = glitch, not a pose
                LOG.append('S10 free hand one-frame spike at %d removed (%.2f m out and back)' % (f + 1, (p1 - p0).length)); break
    cam = O.get('cam_S10')
    if cam and E('GRIPS', '1') == '1':                 # held pose (upstream heldprop) put the mitten mid-sheet: move it to the edge
        LOG.append('S10 sheet: ' + fix_grips('S10', j, 639 + LF, 696, cam, covers=[j], ch='S10_printer', hands=('_h3-1',)))
    register_snaps({'S10_printer_h3-1': [[630, 634], [639, 639 + LF]]})
    LOG.append('S10 sheet slides out %d-618,' % a0 + ' hand grips the near edge 630-639, lifts with the sheet in a %d f snap 639-%d, holds (no unheld flip)' % (LF, 639 + LF))

# ---------------- books S17 / S26 ----------------
def set_key(fc, x, v, interp='LINEAR'):
    """insert/replace a key; on v4 blends keyframe_points.insert can return None (locked group / odd flags): fall back to
    editing the existing key at that frame or adding one directly, so a pass never dies half-way through a character."""
    k = None
    try: k = fc.keyframe_points.insert(x, v, options={'REPLACE'})
    except Exception: k = None
    if k is None:
        k = next((kp for kp in fc.keyframe_points if abs(kp.co[0] - x) < 1e-3), None)
        if k is None:
            fc.keyframe_points.add(1); k = fc.keyframe_points[-1]; k.co = (x, v)
        k.co[1] = v; k.handle_left = (x - .3, v); k.handle_right = (x + .3, v)
    k.interpolation = interp
    return k

def pin_sorted(o, f0, f1, paths=('location', 'rotation_euler', 'rotation_quaternion', 'scale')):
    """v3 key arrays can be UNSORTED (FAST inserts upstream); Blender evaluates them as stored. Capture what renders now
    (modifiers muted), sort, and pin per frame over f0..f1 so later keyframe_insert calls land where they should."""
    ad = o.animation_data
    if not ad or not ad.action: return
    for fc in ad.action.fcurves:
        if fc.data_path not in paths: continue
        fr = [k.co[0] for k in fc.keyframe_points]
        if fr == sorted(fr): continue
        mm = [(m, m.mute) for m in fc.modifiers]
        for m, _ in mm: m.mute = True
        ev = {x: fc.evaluate(x) for x in range(f0 - 1, f1 + 2)}
        for m, mu in mm: m.mute = mu
        fc.update()
        for x, v in ev.items():
            set_key(fc, x, v)
        fc.update()

def fix_grips(S, hb, f0, f1, cam, covers=None, ch=None, hands=('_h31', '_h3-1')):
    """Rick (gap thread hands_props_ink, 12 held-prop moments): mittens grip only the prop's OUTER side edges, overlapping it by at
    most half a dot; the arm line never crosses the prop face (draw order body, arm, prop, hand). Ours had both mitten dots in the
    middle of the pages. Per visible frame: each hand goes to the book's outer edge on its own side (screen), at GRIP_Y of the
    book height below its centre, in front of the book by HAND_GAP; its elbow (b3) moves just outside the same edge, behind the
    book. Eased EASE f from the original at visibility changes."""
    ch = ch or hb.name[5:]; HG = float(E('HAND_GAP', .02)); GY = float(E('GRIP_Y', .10)); EZ = int(E('EASE', 3))
    covers = covers or [c for c in hb.children if c.type == 'MESH' and c.name.startswith('cover')]
    parts = {k: O.get(ch + k) for k in tuple(hands) + tuple('_b3' + x[3:] for x in hands)}
    if not covers or not all(parts.get(x) for x in hands): return 'no covers/hands'
    for o in parts.values():
        if o: pin_sorted(o, f0, f1)
    Ci = None; plan = {}
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        if not any(c.visible_get() for c in covers): continue
        Mc = cam.matrix_world; Ci = Mc.inverted()
        pts = [Ci @ (c.matrix_world @ Vector(b)) for c in covers for b in c.bound_box]
        sx = [p.x / -p.z for p in pts]; sy = [p.y / -p.z for p in pts]; dfront = min(-p.z for p in pts)
        xl, xr, yb, yt = min(sx), max(sx), min(sy), max(sy); ym = (yb + yt) / 2 - GY * (yt - yb); w = xr - xl
        cur = {k: (Ci @ o.matrix_world.translation) for k, o in parts.items() if o}
        if len(hands) == 2:
            right, left = ('_h31', '_h3-1') if (cur['_h31'].x / -cur['_h31'].z) >= (cur['_h3-1'].x / -cur['_h3-1'].z) else ('_h3-1', '_h31')
            sides = ((right, xr, 1), (left, xl, -1))
        else:                                          # one-hand hold: the edge on the side of that arm's shoulder
            hk = hands[0]; ap = O.get(ch + '_ap' + hk[3:]); sp = Ci @ (ap.matrix_world.translation if ap else parts[hk].matrix_world.translation)
            sxp = sp.x / -sp.z; sides = ((hk, xr, 1),) if abs(sxp - xr) <= abs(sxp - xl) else ((hk, xl, -1),)
            hy = cur[hk].y / -cur[hk].z; ym = max(yb + .15 * (yt - yb), min(yt - .15 * (yt - yb), hy))
        tgt = {}
        for hk, xe, sgn in sides:
            d = dfront - HG
            tgt[hk] = Mc @ Vector((xe * d, ym * d, -d))
            bk = '_b3' + hk[3:]
            if parts.get(bk):
                cb = cur[bk]; db = -cb.z; bx = cb.x / db
                if (bx - xe) * sgn < .06 * w:                    # elbow on or over the book face -> just outside the edge
                    bx = xe + sgn * .06 * w
                tgt[bk] = Mc @ Vector((bx * db, cb.y, -db))
        plan[f] = tgt
    if not plan: return 'not visible'
    fr = sorted(plan)
    for k, o in parts.items():
        if not o: continue
        orig = {}
        for f in range(f0, f1 + 1): sc.frame_set(f); orig[f] = o.matrix_world.translation.copy()
        for f in range(f0, f1 + 1):
            if f in plan and k in plan[f]:
                dist = min(abs(f - g) for g in range(f0, f1 + 1) if g not in plan) if len(plan) < f1 - f0 + 1 else 99
                t = min(1., dist / max(EZ, 1)) if dist < 99 else 1.
                p = orig[f].lerp(plan[f][k], cubic_out(t))
            else: p = orig[f]
            key_world_loc(o, f, p)
        sort_keys(o)
    return 'grips on the outer edges %d frames' % len(plan)

def fix_books(S):
    """hands in front of the book, arm noodles behind it -> the arms read as going THROUGH the book face. Rick: the book is held
    in front of the body, mittens over its edges. Move each HELD_<S>_* book along the camera ray so its centre sits just behind
    the front-most mitten (HAND_GAP) and in front of every arm-noodle point (ARM_GAP), scale-compensated so its size on screen
    does not change. Hands and grips stay where heldprop keyed them."""
    cam = O.get('cam_' + S); SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in sc['shots'].items()}
    if not cam or S not in SH: LOG.append(S + ' books skip (no cam/shot)'); return
    f0, f1 = SH[S]; HG, AG = float(E('HAND_GAP', .02)), float(E('ARM_GAP', .02))
    books = [o for o in O if o.name.startswith('HELD_' + S + '_')]
    if not books: LOG.append(S + ' books: none'); return
    for hb in books:
        pin_sorted(hb, f0, f1)
        ch = hb.name[5:]
        hands = [O[ch + s] for s in ('_h31', '_h3-1') if ch + s in O]
        curves = [O[ch + s] for s in ('_n31', '_n3-1', '_noodle1', '_noodle-1') if ch + s in O and O[ch + s].type == 'CURVE']
        plan = []; moved = 0
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            if not any(c.visible_get() for c in hb.children): plan.append((f, hb.matrix_world.copy(), False)); continue
            cp = cam.matrix_world.translation.copy(); M = hb.matrix_world.copy(); bc = M.translation.copy(); db = (bc - cp).length
            hd = [(h.matrix_world.translation - cp).length for h in hands]
            ad = [(c.matrix_world @ Vector(p.co[:3]) - cp).length for c in curves for sp in c.data.splines
                  for p in (sp.bezier_points if sp.type == 'BEZIER' else sp.points)]
            if not hd: plan.append((f, M, False)); continue
            want = max(hd) + HG
            if ad: want = min(want, min(ad) - AG)
            if want >= db - .005: plan.append((f, M, False)); continue     # already in front of the arms
            nb = cp + (bc - cp).normalized() * want
            Mn = M.copy(); Mn.translation = nb
            Mn = Matrix.Translation(nb) @ M.to_quaternion().to_matrix().to_4x4() @ Matrix.Diagonal((M.to_scale() * (want / db)).to_4d())
            plan.append((f, Mn, True)); moved += 1
        if not moved:
            LOG.append('%s %s: already clear' % (S, hb.name))
            if E('GRIPS', '1') == '1': LOG.append('%s %s: %s' % (S, hb.name, fix_grips(S, hb, f0, f1, cam)))
            continue
        clear_keys(hb, f0, f1)
        for f, Mk, _ in plan:      # original matrices were captured BEFORE the keys were cleared
            key_world_mat(hb, f, Mk); hb.keyframe_insert('scale', frame=f)
        sort_keys(hb)
        LOG.append('%s %s: moved in front of the arms on %d/%d frames' % (S, hb.name, moved, f1 - f0 + 1))
        if E('GRIPS', '1') == '1': LOG.append('%s %s: %s' % (S, hb.name, fix_grips(S, hb, f0, f1, cam)))

_PROPS = None
def held_during(ch, a, b):
    """True if a prop that moves during a-1..b sits within .2 m of one of ch's hands at a-1 (a carried stamp, book, sheet):
    retiming the hand alone would tear it off the prop (S21 stamp)."""
    global _PROPS
    if _PROPS is None:
        _PROPS = [o for o in O if o.animation_data and o.animation_data.action and o.type in ('MESH', 'EMPTY')
                  and not re.match(r'S\d+[a-z]?_', o.name) and not o.name.startswith(('cam_', 'CS_'))
                  and (o.type == 'EMPTY' or max(o.dimensions) < 1.2)]
    hands = [O[ch + k] for k in ('_h31', '_h3-1') if ch + k in O]
    if not hands: return False
    for g in (a - 1, b, b + 2):                         # carried at the start, grabbed at the end, or picked up right after
        sc.frame_set(g); h0 = [h.matrix_world.translation.copy() for h in hands]
        near = [p for p in _PROPS if min((p.matrix_world.translation - x).length for x in h0) < .2]
        if not near: continue
        sc.frame_set(a - 1); p0 = [p.matrix_world.translation.copy() for p in near]; sc.frame_set(b + 4)
        if any((p.matrix_world.translation - q).length > .02 for p, q in zip(near, p0)): return True
    return False

PATHS_HS = ('location', 'rotation_euler', 'rotation_quaternion', 'delta_location', 'delta_rotation_euler')
def fix_holdsnap(S):
    """Owner 32 s note (S15 kids 'trying to get the hang of Rick'): the CALM beats drift. Hands and elbows slide 1-1.5 cm EVERY frame
    for 7-27 frames (kid 946-973, girl 948-975, teen 977-983) and a few 35-49 cm limb swaps land in ONE frame. Rick (T187/T188,
    holdsnap 17 spans): bodies HOLD, limbs SNAP in 2-4 f with a cubic-out ease, no slow slides, no anticipation.
    Per character, motion runs are found from the world travel of hands/elbows/head/body; a run longer than DRIFT_F frames with
    more than DRIFT_M travel becomes snap (SNAP_F frames, cubic out, starting on the beat's first frame) + hold at the run's end pose.
    A one-frame jump over JUMP_M becomes a 2-frame snap (70 %% / 100 %%). All channels of the character (incl. shadow twins, arm
    pivots, lean, head) get the same timing, so head/torso/arms stay together."""
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in sc['shots'].items()}
    if S not in SH: LOG.append(S + ' holdsnap skip'); return
    s0, s1 = SH[S]
    w0, w1 = [int(x) for x in E('HS_WIN_' + S, '%d,%d' % (SH[S][0] + 2, SH[S][1] - 2)).split(',')]
    WALK_M = float(E('WALK_M', .25)); IDLE0 = E('IDLE0', '1') == '1'; DRY = E('DRY', '0') == '1'
    MT, DF, DM, JM = float(E('MOVE_T', .006)), int(E('DRIFT_F', 6)), float(E('DRIFT_M', .06)), float(E('JUMP_M', .15))
    chars = sorted({o.name[:len(S) + 1] + o.name[len(S) + 1:].split('_')[0] for o in O
                    if o.name.startswith(S + '_') and o.name.endswith('_h31') and not o.name.endswith('_SHW')})
    chars = [c for c in chars if (c + '_h31') in O]
    spans = {}; info = {}
    for ch in chars:
        meas = [O[ch + p] for p in ('_h31', '_h3-1', '_b31', '_b3-1', '_hp', '_whole') if ch + p in O]
        P = {}
        for f in range(w0 - 1, w1 + 2):
            sc.frame_set(f); P[f] = [o.matrix_world.translation.copy() for o in meas]
        m = {f: max((a - b).length for a, b in zip(P[f], P[f - 1])) for f in range(w0, w1 + 2)}
        runs, f = [], w0
        while f <= w1:
            if m[f] > MT:
                a = f
                while f + 1 <= w1 and m[f + 1] > MT: f += 1
                runs.append((a, f))
            f += 1
        moves = []                                     # split runs at accents (a frame > 2.5x the run median)
        for a, b in runs:
            vals = sorted(m[x] for x in range(a, b + 1)); med = vals[len(vals) // 2]; cur = a
            for x in range(a + 1, b + 1):
                if m[x] > 2.5 * med and m[x] > 3 * MT and x - 1 >= cur: moves.append((cur, x - 1)); cur = x
                elif m[x - 1] > 2.5 * med and m[x - 1] > 3 * MT and x - 1 >= cur: moves.append((cur, x - 1)); cur = x
            moves.append((cur, b))
        plan = {}; ends = []                           # plan: frame -> (pose a, pose b, t); ends: (onset, end of move)
        for a, b in moves:
            L = b - a + 1
            trav = max((P[b][i] - P[a - 1][i]).length for i in range(len(meas)))
            wi = [i for i, o in enumerate(meas) if o.name.endswith('_whole')]
            rtr = max([(P[b][i] - P[a - 1][i]).length for i in wi] + [0.])
            if rtr > WALK_M: continue                   # whole-body travel = a walk: Rick interpolates walks, leave it
            if held_during(ch, a, b): LOG.append('%s %s %d-%d: hand carries a prop, left alone' % (S, ch, a, b)); continue
            if L >= DF and trav > DM:
                sn = 3 if trav < .30 else 4
                for x in range(a, b + 1): plan[x] = (a - 1, b, cubic_out((x - a + 1) / sn))
                spans.setdefault(ch, []).append([a, min(b, a + sn - 1)]); ends.append((a, a + sn - 1, trav))
            elif L == 1 and trav > JM and m.get(a + 1, 0) <= MT:
                plan[a] = (a - 1, a, .70); spans.setdefault(ch, []).append([a, a + 1]); ends.append((a, a + 1, trav))
            elif trav > .03: ends.append((a, b, trav))
        ev_ = []                                       # moves 0-2 f apart are one action for staggering
        for e in sorted(ends):
            if ev_ and e[0] <= ev_[-1][1] + 2: ev_[-1] = (ev_[-1][0], max(ev_[-1][1], e[1]), ev_[-1][2] + e[2])
            else: ev_.append(e)
        info[ch] = (plan, ev_)
        if DRY:
            for a_, b_ in moves:
                L = b_ - a_ + 1; tr = max((P[b_][i] - P[a_ - 1][i]).length for i in range(len(meas)))
                wi = [i for i, o in enumerate(meas) if o.name.endswith('_whole')]
                rt = max([(P[b_][i] - P[a_ - 1][i]).length for i in wi] + [0.])
                if L >= DF and tr > DM: print('HSPROBE %s %s %s %d-%d %d f %.2f m root %.2f' % ('WALK ' if rt > .25 else 'DRIFT', S, ch, a_, b_, L, tr, rt))
                elif L == 1 and tr > JM: print('HSPROBE POP %s %s %d %.2f m' % (S, ch, a_, tr))
    # Rick ensemble (AG T206 #06, Codex T201 #34/#35): one character acts, the others react 2-3 f LATER, never on the same frame.
    # A move whose onset lands within STAG-1 f after another character's onset is delayed to onset+STAG; the delay is absorbed by
    # the hold that follows it (needs a hold >= delay + 2 f, else the move is left alone).
    if DRY: return
    # Rick kids (AG T222, #06/#13/#18): body reactions staggered 4-16 f, at most 1/3 of a group moving at once. The delay is drawn
    # per reaction from STAG_MIN..STAG_MAX (seeded by shot + character + onset), so it never repeats as a fixed pattern.
    import random
    SMIN, SMAX = int(E('STAG_MIN', 4)), int(E('STAG_MAX', 8)); warp = {ch: {} for ch in chars}; acc = []
    for on, ch, end in sorted((e[0], ch, e[1]) for ch in chars for e in info[ch][1]):
        STAG = random.Random('%s|%s|%d' % (S, ch, on)).randint(SMIN, SMAX) if SMAX > 0 else 0
        prev = [o for o, c in acc if c != ch and 0 <= on - o < STAG]
        if prev and STAG > 0:
            D = max(prev) + STAG - on
            nxt = min([e[0] for e in info[ch][1] if e[0] > end] + [w1 + 1])
            if nxt - end - 1 >= D + 2:
                for x in range(on, nxt):
                    if x - on < D: warp[ch][x] = on - 1                 # still holding the previous pose
                    elif x <= end + D: warp[ch][x] = x - D              # the move, D frames late
                    else: warp[ch][x] = x if x >= end + 2 * D + 1 else end  # back in sync inside the hold
                spans.setdefault(ch, []).append([on + D, end + D]); on = on + D
                LOG.append('%s %s: onset %d delayed %d f (react after another character)' % (S, ch, on - D, D))
        acc.append((on, ch))
    for ch in chars:
        plan = info[ch][0]; wp_ = warp[ch]
        frames = set(plan) | set(wp_)
        if not frames: LOG.append('%s %s: already hold/snap' % (S, ch)); continue
        objs = [o for o in O if o.name.startswith(ch + '_') and o.animation_data and o.animation_data.action and '_hand' not in o.name]
        if ch in O and O[ch].animation_data and O[ch].animation_data.action: objs.append(O[ch])
        nfc = 0; done = set()
        for o in objs:
            for fc in o.animation_data.action.fcurves:
                if fc.data_path not in PATHS_HS or fc.as_pointer() in done: continue
                done.add(fc.as_pointer())                    # shadow twins share the action: process each curve once
                # the v3 key arrays are UNSORTED (earlier passes used FAST inserts): Blender evaluates them as they are, so first
                # capture what renders now for every frame of the shot, then sort and pin it per frame, changing only planned frames
                mm = [(md, md.mute) for md in fc.modifiers]      # head NOISE/FNGENERATOR stay on top: pin the keyed base only
                for md, _ in mm: md.mute = True
                ev = {x: fc.evaluate(x) for x in range(s0 - 1, s1 + 2)}
                for md, mu in mm: md.mute = mu
                if IDLE0:                                        # Rick background figures: zero idle bounce (T206: 0 px / 12 f)
                    for md in fc.modifiers:
                        if md.type == 'NOISE': md.mute = True
                V = lambda y: (ev[plan[y][0]] + (ev[plan[y][1]] - ev[plan[y][0]]) * plan[y][2]) if y in plan else ev[y]
                new = {x: V(wp_.get(x, x)) for x in frames}
                fc.update()
                for x in range(s0 - 1, s1 + 2):
                    set_key(fc, x, new.get(x, ev[x]))
                fc.update(); nfc += 1
        LOG.append('%s %s: snaps %s (%d curves)' % (S, ch, spans.get(ch, []), nfc))
    if spans: register_snaps(spans)


if E('PROBE_ALL', '0') == '1':                      # Thursday research: list Rick-breaking drifts/pops in every shot, change nothing
    os.environ['DRY'] = '1'; _sh = sc['shots']; _sh = json.loads(_sh) if isinstance(_sh, str) else dict(_sh)
    for _S in sorted(_sh):
        try: fix_holdsnap(_S)
        except Exception as e: print('HSPROBE ERROR', _S, repr(e))
    FIX = []; OUT = None
for S, fn in (('S09', fix_s09), ('S10', fix_s10), ('S17', lambda: fix_books('S17')), ('S25', lambda: fix_books('S25')), ('S26', lambda: fix_books('S26')), ('S15', lambda: fix_holdsnap('S15'))) + tuple((x, (lambda x=x: fix_holdsnap(x))) for x in E('HOLDSNAP', '').split(',') if x and x != 'S15'):
    if S in FIX or S in E('HOLDSNAP', '').split(','):
        try: fn()
        except Exception as e: LOG.append('%s ERROR %r' % (S, e))
for l in LOG: print('REVIEWFIX', l)
if OUT: bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=False); print('REVIEWFIX saved', OUT)
