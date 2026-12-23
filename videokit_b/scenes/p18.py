from scenes_common import *
from p16 import hall, AUD, M18
S18, S19, S20 = S[18], S[19], S[20]


@seg('p18a', S[18], M18)
def p18a(a, b):
    """a boy keeps score with chalk on a long stick: three strokes under the crown, then five for Beethoven, one on every beat; the emperor's crown slips"""
    warm(); hallside(3.4)
    for o in bpy.data.objects:      # the two balcony lamps threw one shared shadow between the three; one lamp above the lens puts each shadow at its own feet
        if o.type == 'LIGHT': o.data.use_shadow = False; o.data.energy *= .55
    l = bpy.data.lights.new('key', 'POINT'); l.energy = 150; l.color = (1, .78, .50); l.shadow_soft_size = .22; o = link(bpy.data.objects.new('key', l)); o.location = (-.7, -1.0, 4.2)
    ground((14, 6), mats.planks('h_board', (.34, .18, .08), .17, 'Y'), (0, 1.2, 0)); em, th, bt, fv = T.at(18, 'emperor'), T.at(18, 'three'), T.at(18, 'beethoven'), T.at(18, 'five'); cam = Cam().shot(a, b, [(a, (.0, -2.25, 1.22), (.0, 1.6, 1.14), 33), (th + 8, (.0, -2.05, 1.24), (.0, 1.6, 1.16), 33), (bt, (.0, -1.95, 1.26), (.0, 1.6, 1.20), 33), (b, (.0, -1.75, 1.28), (.0, 1.6, 1.24), 33)])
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
    e = Actor('emp', 'crowd3', 'kaiser', size=1.0, girth=1.06); e.hat('crown', .42, .30, stiff=.10, damp=.84); e.set(x=[(a, .58)], y=[(a, 1.05)], z=[(a, 0)], yaw=[(a, -45), (bt + 8, 0)], face=[(a, 'smug'), (th + 6, 'proud'), (bt + 3, 'side_eye'), (fv - 8, 'annoyed'), (fv + 4, 'angry_teeth')], lean=[(a, 3), (th, -3), (bt, 2), (fv, 2), (fv + 5, -5, 'out')], head=[(a, (0, .01, 3)), (bt + 6, (0, 0, -4))] + [q for s_ in ST[3:] for q in ((s_[0], (0, 0, -4)), (s_[0] + 3, (0, -.022, -8), 'out'))]); e.arm = {1: [(a, ('hip',)), (fv, ('at', .16, .10), 6)], -1: [(a, ('hang',)), (bt + 8, ('hip',)), (fv, ('at', -.12, .10), 6)]}; e.bake(a, b, cam.pos)
    l_ = beet(body='tails', size=.92); l_.set(x=[(a, -.66)], y=[(a, 1.05)], z=[(a, 0)], yaw=[(a, 45), (bt, 0)], face=[(a, 'content'), (bt + 2, 'surprise'), (fv, 'ring_blush_smile')], lean=[(a, 2), (bt, 0)], hip=[(a, 0)] + [q for s_ in ST[3:] for q in ((s_[0], 0), (s_[0] + 3, .03, 'out'))]); l_.arm = {1: [(a, ('at', .12, .10)), (fv + 3, ('at', .20, .30))], -1: [(a, ('at', -.10, .10))]}; l_.bake(a, b, cam.pos); cam.bake()


