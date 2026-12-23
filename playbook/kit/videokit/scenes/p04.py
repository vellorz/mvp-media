from places import *
A0, CUT, C2, A1 = T.line(3)[0] - 4, T.at(3, 'moon') - 5, T.at(3, 'and') - 3, T.line(4)[0] - 4


def puffs(cam, a, b):
    """the edge of a thought: soft puffs around the lens"""
    m = mats.emit('vk_thought', (.97, .97, 1.0), 1.0); C = []
    for i in range(26):
        t = 6.283 * i / 26; x, z = .118 * math.copysign(abs(math.cos(t)) ** .7, math.cos(t)), .212 * math.copysign(abs(math.sin(t)) ** .7, math.sin(t)); C.append((x, z, .036 + .010 * math.sin(i * 2.3), i))
    for x, z, r, i in C:
        o = lathe([(0, -r)] + [(r * math.cos(u), r * math.sin(u)) for u in (-1.5708 + 3.1416 * k / 28 for k in range(1, 28))] + [(0, r)], m, seg=72, name='puff', smooth=80); noshadow(o)
        def M(f, x=x, z=z, i=i):
            P, A, lens = cam.at(f); q = (A - P).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); g = 1 + .07 * math.sin(f / 7. + i) + .9 * math.exp(-(f - a) / 3.5); s = 36 / lens * .5 / .5; return Matrix.Translation(P) @ q @ Matrix.Translation((x * 36 / lens * 1.0 * g ** .0 * (1 + .5 * math.exp(-(f - a) / 3.0) + .30 * sm((f - a - 10) / 14.)) * .5 * 1.02 * 1.7, z * 36 / lens * .5 * 1.02 * 1.72 * (1 + .5 * math.exp(-(f - a) / 3.0) + .30 * sm((f - a - 10) / 14.)), -.36)) @ Matrix.Scale(g * 36 / lens * .85, 4) @ Matrix.Scale(.25, 4, (0, 0, 1))
        hold(o, a, b, M)


@seg('p04a', A0, CUT)
def p04a(a, b):
    """he counts the days on the calendar and hits the ringed one"""
    attic(); cal = pic('calendar', .62, .76, None, (-.60, 2.36, 1.32)); t2 = T.at(3, 'twenty'); td = T.at(3, 'days'); cam = Cam().shot(a, b, [(a, (.25, -1.05, 1.18), (-.12, 2.2, 1.18), 35), (t2, (.15, -.85, 1.18), (-.14, 2.2, 1.20), 35), (b, (.02, -.35, 1.22), (-.12, 2.2, 1.24), 36)])
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat', .62, .26); p2, p22 = Vector((-.748, 2.33, 1.479)), Vector((-.822, 2.33, 1.158))      # taps the days with his spyglass
    hit = lambda f: p2.lerp(p22, sm((f - t2 - 2) / (td - t2 - 2.))) + Vector((0, -.09 * abs(math.sin((f - a) * .45)) if f < t2 else 0, 0)); TH = lambda f: (lambda q, sh: q + (sh - q).normalized() * .41)(hit(f), s.M[f] @ Vector((-.085, .03, .272)))
    s.set(x=[(a, .0), (td, -.06), (td + 14, .06)], y=[(a, 2.10)], yaw=[(a, -45), (td + 10, 0)], face=[(a, 'determined'), (t2 + 2, 'stunned'), (td + 9, 'panic')], lean=[(a, -4), (t2, -2), (td, -9, 'over'), (td + 12, 2)], hip=[(td - 5, 0), (td - 1, .03), (td + 4, -.05, 'out'), (td + 12, 0)], head=[(a, (0, 0, -3)), (td, (0, -.01, -6), 'over'), (td + 12, (0, .02, 3))])
    s.arm = {-1: [(a, ('w', TH)), (td + 14, ('at', -.24, .34), 9)], 1: [(a, ('hip',)), (td + 14, ('at', .24, .34), 9)]}; s.far = [(-1, a, b)]; s.bake(a, b, cam.pos); sp = spyglass()
    hold(sp, a, b, lambda f: aim(s.HW[-1][f] + (s.HW[-1][f] - hit(f)).normalized() * .06 + Vector((0, -.03, 0)), hit(f) if f < td + 6 else hit(td).lerp(s.HW[-1][f] + Vector((.2, -.1, .4)), sm((f - td - 6) / 8.)))); cam.bake()


@seg('p04b', CUT, A1)
def p04b(a, b):
    """the thought: the moon slides over the sun above Africa, and one chair is waiting with his name on it"""
    africa(a, b, moon=[(a, -1.0), (T.at(3, 'sun'), 0.0), (b, 0.0)]); dirchair((.62, 1.3, hillz(.62, 1.3)), 'ME', -.25); tele(None, (-.55, 1.55, hillz(-.55, 1.55)), Vector((.10, .9, .75)))
    cam = Cam().shot(a, b, [(a, (.0, -3.2, .85), (0, 3, 1.95), 30), (T.at(3, 'and') - 2, (.0, -2.7, .85), (0, 3, 2.0), 30), (T.at(3, 'be'), (.34, -.75, .98), (.58, 1.4, 1.06), 34), (b, (.36, -.65, .98), (.58, 1.4, 1.06), 34)]); puffs(cam, a, b); cam.bake()
