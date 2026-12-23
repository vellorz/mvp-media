from scenes_common import *
from p05 import town
S7, S8, S9, S10 = S[7] + 2, S[8] - 1, S[9], S[10]


@seg('p07', S[7] + 2, S[8] - 1)
def p07(a, b):
    """he still has his nose-high spot at the window; a lantern swings in, a hand takes the collar, turns him round and lifts him: his legs keep walking in the air"""
    town(2.5, seed=1, lit={2: {(0, 0), (0, 1), (1, 1)}, 1: {(1, 0)}, 3: {(1, 1)}}, doors=False); gb = T.at(7, 'grabbed'); X = -.12; cam = Cam().shot(a, b, [(a, (X + .10, -1.15, 1.2), (X + .16, 1.4, 1.04), 33), (gb, (X + .08, -.75, 1.2), (X + .12, 1.4, 1.10), 33), (gb + 4, (X + .08, -.52, 1.2), (X + .10, 1.4, 1.14), 33, 'out'), (b, (X + .07, -.46, 1.2), (X + .10, 1.4, 1.14), 33)])
    s = beet(back=[(a, gb + 1)]); lf = lambda f: .15 * SM(f, gb + 1, 4) + .02 * math.sin((f - gb) * .9) * SM(f, gb + 4, 4)
    s.set(x=[(a, X - .06), (gb, X - .06), (gb + 4, X, 'out')], y=[(a, 1.55)], yaw=[(a, 180), (gb + 1, 0)], z=[(f, lf(f)) for f in range(a, b)], face=[(a, 'happy'), (gb + 1, 'shock'), (gb + 7, 'angry_teeth')], hip=[(a, .02), (gb - 1, .02), (gb + 2, -.05), (gb + 6, .0, 'over')], lean=[(a, -3), (gb, -3), (gb + 3, 15, 'out'), (gb + 9, 4), (b, 8)], head=[(a, (0, .01, 5)), (gb, (0, .01, -4)), (gb + 3, (.0, -.045, -13), 'out'), (gb + 9, (0, -.03, 0))])
    kick = lambda f, k: (.10 * math.sin((f - gb) * .85 + (0 if k > 0 else 3.1)))
    s.legpose = [(f, f + 1, {k: ((k * .09 + .3 * kick(f, k), -.02, .30), (k * .08 + kick(f, k), -.02, .06 + .05 * abs(math.sin((f - gb) * .85 + (0 if k > 0 else 3.1)))), (k * .6, 0, -.5)) for k in (1, -1)}) for f in range(gb + 3, b)]
    s.arm = {k: [(a, ('at', k * .25, .52)), (gb + 3, ('at', k * .30, .44), 4)] + [(gb + 6 + 4 * i, ('at', k * (.33 if (i + (k > 0)) % 2 else .27), .16 if (i + (k > 0)) % 2 else .46), 4) for i in range(6)] for k in (1, -1)}; s.bake(a, b, cam.pos)
    g = Actor('gd', 'soldier', 'soldier', size=1.10); g.set(x=[(a, X + 1.15), (gb - 4, X + .52, 'lin')], y=[(a, 1.38)], yaw=[(a, -45)], face=[(a, 'determined'), (gb, 'angry_teeth'), (gb + 7, 'smug')], lean=[(a, -7), (gb - 4, -8), (gb, -14, 'in'), (gb + 5, 5, 'over')], hip=[(a, 0), (gb - 2, -.05), (gb + 4, .02, 'over')]); g.walk(a, gb - 4, 5, 1); g.arm = {-1: [(a, ('hang',)), (gb, ('w', lambda f: s.M[f] @ Vector((.10, -.06, .24))), 8)], 1: [(a, ('at', .27, .34)), (gb + 6, ('at', .20, .36))]}; g.far = [(1, a, b), (-1, a, b)]; g.bake(a, b, cam.pos)
    lt = lantern(34); hold(lt, a, b, lambda f: Matrix.Translation(g.HW[1][f] + Vector((0, -.05, .0))) @ Matrix.Rotation(math.radians(13 * math.sin(f * .42)), 4, 'Y')); cam.bake()


