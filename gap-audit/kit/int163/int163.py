# G163 INTEGRATION TEST: one 8 s shot (240 f, 540x960, 30 fps) that uses every new Rick kit together, as a builder would.
# Beat mirrors Rick #02 14.24-22.15 (guard + prisoner in the teal prison corridor, "one strange rule ... 15 minutes ... stopwatch").
# Words: Rick's json3 onsets shifted to f0 = 14.24 s; the guard SAYS the line (talk mouths on ones) in our version.
#   python3 int163.py cards              -> plan (verbplan), speaker composite cards (facelife161 Composer over faces152),
#                                           listener cards (faces152 on organbuilder), stopwatch lift arm cards, tex farm
#   blender -b -P int163.py -- OUT [frames]   (ROUTE=cards env = builder's first try: whole cards + LF lipsync + patch_finish)
# Kits used: faces154/faces152 (cards), face161/facelife161 (plan_face, Composer, patch_finish), react147 (body reactions),
#   plan92/verbplan (word timing), air156 (prop/glint recipe, hands json), cam148/G148 (eased push shapes), G162/634 (camera per class).
import sys, os, json, math
G = '/root/g163'; FARM = G + '/farm/'; CTEX = G + '/ctex/'; ATEX = G + '/armtex/'; LTEX = G + '/tex_lis/'
KIT = '/root/mm/gap-audit/kit'
N = 240; F0 = 14.24
# ---------------------------------------------------------------- words (Rick #02 onsets, our line in the guard's mouth)
RW = [(14.24, 'Then,'), (14.6, 'I'), (14.76, 'give'), (14.96, 'them'), (15.2, 'one'), (15.48, 'strange'), (16.04, 'rule.'),
      (16.44, 'Every'), (16.72, 'prisoner'), (17.12, 'who'), (17.24, 'goes'), (17.52, 'in'), (17.8, 'comes'), (18.12, 'out'),
      (18.32, 'after'), (18.6, 'exactly'), (19.24, '15'), (19.72, 'minutes,'), (20.16, 'and'), (20.28, 'I'), (20.44, 'wait'),
      (20.68, 'at'), (20.8, 'the'), (20.88, 'door'), (21.16, 'with'), (21.28, 'a'), (21.36, 'stopwatch.')]
WORDS = [(t - F0, w) for t, w in RW]
ENDS = {'rule.': 16.36, 'minutes,': 20.10, 'stopwatch.': 21.95}   # sentence-final word ends (s, Rick audio)
def wf(w): return round(next(t for t, x in WORDS if x == w) * 30)
def talk_ranges():
    """speech ranges in frames from word onsets (word end = next onset, or ENDS); merged when the gap <= 4 f"""
    rs = []
    for i, (t, w) in enumerate(WORDS):
        e = (ENDS[w] - F0) if w in ENDS else WORDS[i + 1][0] if i + 1 < len(WORDS) else t + 0.3
        a, b = round(t * 30), round(e * 30) - 1
        if rs and a - rs[-1][1] <= 4 and not rs[-1][2]: rs[-1] = (rs[-1][0], b, w in ENDS)   # G163 fix: never merge across a sentence end
        else: rs.append((a, b, w in ENDS)); continue
    return [(a, b) for a, b, _ in rs]
def plan_actions():
    sys.path.insert(0, KIT + '/plan92'); import verbplan as VP
    return VP.plan(WORDS, [dict(cls='gesture', anchor='rule.'),       # finger up on 'rule.' (Rick #02 16.00, G142)
                           dict(cls='calm', anchor='minutes,'),       # stopwatch lift lands just before 'minutes' (G156 B: -1 f)
                           dict(cls='glint', anchor='minutes,')])     # glint on the prop noun
