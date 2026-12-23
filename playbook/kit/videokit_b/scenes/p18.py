from scenes_common import *
from p16 import hall, AUD, M18
def dawn():
    daysky(.9); d = Vector((-.6, -.55, .55)); light(0, d, (1.05, .99, .92), (.56, .54, .62), (.84, .82, .88))


S18, S19, S20 = S[18], S[19], S[20]


@seg('p18a', S[18], M18)
def p18a(a, b):
    """a boy keeps score with chalk on a long stick: three strokes under the crown, then five for Beethoven, one on every beat; the emperor's crown slips"""
    warm(); hallside(3.4)
    for o in bpy.data.objects:      # the two balcony lamps threw one shared shadow between the three; one lamp above the lens puts each shadow at its own feet
        if o.type == 'LIGHT': o.data.use_shadow = False; o.data.energy *= .55
    l = bpy.data.lights.new('key', 'POINT'); l.energy = 150; l.color = (1, .78, .50); l.shadow_soft_size = .22; o = link(bpy.data.objects.new('key', l)); o.location = (-.7, -1.0, 4.2)
    rk.boards('stageb', 9, 6.4, paint('stagew', (.36, .18, .075), 'wood', tone=.24), .19, .03, loc=(0, 1.0, 0), along='y', lens=1.7); em, th, bt, fv = T.at(18, 'emperor'), T.at(18, 'three'), T.at(18, 'beethoven'), T.at(18, 'five'); cam = Cam().shot(a, b, [(a, (.0, -2.25, 1.22), (.0, 1.6, 1.14), 33), (th + 8, (.0, -2.05, 1.24), (.0, 1.6, 1.16), 33), (bt, (.0, -1.95, 1.26), (.0, 1.6, 1.20), 33), (b, (.0, -1.75, 1.28), (.0, 1.6, 1.24), 33)])
    B = (.0, 2.05, 1.90); box((1.34, .05, .86), mats.flat('t_board', (.045, .11, .08), .9), (B[0], B[1], B[2]), base=False, bev=.004); [box((1.46, .08, .07), wood(), (B[0], B[1], B[2] + s * .45), base=False) for s in (-1, 1)]; [box((.07, .08, .86), wood(), (B[0] + s * .70, B[1], B[2]), base=False) for s in (-1, 1)]; [tube([(q * .52, 2.08, 1.46), (q * .60, 2.05, 0)], .025, wood(), order=2) for q in (-1, 1)]; ch = mats.emit('t_chalk', (.95, .94, .88), .85); box((.010, .008, .74), ch, (0, 2.02, B[2]), base=False, bev=0); fy = 2.018
    p = pic('crown' if False else 'portrait', .22, .293); hold(p, a, b, lambda f: Matrix.Translation((.34, 2.015, 2.16))); im = os.path.join(H_, 'crown.png') if (H_ := '/home/user/vk/cards/hats') else ''; cq = quad('crownp', .30, .19, cardmat(im, 0, 1, (0, 0, .2, .2)), coll('CAST')); cq.location = (-.34, 2.015, 2.08)
    ST = []; e0 = th - 9
    for i in range(3): ST.append((e0 + 7 * i, (-.46 + .12 * i, 1.90), (-.47 + .12 * i, 1.64)))
    f0 = bt + 2; st = max(5, int((fv + 4 - f0) / 4.))
    for i in range(4): ST.append((f0 + st * i, (.18 + .10 * i, 1.90), (.17 + .10 * i, 1.64)))
    ST.append((f0 + st * 4, (.10, 1.68), (.56, 1.86))); D = 4
    def tip(f):
        L_ = [(ST[0][0] - 10, Vector((-.62, 0, 1.58)))]
        for t, p0, p1 in ST: L_ += [(t, Vector((p0[0], 0, p0[1]))), (t + D, Vector((p1[0], 0, p1[1])))]
        L_.append((ST[-1][0] + D + 8, Vector((.62, 0, 1.58)))); q = L_[0][1] if f <= L_[0][0] else L_[-1][1]
        for (u, p), (v, r) in zip(L_, L_[1:]):
            if u <= f <= v: q = p.lerp(r, sm((f - u) / float(max(1, v - u)))); break
        return Vector((q.x, 2.0, q.z))
    for i, (t, p0, p1) in enumerate(ST):
        o = tube([(0, 0, 0), (p1[0] - p0[0], 0, p1[1] - p0[1])], .013, ch, order=2); o.data.bevel_factor_end = 0; o.data.bevel_factor_mapping_end = 'SPLINE'; hold(o, a, b, lambda f, p0=p0: Matrix.Translation((p0[0], fy, p0[1]))); show(o, set(range(t + 1, b)), a, b)
        for f in range(max(a, t - 1), min(b, t + D + 2)): o.data.bevel_factor_end = max(0.001, min(1, (f - t) / float(D))); o.data.keyframe_insert('bevel_factor_end', frame=f)
    k = Actor('boy', 'kid1', 'kid1', size=.72); kx = lambda f: -.30 + .40 * SM(f, bt - 12, 13); k.set(x=[(f, kx(f)) for f in range(a, b)], y=[(a, 1.55)], yaw=[(a, 0)], face=[(a, 'lick' if False else 'tongue'), (th + 9, 'smile'), (bt, 'eager'), (ST[-1][0], 'beam_open')], lean=[(a, 0), (bt - 6, 6), (bt + 2, 0)], hip=[(a, 0)] + [q for s_ in ST for q in ((s_[0] - 2, 0), (s_[0], .035, 'out'), (s_[0] + D, -.02))]); k.walk(bt - 12, bt + 1, 5, 1); hd = lambda f: tip(f).lerp(Vector((kx(f) + .16, 1.5, .98)), .62); k.arm = {1: [(a, ('w', lambda f: Vector((kx(f) + .17 + .22 * (tip(f).x - kx(f)), 1.5, .90 + .28 * (tip(f).z - 1.64)))))], -1: [(a, ('hip',))]}; k.bake(a, b, cam.pos)
    sk = tube([(0, 0, -.10), (0, 0, 1)], .011, wood(), order=2); cp = ball3(.02, ch)
    def SK(f): p, q = k.HW[1][f] + Vector((0, -.02, 0)), tip(f); d = q - p; return Matrix.Translation(p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((1, 1, d.length - .02, 1))
    hold(sk, a, b, SK); hold(cp, a, b, lambda f: Matrix.Translation(tip(f)) @ Matrix.Scale(.018, 4))
    e = Actor('emp', 'crowd3', 'kaiser', size=1.0, girth=1.06); e.hat('crown', .42, .30, stiff=.10, damp=.84); e.set(x=[(a, .58)], y=[(a, 1.05)], z=[(a, 0)], yaw=[(a, -45), (bt + 8, 0)], face=[(a, 'smug'), (th + 6, 'proud'), (bt + 3, 'side_eye'), (fv - 8, 'annoyed'), (fv + 4, 'angry_teeth')], lean=[(a, 3), (th, -3), (bt, 2), (fv, 2), (fv + 5, -5, 'out')], head=[(a, (0, .01, 3)), (bt + 6, (0, 0, -4))] + [q for s_ in ST[3:] for q in ((s_[0], (0, 0, -4)), (s_[0] + 3, (0, -.022, -8), 'out'))]); e.arm = {1: [(a, ('hip',)), (th + 2, ('at', .10, .20), 8), (bt - 4, ('hip',), 8), (fv, ('at', .16, .10), 6)], -1: [(a, ('hang',)), (bt + 8, ('hip',)), (fv, ('at', -.12, .10), 6)]}; e.bake(a, b, cam.pos)
    l_ = beet(body='tails', size=.92); l_.set(x=[(a, -.66)], y=[(a, 1.05)], z=[(a, 0)], yaw=[(a, 45), (bt, 0)], face=[(a, 'content'), (bt + 2, 'surprise'), (fv, 'ring_blush_smile')], lean=[(a, 2), (a + 14, -5), (th + 4, -5), (th + 14, 5), (bt - 14, 5), (bt, 0), (bt + 12, -4), (fv, 3)], head=[(a, (0, 0, 0)), (a + 10, (.01, .01, -7)), (th, (.01, .01, -7)), (th + 9, (0, -.02, 6)), (bt - 10, (0, -.01, 5)), (bt, (0, .01, 0)), (bt + 12, (.01, .01, 6)), (fv, (0, -.02, -4))], hip=[(a, 0), (a + 14, -.02), (th + 6, .01), (bt - 8, -.02)] + [q for s_ in ST[3:] for q in ((s_[0], 0), (s_[0] + 3, .03, 'out'))]); l_.arm = {1: [(a, ('at', .12, .10)), (em + 6, ('at', .16, .32), 8), (th + 14, ('at', .12, .10), 8), (fv + 3, ('at', .20, .30))], -1: [(a, ('at', -.10, .10))]}; l_.bake(a, b, cam.pos); cam.bake()


@seg('p18b', M18, S[19])
def p18b(a, b):
    """the police chief climbs on a chair and yells; the whole room freezes in mid air, one top hat comes down on his head"""
    warm(); hallside(3.6); rk.boards('stageb', 9, 6.4, paint('stagew', (.36, .18, .075), 'wood', tone=.24), .19, .03, loc=(0, 1.0, 0), along='y', lens=1.7); ye, qu = T.at(18, 'yelled'), T.at(18, 'quiet'); cam = Cam().shot(a, b, [(a, (.0, -2.1, 1.36), (.0, 1.6, 1.24), 31), (ye, (.0, -1.55, 1.42), (.0, 1.3, 1.38), 33), (qu - 1, (.0, -1.45, 1.42), (.0, 1.3, 1.38), 33), (qu + 3, (.0, -1.05, 1.44), (.0, 1.3, 1.44), 33, 'out'), (b, (.0, -1.10, 1.44), (.0, 1.3, 1.44), 33)])
    fz = ye + 2; J = lambda i: [(fz - 4 - (i * 3) % 6 - 27 * n, .15 + .03 * (i % 4), 13) for n in range(2)]; hall(a, b, cam, J, lambda h, i: [(a, 'happy'), (fz + i % 3, 'shock' if h in ('customer',) else ('stunned', 'shock', 'oh', 'side_eye', 'surprise')[i % 5])], rows=((2.15, 0, .0), (2.85, 4, .28)), skip=((0, 2),), hopt=lambda f: min(f, fz) + max(0, f - fz - 7))
    ch = empty('CHAIR', (.0, 1.02, 0)); box((.46, .40, .05), mats.cloth('h_red', (.36, .03, .035)), (0, 0, .40), par=ch, bev=.02); [tube([(x, y, .40), (x * 1.08, y * 1.08, 0)], .020, gold(), ch, order=2) for x in (-.19, .19) for y in (-.16, .16)]
    s = Actor('pol', 'crowd4', 'police', size=1.04); s.hat('bicorne', .62, .27); u0 = a + 3; s.set(x=[(a, -1.1), (u0 + 8, -.36, 'lin'), (u0 + 12, -.30), (u0 + 19, .0, 'out')], y=[(a, 1.0)], z=[(a, 0), (u0 + 11, 0), (u0 + 16, .56, 'out'), (u0 + 20, .45, 'in')], yaw=[(a, 45), (u0 + 20, 0)], face=[(a, 'angry_teeth'), (ye, 'shout'), (ye + 16, 'angry')], lean=[(a, 8), (u0 + 11, 10), (u0 + 16, -4), (u0 + 22, 3), (qu - 2, -5), (qu + 3, 9, 'out'), (qu + 14, 4)], hip=[(a, 0), (u0 + 11, -.11), (u0 + 15, .0, 'out'), (u0 + 19, -.01), (u0 + 22, -.12, 'out'), (u0 + 30, 0), (qu - 2, -.04), (qu + 3, .02, 'out')], head=[(a, (0, 0, 0)), (qu - 2, (0, -.03, -5)), (qu + 3, (0, .02, 6), 'out'), (qu + 14, (0, 0, 0))]); s.walk(a, u0 + 8, 5, 1); s.set(face=sorted([q for q in s.T['face'] if q[0] < qu - 3] + [(qu - 3, 'angry_teeth'), (qu, 'shout'), (b - 10, 'angry')], key=lambda q: q[0]))
    s.plant = [u0 + 12, u0 + 19]; s.arm = {1: [(a, ('hang',)), (u0 + 18, ('at', .26, .40), 7), (ye - 2, ('at', .40, .34), 5), (qu + 1, ('at', .47, .40), 4)], -1: [(a, ('hang',)), (u0 + 18, ('at', -.34, .16), 7), (ye - 2, ('at', -.40, .52), 5), (b, ('at', -.40, .52))]}; s.behind = [(u0 + 14, b)]; s.bake(a, b, cam.pos)
    im = os.path.join(KITS[0], 'hats', 'tophat.png'); R = random.Random(9); lz = qu + 5
    for i in range(5):
        th = quad('hf%d' % i, .42, .34, cardmat(im, 0, 1, (0, 0, .2, .2)), coll('CAST')); x, y = ((.0, 1.0), (-.5, 1.5), (.55, 1.6), (-.9, 1.9), (.95, 1.9))[i]
        if i: f1 = fz + 6 + 6 * i; hold(th, a, b, lambda f, x=x, y=y, f1=f1, i=i: Matrix.Translation((x, y, 2.35 + .02 * i + ((-.05 + .006 * i) * (f - fz) - .0036 * (f - fz) ** 2 if f < fz else 0) - .0036 * max(0, f - f1) ** 2 if f - f1 < 24.6 else .17 + max(0, .045 * (f - f1 - 24.6) - .0045 * (f - f1 - 24.6) ** 2))) @ Matrix.Rotation(math.radians(60 * i + (5 + i) * min(0, f - fz) + (360 - 60 * i) * SM(f, f1, 25)), 4, 'Y'))
        else: top = lambda f: s.HM[f] @ Vector((.02, -.05, .74)); hold(th, a, b, lambda f: Matrix.Translation(Vector((top(f).x, top(f).y, max(top(f).z + .05 * abs(math.sin((f - lz) * .55)) * math.exp(-max(0, f - lz) / 5.) * (f > lz), 2.9 - .0042 * max(0, f - lz + 15) ** 2)))) @ Matrix.Rotation(math.radians(10 * math.sin(f * .3) * (f < lz)), 4, 'Y')); show(th, set(range(lz - 14, b)), a, b)
    cam.bake()


@seg('p19', S[19], S[20])
def p19(a, b):
    """today: his statue on the square, two pigeons on the hair; the sheet flips to MARCH 2027 and a girl lays flowers; the statue looks down, then at us"""
    daysky(.95); d = Vector((-.6, -.55, .6)); light(0, d, (1.05, 1.0, .94), (.56, .55, .62), (.84, .83, .88)); street(5.4, seed=1, signs=False); ground((40, 16), mats.setts('b_sett', (.40, .36, .33), (.29, .27, .26), (.10, .09, .08)), (0, 1, 0)); ma, hu, di = T.at(19, 'march'), T.at(19, 'hundred'), T.at(19, 'died'); cam = Cam().shot(a, b, [(a, (-.14, -2.5, 1.10), (-.14, 2.0, 1.28), 33), (hu, (-.12, -2.35, 1.12), (-.12, 2.0, 1.30), 33), (b, (-.02, -1.85, 1.18), (-.02, 2.0, 1.44), 33)])
    st = mats.stone('s_pl', (.58, .56, .52)); box((1.30, 1.18, .16), st, (0, 2.01, 0), bev=.02); box((.98, .80, .62), st, (0, 2.1, .16), bev=.02); box((1.10, .90, .08), st, (0, 2.1, .78), bev=.02); text('BEETHOVEN', .115, mats.flat('s_let', (.10, .08, .07), .6), (0, 1.69, .52), maxw=.74); text('1770 - 1827', .080, mats.flat('s_let', (.10, .08, .07), .6), (0, 1.69, .36))
    s = Actor('stat', 'statue', 'statue', size=1.04); s.blinks = False; s.breath = 0; s.hat('mane_stone', .74, -.06, stiff=.9, damp=.1); s.set(x=[(a, 0)], y=[(a, 2.05)], z=[(a, .855)], face=[(a, 'annoyed'), (di - 6, 'blink'), (di - 3, 'side_eye'), (b - 26, 'blink'), (b - 23, 'happy')], head=[(a, (0, 0, 0)), (di - 6, (0, 0, 0)), (di - 1, (0, -.004, 3)), (b - 24, (0, 0, 0))]); s.arm = {1: [(a, ('at', .10, .12))], -1: [(a, ('hang',))]}; s.bake(a, b, cam.pos)
    for o in list(bpy.data.objects):      # stone limbs
        if o.name.startswith(('stat_arm', 'stat_leg', 'stat_foot')): o.data.materials.clear(); o.data.materials.append(mats.flat('s_limb', (.30, .295, .28), .9))
    for i, (x, z, f0) in enumerate(((.10, .475, 0), (-.20, .385, 9))): p = bird(None); hold(p, a, b, lambda f, x=x, z=z, f0=f0: s.HM[f] @ Matrix.Translation((x, -.03, z + .035 * abs(math.sin((f + f0) * .33)) * (((f + f0) // 22) % 2))) @ Matrix.Rotation(math.pi if ((f + f0) // 31) % 2 else 0, 4, 'Z') @ Matrix.Scale(.85, 4))
    E_ = empty('EASEL', (-.74, 1.15, 0)); [tube([(q * .06, 0, 1.18), (q * .24, .0 if q else .25, 0)], .018, wood(), E_, order=2) for q in (-1, 1)]; m = pic('march', .52, .636); hold(m, a, b, lambda f: Matrix.Translation((-.74, 1.10, .82))); fb = empty('FEB', (-.74, 1.092, 1.138)); fb.location.y = 1.092; f_ = box((.52, .004, .636), mats.flat('s_feb', (.66, .64, .58), .9), (0, 0, -.636), par=fb, bev=0); box((.52, .006, .14), mats.flat('s_febr', (.30, .40, .56), .8), (0, -.002, -.14), par=fb, bev=0); text('FEB', .10, mats.flat('b_white', (.90, .90, .88)), (0, -.008, -.11), par=fb)
    u = lambda f: SM(f, ma - 5, 9)
    g = Actor('girl', 'kid1', 'kid1', size=.80); g.set(x=[(a, -.20), (ma + 14, -.20), (hu + 14, .60, 'lin')], y=[(a, .96), (hu + 3, .96), (hu + 14, 1.32, 'lin')], yaw=[(a, -45), (ma + 13, 45), (hu + 15, -45)], face=[(a, 'smile'), (hu + 14, 'content'), (di + 4, 'look_up'), (b - 14, 'happy')], lean=[(a, -6), (ma + 5, 0), (hu + 14, 2), (hu + 23, -20), (hu + 27, -20), (hu + 34, 0)], hip=[(a, 0), (hu + 14, 0), (hu + 23, -.12), (hu + 27, -.12), (hu + 34, 0)]); g.walk(ma + 14, hu + 14, 6, 1); pt = lambda f: Vector((-.74 + .20, 1.08, 1.138 - .60 * math.cos(math.pi * .92 * min(u(f), .55)))); bq = lambda f: SM(f, hu + 16, 6)
    g.arm = {-1: [(a, ('r', pt)), (ma, ('r', pt)), (ma + 6, ('hang',), 7)], 1: [(a, ('at', .12, .10)), (hu + 23, ('w', (.40, 1.46, .26)), 8), (hu + 27, ('w', (.40, 1.46, .26)), 3), (hu + 35, ('hang',), 8)]}; g.far = [(1, a, b), (-1, a, b)]; g.bake(a, b, cam.pos)
    keyxyz(fb, 'location', {f: (-.74, 1.092 + .035 * u(f), 1.138 + .004 * u(f)) for f in range(a, b)}); keyxyz(fb, 'rotation_euler', {f: (-math.pi * 1.97 * u(f), 0, 0) for f in range(a, b)}); bo = bouquet(); hold(bo, a, b, lambda f: Matrix.Translation((g.HW[1][f] + Vector((-.01, -.05, -.07))).lerp(Vector((.47, 1.55, .205)), SM(f, hu + 24, 4))) @ Matrix.Rotation(math.radians(22 - 112 * SM(f, hu + 17, 8)), 4, 'Y') @ Matrix.Rotation(math.radians(24), 4, 'X') @ Matrix.Scale(.85, 4)); show_all(bo, set(range(a, b)), a, b); cam.bake()


@seg('p20', S[20], END)
def p20(a, b):
    """the poster shop: Beethoven has his face flat on the window again; one passer-by after another joins him; a policeman comes with his QUIET! sign, sees the poster, lets the sign drop and squashes his own face on the glass; the whole row hums and sways. Nobody and nothing covers the poster"""
    dawn(); shopfront(2.0); rk.grade(.94, 1.05, .35); vi, st, qu = T.at(20, 'vienna'), T.at(20, 'still'), T.at(20, 'quiet'); cam = Cam().shot(a, b, [(a, (.42, -2.6, 1.72), (.0, 2.2, 1.70), 34), (st, (.26, -2.62, 1.72), (.0, 2.2, 1.70), 34), (b - 9, (.0, -1.45, 1.88), (.0, 2.2, 1.95), 34), (b, (.0, -1.42, 1.88), (.0, 2.2, 1.95), 34)]); Y = 1.70; HUM = lambda f, k=0: 5 * math.sin((f - qu - 6) * .42) * SM(f, qu + 6, 6)
    def passer(n, h, bd, x, sz, t0, x0, hat=None, me=None, wow='starstruck', up=(1, -1)):
        s = me or Actor(n, h, bd, size=sz); s.behind = [(t0, b)] if t0 > a else [(a, b)]; t1 = t0 + 10; early = t0 <= a; d = 1 if x > x0 else -1
        s.set(x=[(a, x)] if early else [(a, x0), (t0, x0), (t1, x, 'lin')], y=[(a, Y)] if early else [(a, 1.25), (t1, 1.40), (t1 + 6, Y, 'in')], yaw=[(a, 180)] if early else [(a, 45 * d), (t1 - 1, 180)], face=[(a, 'smile'), (t0 + 5, wow)], hip=[(a, 0)] if early else [(a, 0), (t1 + 5, 0), (t1 + 8, .02, 'out')], lean=([(a, -3)] if early else [(a, 4 * d), (t1, 3), (t1 + 7, -3, 'out')]) + [(f, -3 + HUM(f)) for f in range(max(qu + 7, t1 + 9), b, 2)])
        if not early: s.walk(t0, t1 + 6, 5, d)
        hp = lambda k: ('r', Vector((x + k * .25 * sz / .8, 1.955, .98 * sz / .8))); s.arm = {k: ([(a, hp(k))] if early else [(a, ('hang',)), (t1 + 4, hp(k), 6), (b, hp(k))]) for k in (1, -1)}; s.arm.update({k: [(a, ('hang',)), (t1 + 6, ('hip',), 6)] for k in (1, -1) if k not in up}); s.bake(a, b, cam.pos); return s
    s = passer('lud', None, None, -.26, .80, a, 0, me=beet(size=.80, back=[(a, b)])); passer('q1', 'crowd3', 'gown', -.78, .78, a + 5, -1.9, up=(1,)); passer('q2', 'kid1', 'kid1', .22, .56, a + 13, 1.7, wow='open_smile'); passer('q3', 'gran', 'shawl', .98, .74, a + 24, 1.9) if 0 else None
    import beast; dg = beast.beast(a, b, lambda f: Matrix.Translation((1.14, 1.80, .012)) @ Matrix.Rotation(math.radians(98), 4, 'Z'), 'dog', (.62, .40, .18), (.86, .66, .36), (.26, .12, .05), sit=True, s=1.15, look=lambda f: .10 * math.sin((f - qu) * .42) * SM(f, qu + 6, 6))
    gr, see, tn = st - 3, st + 6, qu - 5; p = Actor('pol', 'crowd4', 'police', size=.86); p.hat('bicorne', .62, .27); p.behind = [(tn + 3, b)]; p.set(x=[(a, 1.95), (gr - 13, 1.95), (gr, .60, 'lin')], y=[(a, 1.12), (tn, 1.12), (tn + 7, Y, 'in')], yaw=[(a, -45), (see + 2, 0), (tn, 180)], face=[(a, 'angry_teeth'), (gr + 3, 'shout'), (see, 'surprise'), (see + 6, 'starstruck')], lean=[(a, -5), (gr, 3, 'out'), (gr + 5, 0), (tn + 7, -3)] + [(f, -3 + HUM(f)) for f in range(tn + 9, b, 2)], head=[(a, (0, 0, 0)), (see, (0, 0, 0)), (see + 4, (0, .02, -7), 'out'), (tn, (0, 0, 0))]); p.walk(gr - 13, gr, 5, -1); p.walk(tn - 1, tn + 8, 4, -1)
    p.arm = {1: [(a, ('at', .05, -.10)), (gr - 3, ('at', .03, -.08), 5), (see + 3, ('at', .22, -.02), 4), (tn + 6, ('r', Vector((.60 + .27, 1.955, 1.05))), 6), (b, ('r', Vector((.60 + .27, 1.955, 1.05))))], -1: [(a, ('at', -.16, .06)), (gr + 2, ('at', -.20, .38), 5), (see + 4, ('hang',), 6), (tn + 6, ('r', Vector((.60 - .27, 1.955, 1.05))), 6), (b, ('r', Vector((.60 - .27, 1.955, 1.05))))]}; p.far = [(1, a, tn), (-1, a, tn)]; p.bake(a, b, cam.pos)
    q = empty('QUIETSIGN'); pic('quiet', .42, .22, q, (0, -.012, .30)); box((.44, .016, .24), rk.OAK(), (0, 0, .30), par=q, base=False, bev=.004); tube([(0, .006, -.12), (0, .006, .22)], .012, rk.OAKR(), q, 'stick', order=2); dr = see + 5
    def QM(f):
        h = p.HW[1][min(f, dr)] + Vector((0, -.03, 0)); 
        if f <= dr: return Matrix.Translation(h) @ Matrix.Rotation(math.radians(6 * math.sin(f * .6)), 4, 'Y')
        t = f - dr; z = h.z - .0055 * t * t; fl = .03; t1 = math.sqrt((h.z - fl) / .0055); e = t - t1; z = z if e < 0 else fl + max(0, .05 * math.sin(math.pi * min(1, e / 7.))); return Matrix.Translation((h.x + .10 * min(1, t / t1), h.y - .12 * min(1, t / t1), z)) @ Matrix.Rotation(-1.45 * sm(t / t1), 4, 'X') @ Matrix.Rotation(.25 * min(1, t / t1), 4, 'Z')
    hold(q, a, b, QM, fist=False); show_all(q, set(range(a, b)), a, b); grip(p, 1, a, dr, q, .05)
    for i in range(7): n = note(i % 2, ((.05, .03, .05), (.60, .05, .06), (.05, .16, .42))[i % 3]); f0 = qu + 5 + 4 * i; hold(n, a, b, lambda f, i=i, f0=f0: Matrix.Translation(((-1) ** i * (.86 + .05 * (i % 3)) + .03 * math.sin(f * .3 + i), 1.55, 1.10 + .022 * (f - f0))) @ Matrix.Rotation(.3 * math.sin(f * .2 + i), 4, 'Y') @ Matrix.Scale(max(.001, .8 * SM(f, f0, 5)), 4), fist=False); show_all(n, set(range(f0, b)), a, b)
    cam.bake()
