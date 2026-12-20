"""views.py (track C, Dec 19 2026): ONE yaw value drives the whole character (rules 715/716 clarified, fix 1).

Every frame a character has one yaw (degrees, + = turns toward screen right). From that single number this module
derives, for the SAME frame:
  view        F / Q / P / B           front <22, three-quarter 22-55, profile 55-110, back >110   (rule 715/716 c)
  side        R / L                    which way the character faces (L = mirrored card)
  face        '@F' '@QR' '@QL' '@PR' '@PL' '@B'   face2 card suffix (turncards.py names)
  body_yaw    yaw snapped to the body-card step (15 deg) -> <kind>_btop_y+045.png (bodyturn.py)
  door        0.62 + 0.38*|cos yaw|     card width (already drawn into the body card; also exported for checks)
  far_arm     'L'/'R'/None, behind=True past 30 deg (rule 715/716 d)
Because head, face and body are all read from the same per-frame yaw, they cannot disagree (turnsync.py proves it
on the built .blend).

Turn grammar (Rick, face-turns-arms README, 22 events frame by frame): kind 'A' snap (1 frame, 50 %), 'B' one
in-between drawing (2-3 f, 23 %), 'C' graded 2-5 drawings over 3-8 f (27 %); in-betweens 1 f, last held 2 f.
Q14 recount (Dec 20, 8 turns): 7 snaps, 1 graded 4 f. Default plan = 'A' snap; turnsync accepts 1 f or 3-6 f.
Holds >= 3 f between view changes (Codex T105, Rick #12 f690-692).
"""
import math

TH_Q, TH_P, TH_B = 22.0, 55.0, 110.0
BODY_STEP = 15
FAR_ARM_DEG = 30.0


def wrap(y):
    y = (y + 180.0) % 360.0 - 180.0
    return 180.0 if y == -180.0 else y


def view_of(yaw):
    y = wrap(yaw); a = abs(y)
    side = 'R' if y > 0 else 'L'
    if a < TH_Q: return 'F', side
    if a < TH_P: return 'Q', side
    if a <= TH_B: return 'P', side
    return 'B', side


def face_suffix(yaw):
    v, s = view_of(yaw)
    return '@F' if v == 'F' else ('@B' if v == 'B' else '@' + v + s)


def view_code(yaw):
    """canonical code shared by body and head: F, QR, QL, PR, PL, B"""
    v, s = view_of(yaw)
    return v if v in ('F', 'B') else v + s


def door(yaw):
    """torso drawing width factor at this yaw. C-H1 (Helium, Dec 20): our 0.62 profile width read as a spinning door;
    Rick's bean is round in plan, so the side view keeps most of the width (INFERRED 0.80, Rick #04/#12 backs = full width)."""
    return 0.80 + 0.20 * abs(math.cos(math.radians(wrap(yaw))))


def body_step(yaw, step=BODY_STEP):
    """body drawing for this yaw, snapped to the drawing step but never across a view threshold:
    the snapped yaw must give the same view_code as the true yaw (so body and face always agree)."""
    y = wrap(yaw)
    s = wrap(round(y / step) * step)
    if view_code(s) != view_code(y):
        # step toward y until the view matches
        for k in range(1, 13):
            for c in (s + k * step * (1 if y > s else -1),):
                c = wrap(c)
                if view_code(c) == view_code(y): return int(c)
        return int(round(y))
    return int(s)


def body_card(kind, yaw):
    b = body_step(yaw)
    return '%s_btop_y%+04d.png' % (kind, b)


def far_arm(yaw):
    y = wrap(yaw)
    if abs(y) < FAR_ARM_DEG or abs(y) > 150: return None, False
    # turning to screen right: the character's LEFT arm (screen-left when front) goes behind
    return ('L' if y > 0 else 'R'), True


def state(yaw):
    v, s = view_of(yaw)
    fa, behind = far_arm(yaw)
    return dict(yaw=round(wrap(yaw), 3), view=view_code(yaw), face=face_suffix(yaw), body_yaw=body_step(yaw),
                door=round(door(body_step(yaw)), 4), far_arm=fa, far_arm_behind=behind)


# ---------------------------------------------------------------- planning

def _levels(a, b, n):
    return [a + (b - a) * (i + 1) / (n + 1) for i in range(n)]


def plan(keys, f0, f1, kind='A'):   # Q14 (Dec 20): Rick 7/8 turns are 1 f snaps -> default snap; 'C' for a graded 3-6 f turn
    """keys: [(frame, yaw)] sorted; yaw holds between keys and changes AT the key frame.
    kind A: snap on the key frame (Q5 Dec 20: Rick never snaps, turns take 3-6 f, median 4 -> A only for a deliberate cut).
    B: one in-between drawing held 2 f (3 f turn). C (default): graded, 3 in-betweens 1 f each ending on the key frame (4 f
    turn, Rick's median). D: 3 in-betweens 2 in-betweens held 2 f each + key held (6 f, Rick's slow turn). Returns {frame: state}."""
    keys = sorted(keys)
    out = {}
    cur = keys[0][1]
    ki = 0
    sched = {}
    for i in range(1, len(keys)):
        fk, yk = keys[i]; prev = keys[i - 1][1]
        if kind == 'A': ib = []
        elif kind == 'B': ib = [y_ for y_ in _levels(prev, yk, 1) for _ in range(2)]
        elif kind == 'D': ib = [y_ for y_ in _levels(prev, yk, 2) for _ in range(2)] + [yk]
        else: ib = _levels(prev, yk, 3)
        for j, y in enumerate(ib):
            fj = fk - len(ib) + j
            if fj in sched or fj <= keys[i - 1][0]:
                raise ValueError('turn into key f%d overlaps the previous key/turn (needs %d f)' % (fk, len(ib) + 1))   # C-A2
            sched[fj] = y
        sched[fk] = yk
    y = keys[0][1]
    for f in range(f0, f1 + 1):
        if f in sched: y = sched[f]
        elif f < keys[0][0]: y = keys[0][1]
        out[f] = state(y)
    return out


if __name__ == '__main__':
    for y in (0, 10, 21.9, 22, 40, 54.9, 55, 90, 110, 111, 180, -30, -95, -150):
        print(y, state(y))
