"""places.py: the sets of the balloon story."""
from rig import *
from sets import *
from timing import Timing
T = Timing(); DAWN = Vector((.75, -.45, .38)).normalized()
C1, C2 = (.86, .78, .58), (.74, .10, .06)


def seg(name, f0, f1):
    """register a part: PARTS[name] = (f0, f1, build)"""
    def d(fn): PARTS[name] = (f0, f1, fn); return fn
    return d
PARTS = {}


def yard(bal=True):
    """balloon yard of a Paris railway station, cold dawn, warm windows"""
    sky((.03, .05, .22), (1.0, .45, .22), 1.0, fill=(.42, .45, .75), fill_strength=.75); sun(DAWN, 3.2, (1, .62, .36), .03); light(0, DAWN, (1.05, .93, .82), (.50, .47, .58), (.80, .76, .84))
    ground((60, 40), mats.setts('y_sett', (.36, .32, .30), (.25, .23, .23), (.08, .07, .07), .34, .20)); arcade(-14, 14, 6.5, mats.plaster('y_wall', (.50, .36, .24)), mats.stone('y_trim', (.56, .50, .42)), 6.2, 8, door=3)
    for x in (-3.4, 3.6): lamp_post((x, 3.6, 0))
    crate((.62, .46, .44), (1.72, 1.75, 0), -.18, label='OPTIQUE'); crate((.8, .5, .4), (2.5, 2.5, 0), -.3); crate((.55, .42, .36), (1.70, 1.77, .445), .12); barrel((-2.35, 2.6, 0)); barrel((-2.95, 2.9, 0)); barrel((-2.6, 2.2, 0), .8)
    cloud((-60, 160, 46), 60, 3, (1, .62, .45), (.42, .30, .45), .35); cloud((50, 190, 60), 80, 5, (1, .62, .45), (.42, .30, .45), .35)
    rp = mats.flat('vk_net', (.24, .16, .08), .9)
    for i in range(3): c = [(1.05 + .20 * math.cos(t), .15 + .15 * math.sin(t), .02 + i * .03) for t in (6.283 * k / 14 for k in range(14))]; tube(c, .016, rp, name='coil', closed=True)
    b = empty('BAL', (0, 1.2, 0)); b.rotation_mode = 'XYZ'
    if bal: basket(b); balloon(b, cols=(C1, C2)); sandbags(b)
    return b


def barrel(loc, s=1.0):
    m = mats.planks('vk_barrel', (.34, .17, .07), .09, 'Z'); h = mats.flat('vk_iron', (.045, .055, .055), .5, .3); e = empty('barrel', loc); e.scale = (s,) * 3; pr = [(.17, 0), (.205, .13), (.22, .27), (.205, .41), (.17, .54)]; lathe(pr, m, par=e, name='barrel', smooth=60); lathe([(.155, .50), (.155, .515), (0, .515)], m, par=e, name='lid')
    for z, r in ((.09, .198), (.19, .216), (.35, .216), (.45, .197)): lathe([(r, z - .017), (r + .006, z), (r, z + .017)], h, par=e, name='hoop')
    return e


def sandbags(par, w=1.25, d=.80, h=.56):
    m = mats.cloth('vk_sack', (.52, .42, .25)); O = []
    for i, x in enumerate((-.42, -.16, .30)):
        z = .20 + .03 * (i % 2); O.append(lathe([(.02, 0), (.075, .02), (.085, .09), (.055, .16), (.02, .185), (.045, .215)], m, (x, -d / 2 - .075, z), (0, 0, i), par, 14, 'sandbag', 60)); O.append(tube([(x, -d / 2 - .075, z + .185), (x, -d / 2 - .06, h - .05), (x, -d / 2 + .01, h + .015)], .007, mats.flat('vk_net', (.24, .16, .08), .9), par, 'sbrope'))
    return O


def swing(o, a, b, fn):
    """fn(f) -> (rx, ry, rz) in degrees and (x, y, z)"""
    R, L = {}, {}
    for f in range(a, b): r, l = fn(f); R[f] = tuple(math.radians(v) for v in r); L[f] = l
    keyxyz(o, 'rotation_euler', R); keyxyz(o, 'location', L)


def ring(f, f0, amp, per=16, damp=14.0): return 0.0 if f < f0 else amp * math.exp(-(f - f0) / damp) * math.sin(6.283 * (f - f0) / per)


def pic(name, w, h, par=None, loc=(0, 0, 0), rot=(0, 0, 0), gain=.0):
    """a drawn paper prop from cards/pics"""
    import os; p = os.path.join(KITS[0], 'pics', name + '.png'); return panel(w, h, image_mat('pic_' + name, p, gain or None, alpha=True), loc, rot, par, 'pic_' + name)


def spyglass(par=None):
    """brass spyglass along +z, eyepiece at the origin, .46 long"""
    e = empty('SPY', par=par); br = mats.flat('vk_brass', (.72, .40, .08), .28, .5); lt = mats.flat('vk_leather', (.22, .07, .035), .6); lathe([(.016, 0), (.030, .004), (.030, .02), (.020, .03), (.020, .15), (.028, .152), (.028, .165)], br, par=e, seg=24, name='spy_a'); lathe([(.030, .165), (.030, .40)], lt, par=e, seg=24, name='spy_b'); lathe([(.036, .40), (.036, .455), (.030, .46), (.030, .445), (0, .445)], br, par=e, seg=24, name='spy_c'); return e


def aim(p, q, roll=0.0):
    """matrix that puts a +z prop at p pointing to q"""
    p, q = Vector(p), Vector(q); return Matrix.Translation(p) @ (q - p).to_track_quat('Z', 'Y').to_matrix().to_4x4()


