from scenes_common import *
S6, S7, S8, S9 = S[6] + 2, S[7] + 2, S[8] - 1, S[9]; MD = T.at(6, 'and') - 3
LIT = {0: {(0, 1), (1, 0)}, 1: {(1, 1), (2, 2), (0, 2)}, 2: {(0, 0), (1, 2)}, 3: {(0, 1), (2, 0), (1, 1)}, 4: {(1, 0)}}


def town(y=2.6, seed=2, lit=LIT, **k):
    night(); moonstars(); H = street(y, lit, seed=seed, **k); ground((40, 14), mats.setts('b_nsett', (.30, .30, .34), (.21, .21, .25), (.06, .06, .08)), (0, 0, 0)); return H


def signpost(loc):
    e = empty('POST', loc); box((.09, .09, 1.95), wood(), par=e); wd = mats.planks('b_sign', (.62, .44, .22), .3, 'X'); k = mats.flat('rp_blk', (.01, .01, .01))
    for z, t, q, r in ((1.60, 'WIENER NEUSTADT', 1, .02), (1.28, 'VIENNA  50 KM', -1, -.05)): p = empty('PL', (0, -.075, z), e); p.rotation_euler = (0, r, 0); box((.80, .035, .19), wd, (.03 * q, 0, 0), par=p, base=False); [box((.10, .034, .10), wd, (.03 * q + q * .40, 0, 0), (0, .785, 0), par=p, base=False)]; text(t, .072 if q > 0 else .082, k, (.03 * q, -.021, -.03), par=p)
    return e


@seg('p05', S[5] + 2, S6)
def p05(a, b):
    """night, a strange town: his belly growls, he looks left and right, then he reads the sign; the ducks are already asleep"""
    town(3.4, seed=2); hu, lo, wr = T.at(5, 'hungry'), T.at(5, 'lost'), T.at(5, 'wrong'); signpost((.36, 1.75, 0)); lamp_post((-.98, 2.3, 0), 2.5, watt=85)
    cam = Cam().shot(a, b, [(a, (-.10, -1.5, 1.20), (-.08, 1.6, 1.05), 33), (lo + 8, (-.05, -1.3, 1.20), (-.04, 1.6, 1.08), 33), (wr, (.02, -1.25, 1.30), (.03, 1.7, 1.18), 33), (b, (.03, -1.12, 1.31), (.04, 1.7, 1.20), 33)]); s = beet(); s.set(x=[(a, -.66), (a + 12, -.40, 'lin')], y=[(a, 1.45)], yaw=[(a, 45), (hu - 2, 0), (lo, -45), (lo + 7, 45)], face=[(a, 'sleepy'), (hu, 'sad'), (lo, 'worried'), (lo + 8, 'skeptical'), (wr - 2, 'look_up'), (wr + 6, 'shock'), (T.at(5, 'town'), 'cry_laugh' if 0 else 'panic')], lean=[(a, 4), (hu, 4), (hu + 5, 10), (lo - 2, 6), (lo + 3, -4), (lo + 9, 5), (wr + 6, 2), (wr + 10, -7, 'out')], hip=[(a, 0), (hu + 5, -.05), (lo, 0), (wr + 6, 0), (wr + 10, .02)], head=[(a, (0, 0, 0)), (hu + 5, (0, -.02, 5)), (lo, (0, 0, 0)), (wr, (0, .01, 7)), (wr + 9, (-.01, .01, -6), 'out')]); s.walk(a, a + 12, 7, 1)
    s.arm = {1: [(a, ('hang',)), (hu + 3, ('at', .05, .02), 6), (lo - 1, ('at', .28, .16), 6), (lo + 9, ('hang',), 6), (wr + 8, ('at', .31, .20), 5)], -1: [(a, ('hang',)), (hu + 3, ('at', -.05, .0), 6), (lo - 1, ('hang',), 6), (wr + 8, ('at', -.31, .20), 5)]}; s.bake(a, b, cam.pos)
    for i in range(0):      # growl rings cut: beside his hip they read as something else; the sound, both hands on the belly and the bend tell it
        t = tube([(.10 * math.cos(q), 0, .10 * math.sin(q)) for q in (-.6 + 1.2 * k / 8 for k in range(9))], .009, mats.emit('b_growl', (.95, .90, .80), .9)); noshadow(t); f0 = hu + 3 + 5 * i; hold(t, a, b, lambda f, f0=f0, i=i: Matrix.Translation(s.M[f] @ Vector((.10 + .006 * (f - f0), -.09, .02))) @ Matrix.Scale(max(.01, .6 + .06 * (f - f0)), 4)); show(t, set(range(f0, f0 + 11)), a, b)
    for i in range(3): d = duck(None); m = .9 if i == 0 else .66; hold(d, a, b, lambda f, i=i, m=m: Matrix.Translation((-.70 - .0 * i + (.0, .20, -.17)[i], 1.02 + (.0, .06, .10)[i], -.045 * m)) @ Matrix.Diagonal((m, m, m * (.90 + .025 * math.sin(f * .12 + i)), 1)))
    cam.bake()


