from scenes_common import *
from p10 import YL, PK
S11, S12, S13, S14 = S[11], S[12], S[13], S[14]; C1 = T.at(11, 'and') + 2 if T.at(11, 'and') > 1080 else 1092; C2 = T.at(11, 'still') - 4


def socks(s, r=.021):
    """red striped socks over the drawn feet: they follow the legs"""
    rd, wh = mats.cloth('b_sock', (.66, .05, .05)), mats.cloth('b_sockw', (.90, .87, .80))
    def w(s, a, b, on):
        for k in (1, -1):
            P = {f: [q + Vector((0, -.004, 0)) for q in s.LP[k][f]] for f in range(a, b)}; q = lambda f, u: P[f][3].lerp(P[f][4], u)
            s.tube(f'sock{k}', {f: [q(f, .30), q(f, .65), P[f][4], P[f][4].lerp(P[f][5], .5), P[f][5]] for f in P}, r, rd, on, a, b); s.tube(f'cuff{k}', {f: [q(f, .22), q(f, .42)] for f in P}, r * 1.25, wh, on, a, b, poly=True)
            for i, u in enumerate((.62, .86)): s.tube(f'str{k}{i}', {f: [q(f, u), q(f, u + .09)] for f in P}, r * 1.12, wh, on, a, b, poly=True)
    s.worn.append(w); return s


def pillow():
    """plump, four drawn-out corners, a blue seam stripe"""
    m = mats.cloth('b_pilw', (.93, .92, .90)); e = empty('PIL'); bm = bmesh.new(); n = 14; V = {}
    for q in (-1, 1):
        for i in range(n + 1):
            for j in range(n + 1): u, v = 2. * i / n - 1, 2. * j / n - 1; t = max(0, (1 - u ** 4) * (1 - v ** 4)); k = 1 - .13 * (1 - u * u) * abs(v) - .0; h = 1 - .13 * (1 - v * v) * abs(u); V[q, i, j] = bm.verts.new((.115 * u * h, q * .052 * t ** .5, .165 * v * k))
        for i in range(n):
            for j in range(n): bm.faces.new([V[q, i, j], V[q, i + 1, j], V[q, i + 1, j + 1], V[q, i, j + 1]][::q])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005); obj('pillow', bm, m, par=e, smooth=80); return e


def director(name='dir', body='pyj0', size=1.0, k=0):
    s = Actor(name, 'crowd6', body, size=size, seed='dir'); s.hat('nightcap_b' if k == 0 else 'nightcap_w', .50, .27, stiff=.12, damp=.80); return socks(s)