SW_N = 6   # stopwatch lift drawings (623: calm prop show rises in 5-6 f on ones)
def lift_path():
    """hand px from the shoulder (x out, z up): hang (136,-688) -> raise (377,426), arc out sideways then up, ease-out"""
    a0, r0 = math.atan2(136, 688), math.hypot(136, 688); a1, r1 = math.atan2(377, -426), math.hypot(377, 426)
    us = [0.0, 0.18, 0.42, 0.66, 0.84, 0.95, 1.0]
    return [(round((r0 + (r1 - r0) * u ** 1.5) * math.sin(a0 + (a1 - a0) * u), 1),
             round(-(r0 + (r1 - r0) * u ** 1.5) * math.cos(a0 + (a1 - a0) * u), 1)) for u in us]

# ---------------------------------------------------------------- speaker face plan (facelife161 on faces152 cards)
SPK_SWAPS = lambda: [(wf('strange'), 'smug', 'blink'), (wf('minutes,') + 2, 'smug_grin', 'pop')]
def spk_plan():
    sys.path[:0] = ['/root/cc/src', KIT + '/faces154', KIT + '/face161']
    import facelife161 as FL
    S = FL.plan_face(N, 'deadpan_tick', swaps=SPK_SWAPS(), seed=163, rate=0.68, close_up=True, talk=talk_ranges())
    return S, FL

def cards():
    from PIL import Image
    os.makedirs(CTEX, exist_ok=True); os.makedirs(ATEX, exist_ok=True); os.makedirs(LTEX, exist_ok=True)
    S, FL = spk_plan(); C = FL.Composer(CTEX)
    keys = [C.card(s) for s in S]
    # listener (organbuilder): faces152 applied to a second cast member (the kit defaults to teacher only)
    cast = FL.get_cast(); import faces152
    faces152.apply(cast, chars=('organbuilder',)) if 'deadpan_tick@F' not in cast.C['organbuilder']['faces'] else None
    for fk in ('deadpan_tick@F', 'deadpan_tick@R1', 'blink@F', 'blink@R1'):
        p = f'{LTEX}organbuilder_h_{fk}.png'
        if not os.path.exists(p): cast.head('organbuilder', fk).save(p)
    # stopwatch lift arm drawings (same IK + cast.pose_arm as air156/gen_arms156.py)
    sys.path.insert(0, KIT + '/air156'); U, Fa = 330, 372
    def ik(hx, hz, out=1):   # = air156/gen_arms156.ik (2-bone IK, elbow bows down)
        X, Y = hx, -hz; d = min(math.hypot(X, Y), U + Fa - 2); th = math.atan2(X, Y)
        c = (U * U + d * d - Fa * Fa) / (2 * U * d); al = math.acos(max(-1, min(1, c))); best = None
        for s_ in (1, -1):
            a = th + s_ * al; ex, ey = U * math.sin(a), U * math.cos(a); cc = math.atan2(X - ex, Y - ey)
            score = ey + 0.3 * ex * out
            if best is None or score > best[0]: best = (score, math.degrees(a), math.degrees(cc))
        return best[1], best[2]
    ns = dict(ik=ik)
    hands = {}
    for i, (hx, hz) in enumerate(lift_path()):
        nm = f'swl{i}'; a, cc = ns['ik'](hx, hz); cast.POSES[nm] = (round(a, 1), round(cc, 1))
        im = cast.pose_arm('teacher', nm); im.save(f'{ATEX}teacher_arm_pose_{nm}.png'); im.transpose(Image.FLIP_LEFT_RIGHT).save(f'{ATEX}teacher_arm_pose_{nm}_L.png')
        ex, ey = U * math.sin(math.radians(a)), U * math.cos(math.radians(a))
        hands[nm] = (round(ex + Fa * math.sin(math.radians(cc)), 1), round(-(ey + Fa * math.cos(math.radians(cc))), 1))
    for nm in ('point_up', 'raise', 'lift', 'hang'):
        a, cc = cast.POSES[nm]; hands[nm] = (round(U * math.sin(math.radians(a)) + Fa * math.sin(math.radians(cc)), 1), round(-(U * math.cos(math.radians(a)) + Fa * math.cos(math.radians(cc))), 1))
    json.dump(hands, open(ATEX + 'hands163.json', 'w'), indent=1)
    for nm in ('organbuilder_arm', 'organbuilder_armS'):   # G163 bug: the listener cast member has no mirrored left-arm cards
        p = f'{ATEX}{nm}_L.png'
        if not os.path.exists(f'/root/cc/tex/{nm}_L.png') and not os.path.exists(p):
            Image.open(f'/root/cc/tex/{nm}.png').transpose(Image.FLIP_LEFT_RIGHT).save(p)
    # texture farm: first source wins (never touches /root/cc/tex)
    os.makedirs(FARM, exist_ok=True)
    for d in (CTEX, LTEX, '/root/g161/tex/', '/root/g157/tex/', ATEX, '/root/g156/tex/', '/root/cc/tex/'):
        for fn in os.listdir(d):
            p = FARM + fn
            if not os.path.lexists(p): os.symlink(d + fn, p)
    json.dump(dict(keys=keys, stats=FL.stats(S), talk=talk_ranges(), plan=plan_actions(),
                   states=[dict(face=s['face'], mouth=s['mouth'], eyes=s['eyes']) for s in S]), open(G + '/plan163.json', 'w'), default=str, indent=0)
    return keys

