from places import *
A0, CL, C3, A1 = T.line(13)[0] - 4, T.at(13, 'right') - 5, T.line(14)[0] - 5, T.line(15)[0] - 4
BL = T.at(13, 'one')
TX = (.30, 1.35)


@seg('p11a', A0, CL)
def p11a(a, b):
    """everything is ready: he polishes, counts on his watch, and the light starts to go"""
    africa(a, b, moon=[(a, -1.15), (b + 25, -.30, 'lin')]); z = hillz(*TX); st, tb = tele(None, (*TX, z), Vector((.12, .9, .80))); crate((.62, .42, .44), (-.95, 1.9, hillz(-.95, 1.9)), .2, label='OPTIQUE'); crate((.42, .32, .28), (-.98, 1.9, hillz(-.95, 1.9) + .44), -.1, label='FRAGILE'); pg = bird(None); hold(pg, a, b, lambda f: Matrix.Translation((-.96, 1.9, hillz(-.95, 1.9) + .72)) @ Matrix.Rotation(math.radians(-24 * sm((f - a - 14) / 5.)), 4, 'Y'))
    cam = Cam().shot(a, b, [(a, (-.15, -2.0, 1.45), (-.10, 1.4, 1.42), 32), (b, (-.05, -1.6, 1.45), (-.03, 1.4, 1.46), 32)]); g = T.at(13, 'big'); s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26); x0 = -.26; y0 = 1.20; s.set(x=[(a, x0)], y=[(a, y0)], z=[(a, hillz(x0, y0))], yaw=[(a, 0), (g, 45)], face=[(a, 'eager'), (g - 2, 'starstruck'), (g + 12, 'beam_open')], hip=[(f, .045 * abs(math.sin((f - a) * .36))) for f in range(a, g)] + [(g + 5, -.07), (b, -.06)], lean=[(a, 0), (g, 0), (g + 7, 14), (b, 16)], head=[(a, (0, 0, 0)), (g + 7, (.02, 0, 4))])
    s.arm = {1: [(a, ('at', .17, .28)), (g + 2, ('at', .30, .33), 7)], -1: [(a, ('at', -.17, .28)), (g + 2, ('at', -.06, .06), 7)]}; s.far = [(1, a, b)]; s.bake(a, b, cam.pos)
    w = empty('WATCH'); br = mats.flat('vk_brass', (.72, .40, .08), .28, .5); lathe([(0, 0), (.075, 0), (.085, .015), (.075, .03), (0, .03)], br, par=w, seg=30, name='watch'); lathe([(.066, .031), (0, .032)], mats.flat('vk_white', (.90, .88, .82)), par=w, seg=30, name='dial'); ink = mats.flat('rp_blk', (.01, .01, .01)); box((.007, .05, .004), ink, (0, .022, .033), par=w, bev=0); h2 = box((.005, .058, .004), ink, (0, 0, .035), par=w, bev=0)
    hold(w, a, b, lambda f: Matrix.Translation(s.HW[1][f].lerp(s.HW[-1][f], .5) + Vector((0, -.05, .02))) @ Matrix.Rotation(math.radians(82), 4, 'X') @ Matrix.Rotation(.06 * math.sin(f * 1.5), 4, 'Z')); show_all(w, set(range(a, g + 2)), a, b); cam.bake()