@seg('p06a', S6, T.at(6, 'to') + 2)
def p06a(a, b):
    """from behind: he shuffles to a glowing window, plants both hands and squashes his face on the glass, then hurries to the next one"""
    H = town(2.5, seed=1, lit={2: {(0, 0), (0, 1), (0, 2), (1, 1)}, 1: {(1, 0)}, 3: {(1, 1)}}, doors=False); e1, _, x1, z1, w1, h1 = H[2][0, 0]; e2, _, x2, z2, w2, h2 = H[2][0, 1]; ag, ps = T.at(6, 'pushed'), T.at(6, 'peoples')
    y0 = 2.18; cam = Cam().shot(a, b, [(a, ((x1 + x2) / 2 - .55, -1.1, 1.35), ((x1 + x2) / 2 - .10, 2.4, 1.10), 33), (b, ((x1 + x2) / 2 - .35, -.75, 1.35), ((x1 + x2) / 2 + .06, 2.4, 1.12), 33)]); mv = T.at(6, 'against') + 6; s = beet(back=[(a, b)]); pr = (T.at(6, 'face') - 1, mv + 10)
    s.set(x=[(a, x1 - .55), (ag, x1, 'lin'), (mv - 2, x1), (mv + 8, x2, 'lin')], y=[(a, y0 - .25), (ag, y0 - .10), (pr[0] + 3, y0, 'in'), (mv - 3, y0), (mv + 2, y0 - .14), (mv + 8, y0 - .10), (mv + 12, y0, 'in')], yaw=[(a, 180)], hip=[(a, 0), (pr[0], -.02), (pr[0] + 4, .03, 'out'), (mv - 2, .02), (mv, 0), (mv + 9, -.02), (mv + 13, .03, 'out')], lean=[(a, -4), (ag, 3), (pr[0] + 5, -5), (mv - 2, 4), (mv + 4, 8), (mv + 13, -4)], head=[(a, (0, 0, 0)), (pr[0], (0, -.01, -3)), (pr[0] + 4, (0, .02, 4), 'out'), (mv + 13, (0, .02, -6))]); s.walk(a, ag, 6, 1); s.walk(mv - 2, mv + 8, 5, 1)
    s.arm = {k: [(a, ('hang',)), (pr[0] + 1, ('at', k * .26, .52), 6), (mv - 1, ('hang',), 5), (mv + 11, ('at', k * .26, .52), 6)] for k in (1, -1)}; s.behind = [(a, b)]; s.bake(a, b, cam.pos)
    l = bpy.data.lights.new('wg', 'AREA'); l.energy = 26; l.size = .9; l.color = (1, .62, .28); o = link(bpy.data.objects.new('wg', l)); o.location = ((x1 + x2) / 2, 2.3, 1.5); o.rotation_euler = (-1.2, 0, 0)
    for i in range(3): d = duck(None); m = .9 if i == 0 else .66; waddle(d, a, b, lambda f, i=i: (x1 - 1.35 + .017 * (f - a) - .30 * i, 1.35, 0), 6, 2 * i); [setattr(c, 'scale', [q * m for q in c.scale]) or setattr(c, 'location', c.location * m) for c in d.children]
    cam.bake()


