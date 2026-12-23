from places import *
A0, C1_, A1 = T.line(10)[0] - 4, T.at(10, 'so') - 4, T.line(11)[0] - 4
CR = T.at(10, 'crashed'); REST = ((0, 11, 0), (-.38, 1.35, .07))


SMO = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0.0, min(1.0, u)))


@seg('p08a', A0, C1_)
def p08a(a, b):
    """the wind has them: land runs out below, the ocean comes, the flying book goes overboard"""
    daysky(.75); farland(-34, sea_x=30); V = .16; mv = lambda f: V * (f - a); B = empty('BAL', (0, 0, 0)); basket(B); balloon(B, cols=(C1, C2)); sandbags(B); oc = T.at(10, 'straight'); swing(B, a, b, lambda f: ((2 * math.sin(f / 7.), 9 + 4 * math.sin(f / 8.), 0), (mv(f), 1.2, .05 * math.sin(f / 6.))))
    for i, (x, y, z, s_) in enumerate(((-6, 40, 5, 9), (16, 60, 9, 14), (34, 50, 3, 10), (5, 90, 17, 18))): cloud((x, y, z), s_, 70 + i)
    cam = Cam().shot(a, b, [(a, (-1.05, -1.65, 1.62), (.00, 1.2, .98), 33), (b, (-1.05 + mv(b), -1.30, 1.66), (.08 + mv(b), 1.2, .98), 33, 'lin')]); r = inbasket(B)
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26); s.rel = r; s.set(x=[(a, -.27)], z=[(a, .05)], yaw=[(a, 45)], face=[(a, 'happy'), (oc + 2, 'stunned'), (oc + 13, 'panic')], lean=[(a, 7), (oc + 2, 9), (oc + 12, -13, 'over'), (b, -11)], hip=[(oc, 0), (oc + 5, .03), (oc + 12, -.03)], head=[(a, (0, 0, 4)), (oc + 12, (-.01, 0, -7))]); s.arm = {1: [(a, ('at', .20, .10)), (oc + 9, ('at', .26, .30), 7)], -1: [(a, ('w', lambda f: bmat(B, f) @ Vector((-.50, -.31, .98))))]}; s.bake(a, b, cam.pos)
    m = Actor('mat', 'extra2', 'extra2'); m.hat('matelot', .47, .285); m.rel = r; m.set(x=[(a, .30)], y=[(a, .04)], z=[(a, .05)], yaw=[(a, 0), (oc + 5, 45)], face=[(a, 'skeptical'), (oc, 'surprise'), (oc + 8, 'terrified')], lean=[(a, 5), (oc + 4, 12), (oc + 13, -9, 'over')], hip=[(oc, 0), (oc + 13, -.05)]); m.arm = {1: [(a, ('at', .088, .20)), (oc + 2, ('at', .34, .38), 3), (oc + 13, ('at', .22, .46), 7)], -1: [(a, ('at', -.088, .20)), (oc + 2, ('at', -.33, .36), 3), (oc + 13, ('at', -.22, .46), 7)]}; m.bake(a, b, cam.pos); fly = oc - 1
    BK = pic('book', .24, .32); [grip(m, q, a, fly, BK, .15) for q in (1, -1)]; hold(BK, a, b, lambda f: Matrix.Translation((m.HW[1][f].lerp(m.HW[-1][f], .5) + Vector((0, -.12, .03))) if f < fly else m.HW[1][fly].lerp(m.HW[-1][fly], .5) + Vector((V * (f - fly) + .075 * (f - fly), -.12 - .03 * (f - fly), .03 + .055 * (f - fly) - .0042 * (f - fly) ** 2))) @ Matrix.Rotation(math.radians((f - fly) * 17 if f > fly else 4 * math.sin(f)), 4, 'Y'), fist=False); cam.bake()


