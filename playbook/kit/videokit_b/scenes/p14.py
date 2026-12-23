from scenes_common import *
from p11 import director
S14, S15, S16 = S[14], S[15], S[16]; M14 = T.at(14, 'mayor') + 2


def dawn():
    daysky(.9); d = Vector((-.6, -.55, .55)); light(0, d, (1.05, .99, .92), (.56, .54, .62), (.84, .82, .88))


@seg('p14a', S[14], M14)
def p14a(a, b):
    """very, very sorry: guard and director bow on every "very"; the guard brushes the coat, the mayor lowers a new hat on the wild hair and it hops straight back up"""
    dawn(); street(3.0, seed=2); ground((40, 14), mats.setts('b_sett', (.40, .36, .33), (.29, .27, .26), (.10, .09, .08)), (0, 0, 0)); v1, v2, so = T.at(14, 'very'), T.at(14, 'very', 1), T.at(14, 'sorry'); hb = so + 10; cam = Cam().shot(a, b, [(a, (.0, -2.45, 1.16), (.0, 1.2, .98), 33), (so, (.0, -2.25, 1.18), (.0, 1.2, 1.02), 33), (so + 12, (-.17, -2.45, 1.22), (-.17, 1.2, 1.05), 33), (b, (-.17, -2.35, 1.22), (-.17, 1.2, 1.06), 33)])
    s = beet(); s.set(x=[(a, 0)], y=[(a, 1.2)], yaw=[(a, 0)], face=[(a, 'deadpan'), (v2, 'side_eye'), (so + 2, 'smug'), (hb, 'surprise'), (hb + 9, 'deadpan')], head=[(a, (0, 0, 0)), (hb - 2, (0, 0, 0)), (hb + 2, (0, -.035, 0), 'out'), (hb + 8, (0, .015, 0), 'over'), (hb + 14, (0, 0, 0))], lean=[(a, 0), (so - 4, 0)] + [(so + 3 + 5 * i, 3 if i % 2 else -2) for i in range(7)]); s.arm = {1: [(a, ('at', .10, .12))], -1: [(a, ('at', -.10, .12))]}; s.bake(a, b, cam.pos)
    def bows(k): return [(a, 0)] + [q for y in (v1, v2, so) for q in ((y - 4, 0), (y + 1, k * 21, 'out'), (y + 7, 0))]
    g = Actor('gd', 'soldier', 'soldier'); g.set(x=[(a, .55)], y=[(a, 1.05)], yaw=[(a, -45)], face=[(a, 'sad_tears'), (v1, 'squeeze'), (so + 8, 'worried')], lean=bows(-1) + [(so + 14, -8), (b, -8)], hip=[(a, 0)] + [q for y in (v1, v2, so) for q in ((y - 4, 0), (y + 1, -.06, 'out'), (y + 7, 0))]); bz = lambda f: .88 + .07 * math.sin((f - so) * .75); g.arm = {-1: [(a, ('at', -.10, .05)), (so + 13, ('w', lambda f: (.17, 1.12, bz(f))), 6)], 1: [(a, ('at', -.02, .02)), (so + 13, ('hip',), 6)]}; g.far = [(-1, a, b)]; g.bake(a, b, cam.pos)
    br = empty('BRUSH'); box((.035, .05, .15), wood(), (0, 0, -.075), par=br, base=False, bev=.012); box((.030, .045, .13), mats.flat('b_bris', (.10, .08, .07), .9), (-.030, 0, -.075), par=br, base=False); hold(br, a, b, lambda f: Matrix.Translation(g.HW[-1][f] + Vector((-.01, -.03, .06))) @ Matrix.Rotation(.12, 4, 'Y')); show_all(br, set(range(a, b)), a, b)
    dm = mats.flat('c_dust', (.60, .55, .50), .9)
    for i in range(8): f0 = so + 13 + 5 * i; d = ball3(.03, dm, seg=10); d.visible_shadow = False; hold(d, a, b, lambda f, f0=f0, i=i: Matrix.Translation((.16 + .008 * max(0, f - f0), 1.05, .86 + .03 * (i % 3) + .004 * max(0, f - f0))) @ Matrix.Scale(max(.001, .030 * math.sin(math.pi * min(1, max(0, f - f0) / 11.))), 4)); show(d, set(range(f0, min(b, f0 + 11))), a, b)
    q = director(body='pyj3', k=1); q.set(x=[(a, -.56), (so - 4, -.56), (so + 6, -.99, 'lin')], y=[(a, 1.42)], yaw=[(a, 45)], face=[(a, 'terrified'), (v1, 'squeeze'), (so + 8, 'terrified')], lean=bows(1), hip=[(a, 0)] + [z for y in (v1, v2, so) for z in ((y - 4, 0), (y + 1, -.06, 'out'), (y + 7, 0))]); q.arm = {-1: [(a, ('at', .06, .10))], 1: [(a, ('at', .12, .08))]}; q.walk(so - 4, so + 6, 5, -1); q.bake(a, b, cam.pos)
    m = Actor('may', 'shopman', 'mayor', size=1.04); m.hat('tophat', .58, .27); mx = so + 2; m.set(x=[(a, -2.0), (mx - 12, -2.0), (mx + 6, -.46, 'lin')], y=[(a, .92)], yaw=[(a, 45)], face=[(a, 'cheesy_grin'), (hb + 6, 'nervous')], lean=[(a, 4), (hb, 7), (hb + 8, -3, 'over')]); m.walk(mx - 12, mx + 6, 5, 1); up = lambda f: SM(f, mx, hb - mx); pop = lambda f: .16 * abs(math.sin((f - hb - 3) * .30)) * math.exp(-max(0, f - hb - 3) / 9.) if f > hb + 3 else 0
    HP = lambda f: (m.HW[1][f] + Vector((.02, -.04, .0))) if f <= hb else s.HM[f] @ Vector((0, -.045, .44)) + Vector((0, 0, pop(f)))
    m.arm = {1: [(a, ('at', .22, .16)), (mx + 2, ('at', .26, .30), 7), (hb, ('w', lambda f: s.HM[f] @ Vector((-.10, -.05, .47))), 7), (hb + 9, ('at', .22, .30), 7)], -1: [(a, ('at', -.06, .08))]}; m.far = [(1, a, b)]; m.bake(a, b, cam.pos)
    im = os.path.join(KITS[0], 'hats', 'tophat.png'); th = quad('hat_n', .50, .41, cardmat(im, 0, 1, (0, 0, .2, .2)), coll('CAST')); W0 = lambda f: s.HM[f] @ Vector((0, -.05, .56)); hold(th, a, b, lambda f: Matrix.Translation((m.HW[1][f] + Vector((.10, -.04, .09))).lerp(W0(f) + Vector((0, 0, pop(f))), SM(f, hb - 6, 6))) @ Matrix.Rotation(math.radians(9 * math.sin((f - hb) * .5) * math.exp(-max(0, f - hb) / 9.)) if f > hb else 0, 4, 'Y')); cam.bake()