@seg('p11a', S[11], C1)
def p11a(a, b):
    """middle of the night: the guard, eyes like saucers, pushes his pillow case onto the broom, lifts it and waves it: they give up; the prisoner conducts his own yelling"""
    sh = lambda f: .02 * math.sin(f * 2.1) * (1 if f < C1 - 16 else 0); cell(a, b, sh); gv = T.at(11, 'gave'); cam = Cam().shot(a, b, [(a, (.10, -2.75, 1.2), (.10, .2, .96), 32), (b, (.12, -2.35, 1.2), (.12, .2, 1.02), 32)]); s = beet(); s.set(x=[(a, -.33)], y=[(a, .45)], face=[(a, 'shout'), (gv + 9, 'surprise'), (gv + 13, 'smug_grin')], head=[(f, (0, .012 * math.sin(f * .7), 6 * math.sin(f * .35))) for f in range(a, gv + 8, 2)] + [(gv + 14, (0, 0, 4))], hip=[(f, .02 * math.sin(f * .7)) for f in range(a, b)]); yell(s, [(a, gv + 6)]); s.arm = {1: [(a + 6 * i, ('at', .26, .52 if i % 2 else .22), 6) for i in range(8) if a + 6 * i < gv + 8] + [(gv + 16, ('hip',), 6)], -1: [(a + 6 * i, ('at', -.26, .22 if i % 2 else .52), 6) for i in range(8) if a + 6 * i < gv + 8] + [(gv + 16, ('hip',), 6)]}; s.bake(a, b, cam.pos)
    g = Actor('gd', 'soldier', 'soldier'); g.set(x=[(a, .56)], y=[(a, -.36)], hip=[(a, -.10)], yaw=[(a, 0)], face=[(a, 'dazed'), (gv - 4, 'sad_tears')], lean=[(f, 3 + 3 * math.sin(f * .16)) for f in range(a, b)], head=[(a, (0, -.03, 9)), (gv, (0, -.02, -4))]); g.legpose = [(a, b, {1: ((.17, -.20, .44), (.17, -.22, .02), (.6, -1, 0)), -1: ((-.15, -.20, .44), (-.17, -.18, .02), (-.6, -1, 0))})]
    Z = lambda f: SM(f, gv - 8, 9); wv = lambda f: 16 * math.sin((f - gv) * .42) * SM(f, gv, 5); base = lambda f: Vector((.36, -.62, .58 + .16 * Z(f))); granny(a, b, cam); g.arm = {-1: [(a, ('w', base))], 1: [(a, ('at', .20, .02))]}; g.bake(a, b, cam.pos); lathe([(.17, .50), (.18, .54), (0, .54)], wood(), (.56, -.30, 0), seg=20); [tube([(.56 + .12 * p, -.30 + .10 * q, .5), (.56 + .16 * p, -.30 + .14 * q, 0)], .016, wood(), order=2) for p in (-1, 1) for q in (-1, 1)]
    fl = empty('FLAG'); tube([(0, 0, -.30), (0, 0, .78)], .013, wood(), fl, order=2); n = 14; cl = mats.cloth('b_white', (.90, .90, .88)); bm = bmesh.new(); V = [[bm.verts.new((.36 * i / n, 0, .50 + .26 * j)) for j in (0, 1)] for i in range(n + 1)]; [bm.faces.new((V[i][0], V[i + 1][0], V[i + 1][1], V[i][1])) for i in range(n)]; o = obj('cloth', bm, cl, par=fl, smooth=70); kb = o.shape_key_add(name='Basis'); ks = [o.shape_key_add(name='w%d' % i) for i in (0, 1)]
    for i, kk in enumerate(ks):
        for j, v in enumerate(o.data.vertices): u = v.co.x / .36; kk.data[j].co = v.co + Vector((-.10 * u * u, .06 * u * math.sin(u * 6 + 1.57 * i), -.10 * u * u + .03 * u * math.sin(u * 6 + 1.57 * i)))
        for f in range(a, b): kk.value = .5 + .5 * math.sin(f * .42 + 1.57 * i); kk.keyframe_insert('value', frame=f)
    hold(fl, a, b, lambda f: Matrix.Translation(g.HW[-1][f] + Vector((0, .02, 0))) @ Matrix.Rotation(math.radians(-46 * (1 - Z(f)) - 26 + wv(f)), 4, 'Y')); lt = lantern(30); swing(lt, a, b, lambda f: ((0, 6 * math.sin(f * .2), 0), (-.80, -.55, 2.02))); cyl(.012, .9, iron(), (-.80, -.55, 2.0)); cam.bake()


