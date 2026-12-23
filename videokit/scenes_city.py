"""landmarks: round tower, twin-belfry church, gold dome"""
from places import *
import rk, numpy as np


def tower(p, r, h, mat, roof, seed, flag=None):
    """round tower of curved stone courses with corbels, battlements, arrow slits and a slate cone"""
    P = rk.Pieces(seed); R = P.R; z = 0; j = 0; e = empty('TOWER', p)
    while z < h:
        rh = (.34, .27, .40)[j % 3]; n = int(6.283 * r / .62)
        for i in range(n): a = 6.283 * (i + .5 * (j % 2)) / n; P.add((6.283 * r / n - .012, .26, rh - .014), Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((0, -r + .10, z + rh / 2)), bev=.007, jit=.004, axis=0)
        z += rh; j += 1
    n = int(6.283 * r / .42)
    for i in range(n): a = 6.283 * i / n; P.add((.17, .40, .30), Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((0, -r - .08, z + .02)), bev=.03)
    n = int(6.283 * r / .75)
    for i in range(n):
        a = 6.283 * i / n; T = Matrix.Rotation(a, 4, 'Z'); P.add((6.283 * (r + .2) / n - .014, .34, .24), T @ Matrix.Translation((0, -r - .14, z + .28)), bev=.025)
        if i % 2 == 0 or n < 8: P.add((.52, .30, .52), T @ Matrix.Translation((0, -r - .14, z + .66)), bev=.03)
    P.make('tower', mat, e); lathe([(r - .06, 0), (r - .06, z + .3), (0, z + .3)], rk.DARK(), par=e, seg=24)
    D = rk.Pieces(2)
    for a, q in ((-.4, .35), (.5, .6), (2.0, .4)): D.add((.09, .06, .62), Matrix.Rotation(a, 4, 'Z') @ Matrix.Translation((0, -r - .035, h * q)), bev=.01, axis=2)
    D.make('slit', rk.DARK(), e); return e


