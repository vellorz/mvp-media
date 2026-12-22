"""sleeves_j1.py: the shared sleeves.py (character track, mvp-media 8lsacm charfix/) plus one J1 move: in S02 the loose sleeve slips over the hand
that holds the spoon (f174-183) and he shakes it back (f184-190).  bpyrun.py -- X.blend sleeves_j1.py OUT.blend      env SLV = path of sleeves.py
The shared file is read and extended here, not changed: if its text moves on, the asserts below stop the build."""
import os
SLV = os.environ.get('SLV', '/home/user/sleeves/sleeves.py'); src = open(SLV).read()
def sub(a, b):
    global src
    assert src.count(a) == 1, (src.count(a), a); src = src.replace(a, b)
SLIPK = [(172, 0.), (177, .52), (183, .54), (185, .36), (187, .20), (190, -.04), (196, 0.)]      # share of the arm length the near sleeve is too long by
def slip(sd, f):
    if sd != -1 or not SLIPK[0][0] < f < SLIPK[-1][0]: return 0.
    for (a_, x), (b_, y) in zip(SLIPK, SLIPK[1:]):
        if a_ <= f <= b_: u = (f - a_) / (b_ - a_); return x + (y - x) * u * u * (3 - 2 * u)
sub("r = R[ch, sd, f]; p = r['p']; hw = HW[ch];", "r = R[ch, sd, f]; r['slip'] = slip(sd, f); p = r['p']; hw = HW[ch];")
sub("* (1 - roll) + .40 * roll\n", "* (1 - roll) + .40 * roll + r.get('slip', 0.)\n")
sub("+ (float(np.interp(s, np.linspace(0, 1, 65), down)),)\n", "+ (float(np.interp(s, np.linspace(0, 1, 65), down)),)\n    at_ = at; at = lambda s: at_(s) if s <= 1 else (at_(1.)[0] + at_(1.)[1] * (s - 1) * L,) + at_(1.)[1:]\n")
sub("i = int(round(w[3] * 64)); x = w[:3]", "i = min(64, int(round(w[3] * 64))); x = w[:3]")        # --check: the slipped cuff hangs past the hand
# finer outline: at 1440 the shared drawing shows corners (22 steps along the sleeve, 8-sided patch, 9-point shoulder)
sub("N, NB = 22, 24", "N, NB = 56, 48"); sub("np.linspace(0, math.pi, 9)", "np.linspace(0, math.pi, 25)"); sub("tuple(range(i, i + 9)), slot)); i += 9", "tuple(range(i, i + 25)), slot)); i += 25")
sub("np.linspace(0, 2 * math.pi, 8, False)", "np.linspace(0, 2 * math.pi, 28, False)"); sub("tuple(range(i, i + 8)), slot)); i += 8", "tuple(range(i, i + 28)), slot)); i += 28")
exec(compile(src, SLV, 'exec'))