@seg('p08b', C1_, A1)
def p08b(a, b):
    """down into the field: basket bounces, the sailor goes head first into the haystack, his cap lands last"""
    hay = crashsite(); B = empty('BAL', (0, 0, 0)); basket(B); balloon(B, cols=(C1, C2)); sandbags(B); im = CR; X, Y, Z = REST[1]
    def mo(f):
        u = min(1, max(0, (f - a) / float(im - a))); h = 1.9 * (1 - u ** 1.6) if f < im else .22 * abs(math.sin((f - im) * .28)) * math.exp(-(f - im) / 7.); return ((0, -16 + 6 * u if f < im else REST[0][1] + 24 * math.exp(-(f - im) / 6.) * math.cos((f - im) * .42), 0), (-1.55 + (X + 1.37) * u if f < im else X - .18 * math.exp(-(f - im) / 5.), Y, Z + h))
    swing(B, a, b, mo); cam = Cam().shot(a, b, [(a, (-.35, -3.5, .85), (-.35, 1.4, 1.35), 32), (im, (.10, -3.2, .72), (.10, 1.4, .82), 33), (b, (.14, -2.7, .74), (.14, 1.4, .78), 33)]); cam.kick = [(im, .05)]; r = inbasket(B)
    s = Actor('sci', 'crowd1', 'extra3'); s.hat('tophat_hole', .62, .26); s.rel = r; s.set(x=[(a, -.27)], z=[(a, .05)], yaw=[(a, 45)], face=[(a, 'terrified'), (im - 5, 'squeeze'), (im + 7, 'dazed')], hip=[(a, -.04), (im - 3, -.14), (im + 3, -.24, 'out'), (im + 13, -.06, 'over')], lean=[(a, -10), (im, 10), (im + 9, -5, 'over')]); s.arm = {k: [(a, ('at', k * .22, .50)), (im + 10, ('at', k * .22, .04), 9)] for k in (1, -1)}; s.bake(a, b, cam.pos)
    m = Actor('mat', 'extra2', 'extra2'); m.hat('matelot', .47, .285, frames=[(a, im)]); go = im + 13; m.rel = r
    Q0 = r(im) @ Vector((.30, .04, .70)); Q1 = Vector((1.0, 1.50, .66)); tn = lambda f: 180 * SMO((f - im) / 9.5); foot = lambda f: (lambda u: Q0.lerp(Q1, u) + Vector((0, 0, .62 * 4 * u * (1 - u))) - Matrix.Rotation(math.radians(tn(f)), 3, 'Y') @ Vector((0, 0, .65)))((f - im) / float(go - im)); loc = lambda f: Vector((.30, .04, .05)) if f <= im else r(f).inverted() @ foot(f)
    m.set(turn=[(f, tn(f) if f > im else 0) for f in range(a, go)], x=[(f, loc(f).x) for f in range(a, go)], y=[(f, loc(f).y) for f in range(a, go)], z=[(f, loc(f).z) for f in range(a, go)], yaw=[(a, 45)], face=[(a, 'panic'), (im - 4, 'shout')], hip=[(a, -.04), (im - 2, -.14), (im + 3, 0)], lean=[(a, 5), (im, 14), (im + 6, 0)]); m.arm = {k: [(a, ('at', k * .20, .50)), (im + 1, ('at', k * .26, .66), 4)] for k in (1, -1)}; m.bake(a, go, cam.pos); hatlegs((1.0, 1.56, .99), a, b, go, on=set(range(go, b)))
    hold(hay, a, b, lambda f: Matrix.Translation((.95, 1.75, 0)) @ Matrix.Diagonal((1 + .5 * ring(f, im + 8, .3, 12, 6), 1, 1 - ring(f, im + 8, .3, 12, 6), 1))); straws((.95, 1.5, .8), im + 8, a, b, 60); straws((-.35, 1.0, .02), im, a, b, 22, 5)
    H = os.path.join(KITS[0], 'hats', 'matelot.png'); im_ = bpy.data.images.load(H, check_existing=True); w = .47; h = w * im_.size[1] / im_.size[0]; c = quad('CAP', w, h, cardmat(H, 0.0, 1.0, (0, 0, w * .5, h * .7)), coll('CAST')); p0 = m.HM[im] .translation + Vector((0, -.02, .35)); p1 = Vector((.97, 1.30, 1.28)); n = max(6, min(20, b - im - 6)); land_ = im + n
    hold(c, a, b, lambda f: (lambda u: Matrix.Translation(p0.lerp(Vector((.62, 1.30, .80)), u) + Vector((0, 0, 1.0 * 4 * u * (1 - u) * .7))) @ Matrix.Rotation(math.radians(360 * u - 14 * u), 4, 'Y'))(min(1, max(0, (f - im) / float(n))))); show(c, set(range(im, b)), a, b); cam.bake()