def bust(a, b, cam, fn, by=1.55):
    """his collar stays in the guard's fist"""


@seg('p08', S[8] - 1, S[9])
def p08(a, b):
    """tight: he hangs from the fist and announces himself with one finger up; spit, hair, scarf; the guard at the edge is not impressed"""
    town(3.2, seed=1, lit={2: {(0, 0), (0, 1), (1, 1)}, 1: {(1, 0)}, 3: {(1, 1)}}, doors=False); q = T.at(8, 'beethoven'); cam = Cam().shot(a, b, [(a, (.0, -.55, 1.26), (.10, 1.4, 1.22), 36), (q - 1, (.0, -.42, 1.26), (.08, 1.4, 1.22), 36), (q + 3, (.06, -.48, 1.27), (.12, 1.4, 1.25), 36, 'out'), (b, (.06, -.44, 1.27), (.12, 1.4, 1.25), 36)])
    s = beet(); s.set(x=[(a, -.10)], y=[(a, 1.4)], z=[(a, .12), (q - 2, .10), (q + 3, .16, 'out'), (b, .12)], face=[(a, 'determined')], lean=[(a, 0), (T.at(8, 'i'), 5), (q - 2, -4), (q + 3, 6, 'out'), (b, 2)], head=[(a, (0, -.02, 0)), (q - 2, (0, -.045, -6)), (q + 3, (0, .02, 6), 'out'), (q + 12, (0, 0, -2))]); s.talk(T.say(8), 'fired_up', 'DODT'); s.legpose = [(a, b, {1: ((.10, -.02, .30), (.10, -.02, .04), (.6, 0, -.5)), -1: ((-.10, -.02, .30), (-.10, -.02, .05), (-.6, 0, -.5))})]
    s.arm = {-1: [(a, ('at', -.28, .20)), (q - 4, ('at', -.30, .06), 5), (q + 1, ('at', -.37, .22), 5)], 1: [(a, ('at', .20, .06)), (T.at(8, 'i') + 1, ('at', .05, .14), 5)]}; s.bake(a, b, cam.pos); fg = tube([(0, 0, 0), (0, 0, .055)], .011, flatmat('RK_ink', INK), order=2); hold(fg, a, b, lambda f: Matrix.Translation(s.HW[-1][f] + Vector((0, -.006, .012)))); show(fg, set(range(q - 2, b)), a, b)
    g = Actor('gd', 'soldier', 'soldier', size=1.10); g.set(x=[(a, .52)], y=[(a, 1.55)], yaw=[(a, -45)], face=[(a, 'deadpan'), (q + 2, 'squeeze'), (q + 11, 'deadpan')], lean=[(a, 1), (q, 1), (q + 4, 11, 'out'), (q + 14, 3)], head=[(a, (0, 0, 0)), (q + 4, (.02, 0, 8), 'out'), (q + 13, (0, 0, 2))]); g.arm = {-1: [(a, ('w', lambda f: s.M[f] @ Vector((.10, .02, .25))))], 1: [(a, ('at', .20, .10))]}; g.far = [(-1, a, b), (1, a, b)]; g.bake(a, b, cam.pos)
    R = random.Random(4)
    for i in range(9):      # spit
        v = Vector((R.uniform(-.012, .016), -.020, R.uniform(.002, .014))); d = ball3(.007 + .004 * R.random(), mats.emit('b_spit', (.80, .90, 1), .9)); hold(d, a, b, lambda f, v=v: Matrix.Translation(s.HM[q] @ Vector((.0, -.05, .10)) + v * max(0, f - q) + Vector((0, 0, -.0011 * max(0, f - q) ** 2))) @ Matrix.Scale(.009, 4)); show(d, set(range(q + 1, min(b, q + 14))), a, b)
    cam.bake()


