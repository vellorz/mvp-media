from scenes_common import *
from p05 import town
from p01 import grips
JC = T.at(10, 'jail') + 13; S11 = S[11]; YL = [T.at(10, 'yelled'), T.at(10, 'loud'), T.at(10, 'nobody'), T.at(10, 'sleep')]; PK = lambda f: sum(ring(f, y, .05, 5, 9) for y in YL)


def key(par=None):
    """big jail key on a ring, bit at the origin, shaft along -y"""
    e = empty('KEY', par=par); m = gold(); tube([(0, .05, 0), (0, -.13, 0)], .011, m, e, order=2); box((.012, .035, .05), m, (0, .035, -.045), par=e, bev=0); tube([(0, -.165 + .036 * math.cos(t), .062 * math.sin(t)) for t in (6.283 * k / 14 for k in range(14))], .013, m, e, closed=True); return e      # flat grip in line with the shaft: upright going in, sideways after the turn, so the turn can be SEEN from the front


@seg('p10a', S[10], JC)
def p10a(a, b):
    """he flies into the straw, the gate slams, the key goes in, turns, comes out: all in one move, the guard dusts his hand"""
    j = T.at(10, 'jail'); sl = a + 9; ki, kt, ko = sl + 7, sl + 11, sl + 20; gt = lambda f: -78 * (1 - SM(f, sl - 5, 5)) + ring(f, sl, 5, 6, 5); cell(a, b, lambda f: ring(f, sl, .03, 4, 5), gate=gt); cam = Cam().shot(a, b, [(a, (.22, -2.35, 1.14), (.22, .3, .96), 32), (sl, (.24, -2.25, 1.14), (.24, .3, .98), 32), (sl + 6, (.36, -2.0, 1.12), (.38, .2, 1.0), 32), (b, (.36, -1.92, 1.12), (.38, .2, 1.0), 32)])
    s = beet(); s.set(x=[(a, .10), (a + 6, .06, 'out')], y=[(a, .30), (a + 6, .95, 'out')], z=[(a, .16), (a + 3, .22), (a + 7, 0, 'in')], yaw=[(a, 0)], hip=[(a, 0), (a + 7, -.17, 'in'), (a + 11, -.12), (sl + 14, -.12), (sl + 22, 0, 'over')], lean=[(a, 24), (a + 7, -14, 'out'), (sl + 8, -6), (sl + 22, 3)], face=[(a, 'shock'), (a + 7, 'dazed'), (sl + 8, 'angry_teeth'), (sl + 20, 'shout')], head=[(a, (0, 0, 10)), (a + 8, (0, -.03, -10)), (sl + 14, (0, 0, 0))]); s.arm = {k: [(a, ('at', k * .32, .52)), (a + 8, ('at', k * .26, .02), 5), (sl + 20, ('at', k * .24, .46), 7)] for k in (1, -1)}; s.plant = [a + 6]; s.legpose = [(a, a + 6, {1: ((.16, -.05, .34), (.28, -.05, .22), (1, 0, .3)), -1: ((-.02, -.05, .34), (.12, -.05, .16), (1, 0, .3))})]; s.bake(a, b, cam.pos)
    granny(a, b, cam); LK = Vector((.50, -.055, .93)); K = key(); u = lambda f: 1 - SM(f, ki - 3, 4) + SM(f, ko - 4, 4)
    g = Actor('gd', 'soldier', 'soldier', size=1.02); g.set(x=[(a, .86)], y=[(a, -.34)], yaw=[(a, -45)], face=[(a, 'angry_teeth'), (sl + 1, 'smug'), (ki, 'determined'), (ko, 'proud')], lean=[(a, -14), (sl, -12), (sl + 4, -2, 'over'), (ki, -7), (kt + 5, -9), (ko, 2, 'over')], head=[(a, (0, 0, 0)), (ki, (-.01, -.02, -6)), (kt + 5, (-.01, -.02, -12)), (ko, (0, 0, 3))])
    gh = lambda f: Vector((-.60 + 1.0 * math.cos(math.radians(-gt(f))), -.03 - 1.0 * math.sin(math.radians(-gt(f))) * -1, .95)); kh = lambda f: LK + Vector((0, -.17 - .10 * u(f), 0)) if f < ko else LK.lerp(Vector((.70, -.42, 1.02)), SM(f, ko, 6)) + Vector((0, -.27, 0))
    g.arm = {-1: [(a, ('at', -.34, .30)), (sl, ('w', lambda f: (.40, -.04, 1.05)), 5), (ki - 3, ('w', kh), 5)], 1: [(a, ('at', .20, .30)), (sl + 3, ('hip',), 6)]}; g.far = [(-1, a, b), (1, a, b)]; g.bake(a, b, cam.pos)
    # the keys are in his hand while he slams the gate, then the key goes to the lock
    hold(K, a, b, lambda f: Matrix.Translation((g.HW[-1][f] + Vector((0, -.03, -.05))).lerp(kh(f) + Vector((0, .17, 0)), SM(f, ki - 6, 4))) @ Matrix.Rotation(math.radians(95 * SM(f, kt, 6)), 4, 'Y')); show_all(K, set(range(a, b)), a, b); cam.bake()


