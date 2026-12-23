from setsb import *
from scenes_common import *
P5 = S[5] + 2


@seg('p03', S3, S4)
def p03(a, b):
    """the oldest coat: a moth climbs out of it and flies off, a button pops; behind him the housekeeper holds his top hat out of the window and shouts, he does not hear and walks off"""
    daysky(.85); d = Vector((-.6, -.55, .6)); light(0, d, (1.05, 1.0, .94), (.56, .55, .62), (.84, .83, .88)); H = front(2.4); ol, ht = T.at(3, 'oldest'), T.at(3, 'hat'); fg = T.at(3, 'forgot')
    cam = Cam().shot(a, b, [(a, (.05, -.55, 1.05), (.0, 2.2, .92), 34), (fg - 4, (.0, -.45, 1.07), (.0, 2.2, .96), 34), (fg + 8, (.30, -1.75, 1.25), (.40, 2.2, 1.12), 32), (b, (.30, -1.65, 1.25), (.40, 2.2, 1.14), 32)])
    s = beet(); s.set(x=[(a, -.04), (fg + 2, -.04), (b + 10, -.72, 'lin')], y=[(a, 1.40)], yaw=[(a, 0), (fg, -45)], face=[(a, 'proud'), (ol + 8, 'look_down'), (ol + 16, 'surprise'), (ol + 24, 'smile'), (fg, 'whistle')], lean=[(a, 0), (ol, 0), (ol + 7, 7), (ol + 18, -3), (fg, -4)], head=[(a, (0, 0, 0)), (ol + 7, (.01, -.015, 6)), (ol + 17, (0, 0, -5)), (fg, (0, 0, 0))], hip=[(a, 0), (a + 7, .02, 'over'), (a + 14, 0)]); s.walk(fg + 2, b + 10, 8, -1)
    s.arm = {1: [(a, ('at', .13, .20)), (ol - 1, ('at', .24, .10), 6), (fg - 2, ('hang',), 8)], -1: [(a, ('at', -.13, .20)), (ol - 1, ('at', -.24, .10), 6), (fg - 2, ('hang',), 8)]}; s.bake(a, b, cam.pos)
    q = empty('SIGN'); box((.36, .014, .20), mats.flat('b_card', (.86, .80, .64), .8), par=q, base=False); text('BACK IN', .052, mats.flat('rp_blk', (.01, .01, .01)), (0, -.010, .032), par=q); text('5 MINUTES', .052, mats.flat('rp_blk', (.01, .01, .01)), (0, -.010, -.050), par=q); tube([(-.12, 0, .10), (0, 0, .19), (.12, 0, .10)], .004, mats.flat('vk_net', (.24, .16, .08), .9), q, order=2); q.location = (.27, 2.24, .60)      # the sign from the view before still hangs on the knob
    for i in range(3):      # moths
        m = empty('MOTH'); wm = mats.flat('b_moth', (.62, .54, .42), .9); ball3(.013, mats.flat('b_mothb', (.24, .17, .11), .9), par=m, sc=(.7, .7, 1.8)); W = [empty('W', par=m) for q in (-1, 1)]; [ball3(.03, wm, (q * .030, 0, z_), w_, (1.0 * k_, .10, .85 * k_)) for q, w_ in zip((-1, 1), W) for z_, k_ in ((.016, 1.0), (-.022, .72))]; [tube([(q * .004, 0, .02), (q * .016, 0, .045)], .0022, mats.flat('b_mothb', (.24, .17, .11), .9), m, order=2) for q in (-1, 1)]; f0 = ol + 6 + 5 * i
        for q, w in zip((-1, 1), W): keyxyz(w, 'rotation_euler', {f: (0, 0, q * 1.1 * math.sin(f * 2.2 + i)) for f in range(a, b)})
        def P(f, i=i, f0=f0): t = max(0, f - f0); return s.M[f] @ Vector((.09 * (1, -1, 1)[i], -.07, .05)) + Vector(((1, -1, 1)[i] * (.27 * sm(t / 9.) + .02 * i + .004 * max(0, t - 9)) + .03 * math.sin(t * .22 + i * 2) * sm(t / 9.), 0, .021 * t + .02 * math.sin(t * .4)))
        hold(m, a, b, lambda f, P=P: Matrix.Translation(P(f)) @ Matrix.Rotation(.4 * math.sin(f * .3), 4, 'Y') @ Matrix.Scale(max(.02, sm((f - f0) / 5.)), 4)); show_all(m, set(range(f0, b)), a, b)
    btn = lathe([(.029, 0), (.030, .006), (.026, .012), (0, .010)], mats.flat('b_btn', (.86, .60, .16), .3), seg=20, name='btn'); b0 = ol + 2; 
    def BT(f):      # strains on its thread, snaps off spinning, bounces twice on the stones and rattles flat
        if f <= b0: u = max(0, f - b0 + 9) / 9.; return s.M[f] @ Matrix.Translation((.004 * math.sin(f * 2.4) * u, -.05 - .022 * u * u, .02)) @ Matrix.Rotation(1.57 + .16 * math.sin(f * 2.1) * u, 4, 'X')
        p = s.M[b0] @ Vector((0, -.072, .02)); t = f - b0; g = .0062; vz = .062; fl = .012; t1 = (vz + math.sqrt(vz * vz + 4 * g * (p.z - fl))) / (2 * g); h = p.z + vz * t - g * t * t; tb = t1
        for v in (.048, .024):
            if t > tb: h = fl + v * (t - tb) - g * (t - tb) ** 2; tb += v / g
        x = .019 * min(t, tb); e = max(0, t - tb); an = 1.57 + .85 * min(t, tb); rest = round(an / math.pi) * math.pi; an = an if t < tb - 4 else an + (rest - an) * sm((t - tb + 4) / 6.); an += .35 * math.exp(-e / 4.) * math.sin(e * 1.9) * (t > tb)
        return Matrix.Translation((p.x + x, p.y - .013 * min(t, tb), max(fl, h))) @ Matrix.Rotation(an, 4, 'X')
    hold(btn, a, b, BT); show(btn, set(range(a, b)), a, b); th_ = tube([(0, 0, 0), (.012, -.004, -.016), (-.006, -.004, -.032), (.010, -.004, -.050)], .0032, mats.flat('b_moth', (.62, .54, .42), .9)); hold(th_, a, b, lambda f: s.M[f] @ Matrix.Translation((0, -.052, .02)) @ Matrix.Rotation(.9 * math.exp(-max(0, f - b0) / 7.) * math.sin((f - b0) * 1.1), 4, 'Y')); show(th_, set(range(b0 + 1, b)), a, b)
    e, pane, cx, zz, ww, hh = H[0, 2]; g = Actor('hk', 'extra1', 'gown', size=.86); g.set(x=[(a, cx)], y=[(a, 2.33)], z=[(a, zz - .44)], face=[(a, 'neutral'), (fg + 2, 'shout')], lean=[(a, 0), (ht - 6, 0), (ht, 9, 'out'), (ht + 8, 4)], hip=[(f, .02 * math.sin(f * .6)) for f in range(a, b)]); g.talk([(fg + 3, b)], 'worried'); g.nolegs = [(a, b)]; g.arm = {1: [(a, ('hang',)), (fg + 2, ('at', .37, .42), 6)] + [(f, ('at', .37 + .03 * (i % 2), .46 + .10 * (i % 2)), 4) for i, f in enumerate(range(fg + 8, b, 5))], -1: [(a, ('at', -.20, .20))]}; g.bake(a, b, cam.pos); openwin(e, pane, ww, hh, cx, 2.4, zz)
    im = bpy.data.images.load(os.path.join(KITS[0], 'hats', 'tophat.png'), check_existing=True); th = quad('hat_h', .37, .37 * im.size[1] / im.size[0], cardmat(os.path.join(KITS[0], 'hats', 'tophat.png'), 0, 1, (0, 0, .2, .2)), coll('CAST')); hold(th, a, b, lambda f: Matrix.Translation(g.HW[1][f] + Vector((.02, -.03, .10))) @ Matrix.Rotation(math.radians(12 * math.sin(f * .6)), 4, 'Y')); show(th, set(range(fg - 2, b)), a, b); cam.bake()