def two(a, b, zoom=1.0):
    town(3.2, seed=3, lit={2: {(0, 0), (1, 1)}, 1: {(1, 0), (0, 2)}, 3: {(1, 1)}}, doors=False); lamp_post((-.86, 2.45, 0), 2.6, watt=85)


@seg('p09a', S[9], T.at(9, 'youre') - 3)
def p09a(a, b):
    """the guard looks him up and down with the lantern: patch, scarf, hair with a leaf in it; pats his head like a dog"""
    two(a, b); cs, gd = T.at(9, 'course'), T.at(9, 'guard'); cam = Cam().shot(a, b, [(a, (.05, -1.25, 1.16), (.05, 1.5, 1.04), 34), (b, (.10, -1.0, 1.18), (.12, 1.5, 1.10), 34)]); s = beet(); s.set(x=[(a, -.30)], y=[(a, 1.5)], yaw=[(a, 45)], face=[(a, 'determined'), (cs + 3, 'happy'), (gd + 2, 'deadpan'), (gd + 14, 'annoyed')], lean=[(a, 4), (cs, 0), (cs + 6, 6, 'over'), (gd, 3), (gd + 4, -4)], hip=[(a, 0), (cs + 2, .02), (gd + 2, 0)] + [k for i in range(3) for k in ((gd + 4 + 7 * i, 0), (gd + 7 + 7 * i, -.035, 'out'))], head=[(a, (0, 0, 0)), (cs + 5, (0, .01, 5))] + [k for i in range(3) for k in ((gd + 4 + 7 * i, (0, 0, 0)), (gd + 7 + 7 * i, (0, -.03, 3), 'out'))]); s.arm = {1: [(a, ('at', .12, .14)), (cs + 4, ('at', .20, .20)), (gd + 6, ('hang',))], -1: [(a, ('at', -.05, .10))]}; s.bake(a, b, cam.pos)
    g = Actor('gd', 'soldier', 'soldier', size=1.10); lz = lambda f: 1.10 + .32 * math.sin((f - a) * .11 + 1.2); g.set(x=[(a, .34)], y=[(a, 1.42)], yaw=[(a, -45)], face=[(a, 'skeptical')], lean=[(a, -8), (cs, -4), (gd, 0), (gd + 5, -6)], head=[(f, (0, .012 * math.sin(f * .2), 4 * math.sin(f * .11))) for f in range(a, b, 3)]); g.talk(T.say(9, 'of', 'are'), 'deadpan'); g.talk(T.say(9, 'said', 'guard') if False else [], 'deadpan')
    g.arm = {-1: [(a, ('w', lambda f: (-.02, 1.4, lz(f)))), (gd - 3, ('w', lambda f: (-.02, 1.4, lz(f))))] + [k for i in range(3) for k in ((gd + 3 + 7 * i, ('w', lambda f: s.HM[f] @ Vector((.05, -.05, .56))), 5 if i == 0 else 3), (gd + 7 + 7 * i, ('w', lambda f: s.HM[f] @ Vector((.05, -.05, .43))), 3))], 1: [(a, ('hip',))]}; g.far = [(-1, a, b), (1, a, b)]; g.bake(a, b, cam.pos)
    belt = lantern(30); hold(belt, a, b, lambda f: Matrix.Translation(g.M[f] @ Vector((.12, -.08, -.02))) @ Matrix.Rotation(math.radians(6 * math.sin(f * .3)), 4, 'Y'))
    lf = ball3(.03, mats.flat('b_leaf', (.62, .30, .04), .8), sc=(1, .2, .5)); hold(lf, a, b, lambda f: s.HM[f] @ Matrix.Translation((-.16, -.05, .42)) @ Matrix.Rotation(.6, 4, 'Y') @ Matrix.Diagonal((.045, .006, .020, 1))); cam.bake()


