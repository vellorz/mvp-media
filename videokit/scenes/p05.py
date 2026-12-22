from places import *
A0, CUT, A1 = T.line(4)[0] - 4, T.line(5)[0] - 4, T.line(6)[0] - 4


@seg('p05a', A0, CUT)
def p05a(a, b):
    """two friends beg with flowers and cake; the general sniffs, stamps the pass, points at the road"""
    dawnsky(); field(((.16, .22, .06), (.24, .27, .10)), loc=(0, 34, 0)); en, fine, walk = T.at(4, 'enemy', 1), T.at(4, 'fine'), T.at(4, 'walk')
    tent((.95, 5.2, 0), 1.7, 0, (.62, .58, .46), (.42, .10, .08)); tent((-3.4, 8.5, 0), 1.2, .4); tent((4.6, 9.5, 0), 1.2, -.4); campfire((-1.9, 4.2, 0), .8); rick_tree.grass('gr', [(-3, -2.0, 3.6, 5)], 0.0, per_m2=60, height=(.05, .12), seed=5, avoid=[(-.1, .5, 1.6, 2.6)])
    for x, y, h in ((-6, 22, 4.8), (4.5, 26, 5.4), (-1.5, 30, 5)): rick_tree.street_tree('t%d' % x, (x, y, 0), h, 3.0, seed=int(x + 20), green=(.10, .19, .04))
    fp = cyl(.025, 2.6, mats.flat('vk_pole', (.30, .16, .06), .7), (2.05, 3.6, 0)); bm = bmesh.new(); V = [[bm.verts.new((-.95 * i / 12, .05 * math.sin(i * .9), .55 * j)) for j in (0, 1)] for i in range(13)]; [bm.faces.new((V[i][0], V[i + 1][0], V[i + 1][1], V[i][1])) for i in range(12)]; obj('flag', bm, stripes('g_flag', ((.36, .04, .07), (.72, .48, .10), (.36, .04, .07)), 5.4, 'Z'), (2.04, 3.6, 1.98), smooth=60)
    tw = mats.planks('g_table', (.36, .19, .08), .16, 'Y'); box((1.15, .62, .05), tw, (.72, .98, .60), bev=.01); [box((.06, .06, .60), tw, (.72 + sx * .50, .98 + sy * .24, 0)) for sx in (-1, 1) for sy in (-1, 1)]; [box((.20, .26, .012), mats.flat('g_paper', (.86, .82, .70), .8), (1.08, .98, .65 + i * .013), (0, 0, .08 * math.sin(i * 2)), bev=0, name='papers') for i in range(9)]; lathe([(.035, 0), (.04, .01), (.03, .05), (.018, .055), (.018, .06), (0, .06)], mats.flat('g_ink', (.04, .06, .16), .2), (.36, 1.12, .65), seg=16, name='inkpot')
    box((1.06, .02, .50), stripes('g_cloth', ((.36, .04, .07), (.30, .03, .06)), 9, 'X'), (.72, .675, .11), bev=.004, name='tablecloth'); box((1.07, .025, .04), mats.flat('vk_brass', (.72, .40, .08), .28, .5), (.72, .674, .13), bev=.004)
    ps = pic('pass', .30, .204, None, (.60, .84, .653), (-math.pi / 2, 0, .06)); st = empty('STAMP'); lathe([(.045, 0), (.045, .03), (.016, .04), (.014, .08), (.028, .11), (.022, .14), (0, .15)], mats.flat('vk_rim', (.20, .085, .03), .6), par=st, seg=18, name='stamp', smooth=60)
    cam = Cam().shot(a, b, [(a, (-.05, -2.35, 1.0), (.05, 1.0, .98), 34), (en - 6, (.0, -2.05, 1.0), (.08, 1.0, 1.0), 34), (en + 10, (.38, -1.15, 1.04), (.55, 1.2, 1.02), 36), (b, (.42, -1.0, 1.04), (.56, 1.2, 1.02), 36)])
    g = Actor('gen', 'shopman', 'enemy', size=1.08, girth=1.12); g.hat('spike', .50, .255); g.set(x=[(a, .78)], y=[(a, 1.50)], z=[(a, -.16)], yaw=[(a, -45), (en - 2, 0), (walk - 5, 45)], face=[(a, 'annoyed'), (T.at(4, 'kindly'), 'content'), (en + 4, 'skeptical'), (fine - 2, 'deadpan')], lean=[(a, 5), (T.at(4, 'kindly') - 4, 5), (T.at(4, 'kindly') + 8, -8), (en, 0), (fine - 6, 3), (fine, -2, 'over'), (walk, 4), (b, 2)], head=[(a, (0, 0, 3)), (T.at(4, 'kindly') + 8, (-.02, -.01, -7)), (en, (0, 0, 0)), (fine, (0, -.02, 0), 'out'), (fine + 8, (0, .0, 0)), (walk, (.01, 0, 5))])
    g.talk(T.say(4, 'fine'), 'deadpan'); g.arm = {-1: [(a, ('hang',)), (en, ('at', -.13, .16)), (fine - 5, ('at', -.15, .33), 6), (fine, ('w', Vector((.57, 1.02, .80))), 4), (fine + 8, ('at', -.15, .20), 6)], 1: [(a, ('hip',)), (en, ('hip',)), (walk - 3, ('at', .17, .12)), (walk + 3, ('at', .44, .33), 5)]}; g.far = [(1, walk - 6, b)]; g.bake(a, b, cam.pos)
    hold(st, a, b, lambda f: Matrix.Translation(g.HW[-1][f] + Vector((0, -.05, -.12))) if f > en - 2 else Matrix.Translation((.46, .92, .65)))
    for n, h, bd, x, y, sz, fc in (('f1', 'gran', 'plum', -.33, .75, .98, [(a, 'innocent'), (en - 6, 'hope' if False else 'happy'), (fine, 'grin')]), ('f2', 'crowd3', 'red', -.72, 1.25, 1.06, [(a, 'cheesy_grin'), (en, 'nervous'), (fine + 6, 'happy')])):
        s = Actor(n, h, bd, size=sz); i = n == 'f2'; k0 = T.at(4, 'asked'); s.set(x=[(a, x - .30), (k0 + 4, x)], y=[(a, y)], yaw=[(a, 45)], face=fc, lean=[(a, 6), (k0 + 4, 4), (k0 + 12, 17), (en, 7), (fine + 5, 0), (fine + 12, 9, 'over')], hip=[(a, 0), (k0 + 4, 0), (k0 + 12, -.09), (en, 0), (fine + 4, -.05), (fine + 9, .05, 'out'), (fine + 14, 0)], head=[(k0 + 4, (0, 0, 0)), (k0 + 12, (.01, -.01, 8)), (en, (0, 0, -4))]); s.walk(a, k0 + 4, 6, 1)
        s.arm = {-1: [(a, ('at', .13, .12)), (k0 + 12, ('at', .30, .24), 8), (en, ('at', .22, .16), 9)], 1: [(a, ('at', .17, .10)), (k0 + 12, ('at', .34, .22), 8), (en, ('at', .26, .14), 9)]}; s.far = [(1, a, b)]; s.bake(a, b, cam.pos)
        if i: o = cakestand(); hold(o, a, b, lambda f, s=s: Matrix.Translation(s.HW[-1][f].lerp(s.HW[1][f], .5) + Vector((.02, -.02, .015))) @ Matrix.Rotation(math.radians(4 * math.sin(f / 5.)), 4, 'Y'))
        else: o = bouquet(); hold(o, a, b, lambda f, s=s: Matrix.Translation(s.HW[-1][f] + Vector((.0, -.04, -.10))) @ Matrix.Rotation(math.radians(12 + 4 * math.sin(f / 6.)), 4, 'Y') @ Matrix.Rotation(math.radians(32), 4, 'X'))
    cam.bake()


