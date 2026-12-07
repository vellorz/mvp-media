"""Build rick_glasses_traces.json (C16 glasses v3, owner 21:58Z "Retrace Rick's design for these exactly"). Hand-read from zoomed grids
of the Rick crops (/home/user/c16/gl/rk, grids /home/user/c16/gl/v3/*_g.png). Units: head widths (HW), origin = midpoint between the two
lens-opening centres, +u right, +v down. Each style: lenses [left, right] with 'outer' + 'inner' polygons, 'bridge' polygon, frame colour,
and where Rick's eye sits in the opening (eye: w = eye width / opening width, mode top|centre, at = lid/top or centre as a fraction of
the opening height, measured in the same crop)."""
import json, math

def circ(cx, cy, r, n=72, sy=1.0):
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + sy * r * math.sin(2 * math.pi * k / n)) for k in range(n)]

def rrect(cx, cy, w, h, r, n=10):
    P = []; x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    for qx, qy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n); P.append((qx + r * math.cos(a), qy + r * math.sin(a)))
    return P

def box(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
S = {}

# CAT-EYE: Rick #06 62.5 fishwife (c_cat06.png 480 px, head width ~330 px, mirror axis x 241, opening centres y 238)
HW, AX, CY = 330.0, 241.0, 238.0
OUT_L = [(145,207),(148,214),(153,228),(160,243),(170,255),(182,263),(195,268),(210,267),(222,262),(230,252),(234,240),(236,228),(236,221),(225,218),(205,213),(185,210),(165,208)]
IN_L = [(158,219),(165,232),(173,245),(183,254),(195,258),(208,257),(218,251),(224,241),(226,231),(223,226),(200,222),(180,220)]
def chaikin(P, it=3):
    for _ in range(it):
        Q = []
        for i in range(len(P)):
            a, b = P[i], P[(i + 1) % len(P)]
            Q += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        P = Q
    return P
n = lambda P: chaikin([((x - AX) / HW, (y - CY) / HW) for x, y in P])
m = lambda P: [(-u, v) for u, v in P][::-1]
S['cat06'] = dict(src='#06 62.5 cateye (fishwife)', col=[78, 39, 42],
    lenses=[dict(outer=n(OUT_L), inner=n(IN_L)), dict(outer=m(n(OUT_L)), inner=m(n(IN_L)))],
    bridge=[((x - AX) / HW, (y - CY) / HW) for x, y in [(230, 217), (252, 217), (252, 227), (230, 227)]],
    eye=dict(w=0.59, mode='top', at=0.20), brow_gap=0.012)

# RECT: Rick #12 47.8 blackglasses, re-read on c_rect12.png (420 px, head width ~337 px; grid v3/rect2_g.png): outer 81 x 65,
# opening 63 x 45, stroke ~9.5, lens centres 108 apart, bridge y 187-199 at the opening top. Levelled (Rick's head is rolled ~5 deg).
HW = 337.0; ow, oh, st = 63 / HW, 45 / HW, 9.5 / HW; sp = 108 / HW
L = dict(outer=rrect(-sp / 2, 0, ow + 2 * st, oh + 2 * st, 0.045), inner=rrect(-sp / 2, 0, ow, oh, 0.020))
R = dict(outer=rrect(sp / 2, 0, ow + 2 * st, oh + 2 * st, 0.045), inner=rrect(sp / 2, 0, ow, oh, 0.020))
bx0, bx1 = -sp / 2 + ow / 2 + st * 0.5, sp / 2 - ow / 2 - st * 0.5
S['rect12'] = dict(src='#12 47.8 blackglasses (archivist)', col=[110, 103, 106], lenses=[L, R],
    bridge=box(bx0, -0.068, bx1, -0.036), eye=dict(w=0.57, mode='top', at=0.03), brow_gap=0.012)

# ROUND: Rick #13 glassesguy (c_round13s.png 360 px, head width ~147 px): outer d 32, inner d 21.5, centres 59 / 98.5, bridge y 290-296
HW = 147.0; sp = 39.5 / HW; ro, ri = 16.0 / HW, 10.75 / HW
S['round13'] = dict(src='#13 glassesguy (teen)', col=[47, 40, 44],
    lenses=[dict(outer=circ(-sp / 2, 0, ro), inner=circ(-sp / 2, 0, ri)), dict(outer=circ(sp / 2, 0, ro), inner=circ(sp / 2, 0, ri))],
    bridge=box(-sp / 2 + ri + 0.01, -0.024, sp / 2 - ri - 0.01, 0.016), eye=dict(w=0.46, mode='centre', at=0.56), brow_gap=0.02)

# ROUND, heavy: Rick #06 62.5 greyglasses (c_grey06.png 220 px, head width ~213 px from the 0.225 HW lens): outer d 48-49, inner d 30,
# the top rim heavier (inner circle sits a little low), bridge y 135-141 above centre
HW = 213.0; sp = 58 / HW; ro, ri = 24.5 / HW, 15.0 / HW
S['grey06'] = dict(src='#06 62.5 greyglasses (grandma)', col=[62, 47, 49],
    lenses=[dict(outer=circ(-sp / 2, 0, ro), inner=circ(-sp / 2, 0.012, ri)), dict(outer=circ(sp / 2, 0, ro), inner=circ(sp / 2, 0.012, ri))],
    bridge=box(-sp / 2 + ri + 0.012, -0.040, sp / 2 - ri - 0.012, -0.012), eye=dict(w=0.80, mode='top', at=0.42), brow_gap=0.012)

json.dump(S, open('rick_glasses_traces.json', 'w'), indent=0)
print({k: round(max(p[0] for p in v['lenses'][1]['outer']) - min(p[0] for p in v['lenses'][0]['outer']), 3) for k, v in S.items()})