def rifle(par=None):
    """long rifle along +z, butt at the origin, 1.0 long"""
    e = empty('RIFLE', par=par); w = mats.flat('vk_stock', (.27, .115, .04), .5); st = mats.flat('vk_steel', (.30, .31, .34), .35, .6)
    box((.030, .075, .20), w, (0, .012, 0), par=e, bev=.012, name='butt'); lathe([(.024, .17), (.020, .24), (.021, .80), (.016, .82)], w, par=e, seg=16, name='stock'); lathe([(.011, .30), (.011, 1.0), (.007, 1.0), (.007, .97), (0, .97)], st, (0, -.016, 0), par=e, seg=14, name='barrel')
    for z in (.45, .66): lathe([(.026, z), (.026, z + .02)], st, par=e, seg=16, name='band')
    box((.018, .05, .045), st, (.0, -.045, .27), par=e, bev=.006, name='lock'); tube([(0, .02, .22), (0, .055, .235), (0, .055, .27), (0, .02, .285)], .005, st, e, 'guard'); return e


def between(A, sa, sb, grab, push=-.03):
    """matrix of a +z prop held in both hands of actor A: hand sa at height `grab`, pointing to hand sb"""
    def f(fr): p, q = A.HW[sa][fr].copy(), A.HW[sb][fr].copy(); d = (q - p).normalized(); t = A.M[fr].to_3x3() @ Vector((0, push, 0)); return aim(p - d * grab + t, q + d + t)
    return f


def tent(loc, s=1.0, rz=0.0, rgb=(.62, .58, .46), stripe=None):
    e = empty('tent', loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); m = stripes('vk_tent%s' % (rgb,), (rgb, stripe or rgb), 3.2, 'Y') if stripe else mats.cloth('vk_canvas', rgb); w, d, h = 1.5, 2.2, 1.7; dk = mats.flat('vk_dark', (.03, .025, .03), .9); wd = mats.flat('vk_pole', (.30, .16, .06), .7)
    bm = bmesh.new(); n = 10
    for sx in (-1, 1):
        g = [[bm.verts.new((sx * (w / 2 * (1 - i / n) + .05 * math.sin(math.pi * i / n) * -1), d * (j / n - .5), h * i / n - .05 * math.sin(math.pi * j / n) * (i / n))) for i in range(n + 1)] for j in range(n + 1)]
        for j in range(n):
            for i in range(n): bm.faces.new((g[j][i], g[j + 1][i], g[j + 1][i + 1], g[j][i + 1]))
    o = obj('tentcloth', bm, m, par=e, smooth=60); sd = o.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .03
    for sy, mt in ((1, m), (-1, m)):
        bm = bmesh.new(); y = sy * (d / 2 - .06)
        for q in ([(-w / 2 + .03, y, 0), (-.22 if sy < 0 else 0, y, 0), (0, y, h - .06)], [(w / 2 - .03, y, 0), (0, y, h - .06), (.22 if sy < 0 else 0, y, 0)]): bm.faces.new([bm.verts.new(v) for v in q])
        obj('flap', bm, mt, par=e)
    bm = bmesh.new(); bm.faces.new([bm.verts.new(v) for v in ((-w / 2 + .05, -d / 2 + .14, .005), (w / 2 - .05, -d / 2 + .14, .005), (0, -d / 2 + .14, h - .1))]); obj('inside', bm, dk, par=e); cyl(.025, h + .22, wd, (0, -d / 2 + .02, 0), par=e); cyl(.025, h + .22, wd, (0, d / 2 - .02, 0), par=e); return e


def campfire(loc, s=1.0, watt=25):
    e = empty('fire', loc); e.scale = (s,) * 3; w = mats.flat('vk_log', (.16, .08, .04), .9)
    for i in range(5): a = 1.2566 * i; tube([(.22 * math.cos(a), .22 * math.sin(a), .02), (-.02 * math.cos(a), -.02 * math.sin(a), .20)], .028, w, e, 'log', order=2)
    fl = [mats.emit('vk_fire1', (1, .30, .04), 4.0), mats.emit('vk_fire2', (1, .72, .16), 6.0)]; O = []
    for i, (r, h, x) in enumerate(((.13, .36, 0), (.09, .26, .06), (.07, .24, -.07))): o = lathe([(0, 0), (r * .8, .04), (r, .10), (r * .55, h * .55), (0, h)], fl[i > 0], (x, -.03 * i, .05), par=e, seg=14, name='flame', smooth=80); o.visible_shadow = False; O.append(o)
    l = bpy.data.lights.new('fire', 'POINT'); l.energy = watt; l.color = (1, .5, .18); l.shadow_soft_size = .15; q = link(bpy.data.objects.new('fire', l)); q.parent = e; q.location = (0, 0, .35)
    for k, o in enumerate(O):
        o.scale = (1, 1, 1)
        for ax in range(3):
            fc = o.driver_add('scale', ax).driver; fc.type = 'SCRIPTED'; fc.expression = f'1+{.10 if ax < 2 else .22}*sin(frame*{.9 + .23 * k + .1 * ax:.2f}+{k + ax})'
    return e


def field(col=((.20, .30, .06), (.27, .34, .09)), hill=None, size=90, loc=(0, 30, 0), name='grassland'):
    o = land(size, size, hill or (lambda x, y: .25 * math.sin(x * .11 + 1) * math.sin(y * .09) * min(1, max(0, (y + size / 2 - 12) / 14))), rickset.lawn_mat(name, *col), loc); o.visible_diffuse = False; return o      # no green bounce on people's things


def dawnsky(): sky((.05, .10, .34), (1.0, .50, .26), 1.0, fill=(.45, .50, .78), fill_strength=.8); sun(DAWN, 3.0, (1, .66, .40), .03); light(0, DAWN, (1.05, .94, .84), (.50, .48, .58), (.80, .77, .84)); cloud((-60, 170, 34), 60, 3, (1, .66, .48), (.45, .32, .46), .35); cloud((40, 200, 52), 90, 8, (1, .66, .48), (.45, .32, .46), .35); cloud((90, 180, 22), 50, 4, (1, .66, .48), (.45, .32, .46), .35)