def plop(p, t):
    """the dumpling slips off the fork, lands on the table cloth in front of the plate, bounces twice and rolls to a stop"""
    L = Vector((-.40, 1.17, .755)); g = .0060; t1 = math.sqrt(max(.01, p.z - L.z) / g); u = min(1, t / t1); q = p.lerp(L, u); q.z = p.z - g * min(t, t1) ** 2; e = t - t1
    if e > 0:
        n1, n2 = 2 * math.sqrt(.07 / g), 2 * math.sqrt(.02 / g); q.z = L.z + (.07 * 4 * (e / n1) * (1 - e / n1) if e < n1 else .02 * 4 * ((e - n1) / n2) * (1 - (e - n1) / n2) if e < n1 + n2 else 0); q.x += .10 * sm(e / 20.)
    return q


@seg('p06b', T.at(6, 'to') + 2, S7)
def p06b(a, b):
    """inside: the family at dinner, dumpling on the fork; behind them his face is flat on the glass, breath fogs it up; they turn, freeze, the dumpling falls, the curtain is yanked shut"""
    sky((.01, .015, .05), (.05, .07, .16), 1.0, fill=(.66, .52, .42), fill_strength=.55); light(0, (-.3, -.7, .6), (1.06, .98, .87), (.56, .48, .50), (.84, .78, .80)); wl = mats.plaster('r_wall', (.46, .30, .20)); y = 2.6; ground((8, 6), mats.planks('r_floor', (.30, .15, .06), .16, 'Y'), (0, .5, 0)); W0, W1, Z0, Z1 = -.52, .52, 1.02, 2.12
    for sz, lo in (((2.6, .2, 3.4), (-1.3 + W0, y + .1, 0)), ((2.6, .2, 3.4), (1.3 + W1, y + .1, 0)), ((W1 - W0, .2, Z0), (0, y + .1, 0)), ((W1 - W0, .2, 3.4 - Z1), (0, y + .1, Z1))): box(sz, wl, lo, bev=0)
    fr = mats.flat('r_fr', (.36, .17, .07), .5); [box((.09, .10, Z1 - Z0 + .18), fr, (x, y - .02, Z0 - .09)) for x in (W0 - .03, W1 + .03)]; [box((W1 - W0 + .24, .12, .09), fr, (0, y - .02, z)) for z in (Z0 - .09, Z1)]; panel(1.3, 1.4, mats.emit('r_night', (.030, .045, .13), 1), (0, y + .75, 1.55)); box((8, .05, .14), fr, (0, y - .02, 0)); box((8, .04, .06), fr, (0, y - .02, .92))
    for x, z, w_ in ((-1.0, 1.75, .34), (1.02, 1.62, .30)): box((w_, .03, w_ * 1.2), gold(), (x, y - .03, z), base=False); box((w_ - .07, .035, w_ * 1.2 - .07), mats.flat('r_pic%d' % (x > 0), (.16, .30, .20) if x < 0 else (.45, .30, .14)), (x, y - .032, z), base=False)
    Y1 = 1.0; box((1.55, .74, .05), mats.cloth('r_tab', (.80, .76, .68)), (0, Y1, .66), bev=.01); box((1.57, .02, .22), mats.cloth('r_tab', (.80, .76, .68)), (0, Y1 - .37, .47), bev=.005); [box((.07, .07, .66), fr, (x, yy, 0)) for x in (-.68, .68) for yy in (Y1 - .28, Y1 + .28)]
    lathe([(.20, .72), (.24, .82), (.22, .82), (0, .76)], mats.flat('r_bowl', (.20, .34, .52), .35), (.0, Y1, 0), seg=28); dm = mats.flat('r_dump', (.86, .76, .56), .8); [ball3(.055, dm, (.07 * math.cos(q) * (1 if i < 6 else .4), Y1 + .07 * math.sin(q) * (1 if i < 6 else .4), .815 if i < 6 else .88), seg=12) for i, q in enumerate(1.05 * j for j in range(9))]
    for x in (-.40, .40): lathe([(.0, .715), (.13, .72), (.15, .735)], mats.flat('r_plate', (.86, .85, .82), .3), (x, Y1 - .12, 0), seg=28); ball3(.05, dm, (x + .03, Y1 - .12, .76))
    st = lathe([(.09, 0), (.085, .16), (0, .16)], mats.emit('r_candle', (1, .85, .60), .9), (.27, Y1 + .1, .71), seg=12); st.scale = (.22, .22, 1); fl = ball3(.018, mats.emit('r_flame', (1, .62, .15), 5), (.27, Y1 + .1, .90), sc=(1, 1, 1.7)); fl.visible_shadow = False; l = bpy.data.lights.new('cl', 'POINT'); l.energy = 34; l.color = (1, .66, .34); l.shadow_soft_size = .1; o = link(bpy.data.objects.new('cl', l)); o.location = (.1, .55, 1.95)
    nt, lk = T.at(6, 'did') - 3, T.at(6, 'dinner', 1) - 4; cu = T.at(6, 'like'); cam = Cam().shot(a, b, [(a, (.0, -1.45, 1.34), (.0, 2.0, 1.12), 32), (lk, (.0, -1.05, 1.36), (.0, 2.0, 1.20), 32), (b, (.0, -.95, 1.36), (.0, 2.0, 1.20), 32)]); s = beet(size=1.36); fx = lambda f: .05 * math.sin((f - a) * .09)
    s.set(x=[(f, fx(f)) for f in range(a, b)], y=[(a, y + .28)], z=[(a, .02)], face=[(a, 'starstruck'), (T.at(6, 'dinner') - 2, 'tongue'), (lk, 'happy'), (nt + 8, 'surprise')], lean=[(f, 3 * math.sin((f - a) * .11)) for f in range(a, b)], head=[(a, (0, 0, 0)), (nt + 6, (0, 0, 0)), (nt + 10, (0, .02, 6))]); s.arm = {1: [(a, ('at', .27, .42)), (nt + 1, ('at', .28, .50), 5), (nt + 6, ('at', .25, .60), 4), (nt + 11, ('at', .29, .50), 4)], -1: [(a, ('at', -.27, .42))]}; s.bake(a, b, cam.pos)
    fog = ball3(.1, mats.flat('r_fog', (.78, .82, .90), .9), sc=(1, .05, 1)); m = fog.data.materials[0]; bs = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); bs.inputs['Alpha'].default_value = .42; noshadow(fog); fog.hide_render = True; hold(fog, a, b, lambda f: Matrix.Translation((fx(f), y + .18, 1.50)) @ Matrix.Diagonal((.20 + .035 * math.sin(f * .16), .004, .11 + .025 * math.sin(f * .16), 1)))
    for i, (n, h, bd, x, yy, z, k, sz) in enumerate((('dad', 'shopman', 'olive', -.54, 1.30, 0, 1, 1.0), ('mum', 'customer', 'brick', .54, 1.30, 0, -1, .97), ('kid', 'kid1', 'kid1', .16, 1.62, .08, -1, .66))):
        o = Actor(n, h, bd, size=sz); t0 = nt + (0, 3, -12)[i]; o.set(x=[(a, x)], y=[(a, yy)], z=[(a, z)], yaw=[(a, 45 * k), (t0, (75, -75, -45)[i] if i < 2 else 0), (t0 + 7, 0)] if i < 2 else [(a, 45), (t0, 0)], hip=[(a, -.06), (t0, -.06), (t0 + 4, .01, 'out'), (t0 + 10, -.05)], face=[(a, ('content', 'smile', 'happy')[i]), (T.at(6, 'see') + 5 * i, ('talk_pursed', 'talk_teeth', 'talk_o')[i]), (lk - 14, ('content', 'smile', 'happy')[i]), (t0, ('stunned', 'shock', 'surprise')[i]), (t0 + 10, ('shock', 'surprise', 'oh')[i])], lean=[(f, 2.5 * math.sin(f * .16 + i)) for f in range(a, t0)] + [(t0 + 5, (-7, 7, 3)[i], 'out'), (b, (-4, 4, 0)[i])])
        o.arm = {k: [(a, ('at', k * .13, .10))] + [(f, ('at', k * (.15 if j % 2 else .12), .27 if j % 2 else .08), 6) for j, f in enumerate(range(a + 12, t0 - 6, 12))] + [(t0 + 6, ('at', k * .16, .22), 5)], -k: [(a, ('at', -k * .08, .02)), (t0 + 5, ('at', -k * .22, .34), 5)]} if i < 2 else {1: [(a, ('at', .13, .10)), (t0 + 2, ('at', .25, .62), 6), (t0 + 9, ('at', .20, .66), 5), (t0 + 16, ('at', .26, .62), 5)], -1: [(a, ('at', -.10, .05))]}
        cw = lambda f: .16 + .46 * SM(f, cu, 5) + ring(f, cu + 5, .02, 8, 6)
        if i < 2: o.arm[k] = [q for q in o.arm[k] if q[0] < cu - 5] + [(cu - 1, ('w', lambda f, k=k: ((-k) * (.70 - cw(f)), y - .14, 1.52)), 7)]
        if i < 2: o.far = [(k, a, b), (-k, a, b)]
        if i == 1: o.arm[1] = o.arm[1][:]; o.arm[-1] = [q for q in o.arm[-1] if q[0] <= cu - 8] + [(cu, ('w', (.25, y - .14, 1.85)), 6), (cu + 8, ('w', (-.10, y - .14, 1.85)), 7)] if 0 else o.arm[-1]
        o.bake(a, b, cam.pos)
        if i == 0:
            fk = empty('FORK'); tube([(0, 0, -.06), (0, 0, .12)], .006, iron(), fk, order=2); du = ball3(.045, dm); dr = t0 + 5; hold(fk, a, b, lambda f, o=o, k=k: Matrix.Translation(o.HW[k][f] + Vector((0, -.04, .03))) @ Matrix.Rotation(math.radians(24), 4, 'Y')); tip = lambda f, o=o, k=k: o.HW[k][f] + Vector((.06, -.045, .16)); hold(du, a, b, lambda f, tip=tip, dr=dr: Matrix.Translation(tip(f) if f <= dr else plop(tip(dr), f - dr)) @ Matrix.Rotation(.22 * max(0, min(f - dr, 26)), 4, 'Y') @ Matrix.Scale(.045, 4))
    cm = mats.cloth('r_curt', (.62, .10, .07)); tube([(-.75, y - .13, 2.24), (.75, y - .13, 2.24)], .018, gold(), order=2); n = 40
    for q in (-1, 1):
        bm = bmesh.new(); V = [[bm.verts.new((i / float(n), .030 * math.sin(i * .95), -1.28 * r)) for i in range(n + 1)] for r in (0, 1)]; [bm.faces.new([V[0][i], V[0][i + 1], V[1][i + 1], V[1][i]]) for i in range(n)]; c = obj('curt', bm, cm, smooth=80); w = lambda f: .16 + .46 * SM(f, cu, 5) + ring(f, cu + 5, .02, 8, 6); hold(c, a, b, lambda f, q=q: Matrix.Translation((q * .70, y - .13, 2.23)) @ Matrix.Diagonal((-q * w(f), 1, 1, 1)))
    cam.bake()