@seg('p11b', CL, C3)
def p11b(a, b):
    """first person through the telescope: a sliver of sun left, then one fat cloud rolls in, brakes and settles"""
    africa(a, b, moon=[(a, -.42), (BL + 8, -.14, 'lin'), (b, -.10)]); P0 = Vector((0, 1.3, 1.5)); D = (SUNP - P0).normalized(); wob = lambda f: Vector((.010 * math.sin(f / 5.), 0, .008 * math.sin(f / 7. + 1))); cam = Cam(); cam.shot(a, b, [(f, tuple(P0), tuple(P0 + (D + wob(f)) * 10), 74) for f in range(a, b, 3)] + [(b, tuple(P0), tuple(P0 + D * 10), 74)])
    m = mats.flat('fat', (.86, .86, .92), 1.0); e = empty('FAT'); R = random.Random(4); nt = m.node_tree; bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); bs.inputs['Emission Color'].default_value = (.50, .54, .72, 1); bs.inputs['Emission Strength'].default_value = .42
    for x, z, r in ((0, .1, 1.0), (-.95, -.05, .78), (.98, -.02, .80), (-.48, .62, .72), (.50, .66, .70), (-1.62, -.28, .48), (1.66, -.26, .50), (-.5, -.35, .72), (.55, -.36, .74), (0, .92, .50)):
        o = lathe([(0, -1)] + [(math.cos(u), math.sin(u)) for u in (-1.5708 + 3.1416 * k / 14 for k in range(1, 14))] + [(0, 1)], m, (x, .3 * R.random(), z), par=e, seg=32, name='fatp', smooth=80); o.scale = (r, r, r * .94); noshadow(o)
    q = (SUNP - P0).to_track_quat('Y', 'Z').to_matrix().to_4x4(); C = P0 + (SUNP - P0) * .55; s0 = 5.0; on = BL
    def M(f):
        u = min(1.0, max(0.0, (f - a - 3) / float(max(1, on - a - 3)))); x = -24 * (1 - u) ** 1.7; sq = ring(f, on, .16, 13, 7); return Matrix.Translation(C) @ q @ Matrix.Translation((x + 6 * ring(f, on, .5, 13, 6), 0, -.6 + .3 * math.sin(f / 6.))) @ Matrix.Diagonal((s0 * (1 + sq), s0, s0 * (1 - sq), 1))
    hold(e, a, b, M); mk = mats.emit('rp_mask', (.012, .010, .018), 1.0); n = 72; bm = bmesh.new(); r0, r1 = .0205, .2; V = [(bm.verts.new((r0 * math.cos(6.2832 * i / n), r0 * math.sin(6.2832 * i / n), 0)), bm.verts.new((r1 * math.cos(6.2832 * i / n), r1 * math.sin(6.2832 * i / n), 0))) for i in range(n)]
    for i in range(n): bm.faces.new((V[i][0], V[i][1], V[(i + 1) % n][1], V[(i + 1) % n][0]))
    o = obj('mask', bm, mk); noshadow(o)
    def MM(f): p, t, l = cam.at(f); return Matrix.Translation(p) @ (t - p).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ Matrix.Translation((.0004 * math.sin(f * .4), .0004 * math.sin(f * .3), -.20))
    hold(o, a, b, MM); cam.bake()


@seg('p11c', C3, A1)
def p11c(a, b):
    """he turns to us with the ring of the eyepiece printed around his eye; the pigeon looks too"""
    africa(a, b, moon=[(a, -.42), (b, -.40)]); z = hillz(*TX); tele(None, (*TX, z), Vector((.12, .9, .80))); cam = Cam().shot(a, b, [(a, (-.10, -1.0, 1.42), (-.05, 1.4, 1.46), 34), (b, (-.12, -.55, 1.44), (-.10, 1.4, 1.47), 34)]); x0, y0 = -.20, 1.15; s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26); s.set(x=[(a, x0)], y=[(a, y0)], z=[(a, hillz(x0, y0))], yaw=[(a, 0)], face=[(a, 'deadpan'), (b - 13, 'blink'), (b - 10, 'deadpan')], lean=[(a, 9), (a + 7, -1, 'over')], hip=[(a, -.05), (a + 8, 0), (b, -.03)], head=[(a, (.02, 0, 6)), (a + 8, (0, 0, 0)), (b, (0, -.012, -4))]); s.arm = {1: [(a, ('at', .26, .16)), (a + 7, ('hang',), 6)], -1: [(a, ('hang',))]}; s.bake(a, b, cam.pos)
    rg = tube([(.062 * math.cos(6.283 * i / 20), 0, .062 * math.sin(6.283 * i / 20)) for i in range(20)], .0045, flatmat('RK_ink', INK), None, 'eyering', closed=True); noshadow(rg); hold(rg, a, b, lambda f: s.HM[f] @ Matrix.Translation((.075, -.03, .165)))
    pg = bird(None); hold(pg, a, b, lambda f: Matrix.Translation((TX[0] + .03, TX[1] + .30, z + 1.14)) @ Matrix.Rotation(math.radians(180), 4, 'Z') @ Matrix.Rotation(math.radians(-8 + 10 * (f > a + 14)), 4, 'Y')); cam.bake()