@seg('p10b', JC, S11)
def p10b(a, b):
    """outside, deep night: the jail jumps with every yell, windows go on one after another, nightcaps pop out, one man throws his boot, a cat runs"""
    H = town(3.1, seed=4, lit={}); st = mats.stone('j_stone', (.36, .35, .37)); cam = Cam().shot(a, b, [(a, (-.10, -3.7, 1.45), (-.10, 2.4, 1.75), 34), (YL[1], (-.08, -3.2, 1.5), (-.08, 2.4, 1.72), 34), (b, (-.06, -2.7, 1.5), (-.06, 2.4, 1.70), 34)])
    J = empty('JAIL'); kn = Matrix.Translation((0, 1.75, 0)); x0 = 0
    for sz, lo in (((.52, .8, 2.9), (-.60, 0, 0)), ((.52, .8, 2.9), (.60, 0, 0)), ((.70, .8, 1.02), (0, 0, 0)), ((.70, .8, 1.08), (0, 0, 1.82))): box(sz, st, lo, par=J, bev=.02)
    box((1.92, .96, .16), st, (0, 0, 2.90), par=J, bev=.02); [box((.24, .96, .22), st, (-.84 + .42 * i, 0, 3.06), par=J, bev=.02) for i in range(5)]; box((.70, .03, .80), mats.emit('j_in', (.62, .32, .12), .8), (0, .30, 1.02), par=J, bev=0); [cyl(.016, .84, iron(), (-.24 + .16 * i, -.36, 1.01), par=J, seg=10) for i in range(4)]; box((.86, .10, .07), st, (0, -.42, .95), par=J); text('JAIL', .20, mats.flat('rp_blk', (.01, .01, .01)), (0, -.415, 2.16), par=J); jn = mats.flat('c_jn', (.10, .09, .10), .95); [box((.52, .01, .012), jn, (q * .60, -.402, .30 * k + .2), par=J, bev=0) for q in (-1, 1) for k in range(9)]
    hold(J, a, b, lambda f: Matrix.Translation((0, 1.75, .02 * 0 + .5 * abs(PK(f)))) @ Matrix.Rotation(PK(f) * .9, 4, 'Y') @ Matrix.Scale(.76, 4)); s = beet(size=.50); s.set(x=[(f, 1.0 * PK(f)) for f in range(a, b)], y=[(a, 1.62)], z=[(f, .52 + .5 * abs(PK(f))) for f in range(a, b)], face=[(a, 'shout')], head=[(a, (0, 0, 0))] + [k for y in YL for k in ((y - 3, (0, -.03, -6)), (y + 2, (0, .02, 8), 'out'), (y + 9, (0, 0, 0)))]); yell(s, [(y, y + 14) for y in YL]); s.nolegs = [(a, b)]; s.arm = {k: [(a, ('at', k * .22, .30))] for k in (1, -1)}; s.bake(a, b, cam.pos)
    for y in YL:       # sound rings out of the window
        for i in range(3):
            for q in (-1, 1): t = tube([(q * .30 * math.cos(v), 0, .30 * math.sin(v)) for v in (-.55 + 1.1 * k / 8 for k in range(9))], .016, mats.emit('j_ring', (1, .84, .45), 1.1)); noshadow(t); f0 = y + 3 * i; hold(t, a, b, lambda f, f0=f0: Matrix.Translation((0, 1.20, 1.09)) @ Matrix.Scale(max(.01, 1.0 + .13 * (f - f0)), 4)); show(t, set(range(f0, min(b, f0 + 9))), a, b)
    W = [(h, k) for h in range(5) for k in H[h] if k != 'door' and k[0] in (0, 1, 2) and .66 < abs(H[h][k][2]) < 2.0 and H[h][k][3] < 3.7]; W.sort(key=lambda w: (abs(H[w[0]][w[1]][2]) + .8 * random.Random(str(w)).random())); li = mats.emit('b_lit1', (1, .60, .22), .95); caps = ('nightcap', 'nightcap_w', 'nightcap_b', 'nightcap_g'); hd = (('shopman', 'olive', 'angry_teeth'), ('gran', 'plum', 'squeeze'), ('crowd4', 'red', 'angry_teeth'), ('customer', 'rose', 'shock'), ('kid1', 'kid1', 'oh'), ('crowd3', 'navy', 'sleepy')); out = 0
    for i, w in enumerate(W):
        e, pane, cx, zz, ww, hh = H[w[0]][w[1]]; f0 = YL[0] + 4 + int((b - YL[0] - 14) * i / max(1, len(W) - 1)); hyy = 3.1 + .10 * (w[0] % 2); p = panel(ww, hh, li, (cx, hyy - .020, zz + hh / 2)); show(p, set(range(f0, b)), a, b)
        if abs(cx) < 1.55 and out < 6 and f0 < b - 14:
            h, bd, fc = hd[out]; o = Actor('nb%d' % out, h, bd, size=.84); o.hat(caps[out % 4], .50, .19 if h == 'kid1' else .27); f1 = f0 + 6; o.set(x=[(a, cx)], y=[(a, hyy - .06)], z=[(a, zz - .85), (f1, zz - .85), (f1 + 5, zz - .40, 'over')], yaw=[(a, 0)], face=[(a, fc)], lean=[(f, 4 * math.sin(f * .3 + out)) for f in range(a, b)]); o.nolegs = [(a, b)]; o.span = [(f1 + 1, b)]; o.arm = {1: [(a, ('at', .20, .52 if out % 2 else .30))] + [(f1 + 8 + 5 * k, ('at', .24, .56 if k % 2 else .36), 4) for k in range(6)], -1: [(a, ('at', -.20, .48 if out % 2 else .14))]}
            if h == 'kid1': o.arm = {k: [(a, ('at', k * .25, .44))] for k in (1, -1)}      # the child holds its ears
            o.bake(a, b, cam.pos); out += 1; box((ww * .98, .13, .17), mats.flat('b_box', (.40, .16, .06), .8), (cx, hyy - .16, zz - .02)); [ball3(.036, mats.flat('b_fl%d' % (q % 3), ((.78, .06, .08), (.12, .34, .06), (.90, .50, .60))[q % 3], .8), (cx + (-.40 + .8 * q / 9.) * ww, hyy - .16, zz + .17 + .02 * (q % 2)), None, seg=8) for q in range(10)]
    cm = mats.flat('b_cat', (.06, .055, .08), .8); c = empty('CAT'); ball3(.1, cm, (0, 0, .16), c, (1.5, .6, .65)); ball3(.07, cm, (.17, 0, .26), c); [lathe([(.026, 0), (0, .05)], cm, (.17 + .0, q * .035, .31), par=c, seg=6) for q in (-1, 1)]; tube([(-.14, 0, .18), (-.26, 0, .28), (-.24, 0, .42)], .016, cm, c); [ball3(.011, mats.emit('b_eye', (.6, 1, .3), 1.6), (.215, q * .028, .27), c) for q in (-1, 1)]; [tube([(x, 0, .12), (x + .03, 0, 0)], .013, cm, c, order=2) for x in (-.10, -.05, .07, .12)]
    waddle(c, a, b, lambda f: (-1.6 + .055 * max(0, f - YL[1]), .55, .06 * abs(math.sin((f - YL[1]) * .5))), 5); cam.bake()