@seg('p09b', T.at(9, 'youre') - 3, S[10])
def p09b(a, b):
    """he pulls the neat portrait from behind his back and holds it beside the wild face; Beethoven copies the smile, flattens his hair, it springs back up"""
    two(a, b); tr, bt, lk = T.at(9, 'tramp'), T.at(9, 'beethoven'), T.at(9, 'look'); cam = Cam().shot(a, b, [(a, (.06, -.85, 1.18), (.08, 1.5, 1.12), 34), (bt - 6, (.05, -.80, 1.19), (.07, 1.5, 1.14), 34), (bt + 6, (.08, -.74, 1.21), (.11, 1.5, 1.16), 34), (b, (.08, -.68, 1.21), (.11, 1.5, 1.16), 34)])
    s = beet(); s.set(x=[(a, -.32)], y=[(a, 1.5)], yaw=[(a, 45), (bt + 8, 0)], face=[(a, 'annoyed'), (tr + 1, 'shock'), (bt + 3, 'side_eye'), (bt + 11, 'ring_blush_smile'), (lk + 4, 'cheesy_grin')], lean=[(a, 3), (tr, 3), (tr + 4, -7, 'out'), (bt + 6, 2), (lk, -2)], head=[(a, (0, 0, 0)), (tr + 4, (-.01, .01, -6), 'out'), (bt + 5, (.02, 0, 9)), (bt + 14, (0, .0, 0)), (lk, (0, -.025, 0)), (lk + 5, (0, .015, 0), 'over')])
    s.arm = {1: [(a, ('hang',)), (tr + 4, ('at', .22, .24), 5), (bt + 12, ('at', .19, .52), 7), (lk - 1, ('at', .17, .44), 4), (lk + 5, ('at', .25, .30), 6)], -1: [(a, ('at', -.05, .10)), (tr + 4, ('hang',), 5), (bt + 12, ('at', -.19, .52), 7), (lk - 1, ('at', -.17, .44), 4), (lk + 5, ('at', -.25, .30), 6)]}; s.bake(a, b, cam.pos)
    g = Actor('gd', 'soldier', 'soldier', size=1.10); g.set(x=[(a, .46)], y=[(a, 1.40)], yaw=[(a, -45)], face=[(a, 'deadpan')], lean=[(a, 0), (tr, -5), (tr + 6, 3), (bt, 2), (bt + 5, 5)], head=[(a, (0, 0, 0)), (lk - 2, (0, 0, 0)), (lk + 2, (0, -.01, 7)), (lk + 8, (0, 0, -6)), (lk + 14, (0, 0, 6))]); g.talk(T.say(9, 'youre', 'tramp') + T.say(9, 'beethoven', 'that'), 'deadpan')
    # the portrait comes from behind his back, round his side, then in front of him: never through him
    def PP(f): return Vector((.52, 1.66, .98)).lerp(Vector((.07, 1.46, .98)), SM(f, bt - 17, 8)).lerp(Vector((.16, 1.24, 1.20)), SM(f, bt - 10, 9))
    g.arm = {-1: [(a, ('at', -.10, .12)), (tr - 1, ('at', -.36, .20), 4), (tr + 8, ('at', .06, -.06), 6), (bt - 12, ('w', lambda f: PP(f) - Vector((.02, 0, .20))), 6)], 1: [(a, ('hip',))]}; g.far = [(-1, a, b), (1, a, b)]; g.bake(a, b, cam.pos)
    po = pic('portrait', .33, .44); hold(po, a, b, lambda f: Matrix.Translation(PP(f)) @ Matrix.Rotation(math.radians(3 * math.sin(f * .14) * SM(f, bt - 4, 6) - 10 * (1 - SM(f, bt - 10, 9))), 4, 'Y')); show(po, set(range(bt - 17, b)), a, b)
    belt = lantern(30); hold(belt, a, b, lambda f: Matrix.Translation(g.M[f] @ Vector((.12, -.08, -.02))) @ Matrix.Rotation(math.radians(6 * math.sin(f * .3)), 4, 'Y')); cam.bake()      # the lantern stays on his belt, as in the view before
