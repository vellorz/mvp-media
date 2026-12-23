from places import *
A0, C1_, C2_, A1 = T.line(12)[0] - 4, T.at(12, 'then') - 4, T.at(12, 'then', 1) - 4, T.line(13)[0] - 4


def drum(par):
    """a roast drumstick, bone end at the origin, +z towards the meat"""
    e = empty('DRUM', par=par); lathe([(.011, 0), (.022, .008), (.014, .022), (.011, .03), (.011, .09)], mats.flat('vk_cream', (.92, .88, .78), .5), par=e, seg=12, name='bone', smooth=80); lathe([(.014, .07), (.030, .10), (.052, .16), (.050, .20), (.026, .235), (0, .245)], mats.flat('ch_skin2', (.46, .16, .03), .35), par=e, seg=20, name='meat', smooth=80); return e


@seg('p10a', A0, C1_)
def p10a(a, b):
    """train compartment: the boxes take the seats, he stands squeezed at the window with a drumstick"""
    d = daysky(.9); wd = mats.planks('tr_w', (.17, .055, .025), .16, 'Z'); tr = mats.flat('tr_t', (.46, .22, .08), .5); br = mats.flat('vk_brass', (.72, .40, .08), .28, .5); Y = 2.0; box((5, .10, .86), wd, (0, Y, .37), base=False); box((5, .10, 1.2), wd, (0, Y, 2.55), base=False)
    for x in (-1.75, 1.75): box((1.9, .10, 1.3), wd, (x, Y, 1.4), base=False)
    for z in (.80, 1.95): box((1.75, .16, .07), tr, (0, Y - .02, z), name='sill')
    for x in (-.84, .84): box((.07, .14, 1.15), tr, (x, Y - .02, .82), name='post')
    vel = cl = mats.cloth('tr_cl', (.10, .24, .16))
    for x in (-.80, .80): lathe([(.10, 0), (.13, .2), (.09, .62), (.06, .68), (.10, .75), (.12, 1.16)], vel, (x, Y - .11, .82), seg=9, name='curtain', smooth=25)
    box((5, .62, .16), mats.cloth('tr_seat', (.44, .05, .05)), (0, Y - .34, .44), bev=.05, name='seat'); box((5, .56, .36), wd, (0, Y - .34, .18), base=False); box((5, .10, .05), tr, (0, Y - .62, .36)); ground((8, 5), mats.planks('tr_f', (.24, .12, .06), .18, 'Y'), (0, .3, 0)); box((3, .40, .03), tr, (0, Y - .20, 2.02), name='rack'); l = bpy.data.lights.new('cab', 'AREA'); l.energy = 42; l.size = 1.8; l.color = (1, .86, .66); o = link(bpy.data.objects.new('cab', l)); o.location = (.2, -.4, 2.7); o.rotation_euler = (.55, 0, 0); light(0, (-.4, -.7, .6), (1.02, .98, .92), (.62, .56, .58), (.86, .82, .84))
    jg = lambda f, p=0: .012 * abs(math.sin(f * .52 + p)); hold(crate((.62, .40, .46), (0, 0, 0), 0, label='OPTIQUE'), a, b, lambda f: Matrix.Translation((-.55, Y - .36, .52 + jg(f))) @ Matrix.Rotation(.015 * math.sin(f * .5), 4, 'Y')); hold(crate((.44, .34, .32), (0, 0, 0), 0, label='FRAGILE'), a, b, lambda f: Matrix.Translation((-.50, Y - .36, .985 + jg(f) + jg(f, .6))) @ Matrix.Rotation(.12 + .02 * math.sin(f * .5 + 1), 4, 'Z') @ Matrix.Rotation(.03 * math.sin(f * .5 + 1), 4, 'Y'))
    W = empty('WORLD'); c0 = set(bpy.context.scene.objects); field(((.22, .32, .06), (.36, .36, .10)), loc=(0, 45, -1.2)); [farmyard((x, y, -1.2), s, i + 1, .2 * (-1) ** i) for i, (x, y, s) in enumerate(((-2.5, 17, 1.0), (6, 24, 1.1), (13, 18, 1.0), (22, 21, 1.1)))]; [haystack((2.2 + 5.5 * i, 11.5 + 2 * (i % 2), -1.2), 1.15, i + 2) for i in range(5)]; [cow((-.9 + 3.1 * i, 8.4 + 1.2 * (i % 3), -1.2), (.2, 2.9, -.4)[i % 3], 1.45, i) for i in range(7)]; R_ = random.Random(6)
    for i in range(34): o = link(bpy.data.objects.new('ft', rick_tree.far_tree_mesh(i % 8))); s_ = R_.uniform(1.6, 3.0); o.location = (-9 + 1.25 * i + R_.uniform(-.5, .5), R_.choice((13.5, 20, 29)) + R_.uniform(-1, 1), -1.2 + s_ * .5); o.scale = (s_,) * 3
    fr_ = Pieces(5); [fr_.add((.10, .10, 1.0), (-6 + 1.6 * i, 7.2, -.75), bev=.02, axis=2) for i in range(26)]; [fr_.add((1.62, .05, .09), Matrix.Translation((-5.2 + 1.6 * i, 7.15, z_)) @ Matrix.Rotation(.03 * math.sin(i * 3.1 + z_ * 9), 4, 'Y'), bev=.014) for i in range(25) for z_ in (-.85, -.50)]; fr_.make('trackfence', paint('ladw', (.46, .24, .09), 'wood', tone=.12))
    for i in range(5): o = box((.12, .12, 5), tr, (3.0 + 7.5 * i, 5.0, 1.3), name='pole'); box((.9, .08, .08), tr, (3.0 + 7.5 * i, 5.0, 3.0), name='arm')
    for o in set(bpy.context.scene.objects) - c0:
        if not o.parent: o.parent = W
    br_ = rk.BRASS(); lp = empty('TRAINLAMP'); lathe([(.05, 0), (.055, -.03), (.10, -.10), (.105, -.115), (.02, -.115)], br_, par=lp, seg=26, name='lampcap'); lathe([(.085, -.115), (.092, -.17), (.075, -.24), (.03, -.27), (0, -.27)], mats.emit('trainglow', (1, .72, .34), 1.6), par=lp, seg=26, name='lampglass'); tube([(0, 0, .28), (0, 0, 0)], .008, br_, lp, 'lampchain', order=2); hold(lp, a, b, lambda f: Matrix.Translation((-.36, Y - .42, 2.02)) @ Matrix.Rotation(.13 * math.sin(f * .30), 4, 'Y'), fist=False)      # the oil lamp swings with the carriage
    box((.56, .02, .17), paint('enamel', (.055, .13, .32), 'metal', src='obj', rough=.3), (.18, Y - .07, 2.165), bev=.008, name='plate'); text('2e CLASSE', .10, mats.flat('platew', (.90, .87, .76)), (.18, Y - .085, 2.25), fill=(.56, .17))
    hold(W, a, b, lambda f: Matrix.Translation((-.34 * (f - a), 0, .82)))
    for i, (x, y, z, s_) in enumerate(((-12, 60, 13, 12), (10, 70, 17, 15))): cloud((x, y, z), s_, 80 + i)
    cam = Cam().shot(a, b, [(a, (.0, -1.25, 1.12), (.0, 1.6, 1.06), 34), (b, (.0, -1.0, 1.12), (.0, 1.6, 1.08), 34)]); s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26); bite = a + 12; s.set(x=[(a, .26)], y=[(a, Y - .60)], z=[(f, .07 + jg(f)) for f in range(a, b)], yaw=[(a, -45)], face=[(a, 'happy'), (bite - 4, 'beam_open'), (bite, 'squeeze'), (bite + 4, 'talk_pursed'), (bite + 8, 'content'), (bite + 12, 'talk_pursed'), (bite + 16, 'content')], lean=[(f, 1.5 * math.sin(f * .26)) for f in range(a, b)], head=[(a, (0, 0, 0)), (bite - 4, (0, 0, 5)), (bite, (-.03, -.02, -8), 'in'), (bite + 7, (0, .01, 4))])
    s.legpose = [(a, b, {1: ((.16, -.17, .40), (.20, -.22, .02), (1, 0, 0)), -1: ((-.10, -.17, .40), (-.10, -.24, .02), (-1, 0, 0))})]; s.arm = {1: [(a, ('at', -.13, .16)), (bite - 2, ('at', -.10, .25), 6), (bite + 5, ('at', -.16, .19), 7)], -1: [(a, ('hang',))]}; s.bake(a, b, cam.pos); dr = drum(None); hold(dr, a, b, lambda f: aim(s.HW[1][f] + Vector((-.012, -.05, -.03)), s.HW[1][f] + Vector((.06, -.05, .30)))); from scenes.p09 import napkin; napkin(s, a, b, set(range(a, b))); cam.bake()


