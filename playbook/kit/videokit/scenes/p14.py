from places import *
A0, C1_, C2_, A1 = T.line(17)[0] - 4, T.line(18)[0] - 4, T.line(19)[0] - 4, T.line(20)[0] - 4
CR_ = T.at(17, 'crosses') - 6


def study():
    """the writer's room in Nantes: tall window on the river, wall of books, model ships, a desk with a map of Africa"""
    sky((.05, .14, .40), (.86, .74, .62), 1.0, fill=(.72, .64, .62), fill_strength=1.0); w = mats.plaster('w_wall', (.44, .16, .11)); wd = mats.planks('w_wd', (.20, .085, .035), .4, 'X'); d = Vector((-.60, -.58, .60)); sun(d, 1.9, (1, .84, .60), .04); light(0, d, (1.05, .99, .90), (.54, .49, .54), (.83, .79, .83)); box((7, 6, .1), mats.planks('w_fl', (.26, .12, .055), .20, 'Y'), (0, 0, -.1)); box((7, .1, 4.6), w, (0, 2.6, 0)); box((7, .07, .16), wd, (0, 2.53, 0)); box((7, .09, .10), wd, (0, 2.53, 3.0))
    R = random.Random(12); C = ((.42, .06, .05), (.08, .20, .32), (.55, .36, .08), (.10, .25, .14), (.30, .12, .28), (.62, .50, .32))
    for sx in (-1, 1):
        X = sx * 1.12; box((1.24, .34, 2.75), wd, (X, 2.42, 0), name='case')
        for r in range(6):
            z = .16 + .43 * r; box((1.12, .02, .36), mats.flat('w_in', (.06, .025, .015), .9), (X, 2.245, z), bev=0); x = X - .54
            while x < X + .50: q = R.uniform(.045, .085); h = R.uniform(.22, .33); box((q, .15, h), mats.flat('w_b%d' % R.randrange(6), C[R.randrange(6)], .6), (x + q / 2, 2.18, z), bev=.005, name='bk') if R.random() > .06 else None; x += q + .004
    box((.86, .04, 1.5), mats.emit('w_day', (.50, .68, .92), .62), (0, 2.54, 1.15), bev=0); [box((.05, .08, 1.5), wd, (x, 2.50, 1.15)) for x in (-.44, 0, .44)]; [box((.94, .066, .05), wd, (0, 2.503, z)) for z in (1.12, 1.88, 2.64)]
    box((2.0, .62, .07), wd, (0, .95, .60), bev=.015, name='desk'); [box((.44, .52, .60), wd, (x, .97, 0), name='ped') for x in (-.74, .74)]; ink = lathe([(.05, 0), (.055, .03), (.03, .06), (.03, .075)], mats.flat('w_ink', (.05, .10, .28), .15), (.42, .82, .67), seg=20); tube([(.42, .82, .73), (.46, .83, .90), (.54, .84, 1.02)], .006, mats.flat('vk_white', (.90, .88, .82)), None, 'quill'); fe = lathe([(0, -.10), (.030, -.02), (.024, .06), (0, .11)], mats.flat('vk_white', (.90, .88, .82)), (.55, .84, 1.04), (0, .55, 0), seg=10, name='feather', smooth=80); fe.scale = (1, .15, 1)
    l = bpy.data.lights.new('key', 'AREA'); l.energy = 70; l.size = 1.5; l.color = (1, .84, .62); o = link(bpy.data.objects.new('key', l)); o.location = (-2.2, -2.2, 2.9); o.rotation_euler = (Vector(o.location) - Vector((0, 1.4, .8))).to_track_quat('Z', 'Y').to_euler()


AF = [(-.35, .92), (.10, 1.0), (.42, .84), (.62, .80), (.78, .42), (1.0, .34), (.80, .02), (.62, -.20), (.66, -.46), (.44, -.72), (.24, -1.0), (.06, -1.02), (-.08, -.62), (-.02, -.28), (-.18, .06), (-.42, .08), (-.72, .10), (-.92, .34), (-.84, .60), (-.60, .84)]