@seg('p18b', M18, S[19])
def p18b(a, b):
    """the police chief climbs on a chair and yells; the whole room freezes in mid air, one top hat comes down on his head"""
    warm(); hallside(3.6); ground((14, 6), mats.planks('h_board', (.34, .18, .08), .17, 'Y'), (0, 1.2, 0)); ye, qu = T.at(18, 'yelled'), T.at(18, 'quiet'); cam = Cam().shot(a, b, [(a, (.0, -2.1, 1.36), (.0, 1.6, 1.24), 31), (ye, (.0, -1.55, 1.42), (.0, 1.3, 1.38), 33), (qu - 1, (.0, -1.45, 1.42), (.0, 1.3, 1.38), 33), (qu + 3, (.0, -1.05, 1.44), (.0, 1.3, 1.44), 33, 'out'), (b, (.0, -1.10, 1.44), (.0, 1.3, 1.44), 33)])
    fz = ye + 2; J = lambda i: [(fz - 4 - (i * 3) % 6 - 27 * n, .15 + .03 * (i % 4), 13) for n in range(2)]; hall(a, b, cam, J, lambda h, i: [(a, 'happy'), (fz + i % 3, 'shock' if h in ('customer',) else ('stunned', 'shock', 'oh', 'side_eye', 'surprise')[i % 5])], rows=((2.15, 0, .0), (2.85, 4, .28)), skip=((0, 2),), hopt=lambda f: min(f, fz) + max(0, f - fz - 7))
    ch = empty('CHAIR', (.0, 1.02, 0)); box((.46, .40, .05), mats.cloth('h_red', (.36, .03, .035)), (0, 0, .40), par=ch, bev=.02); [tube([(x, y, .40), (x * 1.08, y * 1.08, 0)], .020, gold(), ch, order=2) for x in (-.19, .19) for y in (-.16, .16)]
    s = Actor('pol', 'crowd4', 'police', size=1.04); s.hat('bicorne', .62, .27); u0 = a + 3; s.set(x=[(a, -1.1), (u0 + 8, -.36, 'lin'), (u0 + 12, -.30), (u0 + 19, .0, 'out')], y=[(a, 1.0)], z=[(a, 0), (u0 + 11, 0), (u0 + 16, .56, 'out'), (u0 + 20, .45, 'in')], yaw=[(a, 45), (u0 + 20, 0)], face=[(a, 'angry_teeth'), (ye + 4, 'angry')], lean=[(a, 8), (u0 + 11, 10), (u0 + 16, -4), (u0 + 22, 3), (qu - 2, -5), (qu + 3, 9, 'out'), (qu + 14, 4)], hip=[(a, 0), (u0 + 11, -.11), (u0 + 15, .0, 'out'), (u0 + 19, -.01), (u0 + 22, -.12, 'out'), (u0 + 30, 0), (qu - 2, -.04), (qu + 3, .02, 'out')], head=[(a, (0, 0, 0)), (qu - 2, (0, -.03, -5)), (qu + 3, (0, .02, 6), 'out'), (qu + 14, (0, 0, 0))]); s.walk(a, u0 + 8, 5, 1); s.talk([(ye, ye + 14)], 'fired_up', 'DOT'); s.set(face=sorted([q for q in s.T['face'] if q[0] < qu - 3] + [(qu - 3, 'angry_teeth'), (qu, 'shout'), (b - 10, 'angry')], key=lambda q: q[0]))
    s.plant = [u0 + 12, u0 + 19]; s.arm = {1: [(a, ('hang',)), (u0 + 18, ('at', .26, .40), 7), (ye, ('at', .22, .20)), (qu + 2, ('hip',), 5)], -1: [(a, ('hang',)), (u0 + 18, ('at', -.34, .16), 7), (ye, ('at', -.10, .10)), (qu + 2, ('hip',), 5)]}; s.far = [(1, a, b)]; s.bake(a, b, cam.pos)
    im = os.path.join(KITS[0], 'hats', 'tophat.png'); R = random.Random(9); lz = qu + 5
    for i in range(5):
        th = quad('hf%d' % i, .42, .34, cardmat(im, 0, 1, (0, 0, .2, .2)), coll('CAST')); x, y = ((.0, 1.0), (-.5, 1.5), (.55, 1.6), (-.9, 1.9), (.95, 1.9))[i]
        if i: f1 = fz + 6 + 6 * i; hold(th, a, b, lambda f, x=x, y=y, f1=f1, i=i: Matrix.Translation((x, y, 2.35 + .02 * i + ((-.05 + .006 * i) * (f - fz) - .0036 * (f - fz) ** 2 if f < fz else 0) - .0036 * max(0, f - f1) ** 2 if f - f1 < 24.6 else .17 + max(0, .045 * (f - f1 - 24.6) - .0045 * (f - f1 - 24.6) ** 2))) @ Matrix.Rotation(math.radians(60 * i + (5 + i) * min(0, f - fz) + (360 - 60 * i) * SM(f, f1, 25)), 4, 'Y'))
        else: top = lambda f: s.HM[f] @ Vector((.02, -.05, .74)); hold(th, a, b, lambda f: Matrix.Translation(Vector((top(f).x, top(f).y, max(top(f).z + .05 * abs(math.sin((f - lz) * .55)) * math.exp(-max(0, f - lz) / 5.) * (f > lz), 2.9 - .0042 * max(0, f - lz + 15) ** 2)))) @ Matrix.Rotation(math.radians(10 * math.sin(f * .3) * (f < lz)), 4, 'Y')); show(th, set(range(lz - 14, b)), a, b)
    cam.bake()