@seg('p10b', C1_, C2_)
def p10b(a, b):
    """a rolling ship: the boxes slide across the deck, he chases them, green in the face, then they chase him"""
    sky((.035, .10, .28), (.52, .64, .76), 1.0, fill=(.58, .66, .84), fill_strength=.8); d = Vector((-.5, -.5, .7)); sun(d, 3.4, (1, .92, .78), .03); light(0, d, (1.04, 1.0, .94), (.55, .57, .66), (.82, .84, .92)); S = empty('SHIP'); c0 = set(bpy.context.scene.objects); wd = mats.planks('sh_d', (.42, .24, .11), .15, 'Y'); wh = mats.flat('sh_w', (.74, .72, .66), .5); br = mats.flat('sh_b', (.30, .13, .05), .45); rd = mats.flat('vk_redp', (.60, .07, .04), .4)
    box((11, 8, .12), wd, (0, -.9, -.07), base=False); box((9, .10, .26), wh, (0, 2.7, .12), base=False); box((9, .14, .07), br, (0, 2.7, 1.02), name='rail')
    for i in range(13): lathe([(.045, 0), (.03, .10), (.05, .38), (.03, .66), (.045, .76)], wh, (-3.6 + .6 * i, 2.7, .25), seg=16, name='bal', smooth=70)
    t = tube([(.19 * math.cos(q * .5236), 0, .19 * math.sin(q * .5236)) for q in range(12)], .055, wh, None, 'ringb', closed=True); t.location = (.62, 2.60, .62)
    for q in (0, 1.571, 3.1416, 4.712): tube([(.62 + .19 * math.cos(q + w), 2.60, .62 + .19 * math.sin(q + w)) for w in (-.2, 0, .2)], .059, rd, None, 'ringr', order=3)
    lathe([(.42, 0), (.42, 2.6), (.46, 2.62), (.46, 2.75)], rd, (-2.3, 5.2, .6), (0, -.10, 0), seg=30, name='funnel'); box((2.6, 1.6, 3.2), wh, (-2.3, 5.4, -2.30), bev=.03); box((2.8, 1.8, .10), rk.OAK(), (-2.3, 5.4, .88), bev=.02); [lathe([(.15, 0), (.15, .03), (.11, .03), (.11, .01), (0, .01)], rk.BRASS(), (-2.9 + .6 * i, 4.60, .45), (math.pi / 2, 0, 0), seg=24, name='porthole') for i in range(4)]; tube([(-3.4, 2.7, 3.6), (0, 2.7, 3.2), (3.4, 2.7, 3.6)], .014, mats.flat('vk_net', (.24, .16, .08), .9), None, 'line')
    for i, c in enumerate(((.62, .07, .05), (.80, .50, .06), (.10, .24, .50), (.80, .76, .66), (.10, .34, .16), (.62, .07, .05), (.80, .50, .06), (.10, .24, .50))): x = -2.6 + .72 * i; bm = bmesh.new(); z = 3.2 + .4 * (x / 3.4) ** 2; bm.faces.new([bm.verts.new(p) for p in ((x - .17, 2.70, z), (x + .17, 2.70, z), (x, 2.68, z - .42))]); obj('pennant', bm, mats.flat('pn%d' % i, c, .8))
    for o in set(bpy.context.scene.objects) - c0:
        if not o.parent and o.type != 'LIGHT': o.parent = S
    n = max(20, b - a); ro = lambda f: 11 * math.cos(math.pi * (f - a) / (n * .52)); hold(S, a, b, lambda f: Matrix.Rotation(math.radians(ro(f)), 4, 'Y')); ground((900, 900), mats.water('sh_sea', (.02, .14, .24)), (0, 380, -3.4)); [cloud((x, y, z), s_, 90 + i) for i, (x, y, z, s_) in enumerate(((-20, 80, 9, 16), (14, 70, 17, 14), (30, 90, 8, 18)))]
    cam = Cam().shot(a, b, [(a, (-.12, -2.9, .98), (-.12, 1.6, 1.0), 33), (b, (-.22, -2.6, .98), (-.22, 1.6, 1.0), 33)]); sl = lambda f, k=0: .55 * math.sin(math.pi * (f - a - 5 - k) / (n * .52)) if f > a + 5 + k else 0.0; R = lambda f: Matrix.Rotation(math.radians(ro(f)), 4, 'Y')
    cr = crate((.56, .42, .42), (0, 0, 0), 0, label='OPTIQUE'); hold(cr, a, b, lambda f: R(f) @ Matrix.Translation((.10 + sl(f), 1.55, 0))); c2 = crate((.36, .32, .28), (0, 0, 0), 0, label='FRAGILE'); hold(c2, a, b, lambda f: R(f) @ Matrix.Translation((.20 + sl(f, 2) * 1.0, 1.55, .42)) @ Matrix.Rotation(.10 * math.sin(f * .3), 4, 'Y'))
    pg = bird(None); hold(pg, a, b, lambda f: R(f) @ Matrix.Translation((.20 + sl(f, 2), 1.50, .745 + .03 * abs(math.sin(f * .4)))) @ Matrix.Rotation(3.14 if (f // 9) % 2 else 0, 4, 'Z'))
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26); s.rel = R; mid = a + n // 2; s.set(x=[(f, -.66 + sl(f, 1)) for f in range(a, b)], y=[(a, 1.25)], yaw=[(a, 45)], face=[(a, 'panic'), (mid - 4, 'shout_teeth'), (mid + 8, 'queasy')], lean=[(f, 9 - .9 * ro(f)) for f in range(a, b)]); s.walk(a, b, 5, 1); s.arm = {1: [(a, ('at', .28, .20))], -1: [(a, ('at', .10, .24)), (mid + 4, ('at', -.05, .42), 6)]}; s.bake(a, b, cam.pos); cam.bake()


@seg('p10c', C2_, A1)
def p10c(a, b):
    """up the hill with the box on a rope; a pigeon rides on top"""
    import places; places.HILL[0] = lambda x, y: .62 * (x + 2.2) * sm((x + 3.4) / 2.) * (1 - sm((x - .7) / 1.6)) * math.exp(-((y - 1.4) / 4.5) ** 2) + 1.75 * sm((x - .7) / 1.6) * math.exp(-((y - 1.4) / 4.5) ** 2); places.NPALM[0] = 1; africa(a, b); places.NPALM[0] = 2
    cam = Cam().shot(a, b, [(a, (-1.50, -2.2, 1.35), (-1.42, 1.3, 1.36), 28), (T.at(12, 'just'), (-.22, -2.1, 1.92), (-.14, 1.3, 1.96), 28, 'lin'), (b, (-.10, -1.9, 2.00), (-.04, 1.3, 2.03), 28)]); fl = T.at(12, 'just'); X = [(a, -1.0), (fl, .36, 'lin')]; tr = lambda f: track(X, f); s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26); gz = lambda x: hillz(x, 1.2); pul = lambda f: .5 + .5 * math.sin((f - a) * .52); s.set(x=X, y=[(a, 1.2)], z=[(f, gz(tr(f))) for f in range(a, b)], yaw=[(a, 45), (fl + 3, 0)], face=[(a, 'angry_teeth'), (a + 20, 'squeeze'), (a + 32, 'shout_teeth'), (fl + 3, 'ouch'), (fl + 13, 'open_smile')], lean=[(f, 17 + 6 * pul(f)) for f in range(a, fl)] + [(fl + 5, 7), (b, 5)], hip=[(a, -.05), (fl, -.05), (fl + 7, .02, 'over')])
    s.walk(a, fl, 8, 1); s.arm = {1: [(a, ('at', .27, .30)), (fl + 9, ('at', .12, .56), 7)], -1: [(a, ('at', .07, .20)), (fl + 8, ('at', -.24, .07), 7)]}; s.far = [(1, a, fl + 9)]; s.ground = lambda x, y: hillz(x, 1.2); s.bake(a, b, cam.pos); cx = lambda f: tr(f) - .98 - .05 * pul(f) * (f < fl)
    def CM(f): x = cx(f); t = math.atan2(gz(x + .28) - gz(x - .28), .56); return Matrix.Translation((x, 1.25, gz(x) + .01)) @ Matrix.Rotation(-t + .03 * math.sin(f * .9) * (f < fl), 4, 'Y')
    hold(crate((.62, .42, .44), (0, 0, 0), 0, label='OPTIQUE'), a, b, CM); hold(crate((.42, .32, .28), (0, 0, 0), 0, label='FRAGILE'), a, b, lambda f: CM(f) @ Matrix.Translation((-.04, 0, .44)) @ Matrix.Rotation(.04 * math.sin(f * .9 + 1) * (f < fl), 4, 'Y'))
    rp = tube([(0, 0, 0)] * 6, .014, mats.flat('vk_net', (.24, .16, .08), .9), name='pull'); u_ = lambda f: 0      # he never lets go: one fist keeps the crates from sliding back while the other hand wipes his brow
    def RP(f):      # taut while he pulls; let go, it drops and lies flat on the slope
        q, h = CM(f) @ Vector((.31, 0, .24)), s.HW[-1][f] + Vector((0, -.012, 0)); d_ = (h - q).normalized(); e_ = s.HW[1][f] + Vector((0, -.012, 0)) if f < fl + 4 else h + d_ * .05; T_ = [q, q.lerp(h, .33), q.lerp(h, .66), h, h.lerp(e_, .6), e_ + (e_ - h).normalized() * .04 + Vector((0, 0, -.012))]; x0 = q.x; G_ = [q, Vector((x0 + .05, 1.20, gz(x0 + .05) + .45 * (q.z - gz(x0 + .05))))] + [Vector((x0 + dx, y, gz(x0 + dx) + .016)) for dx, y in ((.17, 1.02), (.30, 1.20), (.44, .96), (.40, .84))]      # loose bends, like a rope and not a stick
        return [t.lerp(g, u_(f)) for t, g in zip(T_, G_)]
    rope_anim(rp, RP, a, b); grip(s, -1, a, b, rp, .07); grip(s, 1, a, fl + 4, rp, .07); pg = bird(None); hold(pg, a, b, lambda f: CM(f) @ Matrix.Translation((.02, 0, .725 + .012 * abs(math.sin(f * .9)))) @ Matrix.Rotation(math.radians(5 * math.sin(f * .45)), 4, 'Y')); cam.bake()
