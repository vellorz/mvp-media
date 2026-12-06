# ===== rvk3 v3 (owner Dec 5 23:29Z: the Rick-clone style package is the standard for every video) =====
# Ports the v2 shot code to the round-7 rig without rewriting every shot:
#  - every character gets ARM3 rubber-hose arms (L.ARM3 + L.ARM3_ARC; armcheck must report 0 faults);
#  - the old card-arm key arm(ch, sx, f, deg) becomes a hand target (apose): a straight card of rest length rotated by deg
#    (+ = inward) puts the hand at (R sin deg, -R cos deg) from the shoulder; prop arms (books, songbook, paper, pen) hold the prop
#    in front of the chest instead of at the hip when the old key left them hanging;
#  - lib.combo (walks) keeps its body/legs/face channels; its card-arm poses are dropped and its arm swing becomes hand targets;
#  - lib.alive on every character at finish (asynchronous secondary motion, owner 18:14Z), standing listeners energetic, walkers
#    and seated characters gentle (alive's leg dip would fight the walk cycle / the seat).
L.ARM3 = True; L.ARM3_ARC = True
_HOLD = ('readbook', 'songbook', 'books', 'paperream', 'will', 'pen', 'quill')
def _prop_of(ch, sx):
    for k in ch['A'][sx]['cards']:
        if k.startswith('arm_') and not k.startswith('arm_pose_'): return k[4:]
    return None
def _deg_to_hand(ch, sx, deg):
    L0 = ch['arm3_L0']; R = 0.9 * L0; p = _prop_of(ch, sx)
    if p in _HOLD and deg < 40:   # hold the prop up in front of the chest (reading / showing), small lift with the old key's angle
        return 0.13 + 0.002 * max(0, deg), -0.30 * L0 / 0.47 + 0.003 * max(0, deg)
    if deg > 120:   # v4b (S06 "held up a stack of books": the hand went straight up behind the head disc, the arm line crossed the face):
        # a raised arm holds the hand OUT to the side above the shoulder, clear of the head (Rick 'up'/'wave' drawings)
        q_ = L0 / 0.469; return -0.30 * q_, (0.34 + 0.10 * min(1.0, (deg - 120) / 50.0)) * q_
    a = math.radians(deg); return R * math.sin(a), -R * math.cos(a)
_arm_card = arm
def arm(ch, sx, f, deg):
    if not ch.get('arm3'): return _arm_card(ch, sx, f, deg)
    hx, hz = _deg_to_hand(ch, sx, deg)
    ks = ch['A'][sx]['keys3']; ks[:] = [k for k in ks if k['f'] != f]   # last key on a frame wins (old krot semantics)
    # one root per burst of keys: rapid keys (page flicks every 4 f) made the auto root slide edge<->neck every key (armcheck ROOTJUMP);
    # a key within 14 f of the arm's previous key keeps that key's root; a prop-holding arm keeps one root throughout
    _key3(ch, sx, f, hx, hz, 'open' if deg > 90 else 'mitt')
def _key3(ch, sx, f, hx, hz, hand, root=None):
    A = ch['A'][sx]; p = _prop_of(ch, sx); lf, lu = A.get('_rk', (-99, None))
    u = root if root is not None else 0.55 if p in _HOLD else (lu if (f - lf) < 14 and lu is not None else L._u_for_hand(ch, hx, hz, sx)[0])
    A['_rk'] = (f, u)
    L.apose(ch, sx, f, hx, hz, hand=hand, root=u)