def bouquet(par=None):
    e = empty('FLOWERS', par=par); g = mats.flat('vk_stem', (.10, .26, .05), .7); pp = mats.flat('vk_wrap', (.82, .74, .62), .8); lathe([(.028, 0), (.034, .10), (.10, .27), (.095, .27), (.03, .12)], pp, par=e, seg=9, name='wrap', smooth=10); R = random.Random(4); C = [mats.flat(f'vk_fl{i}', c, .6) for i, c in enumerate(((.75, .05, .09), (.90, .55, .06), (.80, .24, .45), (.85, .80, .72)))]; ct = mats.flat('vk_flc', (.60, .30, .03), .7)
    for i in range(9):
        a, r = 2.4 * i, .030 * math.sqrt(i); p = Vector((r * math.cos(a) * 1.1, r * math.sin(a) * .9 - .01, .31 - r * .35 + R.uniform(-.01, .015))); tube([(0, 0, .12), tuple(p)], .005, g, e, 'stem', order=2)
        for k in range(6): b = 1.047 * k; o = lathe([(0, -.012), (.020, 0), (0, .012)], C[i % 4], p + Vector((.026 * math.cos(b), .026 * math.sin(b) * .8, .004)), par=e, seg=10, name='petal', smooth=80)
        lathe([(0, -.014), (.015, 0), (0, .016)], ct, p + Vector((0, -.006, .012)), par=e, seg=10, name='eye', smooth=80)
    return e


def cakestand(par=None):
    """a small cake on a plate, with one cherry"""
    e = empty('CAKE', par=par); lathe([(.05, 0), (.13, .012), (.135, .018), (.05, .014), (0, .014)], mats.flat('vk_china', (.86, .86, .84), .25), par=e, name='plate'); lathe([(.095, .015), (.10, .03), (.10, .10), (.09, .115), (0, .115)], mats.flat('vk_icing', (.90, .62, .60), .5), par=e, name='cake', smooth=60); lathe([(.101, .05), (.104, .058), (.101, .066)], mats.flat('vk_cream', (.92, .88, .78), .5), par=e, name='creamline')
    for i in range(8): a = .785 * i; lathe([(0, 0), (.017, .008), (0, .03)], mats.flat('vk_cream', (.92, .88, .78), .5), (.075 * math.cos(a), .075 * math.sin(a), .112), par=e, seg=10, name='dollop', smooth=80)
    lathe([(0, 0), (.02, .012), (.02, .026), (0, .038)], mats.flat('vk_cherry', (.60, .02, .03), .2), (0, 0, .114), par=e, seg=16, name='cherry', smooth=80); return e


def tinyhouse(w, d, h, wall, roof, seed=0):
    """one object per kind, instanced many times: block with a hipped grey roof, rows of windows painted by a grid material, chimneys"""
    bm = bmesh.new(); R = random.Random(seed)
    def bx(x, y, z, a, b, c, mi, tx=1.0, ty=1.0):
        v = [bm.verts.new((x + sx * a / 2 * k[0], y + sy * b / 2 * k[1], z + zz)) for zz, k in ((0, (1, 1)), (c, (tx, ty))) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): f = bm.faces.new([v[i] for i in q]); f.material_index = mi
    bx(0, 0, 0, w, d, h, 0); bx(0, 0, h, w * 1.05, d * 1.05, h * .06, 2); bx(0, 0, h * 1.06, w, d, h * .34, 1, .72, .62)
    for i in range(2): bx(w * (.22 - .44 * i), d * .08, h * 1.25, w * .09, w * .09, h * .32, 3)
    n = max(2, int(w / .34)); m = max(2, int(h / .42))
    for j in range(m):
        for i in range(n):
            x, z = w * ((i + .5) / n - .5), h * (j + .22) / m
            for sy in (-1, 1): bx(x, sy * d / 2, z, .13, .02, h / m * .52, 4 if R.random() > .25 else 5)
    me = bpy.data.meshes.new('tiny'); bm.normal_update(); bm.to_mesh(me); bm.free()
    for mt in (wall, roof, mats.flat('c_trim', (.62, .56, .46)), mats.flat('c_chim', (.40, .17, .09)), mats.flat('c_win', (.10, .11, .16), .3), mats.emit('c_lit', (1, .62, .22), 1.6)): me.materials.append(mt)
    return me


