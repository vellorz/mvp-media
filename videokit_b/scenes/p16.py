from scenes_common import *
S16, S17, S18, S19 = S[16], S[17], S[18], S[19]; M16 = T.at(16, 'then') - 5; M17 = T.at(17, 'whole') - 4; M18 = T.at(18, 'until') - 2
AUD = (('a1', 'shopman', 'olive', .98), ('a2', 'customer', 'rose', .95), ('a3', 'gran', 'plum', .92), ('a4', 'crowd3', 'navy', 1.0), ('a5', 'crowd4', 'red', 1.0), ('a6', 'mum', 'orange', .95), ('a7', 'crowd6', 'extra3', 1.0), ('a8', 'extra1', 'gown', .95))


def baton(s, k, a, b):
    t = tube([(0, 0, -.03), (0, 0, .26)], .007, mats.flat('b_white', (.90, .90, .88)), order=2); an = lambda f: math.radians((-28 if k < 0 else 28) + 16 * math.sin(f * .42)); hold(t, a, b, lambda f: Matrix.Translation(s.HW[k][f] + Vector((0, -.03 if not s.back else .02, 0))) @ Matrix.Rotation(an(f), 4, 'Y')); return t


def conduct(a, b, per=11, big=1.0):
    """two arms that beat time: mirrored like a real conductor, the baton hand higher, a big one on every fourth"""
    r = {1: [], -1: []}
    for i in range((b - a) // per + 3):
        for k in (1, -1): up = i % 2 == 0; r[k].append((a + per * i, ('at', k * ((.33, .27)[i // 2 % 2] if up else .27) * big, ((.58, .40)[i // 2 % 2] if up else .10) - (.10 if k < 0 and up else 0)), per - 2))
    return r


@seg('p16a', S[16], M16)
def p16a(a, b):
    """opening night: he conducts straight at us, hair whipping, two gold balconies full of people behind him; the bows of the violins saw through the front of the picture"""
    warm(); hallside(3.0); vi = T.at(16, 'vienna'); cam = Cam().shot(a, b, [(a, (.0, -2.0, 1.30), (.0, 1.0, 1.21), 32), (vi, (.0, -1.75, 1.26), (.0, 1.0, 1.16), 32), (b, (.0, -1.5, 1.26), (.0, 1.0, 1.16), 32)]); rk.boards('stageb', 9, 5, paint('stagew', (.36, .18, .075), 'wood', tone=.24), .19, .03, loc=(0, -.35, 0), along='y', lens=1.7); ground((14, 4), mats.cloth('h_red', (.36, .03, .035)), (0, 3.2, -.62)); box((14, .10, .94), mats.cloth('h_red', (.36, .03, .035)), (0, 2.18, -.62)); box((14, .14, .05), gold(), (0, 2.18, .32)); podium((0, 1.0, 0), 1.0, .70, .24); musicstand((-.66, .50, 0), .5)
    s = beet(body='tails'); s.back = 0; s.set(x=[(f, .02 * math.sin((f - a) * .14)) for f in range(a, b)], y=[(a, 1.0)], z=[(a, .24)], face=[(a, 'determined'), (a + 20, 'fired_up'), (a + 44, 'shout'), (vi, 'squeeze'), (vi + 14, 'starstruck')], lean=[(a + 11 * i, (9 if i % 2 else -9)) for i in range(12)], hip=[(a + 11 * i, (.03 if i % 4 == 0 else -.03)) for i in range(12)], head=[(a + 11 * i, (0, .01, (9 if i % 2 else -9))) for i in range(12)]); s.arm = conduct(a, b); s.bake(a, b, cam.pos); baton(s, 1, a, b)
    for z, y, n, k0 in ((1.75, 3.17, 6, 0), (3.15, 3.17, 6, 3)):
        for i in range(n):
            n_, h, bd, sz = AUD[(i + k0) % 8]; o = Actor(f'{n_}_{int(z*10)}{i}', h, bd, size=.62); o.set(x=[(a, -2.0 + .80 * i + (.30 if i == 1 else 0))], y=[(a, y)], z=[(a, z + .03)], face=[(a, ('happy', 'surprise', 'smile', 'starstruck', 'content')[(i + k0) % 5] if h != 'customer' else 'smile')], lean=[(f, 5 * math.sin((f - a) * .285 + (0 if z < 2 else 3.1))) for f in range(a, b)]); o.nolegs = [(a, b)]; o.arm = {k: [(f, ('at', k * (.15 + .03 * math.sin(f * .35 + i + k)), .13 + .04 * math.sin(f * .35 + i)), 5) for f in range(a, b, 6)] for k in (1, -1)}; o.bake(a, b, cam.pos)
    for i in range(6): x = (-1.75, -1.20, -.68, .52, 1.12, 1.75)[i]; q = Actor('s%d' % i, AUD[(i + 5) % 8][1], AUD[(i + 5) % 8][2], size=.86); q.set(x=[(a, x)], y=[(a, 2.35)], z=[(a, -.34)], face=[(a, ('smile', 'proud', 'surprise')[i % 3])], lean=[(f, 4 * math.sin((f - a) * .285 + i)) for f in range(a, b)]); q.nolegs = [(a, b)]; q.arm = {k: [(f, ('at', k * (.13 + .03 * math.sin(f * .35 + i + k)), .13 + .04 * math.sin(f * .35 + i)), 5) for f in range(a, b, 6)] for k in (1, -1)}; q.bake(a, b, cam.pos)
    for i, x in enumerate((-.50, .50)):      # two players from behind, bows sawing over their heads
        q = Actor('fr%d' % i, ('crowd3', 'shopman')[i], 'extra3', size=.95); q.set(x=[(a, x)], y=[(a, -.30)], z=[(a, -.66)], yaw=[(a, 180)], lean=[(f, 5 * math.sin((f - a) * .285 + i)) for f in range(a, b)]); q.nolegs = [(a, b)]; sw = lambda f, i=i: .06 * math.sin((f - a) * .57 + i * .4); q.arm = {1: [(a, ('hang',))], -1: [(a, ('hang',))]}; q.bake(a, b, cam.pos)      # only heads and shoulders in the picture: their violins are below its edge
    box((3.4, .07, .20), paint('pitrail', (.30, .14, .055), 'wood', tone=.2), (0, -.52, 0), bev=.012); box((3.5, .12, .035), gold(), (0, -.52, .20), bev=.012); box((3.3, .46, .012), mats.flat('pitdark', (.03, .02, .02), .9), (0, -.27, .004), bev=0)      # the players sit in the pit behind its rail
    cam.bake()


BA = 36.
def FR(f, i, play):
    """where the bow hand is: it saws along the bow, which crosses the strings beside his chin; bow down = arm at his side"""
    p = play(f); t = .055 * math.sin(f * .57 + i * .3); r = math.radians(BA); return ((.052 + t * math.sin(r)) * p - (.20, .29, .13, .24)[i] * (1 - p), (.155 + t * math.cos(r)) * p + (.0, .12, .16, .05)[i] * (1 - p))


def orchestra(a, b, cam, play, faces):
    """five players in a half circle; play(f) 1 = bows move, 0 = bows down"""
    P = []
    for i, (x, y, h) in enumerate(((-.88, 1.50, 'shopman'), (-.50, 2.36, 'crowd3'), (.50, 2.36, 'crowd6'), (.88, 1.50, 'crowd4'))):
        s = Actor('or%d' % i, h, 'extra3', size=.92); musicstand((x + (.24 if x > 0 else -.24), y - .34, .27 if y > 2 else 0), (-.3 if x > 0 else .3), h=.80); s.set(x=[(a, x)], y=[(a, y)], z=[(a, .27 if y > 2 else 0)], yaw=[(a, 0)], face=faces(i), lean=[(f, 4 * math.sin(f * .285) * play(f) + (1 - play(f)) * 4 * math.sin(f * .13 + i * 1.9)) for f in range(a, b)], head=[(f, (0, .006 * math.sin(f * .13 + i * 1.9), 5 * math.sin(f * .11 + i * 2.3) * (1 - play(f)))) for f in range(a, b, 3)]); vp = lambda f, s=s: s.M[f] @ Vector((.10, -.075, .20)); r0 = ((.27, .06), (.22, .16), (.31, .10), (.25, .02))[i]; nh = lambda f, r0=r0: (r0[0] + (.339 - r0[0]) * play(f), r0[1] + (.36 - r0[1]) * play(f)); s.arm = {1: [(f, ('at', *nh(f))) for f in range(a, b, 2)], -1: [(f, ('at', *FR(f, i, play))) for f in range(a, b, 2)]}; s.bake(a, b, cam.pos)
        # the violin is held by its neck: under the chin while they play, hanging from the hand when they stop
        v = violin(); hold(v, a, b, lambda f, s=s: Matrix.Translation(s.HW[1][f] + Vector((0, -.03, 0))) @ s.M[f].to_quaternion().to_matrix().to_4x4() @ Matrix.Rotation(math.radians(6 + 72 * play(f)), 4, 'Y') @ Matrix.Scale(.95, 4) @ Matrix.Translation((0, 0, -.30))); w = bow(); hold(w, a, b, lambda f, s=s: Matrix.Translation(s.HW[-1][f] + Vector((0, -.09, 0))) @ Matrix.Rotation(math.radians(BA * play(f) + 172 * (1 - play(f))), 4, 'Y') @ Matrix.Scale(.80, 4)); grip(s, 1, a, b, v, .05); grip(s, -1, a, b, w, .05); P.append(s)
    return P


@seg('p16b', M16, S[17])
def p16b(a, b):
    """from behind him: the piece is over, every bow is down, everybody stares; he goes on conducting at full speed, a page turns over by itself"""
    warm(); stage(3.0); hr = T.at(16, 'hear'); cam = Cam().shot(a, b, [(a, (.10, -2.3, 1.34), (.02, 1.3, 1.10), 32), (hr, (.08, -1.95, 1.32), (.02, 1.3, 1.10), 32), (b, (.06, -1.75, 1.32), (.02, 1.3, 1.10), 32)]); stop = a + 14; play = lambda f: 1 - SM(f, stop, 7); podium((0, .55, 0), 1.0, .62, .20)
    P = orchestra(a, b, cam, play, lambda i: [(a, ('content', 'determined', 'proud', 'smile')[i]), (stop + 3 + 3 * i, ('side_eye', 'surprise', 'worried', 'skeptical')[i]), (hr + 2 * i, ('stunned', 'eager' if False else 'nervous', 'shock', 'side_eye')[i])])
    s = beet(body='tails', back=[(a, b)]); s.back = 1; s.set(x=[(f, .03 * math.sin((f - a) * .2)) for f in range(a, b)], y=[(a, .55)], z=[(a, .20)], yaw=[(a, 180)], lean=[(a + 8 * i, (11 if i % 2 else -11)) for i in range(16)], hip=[(a + 8 * i, (.04 if i % 4 == 0 else -.03)) for i in range(16)], head=[(a + 8 * i, (0, .01, (10 if i % 2 else -10))) for i in range(16)]); s.arm = conduct(a, b, 8, 1.08); s.bake(a, b, cam.pos); baton(s, 1, a, b)
    lt = Actor('lone', 'kid1', 'kid1', size=.62); lt.set(x=[(a, .0)], y=[(a, 2.62)], z=[(a, .27)], face=[(a, 'content'), (stop + 5, 'oh'), (hr, 'laugh')]); lt.arm = {1: [(a, ('at', .20, .30))], -1: [(a, ('at', -.20, .30))]}; tri = empty('TRI'); tube([(-.09, 0, 0), (.09, 0, 0), (0, 0, .15)], .009, iron(), tri, order=2, closed=True); lt.bake(a, b, cam.pos); hold(tri, a, b, lambda f: Matrix.Translation(lt.HW[1][f] + Vector((0, -.04, -.13))) @ Matrix.Rotation(math.radians(12 * math.sin(f * .7) * (1 if f < stop + 20 else .2)), 4, 'Y')); cam.bake()


def hall(a, b, cam, jump, faces, hopt=None, rows=((1.95, 0, .0), (2.75, 4, .28)), skip=()):
    """the room seen from the stage: rows of people; jump(i) = that person's hops; hats fly from the word on"""
    A = []; hats = ('tophat', 'cap', 'tophat', 'bicorne')
    for r, (y, k0, dz) in enumerate(rows):
        for i in range(5):
            if (r, i) in skip: continue
            n, h, bd, sz = AUD[(i + k0) % 8]; x = -1.24 + .62 * i + .20 * (r % 2); s = Actor(f'{n}_{r}{i}', h, bd, size=sz); s.set(x=[(a, x)], y=[(a, y)], z=[(a, dz)], face=faces(h, i + r), lean=[(f, 6 * math.sin(f * .42 + i * 1.7)) for f in range(a, b)]); s.hops = jump(i + 2 * r); s.hopt = hopt; s.rel = (lambda s_, x_, y_: (lambda f: Matrix.Identity(4)))(s, x, y); w = (i + r) % 2; s.arm = {k: [(a + 5 * j + (i % 3), ('at', k * (.24 if (j + (k > 0) + i) % 2 else .30), .62 if (j + i) % 2 else .46), 5) for j in range((b - a) // 5 + 2)] for k in (1, -1)}; s.bake(a, b, cam.pos); A.append(s)
            if w == 0:      # every second one waves a hat, brim in the fist
                p = [q for q in (os.path.join(q, 'hats', hats[(i + 2 * r) % 4] + '.png') for q in KITS) if os.path.exists(q)][0]; im = bpy.data.images.load(p, check_existing=True); q = quad('hh%d%d' % (r, i), .28, .28 * im.size[1] / im.size[0], cardmat(p, 0, 1, (0, 0, .2, .2)), coll('CAST')); hold(q, a, b, lambda f, s=s, i=i: Matrix.Translation(s.HW[1][f] + Vector((.01, -.03, .08))) @ Matrix.Rotation(math.radians(14 * math.sin((min(f, hopt(f)) if hopt else f) * .55 + i)), 4, 'Y'))
    return A


@seg('p17a', S[17], M17)
def p17a(a, b):
    """a singer in a big gown takes his shoulders and turns him round, step by step: back, side, face; the baton keeps beating until he sees them"""
    warm(); stage(3.0); podium((-.08, .97, 0), 1.0, .62, .20); tu = T.at(17, 'turned'); cam = Cam().shot(a, b, [(a, (.10, -1.75, 1.34), (.06, 1.1, 1.16), 32), (tu, (.08, -1.60, 1.34), (.05, 1.1, 1.18), 32), (tu + 12, (.18, -1.36, 1.36), (.19, 1.1, 1.20), 32, 'out'), (b, (.18, -1.28, 1.36), (.19, 1.1, 1.21), 32)]); play = lambda f: 0; P = orchestra(a, b, cam, play, lambda i: [(a, ('side_eye', 'nervous', 'worried', 'skeptical')[i]), (tu + 6, 'happy')])
    s = beet(body='tails', back=[(a, tu + 1)]); s.back = 1; s.set(x=[(a, -.18)], y=[(a, .95)], z=[(a, .20)], yaw=[(a, 180), (tu + 1, -45), (tu + 6, 0)], face=[(a, 'squeeze'), (tu + 1, 'determined'), (tu + 6, 'surprise'), (tu + 13, 'shock')], lean=[(a + 8 * i, (10 if i % 2 else -10)) for i in range(max(1, (tu - a) // 8 + 1))] + [(tu + 2, -8), (tu + 7, 4, 'over'), (tu + 14, 0)], hip=[(a, 0), (tu + 1, -.03), (tu + 7, .02, 'over')]); c = conduct(a, tu - 1, 8); s.arm = {k: [q for q in c[k] if q[0] < tu - 1] + [(tu + 5, ('at', k * .20, .20), 6), (tu + 15, ('at', k * .22, .12), 8)] for k in (1, -1)}; s.arm[-1] = [(a, ('at', -.30, .04))] + [q for q in s.arm[-1] if q[0] > a + 7]; s.bake(a, b, cam.pos); s.back = 0; baton(s, 1, a, b)
    g = Actor('sng', 'customer', 'gown', size=1.08); g.set(x=[(a, 1.35), (tu - 4, .42, 'lin'), (tu + 6, .42), (tu + 14, .47)], y=[(a, .58)], yaw=[(a, -45)], face=[(a, 'smile'), (tu + 6, 'happy')], lean=[(a, -4), (tu - 4, -8), (tu + 5, 4), (tu + 13, 0)]); g.walk(a, tu - 4, 5, 1); sh = lambda k: (lambda f: s.M[f] @ Vector((k * .10, -.08, .24))); g.arm = {-1: [(a, ('at', -.12, .14)), (tu - 2, ('w', sh(1.0)), 7), (tu + 8, ('w', sh(1.0)), 6), (tu + 18, ('at', -.30, .20), 8)], 1: [(a, ('hip',)), (tu - 8, ('hip',)), (tu - 1, ('at', .24, .30), 7), (tu + 9, ('hip',), 7)]}; g.far = [(-1, a, b)]; g.bake(a, b, cam.pos)
    fan = ball3(.02, mats.flat('b_heart', (.80, .04, .08), .4)); hold(fan, a, b, lambda f: g.HM[f] @ Matrix.Translation((.16, -.05, .36)) @ Matrix.Diagonal((.05, .02, .05, 1))); cam.bake()


@seg('p17b', M17, S[18])
def p17b(a, b):
    """what he sees: the whole room is in the air, hats and handkerchiefs everywhere, an old lady stands on her chair with two of them"""
    warm(); hallside(3.6); rk.boards('stageb', 9, 6.4, paint('stagew', (.36, .18, .075), 'wood', tone=.24), .19, .03, loc=(0, 1.0, 0), along='y', lens=1.7); jp = T.at(17, 'jumping'); hv = T.at(17, 'hats'); cam = Cam().shot(a, b, [(a, (.0, -2.2, 1.45), (.0, 2.2, 1.28), 30), (jp, (.0, -1.75, 1.45), (.0, 2.2, 1.34), 30), (b, (.0, -1.45, 1.45), (.0, 2.2, 1.42), 30)])
    J = lambda i: [(a - 5 + (i * 7) % 19 + n * (27 + (i * 5) % 6), .15 + .03 * (i % 4), 13) for n in range(-1, 4)]; hall(a, b, cam, J, lambda h, i: [(a, 'happy' if h == 'customer' else ('laugh', 'beam_open', 'shout', 'cry_laugh', 'happy')[i % 5]) if h != 'mum' else (a, 'happy')])
    for z, k0 in ((1.75, 2), (3.15, 5)):
        for i in range(6): n, h, bd, sz = AUD[(i + k0) % 8]; o = Actor(f'bk{k0}{i}', h, bd, size=.62); o.set(x=[(a, -2.0 + .80 * i + (.30 if i == 1 else -.30 if i == 4 else 0))], y=[(a, 3.77)], z=[(a, z + .03)], face=[(a, 'happy')]); o.hops = [(t, h * .6, 11) for t, h, _ in J(i * 2)]; o.nolegs = [(a, b)]; o.arm = {k: [(a + 6 * j + i % 3, ('at', k * .26, .60 if (j + i) % 2 else .40), 5) for j in range(14)] for k in (1, -1)}; o.bake(a, b, cam.pos)
    R = random.Random(6); names = ('tophat', 'cap', 'bicorne', 'tophat', 'matelot'); W = (.50, .46, .52, .50, .44)
    for i in range(16):
        nm = names[i % 5]; p = [q for q in (os.path.join(k, 'hats', nm + '.png') for k in KITS) if os.path.exists(q)][0]; im = bpy.data.images.load(p, check_existing=True); w = W[i % 5] * .62; h = quad('hat%d' % i, w, w * im.size[1] / im.size[0], cardmat(p, 0, 1, (0, 0, .2, .2)), coll('CAST')); f0 = a + 3 + int(i * 3.6); x, y = -1.24 + .62 * ((i * 3 + 1) % 5), 2.12 + .02 * i;      # thrown from behind that person's head, comes down behind it
        vz, vx, sp = R.uniform(.088, .108), R.uniform(-.012, .012), R.uniform(-9, 9)
        td = (vz + math.sqrt(vz * vz + 4 * .0024 * 1.03)) / .0048      # it comes down on the floor behind them, tips over and stays there
        def HP(f, f0=f0, x=x, y=y, vz=vz, vx=vx, sp=sp, td=td):
            t = max(0, f - f0); u = min(t, td); e = max(0, t - td); r = sp * u; r += (round(r / 180.) * 180 - r) * sm(e / 5.); return Matrix.Translation((x + vx * u, y, 1.12 + vz * u - .0024 * u * u + (.05 * math.sin(math.pi * e / 6.) if e < 6 else 0))) @ Matrix.Rotation(math.radians(r), 4, 'Y') @ Matrix.Scale(max(.02, sm((t + 1) / 3.)), 4)
        hold(h, a, b, HP); show(h, set(range(f0, b)), a, b)
    cam.bake()
