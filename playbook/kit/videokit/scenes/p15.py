from places import *
A0, A1 = T.line(20)[0] - 4, T.end + 36
CLD = T.at(20, 'cloud')


@seg('p15', A0, A1)
def p15(a, b):
    """the poster on a wall in Nantes, whole; under it the real one, and the cloud has followed him: it rains through the hole in the hat"""
    sky((.05, .14, .40), (.86, .74, .62), 1.0, fill=(.72, .68, .72), fill_strength=.95); d = Vector((-.62, -.60, .52)); sun(d, 3.0, (1, .86, .62), .03); light(0, d, (1.05, .99, .91), (.55, .53, .60), (.83, .81, .87)); wl = rick_paving_wall(); fl = mats.setts('c_setts', (.36, .30, .28)) if hasattr(mats, 'setts') else mats.plaster('st_fl', (.46, .40, .36)); ground((14, 8), fl, (0, -1.4, 0)); W_, H_ = 1.30, 1.95; pz = 2.36; fr = mats.flat('p_fr', (.13, .055, .025), .4)
    p = pic('poster_nantes', W_, H_, None, (0, 2.03, pz)); box((W_ + .02, .05, H_ + .02), mats.flat('p_bk', (.60, .48, .30), .8), (0, 2.065, pz), base=False, bev=0); [box((W_ + .16, .08, .07), fr, (0, 2.04, pz + s * (H_ / 2 + .045)), base=False) for s in (-1, 1)]; [box((.07, .08, H_ + .02), fr, (s * (W_ / 2 + .045), 2.035, pz), base=False) for s in (-1, 1)]
    for sx in (-1, 1): lm = empty('LM', (sx * 1.0, 2.0, 2.45)); tube([(0, .1, -.1), (0, -.10, -.02), (0, -.16, .10)], .016, fr, lm, 'arm'); lathe([(.05, .10), (.09, .14), (.10, .34), (.05, .40), (0, .46)], mats.emit('p_lamp', (1, .70, .32), .85), (0, -.16, 0), par=lm, seg=16, name='lantern', smooth=20)
    fp = empty('POT', (.98, 1.72, 0)); lathe([(.15, 0), (.20, .30), (.22, .32), (.22, .36), (.18, .36), (0, .34)], mats.flat('p_pot', (.55, .22, .10), .8), par=fp, seg=28); R = random.Random(3)
    for i in range(46): t = R.uniform(0, 6.283); r = R.uniform(0, .17); q = Vector((r * math.cos(t), r * math.sin(t) * .8, R.uniform(.38, .66) - r * .6)); o = lathe([(0, -.03), (.03, 0), (0, .035)], mats.flat('pf%d' % (i % 4), ((.10, .32, .05), (.42, .30, .72), (.88, .86, .84), (.12, .38, .06))[i % 4], .7), q, (R.uniform(-1, 1), R.uniform(-1, 1), t), fp, 8, 'pf', 80)
    cam = Cam().shot(a, b, [(a, (.0, -2.25, 1.55), (.0, 2.0, 1.72), 34), (CLD + 6, (.0, -2.0, 1.55), (.0, 2.0, 1.73), 34), (b, (.0, -1.9, 1.55), (.0, 2.0, 1.74), 34)]); s = Actor('sci', 'crowd1', 'extra3', size=.62); s.hat('tophat_hole', .62, .26); X0 = 0.0; s.set(x=[(a, X0)], y=[(a, 1.62)], yaw=[(a, 45), (CLD + 8, 0)], face=[(a, 'content'), (CLD - 2, 'look_up'), (CLD + 9, 'deadpan'), (CLD + 24, 'blink'), (CLD + 27, 'deadpan')], lean=[(a, 0), (CLD, -5), (CLD + 10, 1), (b, 3)], hip=[(a, 0), (CLD + 10, 0), (b, -.035)], head=[(a, (0, 0, 0)), (CLD - 1, (0, 0, -7)), (CLD + 10, (0, -.02, 3))]); s.arm = {1: [(a, ('hip',)), (CLD + 10, ('hang',), 9)], -1: [(a, ('hang',))]}; s.bake(a, b, cam.pos)
    m = mats.flat('fat', (.66, .68, .78), 1.0); bs = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); bs.inputs['Emission Color'].default_value = (.44, .50, .74, 1); bs.inputs['Emission Strength'].default_value = .22; e = empty('MINI')
    for x, z, r in ((0, .1, 1.0), (-.95, -.05, .78), (.98, -.02, .80), (-.48, .62, .72), (.50, .66, .70), (-1.62, -.28, .48), (1.66, -.26, .50)): o = lathe([(0, -1)] + [(math.cos(u), math.sin(u)) for u in (-1.5708 + 3.1416 * k / 12 for k in range(1, 12))] + [(0, 1)], m, (x, 0, z), par=e, seg=28, name='minip', smooth=80); o.scale = (r, r * .7, r * .94)
    CX = lambda f: X0 + 0.0 - 1.35 * (1 - sm((f - a - 2) / float(max(8, CLD - a - 6)))); CZ = 1.10; hold(e, a, b, lambda f: Matrix.Translation((CX(f), 1.60, CZ + .015 * math.sin(f / 6.))) @ Matrix.Diagonal(((.125) * (1 + ring(f, CLD, .16, 11, 7)), (.125), (.125) * (1 - ring(f, CLD, .16, 11, 7)), 1))); dm = mats.flat('p_drop', (.24, .50, .82), .15)
    for i in range(20):
        o = lathe([(0, -.016), (.0075, -.008), (.004, .006), (0, .022)], dm, seg=8, name='drop', smooth=80); o.visible_shadow = False; x = -.14 + .28 * ((i * 7) % 20) / 19.; per = 13; f0 = CLD + 3 + (i * 5) % per; top = CZ - .08; bot = 1.24 if abs(x) < .20 else .1
        def DM(f, x=x, f0=f0, i=i): t = ((f - f0) % per) / float(per); return Matrix.Translation((X0 + x, 1.50 + .02 * (i % 3), top - (top - .76) * t * t - .08 * t))
        hold(o, a, b, DM); show(o, {f for f in range(max(a, f0), b)}, a, b)
    pg = bird(None); lk = CLD + 14; hold(pg, a, b, lambda f: Matrix.Translation((.44, 2.02, pz + H_ / 2 + .08)) @ Matrix.Rotation(math.pi, 4, 'Z') @ Matrix.Rotation(math.radians(18 * sm((f - lk) / 5.)), 4, 'Y') @ Matrix.Scale(.9, 4)); cam.bake()


def rick_paving_wall():
    """pale stone wall of the old town with a plinth"""
    st = mats.plaster('p_wall', (.66, .56, .42)); w = box((14, .3, 6), st, (0, 2.25, 0)); q = mats.flat('p_q', (.50, .41, .30), .9); box((14, .10, .42), q, (0, 2.07, 0), bev=.02); [box((.012, .02, .42), mats.flat('p_j', (.22, .17, .12), .9), (-3.6 + .72 * i, 2.018, 0), bev=0) for i in range(11)]; box((14, .12, .09), q, (0, 2.06, 3.42), bev=.02); return w
