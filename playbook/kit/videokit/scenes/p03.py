from places import *
A0, CUT, A1 = T.line(2)[0] - 3, T.at(2, 'almost') - 4, T.line(3)[0] - 4


@seg('p03a', A0, CUT)
def p03a(a, b):
    """the city as a model: a ring of guns and fires; a tiny train runs to the gate, thinks again and backs up"""
    sky((.10, .14, .36), (1.0, .56, .32), 1.0, fill=(.50, .54, .78), fill_strength=.75); sun((.75, -.35, .42), 3.2, (1, .70, .45), .02); ground((160, 160), rickset.lawn_mat('c_lawn', (.15, .21, .06), (.21, .25, .09))); g2 = lathe([(12.4, 0), (12.4, .05), (0, .05)], mats.flat('c_pave', (.36, .31, .26), .9), seg=72, name='cityfloor'); st = mats.stone('c_wall', (.46, .38, .28)); R = random.Random(5)
    n = 16; P = [Vector(((13.2 if i % 2 else 12.2) * math.cos(6.28318 * (i + .5) / n), (13.2 if i % 2 else 12.2) * math.sin(6.28318 * (i + .5) / n), 0)) for i in range(n)]; gate = 11; dk = mats.flat('vk_dark', (.03, .025, .03), .9)
    for i in range(n):
        p, q = P[i], P[(i + 1) % n]; d = q - p; g = (p + q) / 2
        if i == gate: box((1.5, .56, 1.75), st, g, (0, 0, math.atan2(d.y, d.x)), name='gatehouse', bev=.04); box((.95, .62, 1.0), dk, g, (0, 0, math.atan2(d.y, d.x)), name='gate'); [box((.05, .70, 1.0), mats.flat('vk_iron', (.045, .055, .055), .5, .3), g + Vector((x, 0, 0)), (0, 0, math.atan2(d.y, d.x))) for x in (-.3, -.1, .1, .3)]
        box((d.length + .3, .5, 1.05), st, (p + q) / 2, (0, 0, math.atan2(d.y, d.x)), name='wall', bev=.03); box((d.length + .3, .66, .16), st, (p + q) / 2 + Vector((0, 0, 1.05)), (0, 0, math.atan2(d.y, d.x)), name='walk', bev=.02); lathe([(.62, 0), (.55, 1.5), (.66, 1.5), (.66, 1.8), (0, 1.8)], st, p, seg=12, name='tower')
    W = [mats.plaster(f'c_h{i}', c) for i, c in enumerate(((.66, .55, .40), (.72, .62, .48), (.58, .46, .33)))]; RF = mats.flat('c_slate', (.115, .135, .19), .55); H = [tinyhouse(w, d, h, W[i % 3], RF, i) for i, (w, d, h) in enumerate(((1.1, .8, 1.3), (.9, .8, 1.6), (1.4, .8, 1.15), (1.0, .9, 1.9)))]; C = coll('CITY')
    river = lambda x: 1.6 * math.sin(x * .28); water = mats.water('c_water', (.05, .16, .24)); bm = bmesh.new(); V = [(bm.verts.new((x, river(x) - .85, .075)), bm.verts.new((x, river(x) + .85, .075))) for x in (-12 + i * .5 for i in range(49))]; [bm.faces.new((p[0], q[0], q[1], p[1])) for p, q in zip(V, V[1:])]; obj('seine', bm, water)
    for r in range(1, 11):
        m = max(1, int(6.283 * r * 1.06 / 1.62))
        for k in range(m):
            t = 6.283 * (k + .5 * (r % 2)) / m; x, y = r * 1.06 * math.cos(t), r * 1.06 * math.sin(t)
            if abs(y - river(x)) < 1.55 or (abs(x - .3) < 1.35 and y < -1): continue
            o = bpy.data.objects.new('house', H[R.randrange(4)]); C.objects.link(o); o.location = (x, y, .05); o.rotation_euler = (0, 0, t + math.pi / 2); o.scale = (1, 1, R.uniform(.85, 1.15))
    for x in (-5, 0.0, 5): box((.7, 2.1, .14), st, (x, river(x), .18), (0, 0, 0), name='bridge', bev=.03)
    st2 = mats.stone('c_church', (.60, .52, .40)); ch = empty('CHURCH', (-4.6, 2.9, .05)); box((1.5, 3.0, 2.6), st2, (0, 0, 0), par=ch); [box((.62, .62, 4.2), st2, (sx * .46, -1.5, 0), par=ch, name='belfry') for sx in (-1, 1)]; lathe([(.10, 2.6), (.16, 2.7), (0, 5.2)], RF, (0, .5, 0), par=ch, seg=10); dm = empty('DOME', (4.8, 3.6, .05)); box((1.7, 1.7, 2.0), st2, par=dm); lathe([(.80, 2.0), (.80, 2.7), (.86, 2.75), (.80, 3.3), (.55, 3.75), (.18, 4.0), (.16, 4.4), (0, 4.9)], mats.flat('c_gold', (.70, .46, .10), .35, .3), par=dm, name='gold', smooth=50)
    for k in range(26): t = 2.4 * k; r = 25 + 1.3 * k; x, y = r * math.cos(t), r * math.sin(t) + 6; (y > -4) and rick_tree.bush(f'cb{k}', (x, y, 0), 2.2, 2.0, 5, 14, .10, seed=k, green=(.10, .19, .04))
    ir = mats.flat('vk_iron', (.045, .055, .055), .5, .3); wd = mats.flat('vk_pole', (.30, .16, .06), .7); gun = []
    for i in range(30):      # the ring of guns, all pointing in
        t = 6.283 * (i + .5) / 30; r = 17.6 + .5 * (i % 2); e = empty('gun', (r * math.cos(t), r * math.sin(t), 0)); e.rotation_euler = (0, 0, t + math.pi / 2); lathe([(0, 0), (.20, .02), (.22, .2), (.15, 1.5), (.18, 1.55), (.10, 1.55), (0, 1.4)], ir, (0, -.35, .62), (math.radians(-68), 0, 0), e, 14, 'barrel')
        for sx in (-1, 1): lathe([(.42, -.05), (.42, .05), (.34, .05), (.34, -.05), (.42, -.05)], wd, (sx * .34, 0, .42), (0, math.pi / 2, 0), e, 18, 'wheel'); box((.04, .74, .05), wd, (sx * .34, 0, .40), par=e); box((.04, .05, .74), wd, (sx * .34, 0, .05), par=e)
        if i % 3 == 0 and not -2.2 < t - 6.283 < -1.1: tent((21.5 * math.cos(t), 21.5 * math.sin(t), 0), 1.5, t + 1.57 * 3)
        if i % 5 == 1: campfire((19.8 * math.cos(t), 19.8 * math.sin(t), 0), 1.6, 60)
    tr = empty('TRAIN'); rd = mats.flat('c_loco', (.56, .05, .04), .4); br = mats.flat('vk_brass', (.72, .40, .08), .28, .5); lathe([(0, 0), (.26, 0), (.28, .04), (.28, 1.0), (0, 1.0)], rd, (0, -.5, .50), (-math.pi / 2, 0, 0), tr, 20, 'boiler'); box((.60, .5, .85), rd, (0, .62, .22), par=tr, name='cab'); box((.70, .60, .08), ir, (0, .62, 1.07), par=tr); lathe([(.07, 0), (.07, .32), (.13, .46), (.10, .46), (0, .40)], ir, (0, -.28, .74), par=tr, seg=14, name='funnel'); lathe([(.09, 0), (.09, .12), (0, .19)], br, (0, .1, .76), par=tr, seg=14, name='dome'); box((.5, 1.7, .16), ir, (0, .1, .16), par=tr)
    for y in (-.35, .1, .55):
        for sx in (-1, 1): lathe([(.17, -.03), (.17, .03), (0, .03)], ir, (sx * .29, y, .20), (0, math.pi / 2, 0), tr, 16, 'wheel')
    box((.62, 1.2, .62), mats.flat('c_car', (.09, .22, .34), .5), (0, 1.75, .22), par=tr, name='car'); box((.68, 1.3, .07), ir, (0, 1.75, .84), par=tr); box((.40, 13.6, .03), mats.planks('c_ties', (.20, .11, .05), .3, 'X'), (0, -5.9, .05)); [box((.05, 13.6, .06), ir, (sx * .22, -5.9, .07), bev=0) for sx in (-1, 1)]
    bk = a + 40; swing(tr, a, b, lambda f: ((ring(f, bk, 5, 12, 8), 0, 0), (0, track([(a, -5.2), (bk, -10.6, 'in' if False else ''), (bk + 8, -10.6), (b + 20, -4.0)], f), .06)))
    for i, y in enumerate((-10.6, -10.45)): s = envfx.steam(f'smoke{i}', (0, y, 1.6), .9, 1.0, 8, .12, (.25, .1), .08, .30, 3 + i)
    cam = Cam().shot(a, b, [(a, (-4.5, -30.5, 17.5), (0, -4.6, 0), 34), (b, (2.0, -25.0, 11.0), (0, -7.4, .4), 34)]); cam.bake()