if __name__ == '__main__' and 'bpy' not in sys.modules:
    keys = cards(); P = json.load(open(G + '/plan163.json'))
    print('CARDS', len(set(keys)), 'STATS', P['stats']); print('TALK', P['talk'])
    for e in P['plan']: print('PLAN', e)
    sys.exit(0)

# ================================================================ Blender scene
import bpy
ARGS = sys.argv[sys.argv.index('--') + 1:]; OUT = ARGS[0]; STILL = [int(a) for a in ARGS[1:] if a.isdigit()]
ROUTE = os.environ.get('ROUTE', 'comp')
sys.path[:0] = ['/root/cc/src', KIT + '/react147', KIT + '/face161', KIT + '/faces154']
import lib as L
L.TX = FARM                                     # set BEFORE LF.apply (it globs L.TX for _t talk cards)
import types
for _m in ('cv2', 'PIL', 'PIL.Image', 'PIL.ImageDraw', 'PIL.ImageFilter'):   # G163 bug 1: facelife161 imports cv2 + PIL at the top,
    if _m not in sys.modules:                                              # Blender's Python has neither; the blink hook needs neither
        try: __import__(_m)
        except ImportError: sys.modules[_m] = types.ModuleType(_m)
for _a in ('Image', 'ImageDraw', 'ImageFilter'): setattr(sys.modules['PIL'], _a, sys.modules['PIL.' + _a])
import lib_faces_patch as LF, react as RX, facelife161 as FL
LF.apply(L)                                     # 573-577
FL.patch_finish(L, rate=0.68)                   # G161 blink planner hook (must come AFTER LF.apply; see G163 doc)
P = json.load(open(G + '/plan163.json')); PL = {e['cls']: e for e in P['plan']}
HANDS = json.load(open(ATEX + 'hands163.json'))
SPEC = ['lid', 'flat', 'flat']
if ROUTE == 'comp':
    L.CI['teacher']['faces'] = {k: SPEC for k in sorted(set(P['keys']))}
else:   # builder's first try: whole faces152 cards, faces_rick talk via LF lipsync, blinks via patch_finish
    base = ['deadpan_tick', 'smug', 'smug_grin', 'talk_pursed', 'talk_o', 'talk_teeth', 'talk_lens', 'talk_D', 'blink']
    L.CI['teacher']['faces'] = {k + s + '@F': SPEC for k in base for s in ('', '_half', '_shut') if os.path.exists(f'{FARM}teacher_h_{k}{s}@F.png')}
L.CI['organbuilder']['faces'] = {k: SPEC for k in ('deadpan_tick@F', 'deadpan_tick@R1', 'blink@F', 'blink@R1')}

sc = L.init(N); sc.frame_start = 0; sc.frame_end = N - 1
cam, tg = L.cam('S', 35); cam.data.dof.use_dof = False; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
# ---------------------------------------------------------------- characters
SPX, LSX = 0.22, -0.48
ch = L.char('S0', 'teacher', 'S', (SPX, 0, 0), (0, N - 1), None, arms=('arm', 'arm'))
li = L.char('S1', 'organbuilder', 'S', (LSX, 0.25, 0), (0, N - 1), 'deadpan_tick@R1', arms=('arm', 'arm'))
ch['closeup'] = True; li['closeup'] = False
# speaker face
if ROUTE == 'comp':
    prev = None
    for f, k in enumerate(P['keys']):
        if k != prev: L.face(ch, f, k); prev = k