def carrotdome(loc):
    """one carrot on a velvet cushion under a glass dome"""
    e = empty('DOME', loc); lathe([(.24, 0), (.25, .02), (.25, .045), (.23, .06), (0, .06)], mats.planks('c_base', (.22, .09, .035), .3, 'X'), par=e, name='dbase'); box((.26, .22, .07), mats.cloth('c_velvet', (.42, .02, .06)), (0, 0, .058), par=e, bev=.03, name='cushion')
    c = empty('CARROT', (0, -.01, .165), e); lathe([(0, 0), (.012, .015), (.030, .13), (.040, .20), (.030, .225), (0, .232)], stripes('c_carrot', ((.90, .27, .02), (.80, .20, .015)), 9, 'Z'), (.11, 0, -.005), (0, -math.pi / 2, 0), c, 18, 'carrot', 60)
    for i, a in enumerate((-.5, -.1, .35)): tube([(-.108, 0, 0), (-.128, -.01 * i, .10 * a + .035), (-.112 + .012 * i, -.02 * i, .20 * a + .085)], .009, mats.flat('c_leaf', (.12, .36, .04), .6), c, 'leaf')
    g = bpy.data.materials.new('c_glass'); g.use_nodes = True; N, L = g.node_tree.nodes, g.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); t = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.85, .93, 1, 1); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .10; mx = N.new('ShaderNodeMixShader'); L.new(lw.outputs[1], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
    d = lathe([(.20, .06), (.20, .26)] + [(.20 * math.cos(t), .26 + .16 * math.sin(t)) for t in (1.5708 * i / 9 for i in range(1, 10))] + [(0, .42)], g, par=e, name='dome', smooth=80, seg=40); d.visible_shadow = False; lathe([(0, .42), (.018, .425), (.024, .445), (0, .468)], mats.flat('vk_brass', (.72, .40, .08), .28, .5), par=e, name='knob', smooth=80, seg=16); return e


# ---- the hill in Africa ------------------------------------------------------------------------------------------------------------------------
HILL = [None]      # a scene may put its own ground height here


def hillz(x, y): return HILL[0](x, y) if HILL[0] else .55 * math.exp(-((x / 3.4) ** 2 + ((y - 1.6) / 2.6) ** 2) ** 2) + .10 * math.sin(x * .7 + 2) * math.sin(y * .5) * (1 - math.exp(-((x / 3.4) ** 2 + ((y - 1.6) / 2.6) ** 2)))


SUNP = Vector((0, 150, 88))


def disc(r, mat, p, name, seg=64):
    o = lathe([(r, 0), (0, .001)], mat, p, seg=seg, name=name); o.rotation_euler = (Vector((0, 0, 1)) - Vector(p)).to_track_quat('Z', 'Y').to_euler(); noshadow(o); return o


NPALM = [2]      # how many of the two palms stand there


def africa(a, b, moon=None, day=1.0, dark=None, green=False):
    """dry hill over a white town and the sea; the sun hangs in front of the lens. moon = [(frame, -1 far .. 0 centred)], the light goes down with it"""
    if moon is None: moon = [(a, -3.0)]
    cov = lambda f: max(0.0, 1 - abs(track(moon, f)) / .75) ** 1.0
    sky((.030, .12, .42), (.62, .74, .86), 1.0, fill=(.60, .66, .82), fill_strength=.55); w = bpy.context.scene.world.node_tree; bg = [n for n in w.nodes if n.type == 'BACKGROUND']; d = Vector((-.55, -.30, .72)); sn = sun(d, 3.6, (1, .90, .72), .02)
    for f in range(a, b):
        k = 1 - .80 * cov(f)
        for n, q in zip(bg, (1.0, .55)): n.inputs[1].default_value = q * k; n.inputs[1].keyframe_insert('default_value', frame=f)
        sn.data.energy = 3.6 * k; sn.data.keyframe_insert('energy', frame=f)
        if f % 2 == a % 2: light(f, d, tuple(c * (.40 + .60 * k) for c in (1.05, 1.0, .93)), tuple(c * (.45 + .55 * k) for c in (.58, .56, .62)), tuple(c * (.55 + .45 * k) for c in (.84, .82, .86)))
    land(60, 60, lambda x, y: hillz(x, y + 20), rickset.lawn_mat('af_ground', (.52, .34, .15), (.62, .43, .21)), (0, 20, 0), 110); rk = rickset.sculpt_rock_mat('af_rock', (.46, .30, .16), (.62, .44, .26)); R = random.Random(8)
    for i in range(22):
        x, y = R.uniform(-5, 5), R.uniform(-.6, 9)
        if abs(x) < 1.7 and y < 4: x += math.copysign(1.9, x)
        s = R.uniform(.05, .17) * (1 + y * .12); o = lathe([(0, 0), (1.0, .1), (1.1, .5), (.6, .95), (0, 1.05)], rk, (x, y, hillz(x, y) - .03), (R.uniform(-.2, .2), 0, R.uniform(0, 6)), seg=7, name='rock', smooth=25); o.scale = (s * 1.3, s, s)
    rick_tree.grass('af_gr', [(-4.5, -1.2, 4.5, 6)], 0.0, per_m2=5, height=(.05, .13), seed=2, avoid=[(-1.4, 0, 1.4, 2.6)])
    for x, y, s in ((-2.35, 3.4, 1.0), (2.75, 4.4, 1.2))[:NPALM[0]]: palm((x, y, hillz(x, y) - .02), 2.1 * s, int(x * 7) + 30)
    sea = mats.water('af_sea', (.03, .20, .36)); ground((900, 600), sea, (0, 330, -6.0)); town = [mats.plaster('af_t%d' % i, c) for i, c in enumerate(((.80, .74, .62), (.72, .62, .48), (.84, .80, .72)))]; dk = mats.flat('af_win', (.05, .06, .10), .5)
    for i in range(46):
        x, y = R.uniform(-26, 26), R.uniform(24, 46); wd, h = R.uniform(1.6, 3.0), R.uniform(1.4, 3.4); z = -4.6 + (46 - y) * .05; box((wd, wd * .8, h + 1), town[i % 3], (x, y, z - 1), bev=.05, name='house'); [box((.26, .05, .45), dk, (x + (k - .5) * wd * .45, y - wd * .4, z + h * .5), bev=0) for k in (0, 1)]
        if i % 9 == 0: lathe([(wd * .36, 0), (wd * .34, .3), (wd * .2, .62), (0, .75)], town[2], (x, y, z + h), seg=24, name='dome', smooth=70)
    mn = Vector((-9, 33, -4)); box((1.2, 1.2, 7.4), town[1], mn, name='minaret'); box((1.6, 1.6, .25), town[2], mn + Vector((0, 0, 7.4))); box((.7, .7, 1.2), town[1], mn + Vector((0, 0, 7.6))); lathe([(.40, 0), (.34, .3), (0, .75)], mats.flat('af_green', (.06, .34, .22), .4), mn + Vector((0, 0, 8.8)), seg=18, smooth=70)
    glow = bpy.data.materials.new('af_glow'); glow.use_nodes = True; N, L = glow.node_tree.nodes, glow.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .86, .50, 1); t = N.new('ShaderNodeBsdfTransparent'); m = N.new('ShaderNodeMixShader'); tc = N.new('ShaderNodeTexCoord'); ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L.new(tc.outputs['Object'], ln.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs[1].default_value = 7; mr.inputs[2].default_value = 25; mr.inputs[3].default_value = .75; mr.inputs[4].default_value = 0; L.new(ln.outputs['Value'], mr.inputs[0]); L.new(mr.outputs[0], m.inputs[0]); L.new(t.outputs[0], m.inputs[1]); L.new(e.outputs[0], m.inputs[2]); L.new(m.outputs[0], o.inputs[0])
    disc(25, glow, SUNP * 1.01, 'halo'); disc(10.5, mats.emit('af_sun', (1, .80, .26), 1.7), SUNP, 'sun'); mo = disc(10.7, mats.emit('af_moon', (.035, .035, .075), 1.0), SUNP * .98, 'moon'); keyxyz(mo, 'location', {f: tuple(SUNP * .98 + Vector((track(moon, f) * 30, 0, track(moon, f) * 9))) for f in range(a, b)}); return cov


def palm(loc, h=2.2, seed=1):
    R = random.Random(seed); e = empty('palm', loc); bk = mats.flat('af_trunk', (.27, .16, .08), .9); lf = mats.flat('af_leaf', (.11, .26, .04), .6); bend = R.uniform(.15, .35) * R.choice((-1, 1)); top = Vector((bend, 0, h)); pts = [Vector((bend * (t / 8) ** 2, 0, h * t / 8)) for t in range(9)]
    for i in range(8): p, q = pts[i], pts[i + 1]; o = lathe([(.075 - .004 * i, 0), (.058 - .004 * i, (q - p).length * 1.02)], bk, p, seg=12, par=e, name='ptrunk'); o.rotation_euler = (q - p).to_track_quat('Z', 'Y').to_euler()
    for k in range(11):
        t = 6.283 * k / 11 + R.uniform(-.2, .2); L = R.uniform(.75, 1.0); bm = bmesh.new(); n = 9; prev = None; di = Vector((math.cos(t), math.sin(t), 0)); sd = Vector((-di.y, di.x, 0))
        for i in range(n + 1):
            u = i / n; c = top + di * L * u + Vector((0, 0, .34 * u - .95 * u * u)); w = .13 * math.sin(math.pi * min(1, u * .92 + .08)) + .004; dr = Vector((0, 0, -.055 * math.sin(math.pi * u))); cur = (bm.verts.new(c + sd * w + dr), bm.verts.new(c + Vector((0, 0, .012))), bm.verts.new(c - sd * w + dr))
            if prev: bm.faces.new((prev[0], cur[0], cur[1], prev[1])); bm.faces.new((prev[1], cur[1], cur[2], prev[2]))
            prev = cur
        obj('frond', bm, lf, par=e, smooth=30)
    return e


def tele(M, loc=(0, 0, 0), d=Vector((0, .8, .8)), h=.78, holes=False):
    """brass telescope on a tripod; returns (stand, tube). The tube turns around its joint"""
    e = empty('TELE', loc); wd = mats.flat('vk_pole', (.30, .16, .06), .7); br = mats.flat('vk_brass', (.72, .40, .08), .28, .5); lt = mats.flat('vk_leather', (.22, .07, .035), .6)
    for i in range(3): a = 2.094 * i + .52; tube([(.03 * math.cos(a), .03 * math.sin(a), h - .02), (.30 * math.cos(a), .30 * math.sin(a), 0)], .016, wd, e, 'tleg', order=2)
    lathe([(.05, h - .05), (.055, h), (.02, h + .03), (.02, h + .07)], br, par=e, seg=18, name='joint'); t = empty('TUBE', (0, 0, h + .10), e); t.rotation_euler = Vector(d).to_track_quat('Z', 'Y').to_euler(); lathe([(.022, -.40), (.034, -.395), (.034, -.36), (.022, -.35), (.022, -.24), (.040, -.235), (.040, -.21)], br, par=t, seg=24, name='eyep'); lathe([(.044, -.21), (.044, .34)], lt, par=t, seg=28, name='tubeb'); lathe([(.052, .34), (.052, .47), (.046, .475), (.046, .44), (0, .44)], br, par=t, seg=28, name='objb'); lathe([(.050, .02), (.050, .06)], br, par=t, seg=28, name='tband'); return e, t


def dirchair(loc, name, rz=0.0):
    e = empty('CHAIR', loc); e.rotation_euler = (0, 0, rz); w = mats.flat('vk_pole', (.30, .16, .06), .7); c = mats.cloth('vk_red', (.62, .07, .05))
    for y in (-.17, .17): tube([(-.22, y, 0), (.22, y, .42)], .016, w, e, 'x', order=2); tube([(.22, y, 0), (-.22, y, .42)], .016, w, e, 'x', order=2)
    for x in (-.24, .24): tube([(x, .17, .40), (x, .19, .86)], .016, w, e, 'post', order=2); box((.05, .40, .025), w, (x, 0, .60), par=e); tube([(x, -.17, .40), (x, -.17, .60)], .014, w, e, 'arm', order=2)
    box((.46, .36, .02), c, (0, 0, .41), par=e, bev=.008); box((.50, .025, .20), c, (0, .185, .65), par=e, bev=.008); text(name, .11, mats.flat('vk_white', (.90, .88, .82)), (0, .168, .75), par=e, depth=.001); return e


def inbasket(B):
    """rel for people who ride in the basket: they stand upright in the moving frame of B at frame f"""
    def rel(f):
        L = [c.evaluate(f) for c in fcs(B, 'location', 3)]; R_ = [c.evaluate(f) for c in fcs(B, 'rotation_euler', 3)]; return Matrix.Translation(L) @ Matrix.Rotation(R_[1] * .6, 4, 'Y')
    return rel


def bmat(B, f): return Matrix.Translation([c.evaluate(f) for c in fcs(B, 'location', 3)]) @ Matrix.Rotation(fcs(B, 'rotation_euler', 3)[2].evaluate(f), 4, 'Z') @ Matrix.Rotation(fcs(B, 'rotation_euler', 3)[1].evaluate(f), 4, 'Y') @ Matrix.Rotation(fcs(B, 'rotation_euler', 3)[0].evaluate(f), 4, 'X')


def flash(p, d, f0, a, b, s=1.0):
    """muzzle flash and a puff of smoke at p on frame f0"""
    p, d = Vector(p), Vector(d).normalized(); o = lathe([(0, 0), (.05, .06), (.03, .16), (0, .30)], mats.emit('vk_fire2', (1, .72, .16), 6.0), seg=8, name='flash', smooth=10); o.visible_shadow = False; hold(o, a, b, lambda f: aim(p, p + d) @ Matrix.Scale(s * (1.0 if f == f0 else .7), 4)); show(o, {f0, f0 + 1}, a, b)
    # one soft puff per shot: grows, drifts up, thins out
    R = random.Random(f0 * 7 + int(p.x * 100)); L = [(Vector((0, 0, 0)), 1.0)] + [(Vector((R.uniform(-1, 1), R.uniform(-.6, .6), R.uniform(-.7, .9))).normalized() * .62, R.uniform(.55, .80)) for _ in range(9)]; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
    for v in bm.verts:      # the outline of ten balls melted together
        n = v.co.normalized(); v.co = n * max((n.dot(c) + math.sqrt(max(0, n.dot(c) ** 2 - c.dot(c) + r * r))) if n.dot(c) ** 2 - c.dot(c) + r * r > 0 else .8 for c, r in L)
    for _ in range(14): bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    q = obj('smoke', bm, softsmoke(), smooth=180); noshadow(q); T_ = 26; g_ = lambda f: max(0.0, f - f0 - 1); show(q, set(range(f0 + 1, f0 + T_)), a, b); hold(q, a, b, lambda f: Matrix.Translation(p + d * (.10 + .10 * sm(g_(f) / 5.)) + Vector((.006 * g_(f), 0, .011 * g_(f)))) @ Matrix.Rotation(.012 * g_(f), 4, 'Y') @ Matrix.Scale(s * (.045 + .115 * (1 - math.exp(-g_(f) / 4.))), 4))
    for f in range(a, b): q.color = (1, 1, 1, .92 * (1 - sm((g_(f) - 4) / float(T_ - 6)))); q.keyframe_insert('color', frame=f)


def softsmoke():
    m = bpy.data.materials.get('vk_softsmoke')
    if m: return m
    m = bpy.data.materials.new('vk_softsmoke'); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); mx = N.new('ShaderNodeMixShader'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); df = N.new('ShaderNodeBsdfDiffuse'); ad = N.new('ShaderNodeAddShader'); oi = N.new('ShaderNodeObjectInfo'); lw = N.new('ShaderNodeLayerWeight'); rp = N.new('ShaderNodeMapRange'); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; gm = N.new('ShaderNodeNewGeometry'); bk = N.new('ShaderNodeMath'); bk.operation = 'SUBTRACT'; bk.inputs[0].default_value = 1; m2 = N.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'
    df.inputs[0].default_value = (.52, .48, .52, 1); em.inputs[0].default_value = (.40, .36, .42, 1); em.inputs[1].default_value = .55; lw.inputs[0].default_value = .5; rp.inputs[1].default_value = .55; rp.inputs[2].default_value = .98; rp.inputs[3].default_value = 1; rp.inputs[4].default_value = 0
    K.new(lw.outputs['Facing'], rp.inputs[0]); K.new(rp.outputs[0], mu.inputs[0]); K.new(oi.outputs['Alpha'], mu.inputs[1]); K.new(gm.outputs['Backfacing'], bk.inputs[1]); K.new(mu.outputs[0], m2.inputs[0]); K.new(bk.outputs[0], m2.inputs[1]); K.new(m2.outputs[0], mx.inputs[0]); K.new(tr.outputs[0], mx.inputs[1]); K.new(em.outputs[0], ad.inputs[0]); K.new(df.outputs[0], ad.inputs[1]); K.new(ad.outputs[0], mx.inputs[2]); K.new(mx.outputs[0], o.inputs[0]); return m