def afmap(loc, s=.40, rx=0.0):
    """a paper map with Africa cut out in card, a red dotted line right across"""
    e = empty('MAP', loc); e.rotation_euler = (rx, 0, 0); box((s * 2.5, .006, s * 2.5), mats.flat('m_sea', (.42, .60, .66), .8), par=e, bev=0, base=False); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x * s, -.004, z * s)) for x, z in AF]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v, 'co', v.co + Vector((0, -.010, 0))) for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]; obj('africa', bm, mats.flat('m_land', (.80, .60, .26), .8), par=e); return e


def toy(par=None):
    """a model balloon, .42 high, basket floor at the origin"""
    e = empty('TOY', par=par); lathe([(.028, .13), (.07, .19), (.125, .27), (.13, .32), (.10, .39), (.05, .425), (0, .43)], stripes('toy_g', ((.80, .56, .12), (.06, .28, .30)), 14), par=e, seg=40, name='toyenv', smooth=80); box((.062, .05, .045), wicker(), par=e, bev=.006)
    for sx in (-1, 1):
        for sy in (-1, 1): tube([(sx * .028, sy * .022, .045), (sx * .03, sy * .03, .15)], .0022, mats.flat('vk_net', (.24, .16, .08), .9), e, 'tr', order=2)
    return e


WR = dict(head='crowd4', body='navy')


