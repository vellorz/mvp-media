from places import *
A0, CUT, C3, A1 = T.line(6)[0] - 4, T.at(6, 'and') - 4, T.line(7)[0] - 4, T.line(9)[0] - 4


@seg('p06a', A0, CUT)
def p06a(a, b):
    """the telescope is longer than its box: he sits on the lid, the end sticks out; then the knot on the basket"""
    B = yard(); swing(B, a, b, lambda f: ((0, .5 * math.sin(f / 14.), 0), (.55, 1.9, 0))); tel, tie = T.at(6, 'telescope'), T.at(6, 'tied'); e = crate((.80, .46, .42), (-.42, .55, 0), .05, label='OPTIQUE'); lid = empty('LID'); box((.84, .50, .035), mats.planks('vk_crate', (.44, .25, .10), .11, 'Z'), (.42, 0, 0), par=lid, name='lid'); br = mats.flat('vk_brass', (.72, .40, .08), .28, .5); t = empty('TB'); lathe([(.044, 0), (.044, .62)], mats.flat('vk_leather', (.22, .07, .035), .6), par=t, seg=28, name='tubeb'); lathe([(.054, .62), (.054, .76), (.048, .765), (.048, .73), (0, .73)], br, par=t, seg=28, name='objb'); lathe([(.050, .30), (.050, .34)], br, par=t, seg=28)
    bump = lambda f: sum(abs(math.sin(math.pi * (f - q) / 9.)) * (q <= f < q + 9) for q in (tel - 4, tel + 6, tel + 16)); op = lambda f: 13 + 17 * bump(f); hold(lid, a, b, lambda f: Matrix.Translation((-.84, .55, .425)) @ Matrix.Rotation(math.radians(-op(f)), 4, 'Y')); hold(t, a, b, lambda f: aim((-.58, .50, .20), (.40, .46, .62 + .006 * bump(f))))
    cam = Cam().shot(a, b, [(a, (-.30, -2.35, .92), (-.22, .6, .92), 34), (tie - 6, (-.20, -2.0, .92), (-.18, .6, .94), 34), (tie + 6, (-.06, -1.75, .95), (-.05, .8, .92), 34), (b, (-.04, -1.6, .95), (-.03, .8, .92), 34)])
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat', .62, .26); sit = lambda f: .425 + .84 * .5 * math.sin(math.radians(op(f))); s.set(x=[(a, -.44)], y=[(a, .43)], z=[(f, sit(f) - .50 + .13 * bump(f)) for f in range(a, b)], yaw=[(a, 45)], face=[(a, 'determined'), (tel - 4, 'squeeze'), (tel + 6, 'angry_teeth'), (tel + 16, 'rage'), (tel + 27, 'phew' if False else 'sigh'), (tie, 'determined')], lean=[(f, -5 + 12 * bump(f)) for f in range(a, tie)] + [(tie + 6, 12), (b, 9)], head=[(a, (0, 0, 0)), (tie, (0, 0, 0)), (tie + 8, (.01, 0, 8))])
    s.legpose = [(a, b, {1: ((.24, -.17, .40), (.25, -.24, .06), (1, 0, 0)), -1: ((.14, -.17, .38), (.10, -.24, .05), (1, 0, 0))})]; s.arm = {-1: [(a, ('at', .10, -.02)), (tel - 4, ('at', -.20, .36), 5), (tel + 5, ('at', .12, -.02), 5), (tel + 9, ('at', -.20, .36), 4), (tel + 15, ('at', .12, -.02), 5), (tie + 5, ('at', .30, .06), 8)], 1: [(a, ('at', .20, .0))]}; s.bake(a, b, cam.pos)
    rp = tube([(0, 0, 0)] * 5, .014, mats.flat('vk_net', (.24, .16, .08), .9), name='tie'); rope_anim(rp, lambda f: (lambda h, q: [Vector((.10, .33, .02)), Vector((.13, .30, .36)), h, h.lerp(q, .5) - Vector((0, 0, .14 * (1 - track([(tie, 0.0), (tie + 10, 1.0)], f)))), q])(s.HW[-1][f] + Vector((0, -.03, 0)), Vector((.38, 1.46, .55))), a, b)
    pg = bird(None); hold(pg, a, b, lambda f: Matrix.Translation((.95, 1.50, .60 + .10 * abs(math.sin((f - tel + 4) / 9. * math.pi)) * (tel - 4 <= f < tel + 23) * .5)) @ Matrix.Rotation(math.radians(180 if (f // 23) % 2 else 0), 4, 'Z'))
    cam.bake()


@seg('p06b', CUT, C3)
def p06b(a, b):
    """the sailor marches in, salutes with the wrong hand, his cap hops"""
    B = yard(); swing(B, a, b, lambda f: ((0, .5 * math.sin(f / 14.), 0), (-.9, 2.6, 0))); sl = T.at(6, 'steer') - 4; cam = Cam().shot(a, b, [(a, (.25, -1.9, .82), (.10, 1.0, .92), 34), (b, (.12, -1.45, .90), (.08, 1.0, .98), 34)])
    m = Actor('mat', 'extra2', 'extra2'); m.hat('matelot', .47, .285); m.set(x=[(a, .95), (sl - 5, .16, 'lin')], y=[(a, 1.0)], yaw=[(a, -45), (sl - 3, 0)], face=[(a, 'proud_blush'), (sl, 'cheesy_grin')], lean=[(a, 5), (sl - 5, 3), (sl, -7, 'over'), (sl + 10, 0)], hip=[(sl - 6, 0), (sl - 2, -.05), (sl + 3, .03, 'out'), (sl + 10, 0)]); m.walk(a, sl - 5, 6, 1); m.arm = {1: [(a, ('hang',)), (sl, ('hang',))], -1: [(a, ('at', -.10, .06)), (sl, ('at', -.19, .52), 5)]}; m.far = [(-1, a, b)]; m.bake(a, b, cam.pos)
    hold(pic('book', .24, .32), a, b, lambda f: Matrix.Translation(m.HW[1][f] + Vector((-.02, -.05, .02))) @ Matrix.Rotation(math.radians(20 + 6 * math.sin(f / 3.)), 4, 'Y')); cam.bake()


@seg('p06c', C3, A1)
def p06c(a, b):
    """have you flown before / never: the book is upside down, he turns it round and it is still wrong"""
    B = yard(); swing(B, a, b, lambda f: ((0, .8 * math.sin(f / 12.), 0), (0, 1.2, 0))); q, nv = T.line(7), T.at(8, 'never'); cam = Cam().shot(a, b, [(a, (-.02, -1.25, 1.04), (.0, 1.2, 1.02), 35), (nv - 5, (-.02, -1.05, 1.04), (.0, 1.2, 1.03), 35), (nv + 5, (.09, -.85, 1.06), (.09, 1.2, 1.05), 36), (b, (.10, -.76, 1.06), (.10, 1.2, 1.05), 36)]); r = inbasket(B)
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat', .62, .26); s.rel = r; s.set(x=[(a, -.27)], z=[(a, .05)], yaw=[(a, 45)], face=[(a, 'grin'), (nv + 5, 'stunned'), (nv + 17, 'terrified')], lean=[(a, 4), (q[1], 9), (nv + 4, -6, 'over'), (b, -4)], head=[(a, (0, 0, 0)), (q[1] - 6, (.01, 0, 7)), (nv + 5, (-.01, .01, -5), 'over')]); s.talk(T.say(7), 'grin'); s.arm = {-1: [(a, ('at', .12, .16)), (q[0] + 8, ('at', .20, .30), 8), (nv + 6, ('at', .06, .05), 8)], 1: [(a, ('hang',))]}; s.bake(a, b, cam.pos)
    m = Actor('mat', 'extra2', 'extra2'); m.hat('matelot', .47, .285); m.rel = r; m.set(x=[(a, .32)], y=[(a, .04)], z=[(a, .05)], yaw=[(a, -45), (nv - 3, 0)], face=[(a, 'hmm_curly'), (nv - 4, 'innocent'), (nv + 10, 'cheesy_grin')], lean=[(a, 0), (nv - 4, -3), (nv, 5, 'over'), (b, 2)], hip=[(nv - 3, 0), (nv + 2, .035, 'over'), (nv + 14, 0)], head=[(a, (-.01, -.02, -7)), (nv - 5, (0, 0, 0)), (nv + 2, (0, .01, 5), 'over')]); m.talk(T.say(8, 'never', 'never'), 'innocent'); m.arm = {1: [(a, ('at', -.02, .04)), (nv + 2, ('at', .20, .16), 6)], -1: [(a, ('at', -.17, .05)), (nv, ('at', -.10, .05))]}; m.far = [(-1, a, nv - 3)]; m.bake(a, b, cam.pos)
    def bk(f): u = track([(nv - 26, 0.0), (nv - 16, 180.0, 'over')], f); w = track([(nv - 4, 0.0), (nv + 3, 1.0)], f); p = (m.M[f] @ Vector((-.10, -.09, .10))).lerp(m.HW[-1][f] + Vector((.03, -.05, .0)), w); return Matrix.Translation(p) @ Matrix.Rotation(math.radians(u - 6 + 3 * math.sin(f / 13.)), 4, 'Y')
    hold(pic('book_upside', .24, .32), a, b, bk); cam.bake()