def bird(par=None, col=(.36, .40, .48)):
    """a fat city pigeon facing +x, feet at the origin"""
    e = empty('BIRD', par=par); g = mats.flat('b_grey', col, .6); d = mats.flat('b_neck', (.10, .26, .24), .3); w = mats.flat('b_wing', (.22, .25, .32), .6); r = mats.flat('b_foot', (.62, .16, .10), .6); b = lathe([(0, -.10), (.045, -.08), (.075, -.01), (.06, .06), (.03, .10), (0, .11)], g, (0, 0, .10), (0, math.radians(70), 0), e, 18, 'bbody', 80); lathe([(.035, 0), (.030, .05), (.034, .075), (.02, .105), (0, .11)], d, (.062, 0, .125), (0, .12, 0), e, 16, 'bhead', 80); lathe([(.010, 0), (0, .035)], mats.flat('b_beak', (.80, .52, .12), .5), (.10, 0, .205), (0, math.radians(100), 0), e, 10, 'beak'); lathe([(0, -.006), (.007, 0), (0, .006)], mats.flat('vk_white', (.90, .88, .82)), (.088, -.026, .212), (math.pi / 2, 0, 0), e, 10, 'eye'); lathe([(0, -.004), (.004, 0), (0, .004)], mats.flat('rp_blk', (.01, .01, .01)), (.090, -.031, .212), (math.pi / 2, 0, 0), e, 8, 'pupil')
    for sy in (-1, 1): o = lathe([(0, -.09), (.035, -.03), (.03, .04), (0, .09)], w, (-.015, sy * .062, .11), (0, math.radians(75), 0), e, 12, 'wing', 80); o.scale = (1, .35, 1); tube([(.01, sy * .02, .05), (.012, sy * .022, .0), (.035, sy * .022, .0)], .005, r, e, 'foot', order=2)
    return e