else:
    L.face(ch, 0, 'deadpan_tick@F')
    fs = wf('strange'); L.face(ch, fs - 1, 'deadpan_tick_half@F'); L.face(ch, fs, 'smug_shut@F'); L.face(ch, fs + 2, 'smug_half@F'); L.face(ch, fs + 3, 'smug@F')
    L.face(ch, wf('minutes,') + 2, 'smug_grin@F')
    ws = [(w, t, (WORDS[i + 1][0] if i + 1 < len(WORDS) else t + 0.3)) for i, (t, w) in enumerate(WORDS)]
    L.lipsync(ch, ws, 0, N - 1)                 # builder default call (TALK_ORDER) -> see doc bug 2
    if not ch.get('_talkframes'):
        L.lipsync(ch, ws, 0, N - 1, shapes=('deadpan_tick@F', 'talk_pursed@F', 'talk_o@F', 'talk_teeth@F', 'talk_lens@F', 'talk_D@F'), rest='deadpan_tick@F')
# listener: held look at the speaker, eye darts to the lens and back (G94/G110), blinks from patch_finish
for f, k in ((0, 'deadpan_tick@R1'), (96, 'deadpan_tick@F'), (124, 'deadpan_tick@R1'), (200, 'deadpan_tick@F')):
    L.face(li, f, k)
# ---------------------------------------------------------------- arms + body reactions
Q = L.ARM_PX * L.ARM_Q; ZC = (L.ARM_H / 2 - L.ARM_OFF - 40 * L.ARM_PX) * L.ARM_Q
G = PL['gesture']; K = PL['calm']; GL = PL['glint']
L.gesture(ch, 1, 0, 'swl0', inb=False)               # stopwatch hand hangs at the side from the cut
gk = G['key']; ret = wf('Every')
L.gesture(ch, -1, gk - 1, 'raise', inb=True)        # 623 energetic: in-between + pose, key on 'rule.' ('point_up' hides behind the head: G163 bug)
RX.react(L, ch, gk - 2, 3, 'raise_one', D=0.55, side=-1, hold_to=ret, back=3)
L.gesture(ch, -1, ret, 'hang', inb=True)            # returns on the next phrase in 2 f
lk = K['key']; l0 = lk - (SW_N - 1)
for i in range(1, SW_N + 1): L.gesture(ch, 1, l0 + i - 1, f'swl{i}', inb=False)
RX.react(L, ch, l0, SW_N, 'raise_one', D=0.55, side=1)
L.finish(ch); L.finish(li)
if os.environ.get('DEBUG'):
    print('LIFACES', li['faces']); print('SPFACES', [x for x in ch['faces'] if 'shut' in x[1] or 'half' in x[1] or 'blink' in x[1]][:60]); print('SPN', len(ch['faces']))
# ---------------------------------------------------------------- stopwatch on the hand (air156 recipe, hand table per card)
def hand_local(card, sx): hx, hz = HANDS[card]; return (sx * hx * Q, L.POSE_DY - 0.004, ZC + hz * Q)
pr = L.empty('sw_root', (0, 0, 0), ch['A'][1]['piv'])
for f in range(N):
    c = 'swl0' if f < l0 else f'swl{min(SW_N, f - l0 + 1)}'
    hl = hand_local(c, 1); pr.location = (hl[0] + 0.01, hl[1] - 0.012, hl[2] + 0.06); pr.keyframe_insert('location', frame=f)