@seg('p04a', S4, T.at(4, 'he') - 3)
def p04a(a, b):
    """the tune gets stuck: notes circle his head like flies, he swats one, it goes in at one ear and will not come out"""
    daysky(.85); d = Vector((-.6, -.55, .6)); light(0, d, (1.05, 1.0, .94), (.56, .55, .62), (.84, .83, .88)); street(4.2, seed=3); ground((40, 12), mats.setts('b_sett', (.40, .36, .33), (.29, .27, .26), (.10, .09, .08)), (0, 1, 0)); st = T.at(4, 'stuck')
    cam = Cam().shot(a, b, [(a, (.10, -1.0, 1.10), (.0, 1.2, 1.08), 34), (b, (.0, -.55, 1.18), (.0, 1.2, 1.14), 34)]); s = beet(); s.set(x=[(a, 0)], y=[(a, 1.2)], yaw=[(a, 0)], face=[(a, 'surprise'), (T.at(4, 'tune') - 2, 'look_up'), (st - 5, 'determined'), (st, 'squeeze'), (st + 6, 'dazed'), (b - 8, 'starstruck')], head=[(a, (0, 0, 6)), (st - 8, (0, 0, -7)), (st - 1, (0, -.02, 0)), (st + 2, (.03, 0, 10), 'out'), (st + 9, (0, 0, -4)), (b, (0, .01, 3))], lean=[(a, 2), (st, -3), (st + 3, 6, 'out'), (st + 12, 0)])
    s.arm = {1: [(a, ('at', .20, .16)), (st - 9, ('at', .26, .56), 6), (st - 1, ('at', .215, .47), 4), (st + 9, ('at', .24, .30), 7)], -1: [(a, ('at', -.15, .14))]}; s.bake(a, b, cam.pos)
    for i in range(6):
        n = note(i % 2, ((.05, .03, .05), (.60, .05, .06), (.05, .16, .42))[i % 3]); f0 = a - 6 + 5 * i; ph = i * 1.05; stuck = i == 1
        def P(f, i=i, ph=ph, stuck=stuck):
            c = s.HM[f] @ Vector((0, 0, .20)); t = f * .20 + ph; p = c + Vector((.40 * math.cos(t), -.05 + .16 * math.sin(t), .10 + .10 * math.sin(t * 1.7 + i)))
            return p.lerp(c + Vector((.10, .03, .0)), SM(f, st - 5, 5)) if stuck else p
        hold(n, a, b, lambda f, P=P, i=i, stuck=stuck, f0=f0: Matrix.Translation(P(f)) @ Matrix.Rotation(.35 * math.sin(f * .33 + i), 4, 'Y') @ Matrix.Scale(max(.001, .92 * SM(f, f0, 6) * ((1 - SM(f, st - 1, 2)) if stuck else 1)), 4))
    cam.bake()


