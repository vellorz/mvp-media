"""settings.py: the big places with depth: near houses at an angle, something to look at in the middle, a landmark, hills and a painted sky behind.
vienna(...) old town street and square, any hour; paris_yard(...) launch yard of the station with the besieged roofs behind."""
from places import *
import rk, food, numpy as np
from rk import Pieces, paint
_H = {}


CHALK = [False]      # the chalk hopscotch reads as a wire object from a low lens: off


def houses(night=False, kind='wien'):
    P = (('w1', 2.5, 2.0, 3, (.80, .62, .34), (.07, .20, .16), (.33, .115, .06)), ('w2', 2.2, 2.0, 4, (.74, .52, .42), (.26, .10, .05), (.30, .105, .055)), ('w3', 2.9, 2.0, 3, (.62, .66, .50), (.52, .48, .36), (.16, .17, .20)), ('w4', 2.3, 2.0, 3, (.82, .76, .62), (.10, .16, .30), (.36, .13, .07)), ('w5', 2.6, 2.0, 4, (.66, .60, .66), (.34, .05, .05), (.17, .18, .22))) if kind == 'wien' else (('p1', 2.5, 1.9, 4, (.68, .58, .43), (.30, .33, .33), (.12, .15, .22)), ('p2', 2.2, 1.9, 4, (.74, .65, .50), (.10, .18, .22), (.11, .14, .21)), ('p3', 2.9, 1.9, 3, (.60, .50, .38), (.34, .30, .22), (.13, .16, .23)))
    return [rk.housemesh(k + ('n' if night else ''), w, d, f, c, s, r, i + 3, lit=.42 if night else .04, door=(i + 1) % 3, fh=1.05) for i, (k, w, d, f, c, s, r) in enumerate(P)]