L._const(pr)
def mat(n, rgb, rough=0.3, metal=0.0): return L.flat(n, rgb, rough, 0.0, metal)
SWS = 1.25   # v1: hero-scaled prop, dial ~0.5 head width (Rick #02 19.7)
rim = L.cyl('sw_rim', (0, 0, 0), 0.085 * SWS, 0.03 * SWS, mat('silver', (0.85, 0.86, 0.9), 0.18, 1.0), v=48, rot=(math.radians(90), 0, 0)); rim.parent = pr
dial = L.plane('sw_face', (0, 0, 0), 0.15 * SWS, 0.15 * SWS, L.card_mat('swface', FARM + 'stopwatch_face.png', emit=0.35)); dial.parent = pr; dial.location = (0, -0.0165 * SWS, 0)
crown = L.cyl('sw_crown', (0, 0, 0.10 * SWS), 0.02 * SWS, 0.03 * SWS, mat('silver', (0.85, 0.86, 0.9), 0.18, 1.0), v=16); crown.parent = pr
ring = L.cyl('sw_ring', (0, 0, 0.13 * SWS), 0.03 * SWS, 0.008 * SWS, mat('silver', (0.85, 0.86, 0.9), 0.18, 1.0), v=24, rot=(math.radians(90), 0, 0)); ring.parent = pr
gl = [GL['key'] + 1, GL['key'] + 2, GL['key'] + 3]    # glint +1..+3 f (G156)
cards_ = []
for k in range(3):
    s_ = 0.13 * SWS * (1.0, 0.8, 0.55)[k]
    o = L.plane(f'glint{k}', (0, 0, 0), s_, s_, L.card_mat(f'glintm{k}', FARM + f'fx_glint{k}.png', emit=2.0)); o.parent = pr; o.location = (0.05 * SWS, -0.03, 0.05 * SWS); o.visible_shadow = False; cards_.append(o)
for i, k in enumerate([1, 0, 2]): L.vis(cards_[k], [(gl[i], gl[i])])
# ---------------------------------------------------------------- set (Rick #02 corridor, from air156/t156prop.py bg_room_A)
def bg_room():
    w = bpy.data.materials.new('tile'); w.use_nodes = True; Nn = w.node_tree.nodes; Ll = w.node_tree.links; pb = Nn['Principled BSDF']; pb.inputs['Roughness'].default_value = 0.35
    tc = Nn.new('ShaderNodeTexCoord'); mp = Nn.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (math.radians(90), 0, 0); bt = Nn.new('ShaderNodeTexBrick'); bt.offset = 0.5
    bt.inputs['Color1'].default_value = (0.20, 0.62, 0.70, 1); bt.inputs['Color2'].default_value = (0.26, 0.70, 0.78, 1); bt.inputs['Mortar'].default_value = (0.06, 0.20, 0.26, 1)
    bt.inputs['Scale'].default_value = 1.0; bt.inputs['Mortar Size'].default_value = 0.012; bt.inputs['Brick Width'].default_value = 0.36; bt.inputs['Row Height'].default_value = 0.18
    Ll.new(tc.outputs['Object'], mp.inputs[0]); Ll.new(mp.outputs[0], bt.inputs['Vector']); Ll.new(bt.outputs['Color'], pb.inputs['Base Color'])
    L.box('wall', (0, 1.2, 1.6), (12, 0.1, 3.2), w, bv=0.0)
    L.box('wallhi', (0, 1.19, 2.6), (12, 0.1, 1.2), mat('paint', (0.30, 0.48, 0.55), 0.6), bv=0.0)
    L.box('trim', (0, 1.12, 1.32), (12, 0.06, 0.06), mat('trim', (0.08, 0.25, 0.32), 0.4), bv=0.01)
    L.box('door', (-0.55, 1.13, 1.0), (0.95, 0.06, 2.0), mat('pink', (0.92, 0.32, 0.62), 0.35), bv=0.01)
    L.box('doorwin', (-0.55, 1.09, 1.55), (0.4, 0.02, 0.22), mat('win', (0.95, 0.95, 1.0), 0.2), bv=0.005)
    for i in range(6): L.box(f'bar{i}', (-0.70 + 0.06 * i, 1.075, 1.55), (0.015, 0.02, 0.24), mat('bar', (0.2, 0.2, 0.22), 0.3, 1.0), bv=0.0)
    L.box('frame', (-0.55, 1.15, 1.0), (1.08, 0.04, 2.1), mat('frame', (0.12, 0.32, 0.40), 0.4), bv=0.01)
    L.box('ceil', (0, 0, 3.25), (12, 6, 0.1), mat('ceilm', (0.80, 0.82, 0.84), 0.8), bv=0.0)
    L.box('floor', (0, 0, -0.05), (12, 12, 0.1), mat('floorg', (0.78, 0.80, 0.82), 0.5), bv=0.0)
    L.box('yline', (0, -0.5, 0.001), (12, 0.08, 0.002), mat('yel', (0.95, 0.85, 0.1), 0.5), bv=0.0)
    for x in (-1.5, 1.5): L.box(f'lamp{x}', (x, 0.2, 3.1), (0.9, 0.25, 0.05), L.flat('lampm', (1, 1, 1), 0.5, 3.0), bv=0.0)
    w_ = bpy.data.worlds.new('w'); sc.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs['Color'].default_value = (0.6, 0.75, 0.8, 1); w_.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.7
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(50), 0, math.radians(-25))); s_ = bpy.context.object.data; s_.energy = 2.6; s_.use_shadow = True; s_.angle = math.radians(8)
bg_room()
# ---------------------------------------------------------------- camera (634: holds = slow push; prop show = eased push ~22 f landing on the noun)
hz = ch['top'] + 0.2535 * L.HS                    # speaker head centre height
C0 = ((-0.10, -1.40, 0.86), (-0.10, 0, 0.80))       # full-figure two-shot (Rick #02 14.9: guard full body, prisoner beside)
def solve_end():
    # the cards billboard to the camera: re-solve the end framing with the camera at its end spot (as t156prop.py)
    C1 = C0
    for it in range(3):
        cam.location = C1[0]; tg.location = C1[1]; sc.frame_set(K['key']); bpy.context.view_layer.update()
        pw = pr.matrix_world.translation.copy(); hw = ch['hp'].matrix_world.translation.copy()
        mx, mz = (pw.x * 0.80 + hw.x * 0.20), (pw.z * 0.85 + (hw.z + 0.2535 * L.HS) * 0.15)   # v1: aim at the PROP (Rick #02 19.7: dial centre-right, face cut at the left edge)
        C1 = ((mx, pw.y - 0.70, mz), (mx, pw.y, mz))   # ECU face + stopwatch (Rick #02 19.7)
    return C1