@seg('p05b', CUT, A1)
def p05b(a, b):
    """he folds the pass into a paper plane and throws it: he will fly"""
    from p04 import attic
    attic(); pic('calendar', .62, .76, None, (-.52, 2.36, 1.42)); no = T.at(5, 'no'); cam = Cam().shot(a, b, [(a, (.10, -.35, 1.12), (.10, 2.0, 1.16), 38), (b, (.12, -.05, 1.14), (.14, 2.0, 1.16), 38)])
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat', .62, .26); s.set(x=[(a, .0)], y=[(a, 1.7)], yaw=[(a, 45)], face=[(a, 'deadpan'), (no - 2, 'smug'), (no + 6, 'smug_grin')], lean=[(a, 0), (no - 6, -10), (no, 9, 'over'), (b, 3)], hip=[(no - 6, -.03), (no, .02, 'over')], head=[(a, (0, 0, -3)), (no, (.01, 0, 6), 'over'), (b, (0, 0, -3))])
    s.arm = {-1: [(a, ('at', .12, .28)), (no - 5, ('at', -.17, .20), 6), (no, ('at', .34, .30), 4), (no + 14, ('hip',), 9)]}; s.arm[1] = [(a, ('hip',))]; s.bake(a, b, cam.pos)
    bm = bmesh.new(); L = .30; v = {k: bm.verts.new(p) for k, p in dict(n=(L / 2, 0, 0), k=(-L / 2, 0, -.055), a=(-L / 2, .10, .02), b=(-L / 2, -.10, .02), c=(-L / 2, .012, .012), d=(-L / 2, -.012, .012)).items()}; [bm.faces.new([v[i] for i in q]) for q in ('nac', 'nck', 'ndk', 'nbd')]; pl = obj('plane', bm, mats.flat('g_plane', (1.0, .96, .82), .8)); rel = no + 1; v0 = Vector((.075, -.035, .020))
    def P(f):
        if f <= rel: return Matrix.Translation(s.HW[-1][f] + Vector((.03, -.05, .05))) @ Matrix.Rotation(math.radians(-8), 4, 'Y')
        t = f - rel; p = s.HW[-1][rel] + Vector((.03, -.05, .05)) + v0 * t + Vector((0, 0, .02 * math.sin(t * .35) * t * .3)); return Matrix.Translation(p) @ Matrix.Rotation(math.radians(-25), 4, 'Z') @ Matrix.Rotation(math.radians(-12 - 6 * math.sin(t * .35)), 4, 'Y') @ Matrix.Rotation(math.radians(12 * math.sin(t * .3)), 4, 'X')
    hold(pl, a, b, P); cam.bake()
