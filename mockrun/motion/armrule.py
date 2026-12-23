# copy of gapkit/arms/armrule.py (claude/project-thread-c24n6t), measured on 70 Rick people: change it there first
"""armrule.py: on which side of the line shoulder-hand Rick puts the elbow, and how far out. Shared by armcheck.py, armfix.py and any rig.
All points are (x to the right, z up) in body space. side = +1/-1: which x direction leads AWAY from the body for this arm
(front body: right arm +1, left arm -1; turned body: the direction of the back, for both arms).
  hand out to the side and below the shoulder  -> elbow out and up       (a lamp, a stick, a hanging arm);
                                                  front body only: or a clear L, upper arm straight down, forearm out (a mug, a microphone), one arm only
  hand out to the side at shoulder height      -> nearly straight, either side
  hand above the shoulder                      -> elbow down; straight overhead: elbow out
  hand in front of the body                    -> elbow out and down     (belly, hip, phone, tray, wheel)"""
import math
HEAD = .40          # width of a videokit head in body units (outline included)
LEN = .77 * HEAD    # Rick's middle arm, shoulder-elbow-hand; the old rig used .45 = 1.13 head widths, longer than his longest (1.07)
LONGEST = 1.07 * HEAD
MAXBOW = 1.2        # elbow of 45 degrees, his tightest (a hand at the chin)


def bend(n, now=9.):
    """how far the elbow stands off the line shoulder-hand (length n) for an arm of Rick's length; now = the old offset, never exceeded"""
    T = max(LEN, n * 1.05); return min(math.sqrt(max(0., T * T - n * n)) / 2, MAXBOW * n * .95, now)


def want(S, H, side):
    """+1 / -1 = side of the normal (-Dz, Dx) the elbow belongs on, 0 = either"""
    x, z = H[0] - S[0], H[1] - S[1]; n = math.hypot(x, z)
    if n < 1e-5: return 0
    px, pz = -z / n, x / n; o = x * side / n; up = z / n
    if up > -.34 and o > .34:                      # out to the side, level or higher
        if up < .20: return 0
        v = -pz if o > .35 else px * side
    elif up > .20: v = px * side if abs(o) < .35 else -pz
    elif o > .05: v = px * side                    # out to the side and below the shoulder
    else: v = px * side - pz                       # in front of the body
    return (1 if v > 0 else -1) if abs(v) > .12 else 0


def bow(P):
    """four curve points -> (signed bow as a share of shoulder-hand, + = side of the normal (-Dz, Dx)), elbow angle)"""
    S, a, b, H = P; x, z = H[0] - S[0], H[1] - S[1]; n = math.hypot(x, z)
    if n < 1e-5: return 0., 0.
    m = [(a[i] + b[i]) / 2 for i in (0, 1)]; h = ((m[0] - S[0]) * -z + (m[1] - S[1]) * x) / n
    return h / n, 2 * math.degrees(math.atan2(n / 2, abs(h))) if abs(h) > 1e-6 else 180.


def wrong(S, H, E, side, turned=False, strict=False):
    """is this elbow on the wrong side? E = the point of the curve farthest from the line shoulder-hand. strict: no L allowed (the other arm already is one)"""
    w = want(S, H, side); g = (E[0] - S[0]) * -(H[1] - S[1]) + (E[1] - S[1]) * (H[0] - S[0]); n = math.hypot(H[0] - S[0], H[1] - S[1])
    if not w or w * g >= 0 or abs(g) < .08 * n * n: return False
    if not strict and not turned and H[1] < S[1] and (H[0] - S[0]) * side > .05 * n and (E[0] - S[0]) * side > -.05 * n and E[1] < H[1] + .25 * n: return False      # the L
    return True


if __name__ == '__main__':      # Rick's own arms: shoulder, elbow, hand (x away from the body, z down), read from the frames by eye
    R = '''rest .34 .06 .43 .49 .29 .87|rest .37 .06 .46 .40 .38 .74|rest .32 .03 .46 .26 .42 .58|rest .20 0 .57 .33 .65 .90|hip .18 .13 .55 .39 .32 .71|hip .36 .05 .50 .33 .22 .47|hip .20 .10 .44 .22 .14 .47|key held out .22 .02 .54 -.02 .80 -.16|stick held out .32 .03 .58 .20 .70 .56|mug .26 .05 .28 .41 .60 .50|microphone .28 .10 .36 .58 .77 .46'''
    ok = 0; T = R.split('|')
    for r in T:
        *_, a, b, c, d, e, f = r.split(); S, E, H = (float(a), -float(b)), (float(c), -float(d)), (float(e), -float(f)); good = not wrong(S, H, E, 1); ok += good; print('ok ' if good else 'NO ', r)
    print(ok, 'of', len(T))
