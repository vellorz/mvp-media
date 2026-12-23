from setsb import *
from scenes_common import *


@seg('p02a', S2, M2)
def p02a(a, b):
    """fame: a stall sells his picture and his little busts, three fans squeal at the pictures; the real one trudges past behind them and nobody looks up"""
    daysky(.85); d = Vector((-.6, -.55, .6)); light(0, d, (1.05, 1.0, .94), (.56, .55, .62), (.84, .83, .88)); street(3.4, seed=1); None
    cam = Cam().shot(a, b, [(a, (.0, -2.7, 1.35), (.0, 1.2, 1.12), 32), (b, (.12, -2.2, 1.32), (.10, 1.2, 1.14), 32)]); t = empty('STALL', (0, 1.35, 0)); box((1.9, .55, .72), mats.planks('b_stall', (.34, .16, .06), .13, 'Z'), par=t); box((2.0, .66, .05), wood(), (0, 0, .72), par=t); rd = [mats.cloth('b_aw%d' % i, c) for i, c in enumerate(((.62, .07, .05), (.86, .80, .66)))]
    for i in range(10): box((.215, .85, .02), rd[i % 2], (-.97 + .215 * i, -.10, 2.12), (.30, 0, 0), par=t, bev=0); box((.215, .02, .13), rd[i % 2], (-.97 + .215 * i, -.51, 1.86), par=t, bev=.01)
    [tube([(q * .98, .24, .7), (q * .98, .24, 2.2)], .022, wood(), t, order=2) for q in (-1, 1)]; [pic('portrait', w_, w_ * 1.333, t, (x, .10, z), (0, r, 0)) for x, z, w_, r in ((-.70, 1.12, .36, .04), (.0, 1.22, .50, 0), (.70, 1.12, .36, -.04))]
    bm_ = mats.flat('b_bust', (.80, .78, .74), .5)
    for i, x in enumerate((-.42, -.24, .24, .42)): lathe([(.045, .77), (.045, .79), (.02, .80), (.055, .84), (.02, .87)], bm_, (x, -.12, 0), par=t, seg=14); ball3(.042, bm_, (x, -.12, .905), t); [ball3(.024, bm_, (x + .042 * math.cos(q), -.10, .92 + .04 * math.sin(q)), t, seg=8) for q in (0, .6, 1.2, 1.9, 2.5, 3.1)]
    s = beet(); g0, g1 = a + 4, b + 14; s.set(x=[(a, -1.75), (g0, -1.75), (g1, 1.6, 'lin')], y=[(a, 2.15)], yaw=[(a, 45)], face=[(a, 'annoyed'), (T.at(2, 'composer'), 'side_eye'), (T.at(2, 'alive'), 'sigh')], lean=[(a, 5)]); s.walk(g0, g1, 9, 1); s.arm = {-1: [(a, ('hang',))], 1: [(a, ('hang',))]}; s.bake(a, b, cam.pos)
    fam = T.at(2, 'famous')
    for i, (n, h, bd, x, y, k, sz) in enumerate((('f1', 'mum', 'mum', -.60, .45, 1, .97), ('f2', 'boyL', 'boyL', .02, .30, 1, .70), ('f3', 'gran', 'rose', .60, .50, -1, .90))):
        o = Actor(n, h, bd, size=sz); o.set(x=[(a, x)], y=[(a, y)], yaw=[(a, 45 * k if i != 1 else 0)], face=[(a, ('happy', 'open_smile', 'starstruck')[i]), (fam + 3 * i, ('beam_open', 'starstruck', 'beam_open')[i])], hip=[(f, .04 * abs(math.sin(f * .30 + i * 1.1))) for f in range(a, b)], lean=[(f, 5 * math.sin(f * .2 + i * 2)) for f in range(a, b)]); kk = k if i != 1 else 1; o.arm = {kk: [(a, ('at', kk * .02, .02))], -kk: [(a, ('at', -kk * .24, .46) if i != 1 else ('at', .02, .10))]}; o.far = [(1, a, b), (-1, a, b)]; o.bake(a, b, cam.pos)
        p = pic('portrait', .24, .32); hold(p, a, b, lambda f, o=o, kk=kk: Matrix.Translation(o.HW[kk][f] + Vector((-.02 * kk, -.045 if o.n == 'f2' else -.13, .07 if o.n == 'f2' else .13))) @ Matrix.Rotation(math.radians(6 * math.sin(f * .3)), 4, 'Y'), fist=False); grip(o, kk, a, b, p, .16 if o.n != 'f2' else .08); bk = box((.235, .012, .315), mats.flat('p_bk', (.60, .48, .30), .8), base=False); hold(bk, a, b, lambda f, o=o, kk=kk: Matrix.Translation(o.HW[kk][f] + Vector((-.02 * kk, -.034 if o.n == 'f2' else -.119, .07 if o.n == 'f2' else .13))) @ Matrix.Rotation(math.radians(6 * math.sin(f * .3)), 4, 'Y'))
        hr = heart(); u0 = fam + 4 * i; hold(hr, a, b, lambda f, o=o, u0=u0: Matrix.Translation(o.HM[f].translation + Vector((.02 * math.sin(f * .4), -.05, .42 + .012 * (f - u0)))) @ Matrix.Scale(max(.001, .10 * min(1, max(0, f - u0) / 5.) * (1 - sm((f - u0 - 16) / 7.))), 4)); show_all(hr, set(range(u0, min(b, u0 + 24))), a, b)
    cam.bake()


