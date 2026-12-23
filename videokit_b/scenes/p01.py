from setsb import *
from scenes_common import *
M1 = T.at(1, 'because') - 1

Y = [T.at(1, w) for w in ('police', 'locked')] + [T.at(1, 'beethoven'), T.at(1, 'yelling'), T.at(1, 'beethoven', 1)]
SHK = lambda f: sum(ring(f, y, .035, 5, 8) for y in Y)


def grips(a, b, xs, z, shake, y=-.028):
    """fingers that close round the bars in front, moving with them"""
    for i, x in enumerate(xs):
        o = ball3(.021, flatmat('RK_ink', INK), seg=16); hold(o, a, b, lambda f, x=x: Matrix.Translation((x + shake(f), y, z)) @ Matrix.Diagonal((.034, .022, .036, 1)))


@seg('p01a', 0, M1)
def p01a(a, b):
    """tight on the bars: he shakes them and yells into the lens, hair flying, straw dust jumping off the bars"""
    cell(a, b, SHK); cam = Cam().shot(a, b, [(a, (.05, -1.36, 1.12), (0, .4, 1.06), 32), (Y[2] - 2, (.02, -1.55, 1.10), (0, .4, 1.02), 32), (Y[2] + 3, (.0, -1.36, 1.12), (0, .4, 1.05), 32, 'out'), (b, (.0, -1.42, 1.12), (0, .4, 1.04), 32)])
    s = beet(); s.set(x=[(a, -.065)], y=[(a, .34)], face=[(a, 'shout')], head=[(a, (0, 0, 0))] + [k for y in Y[:3] for k in ((y - 3, (0, -.02, -5)), (y + 2, (0, .02, 7), 'out'), (y + 9, (0, 0, 0)))], lean=[(a, 0)] + [k for y in Y[:3] for k in ((y - 3, -5), (y + 2, 6, 'out'), (y + 9, 0))], hip=[(a, 0)] + [k for y in Y[:3] for k in ((y - 3, -.03), (y + 2, .03, 'out'), (y + 9, 0))]); yell(s, [(a + 1, Y[1] - 2), (Y[1], Y[2] - 1), (Y[2], b)])
    s.arm = {k: [(a, ('w', lambda f, k=k: (k * .405 + SHK(f), 0, .84)))] for k in (1, -1)}; s.bake(a, b, cam.pos); grips(a, b, (-.405, .405), .84, SHK); dm = mats.flat('vk_straw', (.72, .50, .14), .9); R = random.Random(2)
    for y0 in Y[:3]:
        for i in range(9): x = R.choice((-1, 1)) * R.uniform(.26, .6); v = R.uniform(-.004, .004); y = y0 + R.randint(0, 9); z0 = R.uniform(1.62, 1.86); fr = R.uniform(.7, 1.4); o = tube([(-.03, 0, 0), (.03, 0, .006)], .004, dm, order=2, res=2); hold(o, a, b, lambda f, x=x, v=v, y=y, z0=z0, fr=fr: Matrix.Translation((x + v * (f - y), -.06, z0 - .0016 * fr * max(0, f - y) ** 2 - .006 * max(0, f - y))) @ Matrix.Rotation(.2 * fr * (f - y) + x * 9, 4, 'Y')); show(o, set(range(y, min(b, y + 22))), a, b)
    cam.bake()


@seg('p01b', M1, S2)
def p01b(a, b):
    """the corridor: the guard on his stool plugs his ears with two bread rolls, the old lady in the cell hides under a pillow, the lantern swings with every yell"""
    cell(a, b, SHK); cam = Cam().shot(a, b, [(a, (.10, -3.0, 1.2), (.06, .2, .92), 32), (b, (.14, -2.75, 1.18), (.10, .2, .95), 32)]); s = beet(); x0 = -.13
    s.set(x=[(a, x0)], y=[(a, .34)], face=[(a, 'shout')], hip=[(a, 0)], lean=[(a, 0)] + [k for y in Y[3:] for k in ((y - 4, -6), (y + 2, 8, 'out'), (y + 10, 0))], head=[(a, (0, 0, 0))] + [k for y in Y[3:] for k in ((y - 3, (0, -.02, -6)), (y + 2, (0, .02, 8), 'out'), (y + 9, (0, 0, 0)))]); s.hops = [(y - 2, .10, 9) for y in Y[3:]]; yell(s, [(a, Y[3] - 2), (Y[3], Y[4] - 8), (Y[4] - 4, b)])
    s.arm = {1: [(a, ('w', lambda f: (.405 + SHK(f), 0, .84))), (Y[4] - 3, ('at', .07, .10), 6)], -1: [(a, ('w', lambda f: (-.405 + SHK(f), 0, .84)))]}; s.bake(a, b, cam.pos); grips(a, b, (-.405,), .84, SHK); on = len(bpy.data.objects)
    g = Actor('gd', 'soldier', 'soldier'); sit(g, a, b, .60, -.40, .50); stool((.60, -.36, 0)); g.set(face=[(a, 'squeeze'), (Y[3] + 4, 'wince'), (Y[4] - 6, 'deadpan'), (Y[4] + 3, 'squeeze')], lean=[(a, 4)] + [k for y in Y[3:] for k in ((y, 4), (y + 3, 11, 'out'), (y + 12, 5))], head=[(a, (0, 0, 0))] + [k for y in Y[3:] for k in ((y, (0, 0, 0)), (y + 3, (.01, -.03, 6), 'out'), (y + 11, (0, 0, 0)))])
    g.arm = {k: [(a, ('at', k * .20, .46))] for k in (1, -1)}; g.bake(a, b, cam.pos)      # a finger in each ear
    BR_ = barrel((-.50, -.75, 0), .84); jm = lambda f: abs(SHK(f)) * 1.6; be = food.beer(None, (0, 0, 0), 1.25); hold(be, a, b, lambda f: Matrix.Translation((-.44, -.80, .548 + jm(f))) @ Matrix.Rotation(3 * SHK(f), 4, 'Y'), fist=False); show_all(be, set(range(a, b)), a, b)      # his big beer hops on the barrel with every yell
    granny(a, b, cam, 'pillow', Y[3:])
    lt = lantern(30); swing(lt, a, b, lambda f: ((0, 7 * math.sin(f * .28) + 160 * SHK(f), 0), (-.80, -.55, 2.02))); cyl(.012, .9, iron(), (-.80, -.55, 2.0)); cam.bake()