@seg('p11b', C1, C2)
def p11b(a, b):
    """the corridor: the guard pulls the music director along by the arm; heels first, he slides past the doors in his socks, hugging his pillow, nightcap flying"""
    sky((.01, .015, .05), (.05, .07, .16), 1.0, fill=(.50, .46, .54), fill_strength=.55); st = mats.stone('c_stone', (.34, .33, .34)); fl = mats.setts('c_floor', (.30, .28, .27), (.20, .19, .20), (.06, .05, .05), .42, .30); ground((24, 6), fl, (3, 0, 0)); box((24, .4, 3.6), st, (3, 1.9, 0), bev=0); jn = mats.flat('c_jn', (.10, .09, .10), .95); [box((24, .012, .014), jn, (3, 1.698, .36 * (r + 1)), bev=0) for r in range(9)]; [box((.014, .012, .36), jn, (-3 + .7 * k + .35 * (r % 2), 1.698, .36 * r), bev=0) for r in range(9) for k in range(18)]
    V = .058; X = lambda f: V * (f - a) + .055 * math.sin((f - a) * .52)
    for i in range(5):
        x = -1.1 + 1.9 * i; box((.86, .10, 1.75), mats.flat('c_arch', (.25, .24, .25), .9), (x, 1.68, 0)); box((.70, .08, 1.62), mats.planks('c_door', (.30, .15, .06), .12, 'Z'), (x, 1.62, 0)); box((.24, .04, .18), mats.flat('rp_blk', (.01, .01, .01)), (x, 1.575, 1.22)); [cyl(.010, .18, iron(), (x - .08 + .08 * j, 1.55, 1.22)) for j in range(3)]; box((.05, .05, .14), iron(), (x + .26, 1.57, .75)); text(str(i + 3), .16, mats.flat('b_num', (.86, .74, .42), .5), (x, 1.575, 1.02 - .02)); t = x + .95; tube([(t, 1.68, 1.42), (t, 1.50, 1.36), (t, 1.46, 1.50)], .018, iron()); lathe([(.045, 0), (.06, .09), (0, .09)], iron(), (t, 1.46, 1.48), seg=14)
        fm = ball3(.05, mats.emit('c_fl', (1, .50, .12), 4), (t, 1.46, 1.64)); fm.visible_shadow = False; hold(fm, a, b, lambda f, t=t, i=i: Matrix.Translation((t, 1.46, 1.65)) @ Matrix.Diagonal((.045, .045, .085 + .018 * math.sin(f * 1.3 + i * 2), 1))); l = bpy.data.lights.new('to', 'POINT'); l.energy = 46; l.color = (1, .58, .24); l.shadow_soft_size = .1; o = link(bpy.data.objects.new('to', l)); o.location = (t, 1.15, 1.75)
    light(0, (-.4, -.7, .6), (1.04, .97, .88), (.50, .46, .50), (.80, .75, .78)); cam = Cam().shot(a, b, [(f, (X(f) * .25 + V * (f - a) * .75 + .02, -2.25 + .35 * (f - a) / (b - a), .98), (X(f) * .25 + V * (f - a) * .75 + .05, .6, .90), 33, 'lin') for f in range(a, b + 1, 2)])
    g = Actor('gd', 'soldier', 'soldier'); g.set(x=[(f, X(f) + .42) for f in range(a, b)], y=[(a, .55)], yaw=[(a, 45)], face=[(a, 'determined'), (a + 34, 'effort')], lean=[(f, 15 + 4 * math.sin((f - a) * .52)) for f in range(a, b)], head=[(a, (0, -.01, -6))]); g.walk(a, b + 20, 6, 1); g.far = [(-1, a, b), (1, a, b)]; s = director(); s.set(x=[(f, X(f - 2) - .22) for f in range(a, b)], y=[(a, .62)], yaw=[(a, 45)], z=[(a, 0)], hip=[(a, -.10)], face=[(a, 'asleep'), (T.at(11, 'dragged') + 4, 'shock'), (T.at(11, 'man') + 4, 'annoyed'), (T.at(11, 'towns') if ('towns' in [w[0] for w in T.L[10]]) else T.at(11, 'music') - 2, 'worried')], lean=[(f, -17 + 5 * math.sin((f - a) * .52 - 1)) for f in range(a, b)], head=[(f, (-.01, 0, 5 * math.sin((f - a) * .52 - 2))) for f in range(a, b, 2)])
    s.legpose = [(f, f + 1, {1: ((.20, -.02, .32), (.36, -.02, .035 + .012 * abs(math.sin(f * .8))), (.55, 0, .75)), -1: ((.13, .02, .30), (.25, .02, .035 + .012 * abs(math.cos(f * .8))), (.55, 0, .75))}) for f in range(a, b)]; mid = lambda f: Vector((X(f) + .12, .57, .84 + .015 * math.sin((f - a) * .52)))
    g.arm = {-1: [(a, ('w', mid))], 1: [(a, ('at', .20, .10)), (a + 6, ('at', .24, .18))]}; s.arm = {1: [(a, ('w', mid))], -1: [(a, ('at', .03, .10))]}; s.far = [(1, a, b), (-1, a, b)]; g.bake(a, b, cam.pos); s.bake(a, b, cam.pos)
    pl = pillow(); hold(pl, a, b, lambda f: Matrix.Translation(s.HW[-1][f] + Vector((-.05, .035, .02))) @ Matrix.Rotation(.25, 4, 'Y') ); dm = mats.flat('c_dust', (.60, .55, .50), .9)
    for i in range(12): f0 = a + 5 * i; d = ball3(.03, dm, seg=10); d.visible_shadow = False; hold(d, a, b, lambda f, f0=f0, i=i: Matrix.Translation((X(f0) - .06, .55 + .05 * (i % 3), .03 + .006 * max(0, f - f0))) @ Matrix.Scale(max(.001, .045 * math.sin(math.pi * min(1, max(0, f - f0) / 12.))), 4)); show(d, set(range(f0, min(b, f0 + 12))), a, b)
    cam.bake()


