from places import *
import rk, food
from rk import Pieces, paint
A0, C1_, C2_, A1 = T.line(17)[0] - 4, T.line(18)[0] - 4, T.line(19)[0] - 4, 1980
CR_ = T.at(17, 'crosses') - 6


AF = [(-.35, .92), (.10, 1.0), (.42, .84), (.62, .80), (.78, .42), (1.0, .34), (.80, .02), (.62, -.20), (.66, -.46), (.44, -.72), (.24, -1.0), (.06, -1.02), (-.08, -.62), (-.02, -.28), (-.18, .06), (-.42, .08), (-.72, .10), (-.92, .34), (-.84, .60), (-.60, .84)]


def afmap(loc, s=.40, rx=0.0):
    """a paper map with Africa cut out in card, a red dotted line right across"""
    e = empty('MAP', loc); e.rotation_euler = (rx, 0, 0); box((s * 2.5, .006, s * 2.5), mats.flat('m_sea', (.42, .60, .66), .8), par=e, bev=0, base=False); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x * s, -.004, z * s)) for x, z in AF]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v, 'co', v.co + Vector((0, -.010, 0))) for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]; obj('africa', bm, mats.flat('m_land', (.80, .60, .26), .8), par=e); return e


def toy(par=None):
    """a model balloon, .42 high, basket floor at the origin"""
    e = empty('TOY', par=par); lathe([(.028, .13), (.07, .19), (.125, .27), (.13, .32), (.10, .39), (.05, .425), (0, .43)], stripes('toy_g', ((.80, .56, .12), (.06, .28, .30)), 14), par=e, seg=40, name='toyenv', smooth=80); box((.062, .05, .045), wicker(), par=e, bev=.006)
    for sx in (-1, 1):
        for sy in (-1, 1): tube([(sx * .028, sy * .022, .045), (sx * .03, sy * .03, .15)], .0022, mats.flat('vk_net', (.24, .16, .08), .9), e, 'tr', order=2)
    return e


WR = dict(head='crowd4', body='navy')


def NIB(f):      # along the line in 11 frames, lifted back to the next one in 7
    q = (f * .9) % 17; n = int(f * .9 / 17); u = min(1, q / 10.); w = sm((q - 10) / 7.); r = n % 3; r1 = (n + 1) % 3
    return Vector((.04 + .13 * (u - w), .83 - .018 * (r + (r1 - r) * w), .684 + .006 * abs(math.sin(f * 1.5)) + .03 * math.sin(math.pi * w)))      # the nib runs along the lines and jumps back


def goose():
    """a goose quill, nib at the origin, 44 cm along +z"""
    e = empty('QUILL'); wh = paint('featherw', (.90, .87, .78), 'cloth', src='obj'); tube([(0, 0, 0), (0, 0, .12), (.012, 0, .30), (.05, 0, .44)], .006, wh, e, 'shaft'); lathe([(0, 0), (.004, .012), (.006, .03)], mats.flat('ink', (.01, .01, .01)), par=e, seg=8, name='nib'); bm = bmesh.new(); bm.faces.new([bm.verts.new((x, -.002, z)) for x, z in ((.002, .13), (.045, .17), (.062, .27), (.088, .38), (.066, .47), (.030, .42), (-.012, .32), (-.022, .22))]); obj('vane', bm, wh, par=e); [tube([(.004 + .0055 * k, -.004, .17 + .028 * k), (.035 + .005 * k, -.004, .20 + .028 * k)], .0018, mats.flat('b_note', (.55, .50, .42), .9), e, 'barb', order=2) for k in range(9)]; return e


def quill(s, a, b, g):
    """in his fist, the nib on the paper while he writes; at the idea it goes up with the arm"""
    e = goose()
    def Q(f): h = s.HW[1][f]; p = NIB(f) if f < g else NIB(g).lerp(h + Vector((-.03, -.02, -.09)), sm((f - g) / 3.)); return aim(p, h + (h - p) * .5 + Vector((.02, 0, .02)), 1.57 * (1 - sm((f - g + 1) / 4.)))
    hold(e, a, b, Q, fist=False); grip(s, 1, a, b, e, .06)