@seg('p19', S[19], S[20])
def p19(a, b):
    """today: his statue on the square, two pigeons on the hair; the sheet flips to MARCH 2027 and a girl lays flowers; the statue looks down, then at us"""
    daysky(.95); d = Vector((-.6, -.55, .6)); light(0, d, (1.05, 1.0, .94), (.56, .55, .62), (.84, .83, .88)); street(5.4, seed=1); ground((40, 16), mats.setts('b_sett', (.40, .36, .33), (.29, .27, .26), (.10, .09, .08)), (0, 1, 0)); ma, hu, di = T.at(19, 'march'), T.at(19, 'hundred'), T.at(19, 'died'); cam = Cam().shot(a, b, [(a, (-.14, -2.5, 1.10), (-.14, 2.0, 1.28), 33), (hu, (-.12, -2.35, 1.12), (-.12, 2.0, 1.30), 33), (b, (-.02, -1.85, 1.18), (-.02, 2.0, 1.44), 33)])
    st = mats.stone('s_pl', (.58, .56, .52)); box((1.30, 1.18, .16), st, (0, 2.01, 0), bev=.02); box((.98, .80, .62), st, (0, 2.1, .16), bev=.02); box((1.10, .90, .08), st, (0, 2.1, .78), bev=.02); text('BEETHOVEN', .115, mats.flat('s_let', (.10, .08, .07), .6), (0, 1.69, .52), maxw=.86); text('1770 - 1827', .080, mats.flat('s_let', (.10, .08, .07), .6), (0, 1.69, .36))
    s = Actor('stat', 'statue', 'statue', size=1.04); s.blinks = False; s.breath = 0; s.hat('mane_stone', .74, -.06, stiff=.9, damp=.1); s.set(x=[(a, 0)], y=[(a, 2.05)], z=[(a, .855)], face=[(a, 'annoyed'), (di - 6, 'blink'), (di - 3, 'side_eye'), (b - 26, 'blink'), (b - 23, 'happy')], head=[(a, (0, 0, 0)), (di - 6, (0, 0, 0)), (di - 1, (0, -.004, 3)), (b - 24, (0, 0, 0))]); s.arm = {1: [(a, ('at', .10, .12))], -1: [(a, ('hang',))]}; s.bake(a, b, cam.pos)
    for o in list(bpy.data.objects):      # stone limbs
        if o.name.startswith(('stat_arm', 'stat_leg', 'stat_foot')): o.data.materials.clear(); o.data.materials.append(mats.flat('s_limb', (.30, .295, .28), .9))
    for i, (x, z, f0) in enumerate(((.10, .475, 0), (-.20, .385, 9))): p = bird(None); hold(p, a, b, lambda f, x=x, z=z, f0=f0: s.HM[f] @ Matrix.Translation((x, -.03, z + .035 * abs(math.sin((f + f0) * .33)) * (((f + f0) // 22) % 2))) @ Matrix.Rotation(math.pi if ((f + f0) // 31) % 2 else 0, 4, 'Z') @ Matrix.Scale(.85, 4))
    E_ = empty('EASEL', (-.62, 1.15, 0)); [tube([(q * .06, 0, 1.18), (q * .24, .0 if q else .25, 0)], .018, wood(), E_, order=2) for q in (-1, 1)]; m = pic('march', .52, .636); hold(m, a, b, lambda f: Matrix.Translation((-.62, 1.10, .82))); fb = empty('FEB', (-.62, 1.092, 1.138)); fb.location.y = 1.092; f_ = box((.52, .004, .636), mats.flat('s_feb', (.66, .64, .58), .9), (0, 0, -.636), par=fb, bev=0); box((.52, .006, .14), mats.flat('s_febr', (.30, .40, .56), .8), (0, -.002, -.14), par=fb, bev=0); text('FEB', .10, mats.flat('b_white', (.90, .90, .88)), (0, -.008, -.11), par=fb)
    u = lambda f: SM(f, ma - 5, 9)
    g = Actor('girl', 'kid1', 'kid1', size=.80); g.set(x=[(a, -.96), (ma + 10, -.96), (hu + 14, .60, 'lin')], y=[(a, .96), (hu + 3, .96), (hu + 14, 1.32, 'lin')], yaw=[(a, 45), (hu + 15, -45)], face=[(a, 'smile'), (hu + 14, 'content'), (di + 4, 'look_up'), (b - 14, 'happy')], lean=[(a, 6), (ma + 5, 0), (hu + 14, 2), (hu + 23, -20), (hu + 27, -20), (hu + 34, 0)], hip=[(a, 0), (hu + 14, 0), (hu + 23, -.12), (hu + 27, -.12), (hu + 34, 0)]); g.walk(ma + 10, hu + 14, 6, 1); pt = lambda f: Vector((-.62 - .22, 1.08, 1.138 - .60 * math.cos(math.pi * .92 * min(u(f), .55)))); bq = lambda f: SM(f, hu + 16, 6)
    g.arm = {1: [(a, ('w', pt)), (ma, ('w', pt)), (ma + 8, ('at', .18, .20), 7), (hu + 23, ('w', (.40, 1.46, .26)), 8), (hu + 27, ('w', (.40, 1.46, .26)), 3), (hu + 35, ('hang',), 8)], -1: [(a, ('at', -.05, .12)), (hu + 23, ('hang',), 7)]}; g.far = [(1, a, b)]; g.bake(a, b, cam.pos)
    keyxyz(fb, 'location', {f: (-.62, 1.092 + .035 * u(f), 1.138 + .004 * u(f)) for f in range(a, b)}); keyxyz(fb, 'rotation_euler', {f: (-math.pi * 1.97 * u(f), 0, 0) for f in range(a, b)}); bo = bouquet(); hold(bo, a, b, lambda f: Matrix.Translation((g.HW[1][f] + Vector((.0, -.05, -.10))).lerp(Vector((.47, 1.55, .205)), SM(f, hu + 24, 4))) @ Matrix.Rotation(math.radians(22 - 112 * SM(f, hu + 17, 8)), 4, 'Y') @ Matrix.Rotation(math.radians(24), 4, 'X') @ Matrix.Scale(.85, 4)); show_all(bo, set(range(a, b)), a, b); cam.bake()


@seg('p20', S[20], END)
def p20(a, b):
    """the poster, whole, on a wall in Vienna; under it a street band goes at it, the ducks dance, and the QUIET sign on the wall loses a nail, swings and drops"""
    sys_ = __import__('sys'); sys_.path.insert(0, '/home/user/vk/scenes'); import importlib.util as iu; sp = iu.spec_from_file_location('a15', '/home/user/vk/scenes/p15.py'); src = open(sp.origin).read(); ns = dict(globals()); exec(src[src.index('def rick_paving_wall'):], ns)
    sky((.05, .14, .40), (.86, .74, .62), 1.0, fill=(.72, .68, .72), fill_strength=.95); d = Vector((-.62, -.60, .52)); sun(d, 3.0, (1, .86, .62), .03); light(0, d, (1.05, .99, .91), (.55, .53, .60), (.83, .81, .87)); ns['rick_paving_wall'](); ground((14, 8), mats.setts('c_setts', (.36, .30, .28)), (0, -1.4, 0)); W_, H_ = 1.30, 1.95; pz = 2.36; fr = mats.flat('p_fr', (.13, .055, .025), .4)
    pic('poster_vienna', W_, H_, None, (0, 2.03, pz)); box((W_ + .02, .05, H_ + .02), mats.flat('p_bk', (.60, .48, .30), .8), (0, 2.065, pz), base=False, bev=0); [box((W_ + .16, .08, .07), fr, (0, 2.04, pz + s * (H_ / 2 + .045)), base=False) for s in (-1, 1)]; [box((.07, .08, H_ + .02), fr, (s * (W_ / 2 + .045), 2.035, pz), base=False) for s in (-1, 1)]
    for sx in (-1, 1): lm = empty('LM', (sx * 1.0, 2.0, 2.75)); tube([(0, .1, -.1), (0, -.10, -.02), (0, -.16, .10)], .016, fr, lm, 'arm'); lathe([(.05, .10), (.09, .14), (.10, .34), (.05, .40), (0, .46)], mats.emit('p_lamp', (1, .70, .32), .85), (0, -.16, 0), par=lm, seg=16, name='lantern', smooth=20)
    vi, st, qu = T.at(20, 'vienna'), T.at(20, 'still'), T.at(20, 'quiet'); cam = Cam().shot(a, b, [(a, (.0, -2.45, 1.55), (.0, 2.0, 1.66), 34), (qu, (.0, -2.15, 1.55), (.0, 2.0, 1.70), 34), (b, (.0, -2.05, 1.55), (.0, 2.0, 1.72), 34)])
    q = pic('quiet', .36, .187); nx, nz = 1.02, 1.98; dr = qu + 2
    def QM(f):
        if f < st: an, z, y = 0, nz, 2.0
        elif f < dr: an, z, y = 74 * (1 - math.exp(-(f - st) / 5.) * math.cos((f - st) * .55)), nz, 2.0
        else: t = f - dr; z0 = .10; tz = nz - .0052 * t * t; an, z, y = 74 + 5 * t, max(z0, tz), 1.86; th = math.sqrt((nz - z0) / .0052); e = t - th; z = z if e < 0 else z0 + max(0, .040 * e - .0052 * e * e) + (max(0, .018 * (e - 7.7) - .0052 * (e - 7.7) ** 2) if e > 7.7 else 0); an = 74 * (1 - t / th) if e < 0 else 9 * math.exp(-e / 5.) * math.sin(e * .9)
        return Matrix.Translation((nx - .18 - (.20 * min(1, max(0, f - dr - 7) / 12.)), y - .02, z)) @ Matrix.Rotation(math.radians(an), 4, 'Y') @ Matrix.Translation((.18, 0, 0))
    hold(q, a, b, QM); ball3(.014, iron(), (nx - .18, 1.97, nz)); pl = lambda f, i: math.sin((f - a) * .42 + i)
    P = (('lud', None, -.0, 1.50, .62), ('vb', 'crowd3', -.40, 1.62, .58), ('vc', 'gran', .40, 1.62, .55))
    for i, (n, h, x, y, sz) in enumerate(P):
        s = beet(size=sz) if h is None else Actor(n, h, ('extra3', 'extra3', 'rose')[i], size=sz); s.set(x=[(a, x)], y=[(a, y)], face=[(a, ('fired_up', 'happy', 'content')[i]), (qu + 6, ('laugh', 'cry_laugh', 'happy')[i])], lean=[(f, 8 * pl(f, i)) for f in range(a, b)], hip=[(f, -.03 + .035 * abs(math.sin((f - a) * .42 + i))) for f in range(a, b)], head=[(f, (0, 0, 7 * pl(f, i + .6))) for f in range(a, b, 2)])
        s.arm = {1: [(a, ('at', .24, .34))], -1: [(f, ('at', -.14 - .09 * math.sin(f * .75 + i), .20 + .05 * math.sin(f * .75 + i)), 3) for f in range(a, b, 3)]}; s.bake(a, b, cam.pos); v = violin(); hold(v, a, b, lambda f, s=s: s.M[f] @ Matrix.Translation((.045, -.07, .20)) @ Matrix.Rotation(math.radians(48), 4, 'Y')); w = bow(); hold(w, a, b, lambda f, s=s, sz=sz: Matrix.Translation(s.HW[-1][f] + Vector((0, -.05, 0))) @ Matrix.Rotation(math.radians(66), 4, 'Y') @ Matrix.Scale(.72 * sz, 4))
    for i in range(3): d_ = duck(None); m = (.8, .56, .56)[i]; hold(d_, a, b, lambda f, i=i, m=m: Matrix.Translation(((-.66, -.80, .70)[i], (1.25, 1.12, 1.2)[i], .06 * abs(math.sin((f - a) * .42 + i)))) @ Matrix.Rotation(math.pi * (i == 2) + .5 * math.sin((f - a) * .21), 4, 'Z') @ Matrix.Rotation(.22 * math.sin((f - a) * .42 + i), 4, 'X') @ Matrix.Scale(m, 4))
    for i in range(6): n = note(i % 2, ((.05, .03, .05), (.60, .05, .06), (.05, .16, .42))[i % 3]); f0 = a + 3 + 10 * i; hold(n, a, b, lambda f, i=i, f0=f0: Matrix.Translation(((-1) ** i * (.52 + .16 * (i % 3)) + .03 * math.sin(f * .3 + i), 1.45, .95 + .014 * (f - f0))) @ Matrix.Rotation(.3 * math.sin(f * .2 + i), 4, 'Y') @ Matrix.Scale(max(.001, .62 * SM(f, f0, 5) * (1 - SM(f, f0 + 26, 8))), 4)); show_all(n, set(range(max(a, f0), min(b, f0 + 34))), a, b)
    cam.bake()
