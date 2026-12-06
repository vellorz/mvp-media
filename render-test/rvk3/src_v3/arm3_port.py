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
    a = math.radians(deg); return R * math.sin(a), -R * math.cos(a)
_arm_card = arm
def arm(ch, sx, f, deg):
    if not ch.get('arm3'): return _arm_card(ch, sx, f, deg)
    hx, hz = _deg_to_hand(ch, sx, deg)
    ks = ch['A'][sx]['keys3']; ks[:] = [k for k in ks if k['f'] != f]   # last key on a frame wins (old krot semantics)
    # one root per burst of keys: rapid keys (page flicks every 4 f) made the auto root slide edge<->neck every key (armcheck ROOTJUMP);
    # a key within 14 f of the arm's previous key keeps that key's root; a prop-holding arm keeps one root throughout
    A = ch['A'][sx]; p = _prop_of(ch, sx); lf, lu = A.get('_rk', (-99, None))
    u = 0.55 if p in _HOLD else (lu if (f - lf) < 14 and lu is not None else L._u_for_hand(ch, hx, hz, sx)[0])
    A['_rk'] = (f, u)
    L.apose(ch, sx, f, hx, hz, hand='open' if deg > 90 else 'mitt', root=u)
_combo_lib = combo
def combo(ch, f, name, side=1, face=None, frm=0, face2=None):
    if not ch.get('arm3'): return _combo_lib(ch, f, name, side=side, face=face, frm=frm, face2=face2)
    if name.startswith('walk') or name in ('jog', 'sprint'): ch['walk3q'] = True; ch['view'] = ch.get('view') or '3q'; ch['near'] = side
    keep = {sx: (list(ch['A'][sx]['sched']), ch['A'][sx].get('pose')) for sx in (-1, 1)}
    pc, ph = L._pose_card, L._piv_hold
    def _ph(ch_, sx_, g_, deg_): arm(ch_, sx_, g_, deg_)
    L._pose_card = lambda *a, **k: None; L._piv_hold = _ph
    try: last = _combo_lib(ch, f, name, side=side, face=face, frm=frm, face2=face2)
    finally: L._pose_card, L._piv_hold = pc, ph
    for sx in (-1, 1): ch['A'][sx]['sched'][:] = keep[sx][0]; ch['A'][sx]['pose'] = keep[sx][1]
    return last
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
        n += 1
    print('ALIVE chars', n)