_combo_lib = combo
def combo(ch, f, name, side=1, face=None, frm=0, face2=None):
    if not ch.get('arm3'): return _combo_lib(ch, f, name, side=side, face=face, frm=frm, face2=face2)
    if name.startswith('walk') or name in ('jog', 'sprint'): ch['walk3q'] = True; ch['view'] = ch.get('view') or '3q'; ch['near'] = side
    keep = {sx: (list(ch['A'][sx]['sched']), ch['A'][sx].get('pose')) for sx in (-1, 1)}
    pc, ph = L._pose_card, L._piv_hold
    lastp = {}
    def _pc(ch_, sx_, key_): lastp[sx_] = key_[len('arm_pose_'):]
    def _ph(ch_, sx_, g_, deg_):
        p_ = lastp.pop(sx_, None)
        if p_ is not None and deg_ == 0:
            t_ = pose_target(ch_, p_)
            if t_ is not None:
                ks = ch_['A'][sx_]['keys3']; ks[:] = [k for k in ks if k['f'] != g_]
                _key3(ch_, sx_, g_, t_[0], t_[1], t_[2], t_[3] if len(t_) > 3 else None); return
        arm(ch_, sx_, g_, deg_)
    L._pose_card = _pc; L._piv_hold = _ph
    try: last = _combo_lib(ch, f, name, side=side, face=face, frm=frm, face2=face2)
    finally: L._pose_card, L._piv_hold = pc, ph
    for sx in (-1, 1): ch['A'][sx]['sched'][:] = keep[sx][0]; ch['A'][sx]['pose'] = keep[sx][1]
    return last
# combo arm pose -> ARM3 hand target (hx inward, hz up, metres from the torso-edge shoulder; adult arm ~0.47 m), hand card.
# Read from the pose drawings' intent and Rick's frames (wave 07, point 22, chin tap, akimbo, clap); INFERRED placements, labelled.
POSE3 = {'akimbo': (-0.04, -0.21, 'mitt'), 'clap_up_open': (0.10, -0.08, 'open', 0.85), 'clap_up': (0.19, -0.07, 'open', 0.85), 'cross': (0.27, -0.22, 'mitt', 1.0),
         'dip': (-0.12, -0.30, 'open'), 'up': (-0.12, 0.40, 'open'), 'belly': (0.12, -0.28, 'mitt'), 'reach': (-0.38, -0.08, 'open'),
         'shrug': (-0.24, -0.12, 'open'), 'point_out': (-0.42, 0.04, 'mitt'), 'swing': (-0.26, -0.34, 'mitt'), 'fling': (-0.30, 0.22, 'open'),
         'windup': (-0.16, 0.26, 'mitt'), 'throw': (-0.40, 0.10, 'open'), 'lift': (-0.10, -0.06, 'mitt'), 'chin_hi': (0.22, 0.20, 'mitt'),
         'chin_hi_tap': (0.22, 0.24, 'mitt'), 'palm': (-0.22, -0.15, 'open'), 'wave_a': (-0.26, 0.30, 'open'), 'wave_b': (-0.18, 0.37, 'open')}
def pose_target(ch, p):
    if p.endswith('_m') or p.endswith('_o'): p = p[:-2]
    q = ch['arm3_L0'] / 0.469   # kids: shorter arms
    if p in POSE3: t = POSE3[p]; return (t[0] * q, t[1] * q, t[2]) + tuple(t[3:])
    if len(p) == 6 and p[:2] == 'wa' and p[4] in 'nf' and p[5].isdigit():   # walk swing drawings (near/far arm, phase 0-7): contralateral swing
        ph_ = int(p[5]) * 2 * math.pi / {'st': 10, 'nm': 8, 'br': 6}.get(p[2:4], 8); amp = {'st': 0.08, 'nm': 0.12, 'br': 0.16}.get(p[2:4], 0.12)
        return amp * math.sin(ph_) * (1 if p[4] == 'n' else -1) * q, (-0.43 + 0.04 * abs(math.sin(ph_))) * q, 'mitt'
    for k in POSE3:
        if p.startswith(k): t = POSE3[k]; return (t[0] * q, t[1] * q, t[2]) + tuple(t[3:])
    print('POSE3_MISS', p); return None
def alive_all(chars):
    n = 0
    for ch in chars:
        if not ch.get('arm3') or ch.get('alive'): continue
        if ch.get('walk3q'):
            _pf = L.P_fidget; L.P_fidget = lambda c_: False
            try: L.alive(ch, energy=0.35, seed=n + 101)
            finally: L.P_fidget = _pf
        elif ch.get('seated'): L.alive(ch, listen=True, energy=0.45, seed=n + 101)
        else: L.alive(ch, listen=True, energy=0.9, seed=n + 101)
        if ch['arm3_L0'] < 0.9 * L.ARM3_L0:
            for sx in (-1, 1):
                ks = ch['A'][sx]['keys3']; ks[:] = [k for k in ks if not (k.get('ov') == 0.0 and k['hz'] > 0.15)]
        n += 1
    print('ALIVE chars', n)