@seg('p03b', CUT, A1)
def p03b(a, b):
    """almost no food: one carrot under glass, guarded like a crown, three hungry noses at it"""
    sky((.30, .40, .60), (.62, .66, .74), .9, fill=(.60, .62, .75), fill_strength=.55); w = mats.plaster('c_shop', (.26, .34, .30)); box((8, .2, 4), w, (0, 2.6, 0)); ground((8, 8), mats.planks('c_floor', (.33, .19, .09), .22, 'Y')); box((8.2, .25, .5), mats.planks('c_skirt', (.20, .10, .05), .5, 'X'), (0, 2.5, 0)); d = Vector((-.55, -.6, .65)); sun(d, 2.6, (1, .90, .74), .05); light(0, d, (1.04, 1.0, .94), (.55, .54, .62), (.80, .80, .86))
    pk = mats.planks('c_shelf', (.36, .20, .09), .5, 'X')
    for z in (1.15, 1.65, 2.15): box((3.6, .30, .05), pk, (0, 2.35, z)); [box((.05, .22, .16), pk, (x, 2.38, z - .16)) for x in (-1.5, 0, 1.5)]
    text('EMPTY', .12, mats.flat('c_chalk', (.85, .84, .78)), (-.95, 2.19, 1.30), par=None); box((.62, .03, .22), mats.flat('c_slateb', (.05, .06, .06), .8), (-.95, 2.215, 1.20)); text('ALSO EMPTY', .085, mats.flat('c_chalk', (.85, .84, .78)), (.95, 2.19, 1.80)); box((.72, .03, .22), mats.flat('c_slateb', (.05, .06, .06), .8), (.95, 2.215, 1.70)); jar = mats.flat('c_jar', (.50, .56, .58), .15)
    for x, z in ((-.2, 1.2), (.25, 1.7), (1.3, 1.2), (-1.35, 1.7), (.0, 2.2)): lathe([(.07, 0), (.08, .02), (.08, .17), (.055, .20), (.06, .23)], jar, (x, 2.33, z), seg=18, name='jar')
    mouse = empty('MOUSE', (.62, 2.30, 1.20)); lathe([(0, 0), (.04, .02), (.045, .06), (.02, .11), (0, .12)], mats.flat('c_mouse', (.30, .27, .27)), rot=(0, math.radians(-80), 0), par=mouse, seg=14, name='mouse', smooth=80); tube([(.0, 0, .02), (.08, 0, .01), (.13, 0, .05)], .006, mats.flat('c_tail', (.50, .32, .30)), mouse); box((2.5, .75, .74), mats.planks('c_counter', (.40, .22, .10), .22, 'Z'), (0, 1.0, 0)); box((2.7, .9, .06), pk, (0, 1.0, .74)); swing(mouse, a, b, lambda f: ((0, 0, 0), (.62 - .010 * (f - a), 2.30, 1.18 + .012 * abs(math.sin(f * .9)))))
    c = carrotdome((0, .92, .80)); cam = Cam().shot(a, b, [(a, (.05, -1.75, 1.12), (0, .95, 1.10), 36), (b, (.0, -.85, 1.12), (0, .95, 1.06), 36)]); lick = T.at(2, 'food')
    for i, (n, h, bd, x, y, yw, fc, sz) in enumerate((('g1', 'soldier', 'soldier', -.47, 1.62, 45, [(a, 'stern'), (a + 9, 'side_eye'), (lick, 'tongue')], 1.0), ('g2', 'mum', 'mum', .56, 1.66, -45, [(a, 'starstruck'), (lick + 3, 'lick')], 1.02), ('g4', 'boyL', 'boyL', .10, 1.78, 0, [(a, 'hope'), (lick, 'sad')], .95))):
        s = Actor(n, h, bd, size=sz); s.set(x=[(a, x)], y=[(a, y)], yaw=[(a, yw)], face=fc, lean=[(a, 0), (a + 20, [6, -10, 2][i])], head=[(a, (0, 0, 0)), (a + 22, [(.02, -.02, 7), (-.02, -.03, -8), (0, .01, 0)][i])]); s.arm = {k: [(a, ('at', k * .16, .06))] for k in (1, -1)}
        if i == 0: s.arm = {-1: [(a, ('at', -.215, .25))], 1: [(a, ('hip',))]}; s.far = [(1, a, b)]
        s.bake(a, b, cam.pos)
        if i == 0: r = rifle(); hold(r, a, b, lambda f: Matrix.Translation(s.HW[-1][f] + Vector((0, -.03, 0))) @ Matrix.Rotation(math.radians(-4), 4, 'Y') @ Matrix.Translation((0, 0, -.55)))      # upright beside him, not in front of his face
    cam.bake()