@seg('p04b', T.at(4, 'he') - 3, P5)
def p04b(a, b):
    """all day long: he marches along the canal conducting with one finger; ducklings join the parade in step, the sun goes down behind them, the milestones grow"""
    w = rickset.sky_grad((.05, .22, .62), (.62, .82, .95), 1.0); N, L = w.node_tree.nodes, w.node_tree.links; out = next(n for n in N if n.type == 'OUTPUT_WORLD'); src_ = out.inputs[0].links[0].from_socket
    sky((.05, .22, .62), (.62, .82, .95), 1.0, fill=(.62, .68, .84), fill_strength=.85); w = bpy.context.scene.world; u = lambda f: sm((f - a - 26) / float(b - a - 34)); K = [(0, (.05, .22, .62), (.62, .82, .95), (.62, .68, .84), .85, (1, .96, .86), 3.4), (.55, (.10, .14, .42), (1.0, .56, .22), (.80, .62, .60), .72, (1, .66, .34), 3.0), (1, (.03, .04, .16), (.62, .22, .26), (.42, .40, .66), .60, (1, .42, .24), 1.4)]
    def mixk(t, i):
        for p, q in zip(K, K[1:]):
            if t <= q[0]: v = (t - p[0]) / (q[0] - p[0]); return tuple(x + (y - x) * v for x, y in zip(p[i], q[i])) if isinstance(p[i], tuple) else p[i] + (q[i] - p[i]) * v
        return K[-1][i]
    cr = [e for n in w.node_tree.nodes if n.type == 'VALTORGB' for e in n.color_ramp.elements]; base = [tuple(e.color)[:3] for e in cr]; fillb = [n for n in w.node_tree.nodes if n.type == 'BACKGROUND' and not n.inputs[0].links]; sn = sun((-.6, -.5, .62), 3.4, (1, .96, .86), .03)
    for f in range(a, b, 4):
        t = u(f); z, h = Vector(mixk(t, 1)), Vector(mixk(t, 2)); z0, h0 = Vector(K[0][1]), Vector(K[0][2])
        for e, c in zip(cr, base): v = max(0, min(1, (Vector(c) - z0).dot(h0 - z0) / (h0 - z0).length_squared)); e.color = (*z.lerp(h, v), 1); e.keyframe_insert('color', frame=f)
        for n in fillb: n.inputs[0].default_value = (*mixk(t, 3), 1); n.inputs[1].default_value = mixk(t, 4); n.inputs[0].keyframe_insert('default_value', frame=f); n.inputs[1].keyframe_insert('default_value', frame=f)
        sn.data.color = mixk(t, 5); sn.data.energy = mixk(t, 6); sn.data.keyframe_insert('color', frame=f); sn.data.keyframe_insert('energy', frame=f); c = Vector(mixk(t, 5)); k = 1 - .16 * t; light(f, (-.6, -.55, .6 - .2 * t), tuple(x * k for x in Vector((1.05, 1.0, .94)).lerp(Vector((1.05, .90, .82)), t)), tuple(Vector((.56, .55, .62)).lerp(Vector((.46, .42, .60)), t)), tuple(Vector((.84, .83, .88)).lerp(Vector((.80, .72, .84)), t)))
    ground((60, 1.9), mats.planks('b_path', (.52, .40, .25), .9, 'X'), (0, .95, 0)); ground((60, 5.2), mats.water('b_wat', (.02, .13, .17), (.10, .30, .32)), (0, 4.6, -.22)); box((60, .22, .30), mats.stone('b_quay', (.60, .55, .46)), (0, 1.98, -.26)); field(((.20, .32, .06), (.30, .38, .10)), size=60, loc=(0, 37.2, -.05)); ground((60, 6), mats.flat('b_gr', (.16, .26, .05), .95), (0, -3.0, -.01)); X0, V = -2.2, .046; X = lambda f: X0 + V * (f - a)
    [tinyfarm((x, y, -.05), sc, i + 1) for i, (x, y, sc) in enumerate(((-7, 24, 1.6), (3, 30, 2.0), (13, 22, 1.5)))]; [rick_tree.far_tree_mesh(k) for k in ()]; R = random.Random(8)
    for i in range(13): rick_tree.bush('bk%d' % i, (-7 + 1.25 * i, 7.7 + R.uniform(0, .8), -.05), .9, .8, 6, 26, .05, i)
    for i, (x, t) in enumerate(((-2.0, '5'), (-.05, '20'), (2.0, '50'))): m = box((.30, .16, .52), mats.stone('b_ms', (.68, .66, .60)), (x + .45, 1.72, 0), bev=.05); text(t, .17, mats.flat('rp_blk', (.01, .01, .01)), (x + .45, 1.63, .27)); text('KM', .075, mats.flat('rp_blk', (.01, .01, .01)), (x + .45, 1.63, .14))
    cam = Cam().shot(a, b, [(a, (X(a) + .30, -2.1, 1.20), (X(a) + .10, 1.0, .98), 32), (b, (X(b) - .15, -2.5, 1.25), (X(b) - .32, 1.0, 1.0), 32)] if 0 else [(f, (X(f) + .20 - .55 * u(f), -2.0 - .55 * u(f), 1.2), (X(f) + .08 - .48 * u(f), 1.0, .98), 32, 'lin') for f in range(a, b + 1, 4)])
    s = beet(); s.set(x=[(a, X(a)), (b, X(b), 'lin')], y=[(a, .95)], yaw=[(a, 45)], face=[(a, 'whistle'), (a + 30, 'happy'), (a + 52, 'proud'), (a + 76, 'content')], lean=[(a, 5)], head=[(f, (0, 0, 6 * math.sin(f * .42))) for f in range(a, b)]); s.walk(a, b + 20, 7, 1); s.far = [(1, a, b)]; s.arm = {1: [(a + 7 * i - 3, ('at', .27 + .03 * (i % 2), .42 - .16 * (i % 2)), 7) for i in range(16)], -1: [(a, ('hang',))]}; s.bake(a, b, cam.pos)
    for i in range(4):
        d = duck(None, 1.0); j = a + 6 + 17 * i; off = -.56 - .40 * i; o = d
        waddle(o, a, b, lambda f, j=j, off=off, i=i: (X(f) + off, .95 + (1.7 * (1 - SM(f, j, 12))), (-.17 if f < j + 4 else -.17 + .17 * SM(f, j + 4, 5)) + .20 * math.sin(math.pi * min(1, max(0, f - j - 2) / 9.))), 7, i * 3)
        for c in o.children: c.scale = [q * (1.0 if i == 0 else .72) for q in c.scale]; c.location = c.location * (1.0 if i == 0 else .72)
    n0 = [note(i % 2, ((.05, .03, .05), (.60, .05, .06), (.05, .16, .42))[i]) for i in range(3)]
    for i, n in enumerate(n0): hold(n, a, b, lambda f, i=i: Matrix.Translation(s.HM[f] @ Vector((.36 * math.cos(f * .16 + i * 2.1), .04, .36 + .10 * math.sin(f * .21 + i * 2)))) @ Matrix.Rotation(.3 * math.sin(f * .3 + i), 4, 'Y') @ Matrix.Scale(.8, 4))
    cam.bake()