@seg('p11c', C2, S[12])
def p11c(a, b):
    """close on the floor: striped socks skid in, stop on the word, and one toe comes out through the hole and wiggles"""
    cell(a, b); w = T.at(11, 'socks'); X = lambda f: -.50 * (1 - SM(f, a - 3, w - a + 3)) + .02 * ring(f, w, 1, 7, 5); cam = Cam().shot(a, b, [(a, (.09, -1.72, .30), (.07, -.6, .20), 36), (b, (.10, -1.60, .29), (.08, -.6, .19), 36)]); rd, wh = mats.cloth('b_sock', (.66, .05, .05)), mats.cloth('b_sockw', (.90, .87, .80)); ink = flatmat('RK_ink', INK); L = empty('LEGS')
    for i, (x, y) in enumerate(((-.11, -.58), (.10, -.62))):
        e = empty('FT%d' % i, (x, y, 0), L); tube([(0, 0, .20), (-.02, 0, .55), (-.03, 0, 1.0)], .021, ink, e, order=2); R_ = .040; tube([(-.005, 0, .30), (0, 0, .17), (.0, 0, .062), (.05, -.012, .045), (.15, -.03, .044)], R_, rd, e); ball3(R_, rd, (.15, -.03, .044), e, (1.15, 1, 1)); tube([(-.008, 0, .25), (-.010, 0, .31)], R_ * 1.22, wh, e, order=2)
        for z in (.12, .19): lathe([(R_ * 1.06, 0), (R_ * 1.06, .028)], wh, (0, 0, z), par=e, seg=24)
        if i: lathe([(.019, 0), (.027, .004), (.026, .016), (.018, .018)], rd, (.170, -.040, .046), (0, 1.35, -.35), par=e, seg=20); to = empty('TOE', par=e); ball3(.021, ink, (0, 0, 0), to, (1.25, 1, 1)); ball3(.011, mats.flat('b_nail', (.80, .60, .55), .5), (.012, -.016, .008), to, (1.1, .5, .9)); keyxyz(to, 'location', {f: (.184 - .046 * (1 - SM(f, w + 3, 4)), -.052 + .034 * (1 - SM(f, w + 3, 4)), .050) for f in range(a, b)}); keyxyz(to, 'rotation_euler', {f: (0, -.45 * math.sin((f - w) * .8) * SM(f, w + 7, 3), 0) for f in range(a, b)})
    hold(L, a, b, lambda f: Matrix.Translation((X(f), 0, 0)) @ Matrix.Rotation(math.radians(-9 * (1 - SM(f, w - 3, 6))), 4, 'Y')); dm = mats.flat('c_dust', (.60, .55, .50), .9); R = random.Random(3)
    for i in range(0): v = Vector((R.uniform(.006, .024), -.004, R.uniform(.003, .012))); d = ball3(.03, dm, seg=10); d.visible_shadow = False; f0 = w - 5 + i // 2; hold(d, a, b, lambda f, f0=f0, v=v, i=i: Matrix.Translation(Vector((.20 + .02 * (i % 3), -.58 - .05 * (i % 2), .02)) + v * max(0, f - f0)) @ Matrix.Scale(max(.001, .026 * math.sin(math.pi * min(1, max(0, f - f0) / 14.))), 4)); show(d, set(range(f0, min(b, f0 + 14))), a, b)
    g = Actor('gd', 'soldier', 'soldier'); g.set(x=[(a, .30), (w - 4, .52)], y=[(a, -.30)], yaw=[(a, 45)]); g.walk(a, w - 4, 6, 1); g.bake(a, b, cam.pos); cam.bake()


def drain(a, b, t0, fc, setf, armf, camp, nm='dir'):
    """the same man in four coats of colour: the pink runs out of his stripes from the top down"""
    cut = [a, t0, t0 + 4, t0 + 8, b]; out = []
    for i in range(4):
        s = Actor(nm + str(i), 'crowd6', 'pyj%d' % i, seed='dir'); s.hat('nightcap_b' if i < 2 else 'nightcap_w', .50, .27, stiff=.12, damp=.80); socks(s); s.span = [(cut[i], cut[i + 1])]; s.blinks = False; setf(s); armf(s); s.bake(a, b, camp); out.append(s)
    return out