def farland(z=-60, sea_x=None):
    """country far below: fields in patches, hedges, a river; from sea_x on it is the ocean with a surf line"""
    R = random.Random(11); C = [rickset.lawn_mat(f'fl{i}', c, tuple(x * 1.15 for x in c)) for i, c in enumerate(((.20, .30, .07), (.36, .33, .12), (.27, .36, .10), (.44, .36, .17), (.16, .25, .07)))]
    for i in range(-9, 10):
        for j in range(0, 13):
            x, y = i * 24 + R.uniform(-2, 2), 10 + j * 26
            if sea_x is not None and x > sea_x - 6: continue
            box((28, 30, 1), C[R.randrange(5)], (x, y, z - 1 - R.uniform(0, .25)), (0, 0, R.uniform(-.05, .05)), bev=0)
            for k in range(4): lathe([(0, 0), (1.5, .4), (1.7, 1.4), (1.0, 2.6), (0, 3.0)], mats.flat('fl_tree', (.08, .17, .04), .9), (x - 10 + 6 * k, y - 12.3, z), seg=8, name='ftree', smooth=80)
            if R.random() < .16: box((3.4, 2.2, 2), mats.flat('fl_h', (.66, .56, .42)), (x, y, z), name='farm'); box((3.6, 2.4, 1.2), mats.flat('fl_r', (.36, .12, .06)), (x, y, z + 2), bev=.4)
    ground((900, 900), C[0], (0, 300, z - 1.2))
    if sea_x is not None:
        box((700, 900, .6), mats.water('fl_sea', (.02, .16, .32)), (sea_x + 350, 300, z - .7), bev=0); m = mats.flat('fl_surf', (.90, .92, .92), .6); s = mats.flat('fl_sand', (.70, .58, .36), .9); bm = bmesh.new(); V = [[bm.verts.new((sea_x + o + 2.2 * math.sin(j * .7) + 1.1 * math.sin(j * 1.9), -80 + j * 9, z + h)) for o, h in ((-7, .06), (.6, .05))] for j in range(60)]; [bm.faces.new((p[0], p[1], q[1], q[0])) for p, q in zip(V, V[1:])]; obj('sand', bm, s)
        for w, o in ((1.4, 1.0), (.7, 4.6), (.5, 8.4)): bm = bmesh.new(); V = [[bm.verts.new((sea_x + o + q * w + 2.2 * math.sin(j * .7 + o * .1) + 1.1 * math.sin(j * 1.9 + o * .3), -80 + j * 9, z + .1)) for q in (-.5, .5)] for j in range(60)]; [bm.faces.new((p[0], p[1], q[1], q[0])) for p, q in zip(V, V[1:])]; obj('surf', bm, m)


