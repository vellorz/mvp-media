from places import *
A0, A1 = 0, T.at(1, 'army') - 4


@seg('p01', A0, A1)
def p01(a, b):
    """hunting for the moon with a spyglass he sees it, jumps from the crate into the basket and the whole balloon sways; the sailor reads the flying manual, two helpers hang on the ropes"""
    hop, inn = T.at(1, 'climbed') - 2, T.at(1, 'climbed') + 8      # leaves the step, lands in the basket
    B = yard(); swing(B, a, b, lambda f: ((ring(f, inn, .8, 20), ring(f, inn, -3.2, 18, 20) + .5 * math.sin(f / 14.), 0), (0, 1.2, .012 * math.sin(f / 11.) - max(0, .05 * math.exp(-(f - inn) / 5.)) * (f >= inn)))); crate((.50, .46, .27), (-1.12, 1.18, 0), .06)
    cam = Cam().shot(a, b, [(a, (-1.00, -.95, 1.30), (-1.00, 1.2, 1.36), 34), (a + 7, (-.98, -1.05, 1.28), (-.98, 1.2, 1.36), 34), (a + 27, (-.55, -3.1, .66), (-.40, 1.2, 1.40), 31), (hop - 4, (-.52, -3.0, .68), (-.38, 1.2, 1.38), 31), (inn + 4, (-.18, -2.6, .85), (-.04, 1.2, 1.20), 33, 'out'), (b, (.02, -2.0, 1.0), (.02, 1.2, 1.06), 36)])
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat', .62, .26)      # on the crate, hunting for the moon with a spyglass; sees it, jumps
    s.set(x=[(a, -1.12), (hop, -1.08), (inn, -.27, 'lin')], y=[(a, 1.15)], z=[(a, .28), (hop, .28), ((hop + inn) // 2, .54, 'out'), (inn, .05, 'in')], hip=[(a, 0.0), (a + 12, .03), (hop - 12, .0), (hop - 4, -.11), (hop + 3, .02, 'out'), (inn, .0), (inn + 4, -.10, 'out'), (inn + 14, 0.0)], lean=[(a, -4), (a + 14, -8), (hop - 14, -2), (hop, 14), (inn, -6), (inn + 9, 3), (inn + 24, 0)], yaw=[(a, 45), (inn + 20, 0)], face=[(a, 'look_up'), (hop - 16, 'shock'), (hop - 3, 'grin'), (inn + 4, 'fired_up')], head=[(a, (-.01, 0, -8)), (hop - 16, (-.01, 0, -10)), (hop - 11, (.01, .01, 4), 'over'), (inn, (0, 0, 0)), (inn + 4, (0, -.03, 4), 'out'), (inn + 16, (0, 0, -3)), (b, (0, 0, 3))])
    s.plant = [hop, inn]; s.legpose = [(hop, inn, {1: ((.10, 0, .42), (.02, 0, .16), (1, 0, -.4)), -1: ((-.02, 0, .40), (-.14, 0, .18), (1, 0, -.6))})]
    s.arm[-1] = [(a, ('at', .20, .37)), (hop - 14, ('at', .17, .16), 8), (hop - 3, ('at', .19, .10), 6), (inn + 14, ('at', .05, .02), 9)]; RP_ = ('w', lambda f: bmat(B, f) @ Vector((-.50, -.30, 1.08))); s.arm[1] = [(a, ('at', .30, .12)), (hop - 9, ('at', .30, .12)), (hop, ('at', .36, .30), 7), (hop + 4, RP_, 4), (inn + 8, RP_), (inn + 20, ('hip',), 9)]; s.bake(a, b, cam.pos); sp = spyglass()
    up = lambda f: s.HM[f] @ Vector((.13, -.10, .215)); wd = [(a, 0.0), (hop - 14, 1.0, 'out'), (b, 1.0)]
    def spy(f):
        h = s.HW[-1][f]; u = track([(hop - 24, 0.0), (hop - 15, 1.0), (b, 1.0)], f); d0 = Vector((.72, -.15, .68)); d1 = s.M[f].to_3x3() @ Vector((.55, -.45, -.5 + sm((f - inn) / 10.))); d = d0.lerp(d1.normalized(), u).normalized(); return aim(h + Vector((0, -.11 - .07 * u, 0)) - d * .16, h + Vector((0, -.07 * u, 0)) + d)
    hold(sp, a, b, spy, fist=.26)
    m = Actor('mat', 'extra2', 'extra2'); m.hat('matelot', .47, .285)      # the sailor reads the flying manual
    m.set(x=[(a, .33)], y=[(a, 1.27)], z=[(inn - 1, .05), (inn + 3, .10, 'out'), (inn + 9, .05, 'in')], yaw=[(a, -45)], face=[(a, 'skeptical'), (inn, 'startle'), (inn + 22, 'nervous')], lean=[(a, -3), (inn, 0), (inn + 4, 8, 'out'), (inn + 18, -2)], head=[(a, (-.01, -.02, -6)), (inn, (0, 0, 0)), (inn + 30, (-.01, -.02, -5))]); bk = lambda f: (m.HW[1][f], m.HW[-1][f], m.M[f])[2] @ Matrix.Translation((-.10 - .012 * math.sin(f / 9.), -.09, .10)) @ Matrix.Rotation(math.radians(-6 + 3 * math.sin(f / 13.)), 4, 'Y')
    m.arm = {1: [(a, ('at', .02, .03))], -1: [(a, ('at', -.205, .03))]}; m.arm[1] = [(a, ('at', .005, .02))]; m.far = [(-1, a, b)]; m.bake(a, b, cam.pos); BK = pic('book', .27, .36); hold(BK, a, b, bk, fist=False); [grip(m, q, a, b, BK, .07) for q in (1, -1)]
    for n, h, bd, x, y, yw, fc, sz in (('c1', 'dad', 'dad', -1.95, 2.7, 45, 'determined', 1.0), ('c2', 'boyL', 'boyL', 1.05, 2.5, -45, 'worried', .92)):
        k = Actor(n, h, bd, size=sz); sg = 1 if yw > 0 else -1; k.set(x=[(a, x)], y=[(a, y)], yaw=[(a, yw)], face=[(a, fc), (inn + 2, 'surprise'), (inn + 26, fc)], lean=[(a, -13 * sg), (inn, -13 * sg), (inn + 5, 4 * sg, 'out'), (inn + 18, -14 * sg)], hip=[(a, -.05)]); g = lambda f, x=x, y=y, sg=sg: Vector((x + sg * .20, y - .10, .80))
        k.arm = {sd: [(a, ('w', lambda f, sd=sd, g=g, sg=sg: g(f) + Vector((sg * .05 * (1 if sd == -sg else -1), 0, .03 * (1 if sd == -sg else -1)))))] for sd in (1, -1)}; k.far = [(sg, a, b)]; k.bake(a, b, cam.pos)
        r = tube([(0, 0, 0)] * 6, .016, mats.flat('vk_net', (.24, .16, .08), .9), name='guy' + n); [grip(k, q, a, b, r, .10) for q in (1, -1)]; top = lambda f, sg=sg: Matrix.Translation((0, 1.2, 0)) @ Matrix.Rotation(math.radians(ring(f, inn, -3.2, 18, 20)), 4, 'Y') @ Vector((-sg * .42, .10, 2.05)); rope_anim(r, lambda f, g=g, top=top, sg=sg, x=x, y=y: [top(f), top(f).lerp(g(f), .5) - Vector((0, 0, .03)), g(f), g(f), g(f), Vector((x - sg * .10, y - .12, .02))], a, b)
    cam.bake()