def flame(p, a, b, watt=14):
    """a candle in a holder; p(f) = the hand that carries it"""
    e = empty('CANDLE'); lathe([(0, 0), (.06, .0), (.07, .02), (.02, .02), (.02, .13), (0, .13)], mats.flat('b_cand', (.86, .80, .66), .6), par=e, seg=18); fl = ball3(.018, mats.emit('r_flame', (1, .62, .15), 5), (0, 0, .16), e, (1, 1, 1.8)); fl.visible_shadow = False; l = bpy.data.lights.new('cn', 'POINT'); l.energy = watt; l.color = (1, .64, .30); l.shadow_soft_size = .08; o = link(bpy.data.objects.new('cn', l)); o.parent = e; o.location = (0, -.12, .22); hold(e, a, b, lambda f: Matrix.Translation(p(f) + Vector((0, -.04, .0)))); return e


@seg('p12', S[12], S[13])
def p12(a, b):
    """one look: he lifts the candle, squints, the candle finds the wild face behind the bars, and all the colour runs out of him"""
    cell(a, b); tk, lk, wh = T.at(12, 'took'), T.at(12, 'look'), T.at(12, 'white'); cam = Cam().shot(a, b, [(a, (.0, -2.45, 1.16), (.0, .1, 1.0), 33), (lk, (-.03, -2.15, 1.18), (-.06, .1, 1.04), 33), (wh - 2, (-.08, -1.95, 1.2), (-.14, .1, 1.08), 33), (wh + 4, (-.14, -1.78, 1.20), (-.20, .1, 1.13), 33, 'out'), (b, (-.14, -1.74, 1.20), (-.20, .1, 1.13), 33)])
    granny(a, b, cam); q = beet(); q.set(x=[(a, .335)], y=[(a, .50)], yaw=[(a, -45)], face=[(a, 'deadpan'), (wh + 3, 'smug_grin')], lean=[(a, -4)], head=[(a, (0, 0, -3)), (lk + 6, (0, 0, 3))]); q.arm = {-1: [(a, ('hip',))], 1: [(a, ('hip',))]}; q.bake(a, b, cam.pos)
    def st(s): s.far = [(1, a, wh - 1)]; s.set(x=[(a, -.37)], y=[(a, -.36)], yaw=[(a, 45), (wh - 1, 0)], face=[(a, 'sleepy'), (tk + 2, 'squint'), (lk + 7, 'skeptical'), (wh - 6, 'shock'), (wh, 'stunned')], lean=[(a, 0), (tk, 2), (lk + 3, 13), (wh - 7, 13), (wh - 1, -6, 'out'), (wh + 6, 0)], hip=[(a, 0), (wh - 7, 0), (wh - 2, .03, 'out'), (wh + 9, -.02)], head=[(a, (0, -.02, 6)), (lk + 3, (.02, 0, 0)), (wh - 7, (.02, 0, 0)), (wh - 1, (0, .03, -5), 'out'), (wh + 8, (0, -.01, 0))])
    def ar(s): s.arm = {1: [(a, ('at', .17, .10)), (lk + 1, ('at', .325, .34), 8), (wh + 1, ('at', .24, .20), 5)], -1: [(a, ('at', -.02, .08)), (wh + 1, ('at', -.20, .10), 5)]}
    D = drain(a, b, wh - 1, None, st, ar, cam.pos); flame(lambda f: D[0].HW[1][f], a, b); pl = pillow(); fp = lambda f: min(1, max(0, f - wh) / 9.); hold(pl, a, b, lambda f: Matrix.Translation((D[0].HW[-1][f] + Vector((-.06, .03, .02))).lerp(Vector((-.66, -.42, .07)), fp(f) ** 2)) @ Matrix.Rotation(.2 + 1.35 * fp(f) ** 2, 4, 'Y')); cam.bake()


