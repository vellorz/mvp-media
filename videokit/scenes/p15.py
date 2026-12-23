from places import *
import rk, food
from rk import Pieces, paint
CLD = T.at(20, 'cloud'); A0, A1 = T.line(20)[0] - 4, CLD + 25


@seg('p15', A0, A1)
def p15(a, b):
    """the travel club has turned its chairs from the sky to the poster; the same cloud sneaks up to that one too, the lady with the vacuum cleaner is ready; last look: poster clear, the cloud sulks and rains in the bell"""
    courtyard(); on, gone, pop = CLD - 12, CLD - 2, CLD + 5; cam = Cam().shot(a, b, [(a, (.42, -3.05, 1.42), (-.04, 1.6, 1.62), 30), (on, (.34, -2.95, 1.44), (-.06, 1.6, 1.64), 30), (b - 9, (.12, -1.95, 1.42), (.06, 1.6, 1.62), 30), (b, (.10, -1.92, 1.42), (.07, 1.6, 1.62), 30)])
    v = vacuum((.66, .62, 0), -.15, 1.0); swing(v, a, b, lambda f: ((0, ring(f, pop, 5, 9, 7) + 1.2 * math.sin(f * 2.2) * (on <= f < pop), -8), (.66, .62, .012 * abs(math.sin(f * 1.6)) * (on <= f < pop))))
    s = Actor('vac', 'mum', 'rose', size=1.0); s.set(x=[(a, -.98)], y=[(a, 1.05)], yaw=[(a, 45)], face=[(a, 'side_eye'), (CLD - 9, 'determined'), (on, 'angry_teeth'), (gone, 'squeeze'), (pop, 'proud'), (pop + 16, 'smug_grin')], lean=[(a, 0), (on - 8, -3), (on, -9, 'over'), (gone, -4), (pop + 6, 2)], hip=[(on - 8, 0), (on - 3, -.07), (on + 2, .02, 'over'), (gone, -.04), (pop, 0)], head=[(a, (0, 0, -3)), (on, (-.01, .01, -9)), (pop, (0, 0, 4))]); TIP = [(a, Vector((-.55, 1.0, .95))), (on - 7, Vector((-.55, 1.0, .95))), (on, Vector((-.80, 1.10, 1.78))), (gone + 3, Vector((-.80, 1.10, 1.74))), (pop + 10, Vector((-.62, 1.0, .85)))]
    def tip(f):
        for (p, u), (q, w) in zip(TIP, TIP[1:]):
            if f <= q: return u.lerp(w, sm((f - p) / float(q - p))) if f > p else u
        return TIP[-1][1]
    BASE = lambda f: s.M[f] @ Vector((.16, -.04, .20)); DR = lambda f: (tip(f) - BASE(f)).normalized(); s.arm = {-1: [(a, ('w', lambda f: BASE(f) + DR(f) * .02))], 1: [(a, ('w', lambda f: BASE(f) + DR(f) * .26))]}; s.far = [(1, a, b)]; s.bake(a, b, cam.pos)
    w = empty('WAND'); br = paint('chrome', (.62, .64, .68), 'metal', src='obj', metal=.8, rough=.2); k = paint('rubber', (.05, .05, .055), 'metal', src='obj', rough=.8); L = lambda f: (tip(f) - BASE(f)).length; lathe([(.017, -.16), (.017, .52), (.022, .52), (.022, .55), (.017, .55), (.030, .60), (.060, .70), (.066, .70), (.036, .59)], br, par=w, seg=24, name='wand'); lathe([(.022, .08), (.026, .10), (.026, .20), (.022, .22)], k, par=w, seg=20, name='grip'); hold(w, a, b, lambda f: aim(BASE(f), tip(f)) if L(f) > .1 else Matrix(), fist=False)
    NZ = lambda f: BASE(f) + DR(f) * .70; h = tube([(0, 0, 0)] * 7, .026, k, name='hose'); IN = Vector((.66 - .29, .66, .22)); rope_anim(h, lambda f: [BASE(f) - DR(f) * .15, BASE(f) - DR(f) * .30 - Vector((0, 0, .10)), Vector((-.55, .98, .10)), Vector((-.20, 1.05, .035)), Vector((.10, 1.00, .035)), Vector((.26, .74, .16)), IN], a, b)      # a lump runs through the hose
    lump = food.blob(.055, k, bump=0); PT = lambda f, u: (lambda P: P[min(5, int(u * 6))].lerp(P[min(6, int(u * 6) + 1)], u * 6 - int(u * 6)))([BASE(f) - DR(f) * .15, BASE(f) - DR(f) * .30 - Vector((0, 0, .06)), Vector((-.55, .98, .09)), Vector((-.20, 1.05, .04)), Vector((.10, 1.00, .04)), Vector((.26, .74, .15)), IN]); hold(lump, a, b, lambda f: Matrix.Translation(PT(f, max(0, min(.999, (f - gone) / float(pop - gone))))), fist=False); show(lump, set(range(gone, pop)), a, b)
    S0 = Vector((-1.65, 1.55, 2.95)); S1 = Vector((-.98, 1.50, 2.52))      # it stops one hand short of the frame
    def CM(f):
        if f <= on: p = S0.lerp(S1, sm((f - a - 2) / float(on - a - 4))) + Vector((0, 0, .03 * math.sin(f * .3))); return Matrix.Translation(p) @ Matrix.Rotation(-.06 * math.sin(f * .3), 4, 'Y')
        u = min(1, (f - on) / float(gone - on)); q = u * u; d = NZ(f) - S1; p = S1 + d * (q ** 1.3) + Vector((.018 * math.sin(f * 2.6) * (1 - q), 0, 0)); r = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); k_ = 1 - .93 * q; return Matrix.Translation(p) @ r @ Matrix.Diagonal((k_ * (1 - .35 * math.sin(math.pi * u)), k_, max(.05, k_ * (1 + 1.5 * math.sin(math.pi * u))), 1)) @ r.inverted()
    c1, c2 = facecloud('CLOUDY', 'sly', .30), facecloud('CLOUDY2', 'shock', .30); hold(c1, a, b, CM, fist=False); hold(c2, a, b, CM, fist=False); show_all(c1, set(range(a, on + 1)), a, b); show_all(c2, set(range(on + 1, gone + 1)), a, b)
    c3 = facecloud('SULK', 'sulk', .150); CB = Vector((.66, .62, .635)); hold(c3, a, b, lambda f: Matrix.Translation(CB + Vector((.012 * math.sin(f * .3), 0, .012 * math.sin(f * .21)))) @ Matrix.Diagonal((1 + ring(f, pop, .35, 8, 6), 1, 1 - ring(f, pop, .35, 8, 6), 1)), fist=False); show_all(c3, set(range(pop, b)), a, b); dm = mats.flat('p_drop', (.24, .50, .82), .15)
    for i in range(14):
        o = lathe([(0, -.012), (.006, -.006), (.003, .005), (0, .016)], dm, seg=8, name='drop', smooth=80); o.visible_shadow = False; x = -.11 + .22 * ((i * 5) % 14) / 13.; f0 = pop + 7 + (i * 5) % 11; hold(o, a, b, lambda f, x=x, f0=f0: Matrix.Translation(CB + Vector((x, -.02, -.07 - .15 * (((f - f0) % 9) / 9.) ** 1.6))), fist=False); show(o, set(range(max(a, f0), b)), a, b)
    pd = lathe([(0, .385), (.18, .385), (.18, .392), (0, .392)], mats.flat('p_pud', (.20, .42, .70), .1), par=v, seg=30, name='puddle'); show(pd, set(range(pop + 14, b)), a, b)
    for i, (n, h_, bd, x, y, sz, c) in enumerate((('c1', 'dad', 'orange', -.50, .42, 1.0, ((.06, .26, .44), (.86, .80, .66))), ('c2', 'boyL', 'boyL', .06, .55, .80, ((.70, .08, .06), (.86, .80, .66))))):
        deckchair((x, y, 0), (.10, 0, -.12)[i], c); o = Actor(n, h_, bd, size=sz); t = CLD + 2 + 3 * i; o.set(x=[(a, x)], y=[(a, y + .02)], z=[(a, -.10 if sz == 1 else .02)], yaw=[(a, 180)], hip=[(a, 0), (t, 0), (t + 4, .05, 'over'), (t + 12, 0)], lean=[(a, (3, 0, -3)[i]), (t, (8, 6, 10)[i], 'over'), (pop + 8 + 3 * i, 0)], head=[(a, (0, 0, (3, 0, -4)[i])), (t + 3, (0, .01, (9, 8, 9)[i])), (pop + 10 + 2 * i, (0, 0, (-6, 4, -3)[i]))]); o.nolegs = [(a, b)]; o.arm = {1: [(a, ('at', .27, .06)), (pop + 6 + 3 * i, ('at', .30, (.60, .72, .30)[i]), 7)], -1: [(a, ('at', -.27, .06)), (pop + 9 + 2 * i, ('at', -.30, (.22, .72, .58)[i]), 7)]}; o.bake(a, b, cam.pos)
    pg = bird(None); hold(pg, a, b, lambda f: Matrix.Translation((.30, 1.96, 3.25)) @ Matrix.Rotation(math.pi, 4, 'Z') @ Matrix.Rotation(math.radians(20 * sm((f - pop + 4) / 5.)), 4, 'Y') @ Matrix.Scale(.8, 4), fist=False); cam.bake()