@seg('p14a', A0, CR_)
def p14a(a, b):
    """the writer at his desk, pen flying, pages everywhere, then the idea hits"""
    study(); g = T.at(17, 'already') - 2; cam = Cam().shot(a, b, [(a, (.42, -1.45, 1.28), (.10, 1.4, 1.02), 33), (g - 2, (.30, -1.05, 1.26), (.08, 1.4, 1.04), 33), (g + 7, (.16, -.62, 1.22), (.04, 1.4, 1.08), 33), (b, (.12, -.5, 1.22), (.03, 1.4, 1.08), 33)]); s = Actor('wri', **WR); s.set(x=[(a, 0)], y=[(a, 1.42)], z=[(a, .06)], yaw=[(a, 0)], face=[(a, 'look_down'), (g, 'starstruck'), (g + 13, 'manic_grin')], lean=[(f, 5 + 2 * math.sin(f * .5)) for f in range(a, g)] + [(g + 5, -4, 'over'), (b, 0)], hip=[(a, -.10), (g, -.10), (g + 5, .05, 'over'), (g + 12, 0)], head=[(a, (.01, -.02, 5)), (g + 5, (0, .01, -4), 'over')]); s.arm = {1: [(f, ('at', (.16 + .035 * math.sin(f * 1.1)), .27 + .012 * math.cos(f * 2.2)), 2) for f in range(a, g, 2)] + [(g + 1, ('at', .24, .66), 5)], -1: [(a, ('at', -.20, .10)), (g + 6, ('at', -.24, .34), 8)]}; s.bake(a, b, cam.pos)
    pp = mats.flat('w_pp', (.86, .82, .70), .9); R = random.Random(5); [box((.21, .28, .004), pp, (x, y, .672 + .004 * i), (0, 0, r), bev=0, name='page') for i, (x, y, r) in enumerate(((.12, .84, .1), (.13, .85, -.06), (-.40, .85, .4), (-.62, .95, -.3), (-.60, .92, .15)))]
    LAND = {0: (-.34, .80, .3), 3: (.16, .74, -.5), 5: (-.13, .88, .5)}
    for i in range(7):      # they lie on the desk; the idea blows them up; three come down on the desk and stay, the others sail off over its front edge
        o = box((.19, .26, .004), pp, bev=0, name='flypage'); t0 = g + i // 2; p0 = Vector((-.45 + .105 * i, .84, .690 + .005 * i)); vz, gz_ = .058 + .006 * (i % 3), .00145; L = LAND.get(i); F0 = {0: .676, 3: .690, 5: .676}.get(i, .69); tl = (vz + math.sqrt(vz * vz + 4 * gz_ * (p0.z - F0))) / (2 * gz_); spin = (1 if i % 2 else -1)
        def PG(f, i=i, t0=t0, p0=p0, vz=vz, L=L, tl=tl, spin=spin):
            t = max(0, f - t0); u = min(1, t / tl); z = p0.z + vz * t - gz_ * t * t
            if L: t = min(t, tl); z = p0.z + vz * t - gz_ * t * t; x, y = p0.x + (L[0] - p0.x) * u, p0.y + (L[1] - p0.y) * u - .10 * math.sin(math.pi * u); an = 2 * math.pi * sm(u) * spin; rz = L[2] * u; sw = .5 * math.sin(math.pi * u)
            else: x, y = p0.x + (.012 * (i - 3)) * t, p0.y - .019 * t; an = .15 * t * spin; rz = .05 * t; sw = .4 * math.sin(min(1.5, t * .1))
            return Matrix.Translation((x + .05 * math.sin(t * .2 + i) * (1 - u if L else 1) - (.05 * math.sin(i) if not L else .05 * math.sin(i) * (1 - u)), y, z)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(an, 4, 'X') @ Matrix.Rotation(sw, 4, 'Y')
        hold(o, a, b, PG)
    m = afmap((.62, 1.15, .95), .22, -.20); tb = toy(); tb.location = (-.72, 1.05, .67); cam.bake()


@seg('p14b', CR_, C1_)
def p14b(a, b):
    """the toy balloon crosses the map, and a tiny doctor in it waves; the writer blows it along"""
    study(); cam = Cam().shot(a, b, [(a, (.0, -1.15, 1.40), (.0, 1.2, 1.36), 35), (b, (.05, -.95, 1.40), (.04, 1.2, 1.38), 35)]); mp = afmap((.0, 1.02, 1.17), .36, -.06); go = CR_ + 6; e1 = b - 5; X = lambda f: -.30 + .62 * min(1, max(0, (f - go) / float(e1 - go))); Zt = lambda f: 1.10 + .11 * math.sin(2.6 * (X(f) + .30)) + .012 * math.sin(f * .4); t = toy(); hold(t, a, b, lambda f: Matrix.Translation((X(f), .86, Zt(f))) @ Matrix.Rotation(math.radians(6 + 5 * math.sin(f * .33)), 4, 'Y')); rd = mats.flat('vk_redp', (.60, .07, .04), .4)
    for i in range(16):
        x = -.29 + .60 * i / 15; o = lathe([(.012, 0), (.012, .004), (0, .005)], rd, (x, .995, 1.10 + .11 * math.sin(2.6 * (x + .30)) - .02), (math.pi / 2, 0, 0), seg=14, name='dot'); f0 = next((f for f in range(a, b) if X(f) >= x + .01), b); show(o, set(range(f0, b)), a, b)
    dc = Actor('doc', 'extra1', 'olive', size=.074); dc.rel = lambda f: Matrix.Translation((X(f), .862, Zt(f) - .018)) @ Matrix.Rotation(math.radians(6 + 5 * math.sin(f * .33)), 4, 'Y'); dc.set(x=[(a, 0)], yaw=[(a, 45)], face=[(a, 'smile')]); dc.nolegs = [(a, b)]; dc.arm = {1: [(f, ('at', .26 + .06 * (k % 2), .60), 4) for k, f in enumerate(range(a, b, 6))], -1: [(a, ('hang',))]}; dc.bake(a, b, cam.pos)
    s = Actor('wri', **WR); s.set(x=[(f, X(f) * .55 - .36) for f in range(a, b)], y=[(a, 1.30)], z=[(a, .84)], yaw=[(a, 45)], face=[(a, 'whistle'), (e1 - 8, 'proud_blush')], lean=[(a, 8), (b, 12)]); s.nolegs = [(a, b)]; s.arm = {1: [(a, ('hang',))], -1: [(a, ('hang',))]}; s.bake(a, b, cam.pos); cam.bake()


@seg('p14c', C1_, A1)
def p14c(a, b):
    """he slams the finished book on the desk: 1863; then he is famous: fans push books at him from all sides, his pen cannot keep up; a flash goes off"""
    study(); hit = T.at(18, 'seven') - 1; c = C2_; fl = [T.at(19, 'famous') - 2, T.at(19, 'famous') + 9]; cam = Cam().shot(a, b, [(a, (-.02, -1.35, 1.22), (.0, 1.4, 1.08), 34), (hit, (.0, -1.05, 1.18), (.0, 1.4, 1.04), 34), (C2_ + 1, (.0, -.95, 1.18), (.0, 1.4, 1.03), 34), (C2_ + 17, (.05, -2.3, 1.10), (.0, 1.3, 1.00), 33), (b, (.0, -1.8, 1.10), (.0, 1.3, 1.02), 33)]); s = Actor('wri', **WR); s.set(x=[(a, 0)], y=[(a, 1.35)], z=[(a, .24)], yaw=[(a, 0)], face=[(a, 'proud'), (hit, 'smug_grin'), (hit + 14, 'wink_grin'), (c + 6, 'surprise'), (c + 16, 'beam_open'), (T.at(19, 'got'), 'smug_laugh'), (fl[0], 'cool_shades')], lean=[(a, -3), (hit, 3), (hit + 10, -2)] + [(f, 4 * math.sin((f - c - 10) * .3)) for f in range(c + 10, b)], hip=[(a, .02), (hit - 4, .05), (hit, -.05, 'in'), (hit + 7, 0, 'over'), (fl[0], 0), (fl[0] + 5, .04, 'over')]); s.arm = {1: [(a, ('at', .13, .06)), (hit - 6, ('at', .13, .15), 6), (hit, ('at', .13, .0), 4)] + [(f, ('at', .20 + .05 * math.sin(f * .9), .16 + .02 * math.cos(f * 1.8)), 5 if f == c + 10 else 2) for f in range(c + 10, fl[0], 2)] + [(fl[0] + 1, ('at', .25, .66), 5)], -1: [(a, ('at', -.13, .06)), (hit - 6, ('at', -.13, .15), 6), (hit, ('at', -.13, .0), 4), (fl[0] + 1, ('hip',), 6)]}; s.bake(a, b, cam.pos); HX = {f: (s.HW[1][min(f, c + 3)] + s.HW[-1][min(f, c + 3)]) * .5 for f in range(a, b)}
    bk = pic('verne', .255, .34); back = box((.247, .05, .333), mats.flat('w_cov', (.03, .10, .11), .6), base=False, name='bookblock')
    def BM(f):
        _ = (s.HW[1][f], s.HW[-1][f]) if f < c + 3 else 0; p = HX[f].copy(); p.y = min(p.y, .98) - .05; p.z = max(p.z + .04, .845); u = sm((f - c - 3) / 7.); p = p.lerp(Vector((0, .92, .70)), u); return Matrix.Translation(p) @ Matrix.Rotation(math.radians(-8 - 82 * u), 4, 'X')
    hold(bk, a, b, BM, fist=.5); hold(back, a, b, lambda f: BM(f) @ Matrix.Translation((0, .03, 0)))
    for i, (n, h, bd, x, y, k, sz) in enumerate((('g1', 'mum', 'rose', -.64, .42, 1, .97), ('g2', 'crowd3', 'red', .66, .40, -1, 1.0), ('g3', 'boyL', 'boyL', -.36, .12, 1, .72), ('g4', 'gran', 'plum', .40, .10, -1, .74))):
        o = Actor(n, h, bd, size=sz); o.set(x=[(a, x - k * .72), (c + 2, x - k * .72), (c + 18 + 2 * i, x, 'lin')], y=[(a, y)], yaw=[(a, 45 * k)], face=[(a, ('beam_open', 'starstruck', 'open_smile', 'happy')[i])], hip=[(f, .045 * abs(math.sin(f * .33 + i * 1.3))) for f in range(a, b)], lean=[(a, 9 * k), (b, 6 * k)]); o.walk(c + 2, c + 18 + 2 * i, 4, 1); o.arm = {k: [(f, ('at', k * .27, (.44 if j % 2 else .36)), 6) for j, f in enumerate(range(a, b, 8))], -k: [(a, ('at', k * .16, .30))]}; o.far = [(k, a, b)]; o.bake(a, b, cam.pos); bk = pic('verne', .17, .227); bb = box((.165, .03, .222), mats.flat('w_cov', (.03, .10, .11), .6), base=False); M = lambda f, o=o, k=k: Matrix.Translation(o.HW[k][f] + Vector((k * .03, -.035, .07))) @ Matrix.Rotation(math.radians(8 * k), 4, 'Y'); hold(bk, a, b, M, fist=False); hold(bb, a, b, lambda f, M=M: M(f) @ Matrix.Translation((0, .018, 0)))
    l = bpy.data.lights.new('flash', 'POINT'); o = link(bpy.data.objects.new('flash', l)); o.location = (.2, -1.2, 1.7); l.shadow_soft_size = .15
    for f in range(a, b): l.energy = 130 * sum(math.exp(-(f - q) / 1.6) for q in fl if f >= q); l.keyframe_insert('energy', frame=f)
    cam.bake()