def daysky(fill=.8):
    d = Vector((-.6, -.5, .62)); sky((.030, .11, .42), (.60, .74, .90), 1.0, fill=(.62, .70, .88), fill_strength=fill); sun(d, 3.8, (1, .93, .78), .02); light(0, d, (1.05, 1.0, .94), (.56, .57, .66), (.82, .82, .90)); return d


def haystack(loc, s=1.0, seed=1):
    e = empty('hay', loc); e.scale = (s,) * 3; m = mats.cloth('vk_hay', (.62, .42, .10)); lathe([(.62, 0), (.74, .10), (.76, .38), (.62, .72), (.34, .98), (0, 1.12)], m, par=e, seg=26, name='hay', smooth=70); R = random.Random(seed); V, F = [], []
    for i in range(420):
        t, h = R.uniform(0, 6.283), R.uniform(.02, 1.02); r = .78 * (1 - max(0, h - .3) ** 1.5 * 1.1) ** .6; p = Vector((r * math.cos(t), r * math.sin(t), h)); d = Vector((math.cos(t) * .5 + R.uniform(-.5, .5), math.sin(t) * .5 + R.uniform(-.5, .5), R.uniform(-1, .3))).normalized() * R.uniform(.10, .20); w = d.cross(p).normalized() * .007; k = len(V); V += [p - w, p + w, p + d]; F.append((k, k + 1, k + 2))
    me = bpy.data.meshes.new('straws'); me.from_pydata([tuple(v) for v in V], [], F); me.materials.append(mats.flat('vk_straw', (.80, .58, .18), .8)); o = link(bpy.data.objects.new('straws', me)); o.parent = e; return e


def straws(p, f0, a, b, n=40, seed=2, v=(.0, .0), s=1.0):
    """hay thrown up from p on frame f0"""
    R = random.Random(seed); m = mats.flat('vk_straw', (.80, .58, .18), .8)
    for i in range(n):
        o = box((.012 * s, .004, R.uniform(.09, .19) * s), m, bev=0, base=False, name='straw'); d = Vector((R.uniform(-.07, .07) + v[0], R.uniform(-.05, .03) + v[1], R.uniform(.03, .13))); ax = Vector((R.random() - .5, R.random() - .5, R.random() - .5)).normalized(); q = Vector(p) + Vector((R.uniform(-.3, .3), R.uniform(-.2, .2), R.uniform(0, .3))); w = R.uniform(.1, .3)
        def M(f, d=d, ax=ax, q=q, w=w):
            t = max(0, f - f0); c = q + d * t * (1 / (1 + t * .02)) - Vector((0, 0, .0034 * t * t)); c.z = max(c.z, .02); return Matrix.Translation(c) @ Matrix.Rotation(w * min(t, 40), 4, ax)
        hold(o, a, b, M); show(o, set(range(f0, b)), a, b)


def chicken(par=None):
    """roast chicken on a plate, legs up, a sprig of green"""
    e = empty('CHICKEN', par=par); g = mats.flat('ch_skin', (.60, .24, .05), .30); h = mats.flat('ch_skin2', (.46, .16, .03), .35); lathe([(.07, 0), (.19, .014), (.20, .024), (.07, .016), (0, .016)], mats.flat('vk_china', (.86, .86, .84), .25), par=e, seg=36, name='plate')
    b = lathe([(0, -.14), (.055, -.12), (.095, -.04), (.10, .04), (.07, .11), (0, .135)], g, (0, 0, .10), (0, math.radians(84), 0), e, 24, 'chbody', 80); b.scale = (.85, 1, 1)
    for sy in (-1, 1): lathe([(0, -.02), (.044, .015), (.040, .06), (.017, .115), (.015, .13)], h, (.055, sy * .062, .13), (sy * -.35, math.radians(38), 0), e, 16, 'leg', 80); q = Vector((.055, sy * .062, .13)) + Matrix.Rotation(sy * -.35, 3, 'X') @ Matrix.Rotation(math.radians(38), 3, 'Y') @ Vector((0, 0, .145)); lathe([(.012, -.02), (.012, .012), (.022, .02), (.014, .036), (0, .036)], mats.flat('vk_cream', (.92, .88, .78), .5), q, (sy * -.35, math.radians(38), 0), e, 12, 'bone', 80); lathe([(0, -.05), (.026, -.02), (.024, .03), (0, .055)], h, (-.03, sy * .09, .115), (0, math.radians(100), 0), e, 12, 'chwing', 80)
    for i in range(5): t = 1.25 * i + .3; o = lathe([(0, -.03), (.022, 0), (0, .035)], mats.flat('c_leaf', (.12, .36, .04), .6), (.145 * math.cos(t), .145 * math.sin(t), .030), (0, 1.4, t), e, 8, 'sprig', 80); o.scale = (.35, 1, 1)
    return e