@seg('p13', S[13], S[14])
def p13(a, b):
    """he points through the bars, almost without a voice; the guard's keys slide off his finger, bounce twice; the prisoner gives a tiny wave"""
    cell(a, b); bt = T.at(13, 'beethoven'); cam = Cam().shot(a, b, [(a, (.02, -2.65, 1.14), (.03, .1, .98), 33), (b, (.02, -2.35, 1.16), (.04, .1, 1.0), 33)]); q = beet(); q.set(x=[(a, .0)], y=[(a, .50)], yaw=[(a, 0)], face=[(a, 'smug_grin'), (bt + 8, 'ring_blush_smile')], lean=[(a, 0), (bt + 4, 3)], head=[(a, (0, 0, 0)), (bt + 8, (0, 0, 7))]); q.arm = {-1: [(a, ('hip',))], 1: [(a, ('hang',)), (bt + 6, ('at', .24, .46), 6)] + [(bt + 11 + 5 * i, ('at', .28 if i % 2 else .21, .47), 4) for i in range(6)]}; q.bake(a, b, cam.pos)
    s = director(body='pyj3', k=1); s.set(x=[(a, -.42)], y=[(a, -.36)], yaw=[(a, 45)], face=[(a, 'terrified')], lean=[(f, 4 + .8 * math.sin(f * 1.9)) for f in range(a, b)], head=[(a, (0, -.03, 0)), (bt, (.02, .0, 3)), (b, (.01, -.02, 0))]); s.talk(T.say(13), 'terrified', 'POLP'); s.arm = {1: [(a, ('at', .20, .18)), (T.at(13, 'that') + 2, ('at', .37, .27), 6)] + [(f, ('at', .37 + .008 * (i % 2), .27 + .02 * (i % 2)), 3) for i, f in enumerate(range(T.at(13, 'that') + 5, b, 3))], -1: [(a, ('at', -.12, .10))]}; s.far = [(1, a, b), (-1, a, b)]; s.bake(a, b, cam.pos); flame(lambda f: s.HW[-1][f], a, b); pl = pillow(); hold(pl, a, b, lambda f: Matrix.Translation((-.66, -.42, .07)) @ Matrix.Rotation(1.55, 4, 'Y'))      # candle still in his hand, pillow where it fell
    dr = bt - 4; g = Actor('gd', 'soldier', 'soldier'); g.set(x=[(a, .50)], y=[(a, -.34)], yaw=[(a, -45)], face=[(a, 'sly' if False else 'smug'), (bt - 2, 'shock'), (bt + 12, 'sad_tears')], lean=[(a, 0), (bt + 1, 0), (bt + 5, 8, 'out'), (bt + 16, 2)], hip=[(a, 0), (bt + 5, .02, 'out'), (bt + 18, -.07)], head=[(a, (0, 0, 0)), (bt + 5, (0, .03, 5), 'out'), (bt + 18, (0, -.03, -8))]); g.arm = {-1: [(a, ('at', -.25, .17)), (bt + 18, ('at', -.24, .34), 7)], 1: [(a, ('hip',)), (bt + 18, ('at', .26, .36), 7)]}; g.far = [(-1, a, b)]; g.bake(a, b, cam.pos)
    granny(a, b, cam); from p10 import key; Q = empty('KEYS'); [tube([(.045 * math.cos(t), 0, .045 * math.sin(t) - .045) for t in (6.283 * k / 14 for k in range(14))], .006, iron(), Q, closed=True)]
    for i in range(3): k = key(Q); k.rotation_euler = (math.radians(-90), 0, 0); k.scale = (.6,) * 3; k.location = (.02 * (i - 1), 0, -.19); k.rotation_euler = (math.radians(-90), math.radians(16 * (i - 1)), 0)
    def KM(f):
        p = g.HW[-1][min(f, dr)] + Vector((0, -.05, 0)); 
        if f <= dr: return Matrix.Translation(p) @ Matrix.Rotation(math.radians(360 * (f - a) / 14. if f < bt - 4 else 20 * math.sin(f)), 4, 'Y')
        z = p.z - .0044 * (f - dr) ** 2; fl = .035; t1 = math.sqrt((p.z - fl) / .0044); u = f - dr - t1; z = z if u < 0 else fl + max(0, .10 * math.sin(math.pi * min(1, u / 9.))) + (max(0, .03 * math.sin(math.pi * min(1, (u - 9) / 6.))) if u > 9 else 0); return Matrix.Translation((p.x, p.y, z)) @ Matrix.Rotation(math.radians(90 * SM(f, dr + t1 - 3, 5)), 4, 'X') @ Matrix.Rotation(.05 * u if 0 < u < 15 else 0, 4, 'Y')
    hold(Q, a, b, KM); cam.bake()
