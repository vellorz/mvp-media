from places import *
import rk
A0, CUT, A1 = T.line(2)[0] - 3, T.at(2, 'almost') - 4, T.line(3)[0] - 4


def loco():
    """little red engine with brass dome; front to -y"""
    ir = mats.flat('vk_iron', (.045, .055, .055), .5, .3)
    tr = empty('TRAIN'); rd = mats.flat('c_loco', (.56, .05, .04), .4); br = mats.flat('vk_brass', (.72, .40, .08), .28, .5); lathe([(0, 0), (.26, 0), (.28, .04), (.28, 1.0), (0, 1.0)], rd, (0, -.5, .50), (-math.pi / 2, 0, 0), tr, 20, 'boiler'); box((.60, .5, .85), rd, (0, .62, .22), par=tr, name='cab'); box((.70, .60, .08), ir, (0, .62, 1.07), par=tr); lathe([(.07, 0), (.07, .32), (.13, .46), (.10, .46), (0, .40)], ir, (0, -.28, .74), par=tr, seg=14, name='funnel'); lathe([(.09, 0), (.09, .12), (0, .19)], br, (0, .1, .76), par=tr, seg=14, name='dome'); box((.5, 1.7, .16), ir, (0, .1, .16), par=tr)
    for y in (-.35, .1, .55):
        for sx in (-1, 1): lathe([(.17, -.03), (.17, .03), (0, .03)], ir, (sx * .29, y, .20), (0, math.pi / 2, 0), tr, 16, 'wheel')
    box((.62, 1.2, .62), mats.flat('c_car', (.09, .22, .34), .5), (0, 1.75, .22), par=tr, name='car'); box((.68, 1.3, .07), ir, (0, 1.75, .84), par=tr)
    return tr


@seg('p03a', A0, CUT)
def p03a(a, b):
    """Paris closed in: a gunner grills his sausage under the noses of the city; the train pokes its nose out of the gate, sees the guns, backs in and the grate slams; the camera climbs over the field after the smell to the hungry faces on the wall"""
    import cityset; nt = T.at(2, 'trains'); up = nt + 16; F = cityset.W(0, .95, cityset.WH + .55); cityset.build(a, b, shots=[(a, (-1.25, -4.7, 1.28), (.62, 6.0, 2.30), 22), (up, (-1.10, -4.3, 1.34), (.62, 6.0, 2.35), 22), (up + 22, (-.35, 5.2, 4.25), tuple(F), 30), (b, (-.10, 6.2, 4.15), tuple(F), 30)])
    e = empty('RAILS', cityset.W(0, 0)); e.rotation_euler = (0, 0, cityset.ANG); P = rk.Pieces(3); [P.add((.86, .12, .06), (0, 3.2 - .30 * i, .03), bev=.012, jit=.012) for i in range(22)]; P.make('ties', rk.OAK(), e); [tube([(q * .27, 3.4, .10), (q * .27, -2.2, .10), (q * .27, -2.7, .10), (q * .30 + .10, -3.1, .30 + .15 * (q > 0)), (q * .30 + .26, -3.25, .62 + .15 * (q > 0))], .030, rk.IRON(), e, 'rail') for q in (-1, 1)]      # the line is torn up and bent in front of the guns
    t = loco(); t.parent = e; t.scale = (1.12,) * 3; bk = nt + 5; swing(t, a, b, lambda f: ((ring(f, bk, 7, 9, 6), 0, 0), (0, track([(a, 1.9), (nt - 5, -.55, 'out'), (bk, -.62), (bk + 7, 2.9, 'in')], f), .10))); st = envfx.steam('locosmoke', tuple(cityset.W(0, 1.2, 2.2)), .5, 1.2, 7, .12, (.25, .1), .10, .32, 4)
    g = [o for o in bpy.data.objects if o.name.startswith('portcullis')][0]; base = g.matrix_world.copy() if g.matrix_world != Matrix() else Matrix.LocRotScale(g.location, g.rotation_euler, g.scale); sl = bk + 6; hold(g, a, b, lambda f: Matrix.Translation((0, 0, .95 if f < sl else -.35 + .10 * abs(math.sin((f - sl) * .9)) * math.exp(-(f - sl) / 3.))) @ base, fist=False)


@seg('p03b', CUT, A1)
def p03b(a, b):
    """almost no food: what is left lies in a glass case like crown jewels: a turnip, a bitten slice, one pea under its own dome and a pie whose tail still moves; three hungry faces hang over it, the mouse on the shelf gives up"""
    foodshop(); cs = showcase(.98, .36, .27, (0, .86, .80)); tail = leftovers(cs); glints(cs, .98, .36, .27); lick = T.at(2, 'food'); cam = Cam().shot(a, b, [(a, (-.55, -1.55, 1.42), (.02, 1.1, 1.12), 34), (b - 12, (-.10, -.62, 1.36), (.0, 1.0, 1.05), 34), (b, (-.02, -.45, 1.30), (.02, 1.0, 1.02), 34)])
    for f in range(a, b, 2): tail.rotation_euler = (0, 0, .16 * math.sin((f - a) * .55) * (f > a + 8)); tail.keyframe_insert('rotation_euler', frame=f)
    for i, (n, h, bd, x, y, yw, fc, sz) in enumerate((('g1', 'soldier', 'soldier', -.50, 1.50, 45, [(a, 'stern'), (a + 12, 'side_eye'), (lick, 'tongue')], 1.0), ('g2', 'mum', 'mum', .56, 1.50, -45, [(a, 'starstruck'), (lick + 2, 'lick')], 1.02), ('g4', 'boyL', 'boyL', .06, 1.66, 0, [(a, 'hope'), (a + 16, 'surprise'), (lick, 'lick')], 1.0))):
        s = Actor(n, h, bd, size=sz); s.set(x=[(a, x)], y=[(a, y)], z=[(a, .20)], yaw=[(a, yw)], face=fc, lean=[(a, [2, -2, 0][i]), (a + 18, [9, -11, 3][i])], hip=[(f, .012 * math.sin(f * .25 + i * 2)) for f in range(a, b, 4)], head=[(a, (0, 0, 0)), (a + 20, [(.02, -.03, 8), (-.02, -.04, -9), (0, -.02, 2)][i])]); s.arm = {k: [(a, ('r', Vector((x + k * .20, 1.27, .815))))] for k in (1, -1)}
        if i == 0: s.arm = {-1: [(a, ('at', -.24, .22))], 1: [(a, ('r', Vector((-.36, 1.27, .815))))]}; s.far = [(1, a, b)]
        if i == 1: s.far = [(-1, a, b)]; s.arm = {1: [(a, ('r', Vector((x + .16, 1.27, .815))))], -1: [(a, ('r', Vector((x - .24, 1.27, .815))))]}
        if i == 2: s.arm = {1: [(a, ('r', Vector((x + .15, 1.27, .815))))], -1: [(a, ('at', -.11, .10)), (a + 20, ('at', -.09, .14), 8)]}
        s.bake(a, b, cam.pos)
        if i == 0: r = rifle(); hold(r, a, b, lambda f, s=s: Matrix.Translation(s.HW[-1][f] + Vector((0, -.03, 0))) @ Matrix.Rotation(math.radians(-6), 4, 'Y') @ Matrix.Translation((0, 0, -.55)))
    cam.bake()