@seg('p02b', M2, S3)
def p02b(a, b):
    """his front door: he steps out into the sun, stretches, and hangs a little sign on the knob: BACK IN 5 MINUTES"""
    daysky(.85); d = Vector((-.6, -.55, .6)); light(0, d, (1.05, 1.0, .94), (.56, .55, .62), (.84, .83, .88)); H = front(2.4); openwin(None, None, H[0, 2][4], H[0, 2][5], H[0, 2][2], 2.4, H[0, 2][3]); out = T.at(2, 'went') - 4; sg = T.at(2, 'short') - 2
    cam = Cam().shot(a, b, [(a, (.10, -1.9, 1.25), (.0, 2.2, 1.10), 34), (out + 6, (.05, -1.7, 1.22), (.0, 2.2, 1.06), 34), (sg, (.06, -1.35, 1.16), (.04, 2.2, 1.02), 34), (b, (-.02, -1.0, 1.10), (-.04, 2.2, .98), 34)]); s = beet(); s.set(x=[(a, -.02), (out - 8, -.02), (out + 6, -.10), (sg + 6, -.10), (sg + 15, -.42, 'lin')], y=[(a, 2.10), (out - 8, 2.10), (out + 6, 1.62)], z=[(a, .10), (out - 3, .10), (out + 4, 0)], yaw=[(a, 0), (sg - 6, 45), (sg + 5, -45), (sg + 15, 0)], face=[(a, 'sleepy'), (a + 8, 'content'), (out + 6, 'happy'), (sg, 'smile')], hip=[(a, -.02), (a + 9, .03, 'over'), (out - 6, 0)], lean=[(a, -4), (a + 9, 6), (a + 16, -5), (out, 0), (sg, 7)], head=[(a, (0, 0, 0)), (a + 9, (0, .015, -7)), (a + 17, (0, 0, 6)), (out, (0, 0, 0))]); s.walk(out - 8, out + 6, 7, 1); s.walk(sg + 6, sg + 15, 5, -1)
    K0 = (.27, 2.2, .80); s.arm = {1: [(a, ('at', .27, .70)), (out - 6, ('hang',), 7), (sg - 11, ('at', .10, .05), 6), (sg - 1, ('w', K0), 7), (sg + 6, ('hang',), 6)], -1: [(a, ('at', -.27, .70)), (out - 3, ('hip',), 8)]}; s.far = [(1, sg - 18, b)]; s.bake(a, b, cam.pos)
    q = empty('SIGN'); box((.50, .014, .30), mats.flat('b_card', (.86, .80, .64), .8), par=q, base=False); text('BACK IN', .100, mats.flat('rp_blk', (.01, .01, .01)), (0, -.010, .030), par=q, maxw=.43); text('5 MINUTES', .080, mats.flat('rp_blk', (.01, .01, .01)), (0, -.010, -.095), par=q, maxw=.45); tube([(-.16, 0, .15), (0, 0, .25), (.16, 0, .15)], .004, mats.flat('vk_net', (.24, .16, .08), .9), q, order=2); K = Vector((.27, 2.24, .55))
    # he brings it out from behind his back
    BK = lambda f: s.M[f] @ Vector((.02, .24, .02))
    hold(q, a, b, lambda f: Matrix.Translation(BK(f).lerp(s.HW[1][f] + Vector((.0, -.05, -.24)), SM(f, sg - 9, 7)).lerp(K, SM(f, sg - 1, 5))) @ Matrix.Rotation(1.45 * (1 - SM(f, sg - 9, 7)), 4, 'Z') @ Matrix.Rotation(math.radians(ring(f, sg + 4, 14, 12, 10)), 4, 'Y')); show_all(q, set(range(a, b)), a, b); cam.bake()