def hangsign(p, rz, kind, par=None):
    """wrought-iron arm with a big wooden (or bread) shop sign, seen edge-on to the wall"""
    e = empty('SHOPSIGN', p, par); e.rotation_euler = (0, 0, rz); ir = rk.IRON(); tube([(0, 0, .16), (0, -.62, .16)], .014, ir, e, order=2); tube([(0, 0, -.10), (0, -.22, -.02), (0, -.40, .16)], .010, ir, e); tube([(0, -.62, .16), (0, -.70, .18), (0, -.70, .25), (0, -.64, .24)], .010, ir, e); [tube([(0, y, .16), (0, y, .02)], .005, ir, e, order=2) for y in (-.18, -.54)]
    if kind == 'pretzel':
        m = food.P_('crustsign', (.50, .20, .045), light=(.86, .52, .18), dark=(.22, .07, .015), rough=.35); K = [(.0, .0), (.10, .10), (.20, .06), (.21, -.08), (.10, -.18), (-.02, -.10), (-.10, .10)]; L = [(0, -.36 + x, -.20 + z) for x, z in K]; R_ = [(0, -.36 - x, -.20 + z) for x, z in K]; tube(L, .035, m, e, 'pz', order=3); tube(R_, .035, m, e, 'pz', order=3)
    elif kind == 'boot':
        m = paint('bootsign', (.24, .09, .035), 'wood', src='obj', rough=.4); bm = bmesh.new(); O = [(-.13, 0), (.07, 0), (.06, -.22), (.10, -.28), (.24, -.33), (.25, -.41), (-.03, -.41), (-.04, -.37), (-.13, -.37)]; f = bm.faces.new([bm.verts.new((-.035, -.40 - y, z)) for y, z in O]); x = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(.07, 0, 0), verts=[v for v in x['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj('boot', bm, m, par=e, bev=.014, smooth=40)
    else:
        lathe([(0, -.03), (.21, -.03), (.22, 0), (.21, .03), (0, .03)], paint('roundsign', (.10, .22, .30), 'wood', src='obj'), (0, -.36, -.22), (0, math.pi / 2, 0), e, 32, 'disc'); [tube([(q * .036, -.36 + .20 * math.cos(t), -.22 + .20 * math.sin(t)) for t in (6.283 * k / 24 for k in range(24))], .010, rk.BRASS(), e, closed=True) for q in (-1, 1)]; [lathe([(.06, -.13), (.075, -.02), (.065, .10), (.068, .11), (.05, .11), (0, .10)], rk.BRASS(), (q * .045, -.36, -.22), par=e, seg=20, name='mug') for q in (-1, 1)]
    return e


def cart(loc, rz=0.0, s=1.0):
    """two-wheeled handcart full of cabbages and carrots"""
    e = empty('CART', loc); e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; P = Pieces(3); [P.add((1.0, .11, .03), (0, i * .118 - .235, .40), bev=.006, jit=.002) for i in range(5)]; [P.add((1.02, .03, .10), (0, q * .30, .47 + .11 * k), bev=.006) for q in (-1, 1) for k in (0, 1)]; [P.add((.03, .60, .10), (q * .50, 0, .47 + .11 * k), bev=.006, axis=1) for q in (-1, 1) for k in (0, 1)]; [P.add((.045, .045, .30), (a * .47, b * .33, .50), bev=.008, axis=2) for a in (-1, 1) for b in (-1, 1)]; [P.add((.90, .045, .05), Matrix.Translation((.86, q * .24, .36)) @ Matrix.Rotation(.12, 4, 'Y'), bev=.012) for q in (-1, 1)]; P.add((.05, .56, .05), (1.28, 0, .30), bev=.014, axis=1); P.add((.05, .05, .30), (.52, 0, .20), bev=.01, axis=2); P.make('cartwood', rk.OAK(), e); tube([(-.05, -.40, .30), (-.05, .40, .30)], .022, rk.IRON(), e, order=2); [rk.wheel(.30, 8, e, (-.05, q * .38, .30), width=.045) for q in (-1, 1)]
    R = random.Random(2); g = food.P_('cabg', (.24, .42, .10), light=(.58, .72, .32), dark=(.08, .20, .03)); c = food.P_('carro', (.80, .27, .03), light=(.98, .50, .12)); [food.blob(R.uniform(.075, .10), g, (R.uniform(-.40, .40), R.uniform(-.20, .20), .52 + .10 * (i > 9)), (1, 1, .86), e, bump=.09) for i in range(15)]; [lathe([(0, -.10), (.012, -.04), (.026, .06), (.02, .08), (0, .085)], c, (R.uniform(-.35, .35), R.uniform(-.2, .2), .68), (R.uniform(1.2, 1.9), 0, R.uniform(0, 6)), e, 10, 'carrot', 60) for _ in range(10)]; return e


def pump(loc, rz=0.0):
    """town pump: stone post with iron spout and handle, trough with water"""
    e = empty('PUMP', loc); e.rotation_euler = (0, 0, rz); st = paint('pumpst', (.56, .52, .44), 'stone'); P = Pieces(4); [P.add((.34 - .02 * i, .34 - .02 * i, .26), (0, 0, .13 + .262 * i), bev=.012, jit=.003) for i in range(5)]; P.add((.44, .44, .10), (0, 0, 1.36), bev=.02); P.add((.30, .30, .16), (0, 0, 1.48), bev=.05, taper=.4); [P.add((.90, .10, .30), (0, q * .26 - .52, .17), bev=.014) for q in (-1, 1)]; [P.add((.10, .44, .30), (q * .42, -.52, .17), bev=.014, axis=1) for q in (-1, 1)]; P.make('pump', st, e); box((.74, .42, .02), mats.water('pumpw', (.05, .20, .24)), (0, -.52, .24), par=e, bev=0); tube([(0, -.12, .86), (0, -.34, .86), (0, -.44, .74)], .028, rk.IRON(), e); tube([(.17, 0, 1.12), (.40, 0, 1.18), (.46, 0, .72)], .016, rk.IRON(), e); return e


def laundry(p, q, seed=1, a=None, b=None):
    """washing line with shirts, socks, a pair of long underpants; moves in the wind"""
    p, q = Vector(p), Vector(q); d = q - p; n = 16; sag = lambda u: p.lerp(q, u) - Vector((0, 0, .22 * 4 * u * (1 - u))); tube([sag(i / n) for i in range(n + 1)], .008, mats.flat('vk_net', (.24, .16, .08), .9), None, 'line'); R = random.Random(seed); az = math.atan2(d.y, d.x)
    SH = {'shirt': [(-.20, 0), (.20, 0), (.34, -.16), (.25, -.24), (.17, -.16), (.18, -.52), (-.18, -.52), (-.17, -.16), (-.25, -.24), (-.34, -.16)], 'pants': [(-.16, 0), (.16, 0), (.21, -.58), (.07, -.60), (0, -.20), (-.07, -.60), (-.21, -.58)], 'sock': [(-.05, 0), (.05, 0), (.055, -.20), (.16, -.24), (.16, -.31), (-.03, -.31), (-.05, -.24)], 'towel': [(-.20, 0), (.20, 0), (.20, -.46), (-.20, -.46)]}; C = ((.86, .82, .74), (.66, .20, .16), (.80, .74, .62), (.24, .38, .52), (.84, .66, .30)); u = .10
    for i, k in enumerate(('shirt', 'sock', 'sock', 'pants', 'towel', 'shirt', 'sock', 'pants') * 2):
        if u > .92: break
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in SH[k]]); x_ = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .02, 0), verts=[v for v in x_['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = obj('wash', bm, paint('wash%d' % (i % 5), C[i % 5], 'cloth', src='obj'), sag(u), par=None, bev=.006); o.rotation_euler = (R.uniform(-.1, .25), R.uniform(-.05, .05), az); u += (.62 if k in ('shirt', 'towel') else .50 if k == 'pants' else .24) / d.length


def tubtree(loc, s=1.0, seed=1):
    e = empty('TUB', loc); lathe([(.15, 0), (.19, .26), (.17, .26), (.16, .22), (0, .22)], paint('tubw', (.36, .18, .07), 'wood', src='obj'), par=e, seg=20); [lathe([(r, z), (r + .008, z + .015), (r, z + .03)], rk.IRON(), par=e, seg=20) for r, z in ((.163, .05), (.184, .18))]; lathe([(.026, .2), (.020, .62)], rk.OAKR(), par=e, seg=10); e.scale = (s,) * 3; b = rick_tree.bush('tubleaf%d' % seed, (loc[0], loc[1], loc[2] + .52 * s), .52 * s, .52 * s, 5, 24, .05, seed); return e


def vienna(y=2.6, seed=0, night=False, ang=.40, gap=.45, side=None, church_=True, signs=True, props=True, row2=6.4, far=True):
    """near row of houses running away from the lens at an angle, then a crossing with a pump and trees, a second row facing it, the church tower and hills"""
    m = side or (1 if seed % 2 else -1); H = houses(night); t = ang; U = Vector((m * math.cos(t), math.sin(t), 0)); B = Vector((-m * math.sin(t), math.cos(t), 0)); O = Vector((0, y, 0)); rz = m * t; s = gap; i = seed; S = 1.34; W = (2.5, 2.2, 2.9, 2.3, 2.6)
    while s > -7.5: w = W[i % 5] * S + .03; c = O + U * (s - w / 2) + B * (1.0 * S + .06 * (i % 2)); rk.place(H[i % 5], c, rz, S); s -= w; i += 1
    c0 = O + U * (gap + .1); k = i + 2      # the crossing: second row faces the first, further off
    for j in range(5): w = W[(k + j) % 5] * S + .03; rk.place(H[(k + j) % 5], Vector((m * (row2 + .10 * j * 0), y + 5.0 + j * 3.4, 0)), -m * math.pi / 2 + m * .10, S)
    for j in range(4): rk.place(H[(k + j + 1) % 5], O + U * (gap - 2.2) + Vector((-m * .25 * j, 5.6 + j * 3.4, 0)), m * (math.pi / 2 - .16), S)
    if far:
        for j in range(9): rk.place(H[(j * 2) % 5], Vector((-14 + 3.9 * j, y + 25 + 1.5 * (j % 2), 0)), .05 * (j % 3 - 1), S * 1.1)
        rk.hills('vh1', 60, 170, 17, 2 + seed, ((.05, .13, .04), (.20, .32, .08)) if not night else ((.010, .022, .045), (.022, .045, .075)), k=.25, z0=0, haze=(.45, .62, .82) if not night else (.06, .10, .24)); rk.hills('vh2', 120, 320, 34, 6 + seed, ((.05, .12, .06), (.16, .27, .12)) if not night else ((.012, .026, .055), (.026, .05, .09)), k=.5, z0=0, haze=(.45, .62, .82) if not night else (.06, .10, .24))
    if church_: from scenes_city import church; church(Vector((m * 4.0, y + 15.5, 0)), m * -.22, 1.05, night)
    cb = paint('cob' + ('n' if night else ''), (.46, .355, .245) if not night else (.27, .27, .31), 'stone', tone=.24); rk.flags('paving', 9.5, 9, cb, (0, 1.4, 0), (.20, .34), (.18, .26), bump=.004, gap=.014, seed=seed + 1); ground((60, 60), paint('farcob' + ('n' if night else ''), (.42, .325, .225) if not night else (.18, .18, .22), 'stone', src='obj', tone=.05), (0, 24, -.02))
    kerb = Pieces(8); [kerb.add((.62, .20, .09), Matrix.Translation(O + U * (gap - .1 - .63 * j) - B * .42 + Vector((0, 0, .035))) @ Matrix.Rotation(rz, 4, 'Z'), bev=.014, jit=.004) for j in range(10)]; kerb.make('kerb', paint('kerbst', (.50, .47, .42), 'stone'))
    if not night:      # what lies about in a street: straw, a puddle with sky in it, grass in the joints, a hopscotch in chalk
        import flora; R_ = random.Random(seed + 40); sw = paint('streetstraw', (.72, .52, .18), 'cloth', src='obj'); ch = mats.flat('streetchalk', (.88, .84, .76), .95)
        for i in range(90): cx_, cy_ = ((-1.35, .2), (1.45, 1.0), (-1.1, 2.4))[i % 3]; x_, y_ = cx_ + R_.gauss(0, .30), cy_ + R_.gauss(0, .18); q_ = R_.uniform(0, 3.14); l_ = R_.uniform(.05, .11); tube([(x_ - l_ * math.cos(q_), y_ - l_ * math.sin(q_), .012), (x_, y_, .020), (x_ + l_ * math.cos(q_), y_ + l_ * math.sin(q_), .012)], .004, sw, order=2, res=1)
        for x_, y_, r_ in ((-.95, .55, .20), (1.25, -.10, .16)): bm = bmesh.new(); bm.faces.new([bm.verts.new((x_ + r_ * 1.5 * (1 + .12 * math.sin(3 * t_ + x_)) * math.cos(t_), y_ + r_ * .62 * (1 + .12 * math.sin(3 * t_ + x_)) * math.sin(t_), .0125)) for t_ in (6.283 * k_ / 30 for k_ in range(30))]); obj('puddle', bm, flora.stillwater('streetpuddle', (.13, .12, .11), (.27, .32, .36), 2.0, 5.0))
        import rick_tree; rick_tree.grass('joints%d' % seed, [(-2.6, 1.55, -1.5, 1.75), (1.5, 1.5, 2.6, 1.7), (-2.4, -.35, -1.7, -.2), (1.6, .35, 2.3, .5)], 0, 60, (.03, .07), seed + 9)
        for j_ in range(5 if CHALK[0] else 0): z0_ = -.75 + .27 * j_; [tube([(.85 + a_[0], z0_ + a_[1], .013), (.85 + b_[0], z0_ + b_[1], .013)], .006, ch, order=2, res=1) for a_, b_ in (((0, 0), (.25, .01)), ((.25, .01), (.255, .26)), ((.255, .26), (0, .255)), ((0, .255), (0, 0)))]
    if signs:
        for j, (q, kd) in enumerate(((gap - .35, 'pretzel'), (gap - 3.3, 'mug'), (gap - 5.6, 'boot'))): hangsign(O + U * q + Vector((0, 0, 2.02)), rz, kd)
    if props:
        pump((m * 1.75, y + 3.0, 0), m * -.4); tubtree(O + U * (gap - .55) - B * .22, 1.0, 3); tubtree(O + U * (gap - 2.9) - B * .22, .9, 4); laundry(O + U * gap + Vector((0, 1.6, 3.2)), Vector((m * 4.6, y + 4.4, 3.9)), seed)
        for j in range(3): barrel(O + U * (gap - 1.35 - .30 * j) - B * (.26 + .05 * (j % 2)), .82)
    return O, U, B