def pitchfork(par=None):
    e = empty('FORK', par=par); st = mats.flat('vk_steel', (.30, .31, .34), .35, .6); tube([(0, 0, 0), (.005, 0, .5), (0, 0, .95)], .014, mats.flat('vk_pole', (.30, .16, .06), .7), e, 'shaft'); tube([(-.085, 0, 1.24), (-.08, 0, 1.0), (0, 0, .955), (.08, 0, 1.0), (.085, 0, 1.24)], .009, st, e, 'tines'); tube([(0, 0, .94), (0, 0, 1.26)], .009, st, e, 'tine', order=2); return e


def crashsite(rest=True):
    """the field where they came down: haystack, basket, farm behind"""
    daysky(); field(((.22, .32, .06), (.36, .36, .10))); rick_tree.grass('cr_g', [(-3, -1.5, 3, 5)], 0.0, per_m2=45, height=(.05, .12), seed=4, avoid=[(-1.1, .8, .5, 2.0)]); tinyfarm((-3.6, 11, 0), 1.0); tinyfarm((4.8, 15, 0), 1.25, 2)
    for i, (x, y, s) in enumerate(((3.0, 7, 1.0), (-1.6, 9.5, 1.0), (1.4, 12, 1.0))): haystack((x, y, 0), s, i + 3)
    fw = mats.flat('vk_pole', (.30, .16, .06), .7)
    for i in range(12): box((.07, .07, .75), fw, (-6 + i * 1.1, 5.6, .33), (0, .06 * math.sin(i * 2.3), 0), name='fpost', base=False)
    for z in (.34, .60): box((13, .04, .07), fw, (0, 5.55, z), (0, .008, 0), name='frail', base=False)
    for i, (x, y, z, s_) in enumerate(((-14, 60, 15, 14), (9, 70, 21, 17), (24, 60, 11, 12))): cloud((x, y, z), s_, 60 + i)
    return haystack((.95, 1.75, 0), 1.0, 1)


def tinyfarm(loc, s=1.0, seed=1):
    e = empty('farm', loc); e.scale = (s,) * 3; w = mats.plaster('fm_w', (.76, .68, .54)); r = mats.flat('fm_r', (.34, .09, .04), .95); d = mats.flat('af_win', (.05, .06, .10), .5); bl = mats.flat('fm_b', (.10, .26, .42), .6); box((3.2, 2.2, 1.9), w, (0, 0, .93), par=e, name='farmhouse', base=False)
    for sy in (-1, 1): box((3.6, 1.62, .09), r, (0, sy * .62, 2.32), (sy * -.72, 0, 0), par=e, name='froof', base=False)
    for sx in (-1, 1):
        bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((sx * 1.6, -1.1, 1.86), (sx * 1.6, 1.1, 1.86), (sx * 1.6, 0, 2.86))]); obj('gable', bm, w, par=e)
    box((.42, .42, 1.0), mats.flat('fm_ch', (.40, .20, .14), .8), (.95, 0, 3.0), par=e, name='chimney', base=False); box((.62, .05, 1.25), bl, (0, -1.11, .62), par=e, name='door', base=False)
    for x in (-1.0, 1.0):
        box((.50, .04, .56), d, (x, -1.11, 1.1), par=e, bev=0, name='win', base=False)
        for q in (-1, 1): box((.22, .06, .60), bl, (x + q * .37, -1.13, 1.1), par=e, name='shutter', base=False)
    return e


def hatlegs(p, a, b, f0, lean=.0, on=None):
    """two ink legs sticking out of the hay, kicking"""
    for k in (1, -1):
        o = tube([(0, 0, 0)] * 5, .0175, flatmat('RK_ink', INK), name='kick'); noshadow(o); rope_anim(o, lambda f, k=k: (lambda w: [Vector(p) + Vector((k * .055, 0, 0)), Vector(p) + Vector((k * .075 + w * .4, 0, .15)), Vector(p) + Vector((k * .09 + w * 1.3 + lean, 0, .31)), Vector(p) + Vector((k * .10 + w * 2.0 + lean, 0, .325)), Vector(p) + Vector((k * .175 + w * 2.0 + lean, 0, .335))])(.055 * math.sin((f - f0) * .62 + (0 if k > 0 else 2.6)) * (.45 + .8 * math.exp(-(f - f0) / 12.))), a, b)
        if on: show(o, on, a, b)


def show_all(e, on, a, b):
    for o in [e] + list(e.children_recursive):
        if o.type != 'EMPTY': show(o, on, a, b)


def flatpuff(i): o = lathe([(0, -1), (.7, -.7), (1, 0), (.7, .7), (0, 1)], mats.emit('vk_steam', (.95, .93, .90), .9), seg=14, name='steam', smooth=80); noshadow(o); return o


def grip(s, k, f0, f1, prop, d=.05):
    """a real fist: hand k of actor s closes in front of prop on frames f0..f1 (hand and wrist are drawn d metres nearer than the prop) and the contact is logged for the checks"""
    from rig import forward, CONTACTS
    K = s.__dict__.setdefault('fk', {}).setdefault(k, {}); T_ = range(max(s.a, f0), min(s.b, f1)); [K.__setitem__(f, max(K.get(f, 0.), d * min(1, (f - f0 + 1) / 3. if f0 > s.a else 1, (f1 - f) / 3. if f1 < s.b else 1))) for f in T_]; forward(s, k, K); CONTACTS.setdefault((prop if isinstance(prop, str) else prop.name, s.n, k), set()).update(T_)


import up      # noqa: replaces flat materials, sheets and old clothes with the Rick-look parts
from up import box, ground, sky, cloud, crate, field
try:
    from sets_a import *      # noqa: the balloon film's places with depth
except ModuleNotFoundError as e:
    if e.name != 'sets_a': raise