@seg('p14b', M14, S[15])
def p14b(a, b):
    """the fancy coach from behind: gold curls, two big wheels, his face in the back window; he waves the new hat like a flag and the ducks run after him"""
    dawn(); ground((60, 90), mats.setts('b_sett', (.40, .36, .33), (.29, .27, .26), (.10, .09, .08)), (0, 40, 0)); go = lambda f: 1.9 + .008 * (f - a) + .0006 * max(0, f - a) ** 2
    for q in (-1, 1): 
        for i in range(5): h = facade(0, 2.5, 4.6 + .4 * (i % 2), 0, COL[(i + (q > 0) * 3) % 6], i + 3 * (q > 0), floors=3, flowers=True)
    # the fronts are built facing the lens; turn each block to line the street
    hs = [o for o in bpy.context.scene.objects if o.parent is None and o.type in ('MESH', 'EMPTY') and not o.name.startswith(('Plane', 'Grid'))]; cuts = []; n = len(hs) // 10
    for k in range(10):
        q = -1 if k < 5 else 1; i = k % 5; e = empty('BLK%d' % k); [setattr(o, 'parent', e) for o in hs[k * n:(k + 1) * n]]; e.location = (q * 1.95, 2.4 + 2.55 * i, 0); e.rotation_euler = (0, 0, q * -math.pi / 2)
    cam = Cam().shot(a, b, [(a, (.10, -1.7, 1.12), (.0, 3, .98), 32), (b, (.10, -1.1, 1.18), (.0, 6, 1.0), 32)]); C = empty('COACH'); rd = mats.flat('o_red', (.50, .03, .05), .25); gd = gold(); wd = mats.flat('o_wheel', (.70, .42, .08), .35)
    B = empty('BODY', (0, 0, 0), C); W_, H0, H1 = 1.02, .50, 1.62; ow, oz, oh = .56, .98, .50
    for sz, lo in ((((W_ - ow) / 2, .9, H1 - H0), (-(W_ + ow) / 4, .45, H0)), (((W_ - ow) / 2, .9, H1 - H0), ((W_ + ow) / 4, .45, H0)), ((ow, .9, oz - H0), (0, .45, H0)), ((ow, .9, H1 - oz - oh), (0, .45, oz + oh))): box(sz, rd, lo, par=B, bev=.012)
    box((ow, .02, oh), mats.flat('o_in', (.12, .05, .04), .9), (0, .62, oz), par=B, base=True, bev=0); [box((ow + .10, .04, .05), gd, (0, -.01, z), par=B) for z in (oz - .05, oz + oh)]; [box((.05, .04, oh), gd, (q * (ow / 2 + .025), -.01, oz), par=B) for q in (-1, 1)]; box((W_ + .14, 1.04, .09), rd, (0, .45, H1), par=B, bev=.03); [ball3(.05, gd, (q * .52, -.02, H1 + .13), B) for q in (-1, 1)]; tube([(-.50, -.03, H1 + .10), (-.25, -.03, H1 + .20), (0, -.03, H1 + .12), (.25, -.03, H1 + .20), (.50, -.03, H1 + .10)], .020, gd, B); ball3(.06, gd, (0, -.03, H1 + .17), B)
    for q in (-1, 1): tube([(q * .38, -.03, .58), (q * .20, -.03, .70), (q * .10, -.03, .60), (q * .20, -.03, .55), (q * .26, -.03, .62)], .014, gd, B); tube([(q * .40, .1, .52), (q * .52, .0, .36), (q * .40, -.02, .28)], .022, iron(), C)
    whs = []
    for q in (-1, 1): w = empty('WH', (q * .64, .25, .42), C); lathe([(.36, -.03), (.42, -.03), (.42, .03), (.36, .03), (.36, -.03)], wd, rot=(0, math.pi / 2, 0), par=w, seg=36); lathe([(.07, -.05), (.07, .05), (0, .06)], gd, rot=(0, q * math.pi / 2, 0), par=w, seg=18); [tube([(0, 0, 0), (0, .37 * math.cos(t), .37 * math.sin(t))], .014, wd, w, order=2) for t in (6.283 * k / 8 for k in range(8))]; whs.append(w)
    for w in whs: keyxyz(w, 'rotation_euler', {f: (-(go(f) - 1.9) / .42, 0, 0) for f in range(a, b)})
    rk = lambda f: math.radians(2.2 * math.sin((f - a) * .5)); keyxyz(B, 'rotation_euler', {f: (0, rk(f), 0) for f in range(a, b)}); hold(C, a, b, lambda f: Matrix.Translation((0, go(f), .010 * abs(math.sin((f - a) * .9)))))
    dv = Actor('drv', 'shopman', 'mayor', size=.86); dv.hat('tophat', .58, .27); dv.set(x=[(a, .0)], y=[(f, go(f) + 1.15) for f in range(a, b)], z=[(a, 1.12)], yaw=[(a, 180)]); dv.nolegs = [(a, b)]; dv.arm = {1: [(a + 9 * i, ('at', .22, .40 if i % 2 else .22), 5) for i in range(9)], -1: [(a, ('at', -.16, .12))]}; dv.bake(a, b, cam.pos)
    s = beet(size=.92); s.set(x=[(f, .02 + .5 * math.sin(rk(f))) for f in range(a, b)], y=[(f, go(f) + .22) for f in range(a, b)], z=[(a, .14)], yaw=[(a, 0)], face=[(a, 'happy'), (T.at(14, 'fancy'), 'proud'), (T.at(14, 'coach'), 'laugh')], lean=[(f, 5 * math.sin((f - a) * .4)) for f in range(a, b)]); s.nolegs = [(a, b)]; s.arm = {1: [(a + 5 * i, ('at', .22 if i % 2 else .30, .40), 5) for i in range(16)], -1: [(a, ('at', -.12, .12))]}; s.bake(a, b, cam.pos); th = quad('hat_w', .38, .31, cardmat(os.path.join(KITS[0], 'hats', 'tophat.png'), 0, 1, (0, 0, .2, .2)), coll('CAST')); hold(th, a, b, lambda f: Matrix.Translation(s.HW[1][f] + Vector((.02, -.03, .10))) @ Matrix.Rotation(math.radians(16 * math.sin((f - a) * .628 - .6)), 4, 'Y'))      # the hat the mayor gave him, waved like a flag
    for i in range(4):
        d = duck(None); m = 1.0 if i == 0 else .70; f0 = 3 * i; X_ = (.0, -.26, .27, .04)[i]; Y_ = lambda f, i=i: go(f) - .55 - .30 * i - .10 * math.sin(f * .2 + i) - .002 * (f - a) * i
        hold(d, a, b, lambda f, X_=X_, Y_=Y_, m=m, i=i: Matrix.Translation((X_ + .05 * math.sin(f * .17 + i), Y_(f), .05 * abs(math.sin((f + 2 * i) * .8)))) @ Matrix.Rotation(math.pi / 2 - .25 * (1 if X_ > 0 else -1), 4, 'Z') @ Matrix.Rotation(.18 * math.sin((f + 2 * i) * .8), 4, 'X') @ Matrix.Scale(m, 4))
    dm = mats.flat('o_dust', (.70, .62, .50), .9)
    for i in range(18): f0 = a + 3 * i; q = (-1, 1)[i % 2]; d = ball3(.03, dm, seg=10); d.visible_shadow = False; hold(d, a, b, lambda f, f0=f0, q=q: Matrix.Translation((q * (.64 + .004 * max(0, f - f0)), go(f0) - .10 - .01 * max(0, f - f0), .05 + .009 * max(0, f - f0))) @ Matrix.Scale(max(.001, .085 * math.sin(math.pi * min(1, max(0, f - f0) / 15.))), 4)); show(d, set(range(f0, min(b, f0 + 15))), a, b)
    cam.bake()