def church(p, rz, s=1.0, night=False):
    """two square belfries, a rose window, a needle spire: the city's own cathedral at a glance"""
    e = empty('CHURCH', p); e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; st = rk.paint('ck_stone', (.60, .49, .33), 'stone', tone=.12); sl = rk.paint('ck_slate', (.13, .17, .25), 'slate', tone=.3, light=(.34, .38, .48)); P = rk.Pieces(8); D = rk.Pieces(1)
    def block(x0, x1, y0, y1, z0, z1, bh=.24, bl=.55):
        z = z0; j = 0
        while z < z1 - .02:
            for ax, c, a0, a1 in ((0, y0, x0, x1), (0, y1, x0, x1), (1, x0, y0, y1), (1, x1, y0, y1)):
                n = max(1, round((a1 - a0) / bl)); w = (a1 - a0) / n
                for i in range(-(j % 2), n):
                    q0, q1 = max(a0, a0 + w * (i + .5 * (j % 2))), min(a1, a0 + w * (i + 1 + .5 * (j % 2)))
                    if q1 - q0 > .05: m = (q0 + q1) / 2; P.add((q1 - q0 - .012, .10, bh - .012) if ax == 0 else (.10, q1 - q0 - .012, bh - .012), (m, c, z + bh / 2) if ax == 0 else (c, m, z + bh / 2), bev=.005, axis=ax)
            z += bh; j += 1
        D.add((x1 - x0 - .02, y1 - y0 - .02, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), bev=.001)
    block(-1.9, 1.9, 0, 5.5, 0, 3.6)
    for sx in (-1, 1):
        block(sx * 1.55 - .75, sx * 1.55 + .75, -.35, 1.15, 0, 6.4); P.add((1.8, 1.8, .18), (sx * 1.55, .4, 6.45), bev=.04); P.add((1.75, 1.75, .12), (sx * 1.55, .4, 3.8), bev=.03)
        for i in range(-2, 3): P.add((.20, .14, .30), (sx * 1.55 + i * .36, -.40, 6.68), bev=.03); P.add((.14, .20, .30), (sx * (1.55) - sx * .80, .4 + i * .36, 6.68), bev=.03)
        for q in (-.3, .3):
            for zz, hh in ((4.95, 1.7), (2.5, 1.2)): D.add((.30, .06, hh), (sx * 1.55 + q, -.41, zz), bev=.02); [P.add((.06, .10, hh + .1), (sx * 1.55 + q + t, -.42, zz), bev=.015, axis=2) for t in (-.18, .18)]; P.add((.46, .12, .12), (sx * 1.55 + q, -.42, zz + hh / 2 + .08), bev=.03)
    lathe([(.62, -.02), (.62, .06), (.78, .06), (.78, -.02)], st, (0, -.05, 3.1), (math.pi / 2, 0, 0), e, 32); lathe([(.62, 0), (0, .001)], rk.glass(night), (0, -.08, 3.1), (math.pi / 2, 0, 0), e, 32); [box((.05, .05, 1.2), st, (0, -.10, 3.1), (0, 3.1416 * i / 6, 0), e, 0, base=False) for i in range(6)]
    for x in (-1.5, 0, 1.5): D.add((.62, .1, 1.3), (x, -.36 if x else -.06, .65), bev=.02)
    for i in range(9): u = (i + .5) / 9; [[P.add((.02, .02, .02), (0, 0, 0)) or None for _ in ()], None]
    S = rk.Pieces(4)
    for sx in (-1, 1):
        for r in range(9):
            for i in range(14): u = (r + .5) / 9; S.add((.36, .03, .30), Matrix.Translation((sx * 1.95 * (1 - u), 1.0 + (i + .5 * (r % 2)) * .34, 3.6 + 1.8 * u)) @ Matrix.Rotation(sx * math.pi / 2, 4, 'Z') @ Matrix.Rotation(-math.atan2(1.95, 1.8) + .05, 4, 'X'), bev=.006, axis=2)
    for r in range(8):      # the gable between the towers is built of stone
        u = (r + .5) / 8; w_ = 3.9 * (1 - u); n_ = max(1, round(w_ / .5)); [P.add((w_ / n_ - .012, .12, .213), (w_ * ((i + .5) / n_ - .5), -.02, 3.6 + 1.8 * u), bev=.006) for i in range(n_)]
    S.make('slates', sl, e); lathe([(.34, 4.9), (.30, 5.6), (.40, 5.65), (.05, 9.2), (0, 9.3)], sl, (0, 3.4, 0), par=e, seg=8); P.make('church', st, e); D.make('church_dark', rk.DARK(), e); return e


def dome(p, s=1.0):
    e = empty('DOME', p); e.scale = (s,) * 3; st = rk.paint('dm_stone', (.68, .58, .42), 'stone', src='obj'); au = rk.paint('dm_gold', (.80, .47, .07), 'metal', src='obj', metal=.55, rough=.28, light=(1, .82, .38), dark=(.34, .16, .02))
    lathe([(1.9, 0), (1.9, 2.0), (2.05, 2.05), (2.05, 2.2), (1.5, 2.25), (1.5, 3.7), (1.68, 3.75), (1.68, 3.9), (0, 3.9)], st, par=e, seg=40); [lathe([(.10, 2.25), (.085, 3.6), (.13, 3.7)], st, (1.62 * math.cos(6.283 * i / 16), 1.62 * math.sin(6.283 * i / 16), 0), par=e, seg=10) for i in range(16)]; D = rk.Pieces(1); [D.add((.24, .05, .9), Matrix.Rotation(6.283 * (i + .5) / 16, 4, 'Z') @ Matrix.Translation((0, -1.5, 3.0)), bev=.02) for i in range(16)]; D.make('dw', rk.DARK(), e)
    lathe([(1.58, 3.9), (1.56, 4.5), (1.38, 5.2), (1.0, 5.85), (.45, 6.25), (.34, 6.3), (.34, 6.9), (.42, 6.95), (.10, 7.5), (.03, 8.3), (0, 8.4)], au, par=e, seg=48, smooth=50); [tube([(1.60 * math.cos(t), 1.60 * math.sin(t), 3.95), (1.40 * math.cos(t), 1.40 * math.sin(t), 5.2), (1.01 * math.cos(t), 1.01 * math.sin(t), 5.87), (.40 * math.cos(t), .40 * math.sin(t), 6.28)], .045, au, e) for t in [6.283 * i / 12 for i in range(12)]]; return e
