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
import bpy, sys, os, json, math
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
    cur = sc.get('snaphold')
    try: d = json.loads(cur) if isinstance(cur, str) else (dict(cur) if cur else {})
    except Exception: d = {}
    for k, v in spans.items(): d.setdefault(k, []); d[k] = list(d[k]) + [list(x) for x in v]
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
    for k in list(axis.keyframe_points)[::-1]:
        if 545 <= k.co[0] <= 570: axis.keyframe_points.remove(k)
    for f, v in ((550, 0.), (552, .55), (553, .85), (554, 1.), (560, 1.), (561, .7), (562, .25), (563, 0.)):
        k = axis.keyframe_points.insert(f, sgn * ang * v); k.interpolation = 'LINEAR'
    axis.update()
    # hand rides the knob: grip offset measured where the hand first reaches it
    g0 = 540
    off = wp(h, g0) - wp(kn, g0)
    path = [(f, wp(kn, f) + off) for f in range(g0, 563)]
    clear_keys(h, g0, 562, ('location',))
    for f, p in path: key_world_loc(h, f, p)
    sort_keys(h)
    register_snaps({'S09_printer_h3-1': [[550, 554], [560, 563]]})
    LOG.append('S09 lever retimed 550-554 snap / hold / 560-563 snap, hand keyed on knob 540-562 (offset %.3f m)' % off.length)

# ---------------- S10 paper ----------------
def fix_s10():
    j, h = O.get('G_journal'), O.get('S10_printer_h3-1')
    if not (j and h): LOG.append('S10 skip (objects missing)'); return
    bed = wm(j, 618); held = wm(j, 651)
    # (1) slide out of the press 613 -> 618 instead of popping in at 618
    start = wp(j, 612)
    s_from = bed.translation + (start - bed.translation).normalized() * .35
    clear_keys(j, 613, 650)
    for f in range(613, 619):
        M = bed.copy(); M.translation = s_from.lerp(bed.translation, cubic_out((f - 613) / 5)); key_world_mat(j, f, M)
    for f in range(619, 639): key_world_mat(j, f, bed)          # lies on the bed (insert)
    # (2) hand onto the sheet edge 630 -> 634 (snap), grip until 639
    near = bed.translation + (wp(h, 630) - bed.translation).normalized() * .10
    near.z = bed.translation.z + .01
    h0 = wp(h, 629)
    clear_keys(h, 630, 647, ('location',))
    for f in range(630, 640): key_world_loc(h, f, h0.lerp(near, cubic_out((f - 629) / 4)))
    hend = wp(h, 648)
    # (3) lift: hand snaps from the bed grip to its held position 639 -> 648; sheet follows it, rotating flat -> upright
    qa, qb = bed.to_quaternion(), held.to_quaternion()
    for f in range(639, 649):
        t = cubic_out((f - 639) / 9)
        hp = near.lerp(hend, t); key_world_loc(h, f, hp)
        rel_a = bed.translation - near; rel_b = held.translation - hend
        loc = hp + rel_a.lerp(rel_b, t)
        M = Matrix.Translation(loc) @ qa.slerp(qb, t).to_matrix().to_4x4() @ Matrix.Diagonal(bed.to_scale().to_4d())
        key_world_mat(j, f, M)
    for f in (649, 650): key_world_mat(j, f, held)
    sort_keys(h); sort_keys(j)
    register_snaps({'S10_printer_h3-1': [[630, 634], [639, 648]]})
    LOG.append('S10 sheet slides out 613-618, hand grips 630-639, lifts with sheet 639-648 (no unheld flip)')

# ---------------- books S17 / S26 ----------------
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
        if not moved: LOG.append('%s %s: already clear' % (S, hb.name)); continue
        clear_keys(hb, f0, f1)
        for f, Mk, _ in plan:      # original matrices were captured BEFORE the keys were cleared
            key_world_mat(hb, f, Mk); hb.keyframe_insert('scale', frame=f)
        sort_keys(hb)
        LOG.append('%s %s: moved in front of the arms on %d/%d frames' % (S, hb.name, moved, f1 - f0 + 1))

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
    MT, DF, DM, JM = float(E('MOVE_T', .006)), int(E('DRIFT_F', 6)), float(E('DRIFT_M', .06)), float(E('JUMP_M', .15))
    chars = sorted({o.name[:len(S) + 1] + o.name[len(S) + 1:].split('_')[0] for o in O
                    if o.name.startswith(S + '_') and o.name.endswith('_h31') and not o.name.endswith('_SHW')})
    chars = [c for c in chars if (c + '_h31') in O]
    spans = {}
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
        plan = []                                      # (frame, t-weights dict) per modified frame
        for a, b in moves:
            L = b - a + 1
            trav = max((P[b][i] - P[a - 1][i]).length for i in range(len(meas)))
            if L >= DF and trav > DM:
                sn = 3 if trav < .30 else 4
                for x in range(a, b + 1):
                    plan.append((x, a - 1, b, cubic_out((x - a + 1) / sn)))
                spans.setdefault(ch, []).append([a, min(b, a + sn - 1)])
            elif L == 1 and trav > JM and m.get(a + 1, 0) <= MT:
                plan.append((a, a - 1, a, .70)); spans.setdefault(ch, []).append([a, a + 1])
        if not plan: LOG.append('%s %s: already hold/snap' % (S, ch)); continue
        objs = [o for o in O if o.name.startswith(ch + '_') and o.animation_data and o.animation_data.action and '_hand' not in o.name]
        if ch in O and O[ch].animation_data and O[ch].animation_data.action: objs.append(O[ch])
        nfc = 0
        for o in objs:
            for fc in o.animation_data.action.fcurves:
                if fc.data_path not in PATHS_HS: continue
                # the v3 key arrays are UNSORTED (earlier passes used FAST inserts): Blender evaluates them as they are, so first
                # capture what renders now for every frame of the shot, then sort and pin it per frame, changing only the plan frames
                mm = [(md, md.mute) for md in fc.modifiers]          # head NOISE/FNGENERATOR stay on top: pin the keyed base only
                for md, _ in mm: md.mute = True
                ev = {x: fc.evaluate(x) for x in range(s0 - 1, s1 + 2)}
                for md, mu in mm: md.mute = mu
                new = {x: ev[pa] + (ev[pb] - ev[pa]) * t for x, pa, pb, t in plan}
                fc.update()
                for x in range(s0 - 1, s1 + 2):
                    k = fc.keyframe_points.insert(x, new.get(x, ev[x]), options={'REPLACE'}); k.interpolation = 'LINEAR'
                fc.update(); nfc += 1
        LOG.append('%s %s: %d drift/jump moves -> snap+hold %s (%d curves)' % (S, ch, len(spans.get(ch, [])), spans.get(ch, []), nfc))
    if spans: register_snaps(spans)


for S, fn in (('S09', fix_s09), ('S10', fix_s10), ('S17', lambda: fix_books('S17')), ('S25', lambda: fix_books('S25')), ('S26', lambda: fix_books('S26')), ('S15', lambda: fix_holdsnap('S15'))):
    if S in FIX:
        try: fn()
        except Exception as e: LOG.append('%s ERROR %r' % (S, e))
for l in LOG: print('REVIEWFIX', l)
if OUT: bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=False); print('REVIEWFIX saved', OUT)