@seg('p15', S[15], S[16])
def p15(a, b):
    """the police chief: first the hat, then one eye behind the poster column; he notes something in his little book, and slides back"""
    dawn(); street(3.6, seed=0); ground((40, 14), mats.setts('b_sett', (.40, .36, .33), (.29, .27, .26), (.10, .09, .08)), (0, 0, 0)); po, dn = T.at(15, 'police'), T.at(15, 'done'); cam = Cam().shot(a, b, [(a, (.0, -1.9, 1.18), (.05, 1.4, 1.06), 34), (dn, (.10, -1.25, 1.22), (.16, 1.4, 1.14), 34), (b, (.12, -1.12, 1.23), (.18, 1.4, 1.15), 34)]); CX, CY, R_ = -.42, 1.30, .46
    cr = mats.flat('l_col', (.22, .34, .26), .6); lathe([(R_ + .07, 0), (R_ + .07, .22), (R_, .27), (R_, 2.10), (R_ + .10, 2.14), (R_ + .10, 2.24), (R_ * .8, 2.40), (.10, 2.62), (0, 2.66)], cr, (CX, CY, 0), seg=56); ball3(.07, gold(), (CX, CY, 2.70))
    def wrap(name, w, h, z, t0):      # a poster that follows the round column
        W0 = pic(name, 1, 1); mt = W0.data.materials[0]; bpy.data.objects.remove(W0); bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap'); n = 16; r = R_ + .006; V = [[bm.verts.new((CX + r * math.sin(t0 + (i / n - .5) * w / r), CY - r * math.cos(t0 + (i / n - .5) * w / r), z + h * (j - .5))) for j in (0, 1)] for i in range(n + 1)]
        for i in range(n):
            f = bm.faces.new((V[i][0], V[i + 1][0], V[i + 1][1], V[i][1])); [setattr(l[uv], 'uv', c) for l, c in zip(f.loops, ((i / n, 0), ((i + 1) / n, 0), ((i + 1) / n, 1), (i / n, 1)))]
        return obj('poster', bm, mt, smooth=80)
    wrap('portrait', .48, .64, 1.22, -.05); wrap('quiet', .42, .22, .60, .30); wrap('portrait', .30, .40, 1.80, .75); wrap('quiet', .36, .19, 1.78, -.45)
    s = Actor('pol', 'crowd4', 'police', size=1.04); s.hat('bicorne', .62, .27); out = lambda f: SM(f, po - 9, 7) * .55 + SM(f, po + 3, 7) * .45; s.set(x=[(f, CX + .30 + .36 * out(f) - .36 * SM(f, b - 7, 8)) for f in range(a, b)], y=[(a, 1.62)], yaw=[(a, 45), (po + 6, 0), (dn - 2, 45), (dn + 9, 0)], face=[(a, 'squint'), (po + 6, 'side_eye'), (dn - 1, 'look_down'), (dn + 9, 'squint')], lean=[(a, 13), (po + 8, 11), (dn, 8), (b, 11)], head=[(a, (0, 0, 0)), (dn, (.01, -.02, 6)), (dn + 10, (0, 0, -4))], hip=[(a, -.04)]); s.walk(po - 9, po + 9, 5, 1); s.walk(b - 8, b + 6, 4, 1)
    wr = lambda f: Vector((.10 + .035 * math.sin(f * .55) + .0012 * (f - dn), 0, .17 + .012 * math.sin(f * 1.7))); s.arm = {1: [(a, ('at', .20, .10)), (dn - 3, ('at', .17, .10), 6)], -1: [(a, ('at', -.10, .20)), (dn - 1, ('at', .03, .20), 6), (dn + 3, ('at', .09, .19), 4)] + [(dn + 6 + 3 * i, ('at', .06 + .05 * (i % 2), .18 + .01 * (i % 3)), 3) for i in range(6)]}; s.far = [(1, a, b), (-1, a, b)]; s.bake(a, b, cam.pos)
    nb = empty('NB'); box((.15, .02, .19), mats.flat('l_nb', (.10, .20, .40), .6), (0, .012, 0), par=nb, base=False); box((.135, .008, .175), mats.flat('g_paper', (.86, .82, .70), .8), (0, -.002, 0), par=nb, base=False, bev=0); [box((.09, .004, .006), mats.flat('rp_blk', (.01, .01, .01)), (-.01, -.007, .055 - .03 * i), par=nb, base=False, bev=0) for i in range(3)]; hold(nb, a, b, lambda f: Matrix.Translation(s.HW[1][f] + Vector((-.02, -.035, .06))) @ Matrix.Rotation(-.15, 4, 'Y')); pn = tube([(0, 0, 0), (-.03, 0, .10)], .008, gold(), order=2); hold(pn, a, b, lambda f: Matrix.Translation(s.HW[-1][f] + Vector((.02, -.05, -.03))))
    pg = bird(None); hold(pg, a, b, lambda f: Matrix.Translation((CX + .30, CY - .05, 2.43)) @ Matrix.Rotation(math.pi * (f > po + 4), 4, 'Z') @ Matrix.Scale(.9, 4)); cam.bake()