@seg('p14a', A0, CR_)
def p14a(a, b):
    """the writer at his desk, pen flying, pages everywhere, then the idea hits"""
    study(); g = T.at(17, 'told') - 2; cam = Cam().shot(a, b, [(a, (.62, -.95, 1.74), (.10, 1.2, .90), 33), (g - 2, (.42, -.50, 1.66), (.09, 1.2, .90), 33), (g + 8, (.16, -.74, 1.22), (.04, 1.4, 1.08), 33), (b, (.12, -.22, 1.22), (.03, 1.4, 1.08), 33)]); s = Actor('wri', **WR); s.set(x=[(a, 0)], y=[(a, 1.42)], z=[(a, .06)], yaw=[(a, 0)], face=[(a, 'look_down'), (a + 22, 'determined'), (a + 36, 'look_down'), (g, 'starstruck'), (g + 13, 'manic_grin')], lean=[(f, 7 + 2 * math.sin(f * .5)) for f in range(a, g)] + [(g + 5, -4, 'over'), (b, 0)], hip=[(a, -.10), (g, -.10), (g + 5, .05, 'over'), (g + 12, 0)], head=[(a, (.02, -.05, 9)), (g - 1, (.02, -.05, 7)), (g + 5, (0, .01, -4), 'over')]); PN = ('r', lambda f: NIB(f) + Vector((.060, -.03, .080))); PG_ = ('r', Vector((-.045, .86, .70))); s.arm = {1: [(a, PN), (g - 1, PN), (g + 5, ('at', .26, .60), 5)], -1: [(a, PG_), (g, PG_), (g + 2, ('r', Vector((-.10, .84, .72))), 2), (g + 9, ('at', -.27, .40), 7)]}; s.bake(a, b, cam.pos)
    pp = mats.flat('w_pp', (.86, .82, .70), .9); R = random.Random(5); [box((.21, .28, .004), pp, (x, y, .672 + .004 * i), (0, 0, r), bev=0, name='page') for i, (x, y, r) in enumerate(((.50, .74, .5), (-.40, .85, .4), (-.62, .95, -.3), (-.60, .92, .15)))]; box((.36, .30, .005), pp, (.08, .85, .674), bev=0, name='sheet'); ik = mats.flat('ink', (.01, .01, .01)); [box((.27 - .07 * (i % 4 == 2), .005, .002), ik, (.08 - .035 * (i % 4 == 2), .965 - .027 * i, .6795), bev=0, name='line') for i in range(5)]
    LAND = {0: (-.34, .80, .3), 3: (.40, .74, -.5), 5: (-.13, .88, .5)}
    for i in range(7):      # they lie on the desk; the idea blows them up; three come down on the desk and stay, the others sail off over its front edge
        o = box((.19, .26, .004), pp, bev=0, name='flypage'); t0 = g + 2 + i // 2; p0 = Vector((-.50 + .040 * i, .86, .690 + .005 * i)); vz, gz_ = .030 + .004 * (i % 3), .00125; L = LAND.get(i); F0 = {0: .676, 3: .690, 5: .676}.get(i, .69); tl = (vz + math.sqrt(vz * vz + 4 * gz_ * (p0.z - F0))) / (2 * gz_); spin = (1 if i % 2 else -1)
        def PG(f, i=i, t0=t0, p0=p0, vz=vz, L=L, tl=tl, spin=spin):
            t = max(0, f - t0); u = min(1, t / tl); z = p0.z + vz * t - gz_ * t * t
            if L: t = min(t, tl); z = p0.z + vz * t - gz_ * t * t; x, y = p0.x + (L[0] - p0.x) * u, p0.y + (L[1] - p0.y) * u - .10 * math.sin(math.pi * u); an = 2 * math.pi * sm(u) * spin; rz = L[2] * u; sw = .5 * math.sin(math.pi * u)
            else: x, y = p0.x + (.034 if i >= 3 else -.034) * t, p0.y - .016 * t; an = .15 * t * spin; rz = .05 * t; sw = .4 * math.sin(min(1.5, t * .1))
            return Matrix.Translation((x + .05 * math.sin(t * .2 + i) * (1 - u if L else 1) - (.05 * math.sin(i) if not L else .05 * math.sin(i) * (1 - u)), y, z)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(an, 4, 'X') @ Matrix.Rotation(sw, 4, 'Y')
        hold(o, a, b, PG)
    quill(s, a, b, g); m = afmap((.70, 1.22, .92), .20, -.20); cam.bake()


@seg('p14b', CR_, C1_)
def p14b(a, b):
    """inside his story: the doctor stands in the basket of the green and gold balloon, one hand on the rim, his map in the other, and crosses Africa; the writer's own giant quill dots the route on the ground right in front of him"""
    africa(a, b, moon=[(a, -3.0)]); [bpy.data.objects.remove(o_) for o_ in list(bpy.data.objects) if o_.type == 'MESH' and o_.name.split('.')[0] in ('sun', 'moon', 'halo')]; X = lambda f: -1.25 + 1.75 * sm((f - a + 6) / float(b - a + 12)); Zt = lambda f: 1.62 + .10 * math.sin((f - a) * .13); B = empty('BAL', (0, 0, 0)); basket(B, 1.0, .64, .46); balloon(B, 1.42, 3.80, cols=((.86, .62, .14), (.05, .30, .27)), w=1.0, d=.64, h=.46); swing(B, a, b, lambda f: ((0, 5 * math.sin((f - a) * .16) + 3, 0), (X(f), 2.6, Zt(f))))
    af = T.at(17, 'africa'); cam = Cam().shot(a, b, [(a, (-1.55, -2.9, 1.75), (-1.0, 2.6, 2.55), 27), (b, (.40, -2.25, 1.64), (.55, 2.6, 2.45), 27)]); s = Actor('doc', 'extra1', 'olive', size=.95); s.rel = inbasket(B); s.nolegs = [(a, b)]; s.set(x=[(a, -.06)], z=[(a, -.17)], yaw=[(a, 45)], face=[(a, 'fired_up'), (af, 'look_down'), (T.at(17, 'balloon') - 2, 'beam_open')], lean=[(a, 7), (af, 14), (b - 6, 3)], hip=[(f, .012 * math.sin(f * .3)) for f in range(a, b, 3)], head=[(a, (0, 0, -3)), (af, (.02, -.02, 9)), (b - 4, (0, 0, -3))])
    s.arm = {1: [(a, ('w', lambda f: bmat(B, f) @ Vector((.30, -.335, .475))))], -1: [(a, ('at', -.20, .34)), (af - 2, ('at', -.22, .24), 7)]}; s.far = [(1, a, b)]; s.bake(a, b, cam.pos); grip(s, 1, a, b, 'basket_rim', .10)
    e = empty('SHEET'); m_ = afmap((0, 0, 0), .115); m_.parent = e; hold(e, a, b, lambda f: Matrix.Translation(s.HW[-1][f] + Vector((-.04, -.03, .10))) @ Matrix.Rotation(math.radians(-10 + 4 * math.sin(f * .4)), 4, 'Y'), fist=False); grip(s, -1, a, b, e, .07)
    rd = mats.flat('vk_redp', (.60, .07, .04), .4); PX = lambda i: -2.6 + .26 * i; PEN = lambda f: X(f) + .95; GY = 2.05
    for i in range(20): x = PX(i); o = lathe([(0, .026), (.050, .022), (.062, .010), (.062, 0)], rd, (x, GY, hillz(x, GY) + .004), seg=20, name='routedot'); f0 = next((f for f in range(a - 30, b) if PEN(f) >= x), b + 1); show(o, set(range(max(a, f0), b)), a, b)
    q = empty('GIANTQUILL'); wh = paint('featherw', (.90, .87, .78), 'cloth', src='obj'); tube([(0, 0, .1), (0, 0, 1.2), (.12, 0, 2.6), (.45, 0, 3.9)], .035, wh, q, 'shaft'); lathe([(0, 0), (.022, .06), (.038, .20), (.036, .30)], mats.flat('ink', (.01, .01, .01)), par=q, seg=12, name='nib'); bm = bmesh.new(); bm.faces.new([bm.verts.new((x, -.01, z)) for x, z in ((.0, 1.1), (.34, 1.4), (.50, 2.3), (.74, 3.3), (.60, 4.2), (.26, 3.7), (-.10, 2.8), (-.20, 1.9))]); obj('vane', bm, wh, par=q); [tube([(.03 + .035 * k, -.02, 1.35 + .19 * k), (.26 + .038 * k, -.02, 1.6 + .19 * k)], .010, mats.flat('b_note', (.55, .50, .42), .9), q, 'barb', order=2) for k in range(12)]
    def QM(f): i = int((PEN(f) + 2.6) / .26); u = (PEN(f) + 2.6) / .26 - i; w = min(1, max(0, (u - .25) / .6)); x = PX(i) + .26 * sm(w); return Matrix.Translation((x, GY, hillz(x, GY) + .03 + .16 * math.sin(math.pi * w))) @ Matrix.Rotation(math.radians(16 + 3 * math.sin(f * .5)), 4, 'Y')
    hold(q, a, b, QM, fist=False); cam.bake()


@seg('p14c', C1_, A1)
def p14c(a, b):
    """he slams the finished book on the desk: 1863; then he is famous: fans push books at him from all sides, his pen cannot keep up; a flash goes off"""
    study(); hit = T.at(18, 'seven') - 1; c = C2_; fl = [C2_ + 34, C2_ + 44]; cam = Cam().shot(a, b, [(a, (-.02, -1.35, 1.22), (.0, 1.4, 1.08), 34), (hit, (.0, -1.05, 1.18), (.0, 1.4, 1.04), 34), (C2_ + 1, (.0, -.95, 1.18), (.0, 1.4, 1.03), 34), (C2_ + 17, (.05, -2.3, 1.10), (.0, 1.3, 1.00), 33), (b, (.0, -1.8, 1.10), (.0, 1.3, 1.02), 33)]); s = Actor('wri', **WR); s.set(x=[(a, 0)], y=[(a, 1.35)], z=[(a, .10)], yaw=[(a, 0)], face=[(a, 'proud'), (hit, 'smug_grin'), (hit + 14, 'wink_grin'), (c + 6, 'surprise'), (c + 16, 'beam_open'), (C2_ + 27, 'smug_laugh'), (fl[0], 'cool_shades')], lean=[(a, -3), (hit, 3), (hit + 10, -2)] + [(f, 4 * math.sin((f - c - 10) * .3)) for f in range(c + 10, b)], hip=[(a, .02), (hit - 4, .05), (hit, -.05, 'in'), (hit + 7, 0, 'over'), (fl[0], 0), (fl[0] + 5, .04, 'over')]); s.arm = {1: [(a, ('at', .13, .06)), (hit - 6, ('at', .13, .15), 6), (hit, ('at', .13, .0), 4), (c + 8, ('at', .25, .06), 6)] + [(f, ('at', .20 + .05 * math.sin(f * .9), .16 + .02 * math.cos(f * 1.8)), 5 if f == c + 10 else 2) for f in range(c + 10, fl[0], 2)] + [(fl[0] + 1, ('at', .25, .66), 5)], -1: [(a, ('at', -.13, .06)), (hit - 6, ('at', -.13, .15), 6), (hit, ('at', -.11, -.05), 4), (c + 8, ('at', -.25, .06), 6), (fl[0] + 1, ('hip',), 6)]}; s.bake(a, b, cam.pos); HX = {f: (s.HW[1][min(f, c + 1)] + s.HW[-1][min(f, c + 1)]) * .5 for f in range(a, b)}
    bk = pic('verne', .255, .34); back = box((.247, .05, .333), mats.flat('w_cov', (.03, .10, .11), .6), base=False, name='bookblock')
    def BM(f):
        _ = (s.HW[1][f], s.HW[-1][f]) if f < c + 11 else 0; p = HX[f].copy(); p.x += .055 + .055 * (1 - sm((f - c - 1) / 6.)); p.y = min(p.y, .98) - .05; p.z = max(p.z + .04, .845); u = sm((f - c - 3) / 7.); p = p.lerp(Vector((0, .92, .70)), u); return Matrix.Translation(p) @ Matrix.Rotation(math.radians(-8 - 82 * u), 4, 'X')
    hold(bk, a, b, BM, fist=.5); hold(back, a, b, lambda f: BM(f) @ Matrix.Translation((0, .03, 0)))
    for i, (n, h, bd, x, y, k, sz) in enumerate((('g1', 'mum', 'rose', -.64, .42, 1, .97), ('g2', 'crowd3', 'red', .66, .40, -1, 1.0), ('g3', 'boyL', 'boyL', -.36, .12, 1, .72), ('g4', 'gran', 'plum', .40, .10, -1, .74))):
        o = Actor(n, h, bd, size=sz); o.set(x=[(a, x - k * .72), (c + 2, x - k * .72), (c + 18 + 2 * i, x, 'lin')], y=[(a, y)], yaw=[(a, 45 * k)], face=[(a, ('beam_open', 'starstruck', 'open_smile', 'happy')[i])], hip=[(f, .045 * abs(math.sin(f * .33 + i * 1.3))) for f in range(a, b)], lean=[(a, 9 * k), (b, 6 * k)]); o.walk(c + 2, c + 18 + 2 * i, 4, 1); o.arm = {k: [(f, ('at', k * .27, (.44 if j % 2 else .36)), 6) for j, f in enumerate(range(a, b, 8))], -k: [(a, ('at', k * .16, .30))] if sz > .9 else [(a, ('hang',))]}; o.arm[k] = o.arm[k] if sz > .9 else [(f, ('at', k * (.20 if j % 2 else .24), .24), 6) for j, f in enumerate(range(a, b, 10))]; o.far = [(k, a, b)]; o.bake(a, b, cam.pos); bk = pic('verne', .17, .227); bb = box((.165, .03, .222), mats.flat('w_cov', (.03, .10, .11), .6), base=False); M = lambda f, o=o, k=k: Matrix.Translation(o.HW[k][f] + Vector((k * .03, -.035, .07))) @ Matrix.Rotation(math.radians(8 * k), 4, 'Y'); hold(bk, a, b, M, fist=False); hold(bb, a, b, lambda f, M=M: M(f) @ Matrix.Translation((0, .018, 0)), fist=False); grip(o, k, a, b, bk, .07)
    l = bpy.data.lights.new('flash', 'POINT'); o = link(bpy.data.objects.new('flash', l)); o.location = (.2, -1.2, 1.7); l.shadow_soft_size = .15
    for f in range(a, b): l.energy = 130 * sum(math.exp(-(f - q) / 1.6) for q in fl if f >= q); l.keyframe_insert('energy', frame=f)
    cam.bake()