C1 = solve_end(); print('PUSH_END', C1)
PS = K['anchor_f'] - 22; PE = K['anchor_f']           # eased push f142..f164, lands ON 'minutes'
def ease(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
def u_at(f):
    if f < PS: return 0.10 * f / PS                    # slow push-in during the talk (G74 hold, ~+8 %)
    if f <= PE: return 0.10 + 0.90 * ease((f - PS) / 22.0)
    return 1.0 + 0.10 * (f - PE) / (N - 1 - PE)          # keeps creeping in after the land (G74)
for f in range(N):
    u = u_at(f)
    L.kloc(cam, f, tuple(C0[0][i] + (C1[0][i] - C0[0][i]) * u for i in range(3))); L.kloc(tg, f, tuple(C0[1][i] + (C1[1][i] - C0[1][i]) * u for i in range(3)))
L._const(cam); L._const(tg)
for o in bpy.data.objects:
    if o.type == 'MESH' and not o.name.startswith('sw_'): o['noink'] = 1
L.ink()
sc.camera = cam; r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', '4')); sc.cycles.device = 'CPU'; sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 1; r.use_persistent_data = True
r.resolution_x = 540; r.resolution_y = 960; sc.view_settings.view_transform = 'Standard'; r.fps = 30; r.image_settings.file_format = 'PNG'; r.use_motion_blur = False
if os.environ.get('SAVEBLEND'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['SAVEBLEND']); sys.exit(0)
if STILL:
    for f in STILL: sc.frame_set(f); r.filepath = f'{OUT}/s_{f:04d}.png'; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start = int(os.environ.get('FS', '0')); sc.frame_end = int(os.environ.get('FE', N - 1)); r.filepath = OUT + '/f_'; bpy.ops.render.render(animation=True)
