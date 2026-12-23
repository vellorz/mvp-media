"""rooms.py: rooms seen into a corner (walls 20-45 degrees off the lens), windows with a view, full bookcases, shop shelves, glass show case. Shared by all films."""
from places import *
import rk, food, numpy as np
from rk import Pieces, paint


def paper(name, a, b, c, kind='leaf', s=3.2):
    """wallpaper: kind leaf | star | trellis, between thin stripes"""
    def pat(g, v, col):
        x, y, z = g.xyz(v); st = g.rng(g.m('ABSOLUTE', g.add(g.m('FRACT', g.mul(x, s)), -.5)), .455, .465, 0, 1)
        if kind == 'trellis':
            u, w = g.add(g.mul(x, s), g.mul(z, s)), g.add(g.mul(x, s), g.mul(z, -s)); q = [g.m('ABSOLUTE', g.add(g.m('FRACT', t), -.5)) for t in (u, w)]; m = g.m('MAXIMUM', g.rng(q[0], .45, .47, 0, 1), g.rng(q[1], .45, .47, 0, 1)); d = g.rng(g.add(q[0], q[1]), .10, .12, 1, 0); return g.mix(d, g.mix(m, col, b), c)
        fx = g.add(g.m('FRACT', g.mul(x, s)), -.5); row = g.m('FLOOR', g.mul(x, s)); fz = g.add(g.m('FRACT', g.add(g.mul(z, s * .8), g.mul(row, .5))), -.5); r = g.m('SQRT', g.add(g.mul(fx, fx), g.mul(g.mul(fz, fz), .55))); th = g.m('ARCTAN2', fz, fx); n = 5.0 if kind == 'star' else 4.0; pet = g.add(.17, g.mul(g.m('COSINE', g.mul(th, n)), .10 if kind == 'star' else .07)); q = g.mix(g.rng(g.add(r, g.mul(pet, -1)), -.012, .012, 1, 0), col, b); q = g.mix(g.rng(r, .05, .065, 1, 0), q, c); return g.mix(g.mul(st, .7), q, b)
    return paint(name, a, 'plaster', pattern=pat, src='pc', grain=.35, tone=.03, hue=0, edge=0, bump=.3)


def inwall(w, h, name, loc, rz, holes=(), seed=1, wain=(.24, .115, .045), H1=.80, pap=None, trim=(.17, .08, .03), crown=True):
    """inside wall: plank wainscot, rail, paper or plaster above, crown. local x along the wall, the room is on -y. holes = [(x0, x1, z0, z1)] cut right through"""
    e = empty(name, loc); e.rotation_euler = (0, 0, rz); k = '%02x%02x%02x' % tuple(int(c * 255) for c in wain); wd = paint('wain' + k, wain, 'wood', tone=.14); dk = paint('trim%02x' % int(trim[0] * 255), trim, 'wood', tone=.10); P = Pieces(seed); X_ = Pieces(seed + 1); Wp = Pieces(3)
    def runs(z):
        X = [(0, w)]
        for x0, x1, z0, z1 in holes:
            if z0 - .01 < z < z1 + .01: X = [s for a, b in X for s in ((a, min(b, x0)), (max(a, x1), b)) if s[1] - s[0] > .02]
        return X
    low = sorted({0, H1, *[q for hh in holes for q in hh[2:4] if q < H1]})
    for z0, z1 in zip(low, low[1:]):
        for a, b in runs((z0 + z1) / 2): n = max(1, round((b - a) / .17)); [P.add(((b - a) / n - .006, .03, z1 - z0 - .004), (a + (b - a) * (i + .5) / n, .015, (z0 + z1) / 2), bev=.006, axis=2) for i in range(n)]
    for a, b in runs(.05): X_.add((b - a, .05, .13), ((a + b) / 2, 0, .065), bev=.012)
    for a, b in runs(H1): X_.add((b - a, .08, .035), ((a + b) / 2, -.02, H1 + .02), bev=.012); X_.add((b - a, .045, .05), ((a + b) / 2, -.004, H1 - .02), bev=.012)
    zs = sorted({H1, h, *[q for hh in holes for q in hh[2:4] if q > H1]})
    for z0, z1 in zip(zs, zs[1:]):
        for a, b in runs((z0 + z1) / 2): Wp.add((b - a, .02, z1 - z0), ((a + b) / 2, .02, (z0 + z1) / 2), bev=.0002, axis=0)
    if crown: [X_.add((w, d, t), (w / 2, -d / 2 + .03, h - .03 - o), bev=.014) for o, d, t in ((0, .10, .05), (.05, .07, .05), (.11, .045, .06))]
    P.make('wain', wd, e); X_.make('trim', dk, e); o = Wp.make('paper', pap or paint('lime', (.62, .54, .42), 'plaster'), e); at = o.data.attributes['pc']; v = np.zeros(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); at.data.foreach_set('vector', v); D = Pieces(1)
    for z0, z1 in zip(low + zs[1:], (low + zs[1:])[1:]):
        for a, b in runs((z0 + z1) / 2): D.add((b - a, .10, z1 - z0), ((a + b) / 2, .10, (z0 + z1) / 2), bev=.0002)
    D.make('wallcore', rk.DARK(), e)
    for i, (x0, x1, z0, z1) in enumerate(holes):      # window: deep casing, sill, bars
        if z0 < .3: continue
        W_ = Pieces(5 + i); c = (x0 + x1) / 2; f = paint('casing', (.70, .62, .46), 'wood', tone=.05, grain=.5); [W_.add((.10, .09, z1 - z0 + .12), (x, -.01, (z0 + z1) / 2), bev=.012, axis=2) for x in (x0 - .03, x1 + .03)]; W_.add((x1 - x0 + .22, .11, .12), (c, -.02, z1 + .05), bev=.014); W_.add((x1 - x0 + .28, .22, .05), (c, -.06, z0 - .02), bev=.012); [W_.add((.035, .035, z1 - z0), (x0 + (x1 - x0) * u, .05, (z0 + z1) / 2), bev=.006, axis=2) for u in (.03, .5, .97)]; [W_.add((x1 - x0, .03, .035), (c, .05, z0 + (z1 - z0) * u), bev=.006) for u in (.02, .36, .68, .98)]; W_.make('casing', f, e)
    return e


def corner(C, a=.38, wl=3.4, wr=4.6, H=2.75, holesL=(), holesR=(), floor=(.30, .15, .06), beams=True, ceil=(.30, .17, .08), bw=.20, **k):
    """two walls meeting at C far from the lens. right wall runs from C to the front right, left wall from the front left to C. returns (left empty, right empty)"""
    C = Vector((C[0], C[1], 0)); d = Vector((math.sin(a), math.cos(a), 0)); R = inwall(wr, H, 'WALL_R', C, -a, holesR, 2, **k); L = inwall(wl, H, 'WALL_L', C - d * wl, math.pi / 2 - a, holesL, 5, **k); u = Vector((math.cos(a), -math.sin(a), 0)); m = C + u * wr / 2 - d * wl / 2
    rk.boards('floor', wr, wl, paint('fl%02x' % int(floor[0] * 255), floor, 'wood', tone=.22), bw, .03, loc=tuple(m), rot=(0, 0, -a), along='y', lens=1.5)
    if beams:
        rk.boards('ceil', wr, wl, paint('ceilb%02x' % int(ceil[0] * 255), ceil, 'wood', tone=.12), .26, .02, loc=tuple(m + Vector((0, 0, H + .02))), rot=(math.pi, 0, -a), nails=False); P = Pieces(2); [P.add((.16, wl, .16), (x, 0, H - .08), bev=.02, axis=1) for x in np.arange(-wr / 2 + .5, wr / 2, .95)]; P.make('beams', paint('beam', (.17, .080, .034), 'wood', tone=.12), loc=tuple(m), rot=(0, 0, -a))
    D = Pieces(1); D.add((wr + .6, .1, H + .6), (0, wl / 2 + .22, H / 2), bev=.001) if not holesR else 0; D.add((.1, wl + .6, H + .6), (-wr / 2 - .22, 0, H / 2), bev=.001) if not holesL else 0; D.add((wr + .5, wl + .5, .1), (0, 0, H + .12), bev=.001) if beams else 0; D.P and D.make('shell', rk.DARK(), loc=tuple(m), rot=(0, 0, -a))
    if beams: S_ = Pieces(1); S_.add((wr + .7, .24, .5), (0, wl / 2 + .18, H + .13), bev=.001); S_.add((.24, wl + .7, .5), (-wr / 2 - .18, 0, H + .13), bev=.001); S_.add((.16, .16, H + .5), (-wr / 2 - .12, wl / 2 + .12, H / 2), bev=.001); S_.make('seal', rk.DARK(), loc=tuple(m), rot=(0, 0, -a))      # no daylight over the walls or through the corner
    return L, R


BC = ((.42, .06, .05), (.06, .20, .30), (.58, .36, .08), (.08, .24, .12), (.32, .11, .24), (.66, .54, .36), (.16, .09, .05))


def bookcase(par, x, w=1.2, h=2.3, d=.28, seed=1, loc=None, rz=0.0, rows=None, things=True):
    """oak case with cornice and foot, books standing, leaning, stacked, some with gold bands, gaps with small things. sits on the wall empty at local x, front to -y"""
    e = empty('CASE', loc or (x, -d / 2 - .02, 0), par); e.rotation_euler = (0, 0, rz); oak = paint('casew', (.27, .125, .045), 'wood', tone=.14); P = Pieces(seed); R = random.Random(seed); n = rows or round((h - .25) / .36); st = (h - .22) / n
    [P.add((.045, d, h), (q * w / 2, 0, h / 2), bev=.008, axis=2) for q in (-1, 1)]; P.add((w + .14, d + .08, .06), (0, -.02, h), bev=.016); P.add((w + .08, d + .04, .05), (0, -.01, h - .05), bev=.012); P.add((w + .06, d + .03, .12), (0, -.01, .06), bev=.012); [P.add((w, d - .02, .03), (0, 0, .13 + st * i), bev=.006) for i in range(n)]; P.make('case', oak, e); D = Pieces(1); D.add((w, .02, h - .05), (0, d / 2 - .01, h / 2), bev=.0002); D.make('caseback', rk.DARK(), e)
    B = {i: Pieces(20 + i) for i in range(len(BC))}; G_ = Pieces(3); Pg = Pieces(4)
    def bk(M, t, bh, c): 
        B[c].add((t, .17, bh), M, bev=min(.008, t * .22), axis=2, jit=0); Pg.add((t * .72, .165, .004), M @ Matrix.Translation((0, .004, bh / 2)), bev=.0005)
        if R.random() < .55: [G_.add((t * 1.03, .172, .006), M @ Matrix.Translation((0, -.0012, q * bh)), bev=.0005) for q in (.30, -.32)]
    for i in range(n):
        z = .145 + st * i; x_ = -w / 2 + .05; lim = st - .075; gap = R.choice((-1, 0, 1, 2)) if things else -1; k = 0
        while x_ < w / 2 - .09:
            if k == 6 + gap * 2 and gap >= 0:
                r = R.random()
                if r < .4: [bk(Matrix.Translation((x_ + .13, -.03, z + .026 + .05 * j)) @ Matrix.Rotation(math.pi / 2, 4, 'Y') @ Matrix.Rotation(R.uniform(-.1, .1), 4, 'X'), .046, R.uniform(.20, .25), R.randrange(7)) for j in range(3)]
                elif r < .7: lathe([(0, 0), (.045, 0), (.065, .05), (.06, .09), (.035, .125), (.045, .15), (.04, .15), (0, .12)], paint('jar%d' % (i % 3), ((.12, .30, .34), (.62, .24, .07), (.72, .60, .40))[i % 3], 'clay', src='obj', rough=.3), (x_ + .12, -.03, z), par=e, seg=22, name='jar')
                else: tube([(x_ + .12 + .062 * math.cos(t), -.03, z + .12 + .062 * math.sin(t)) for t in (6.283 * q / 20 for q in range(20))], .008, rk.BRASS(), e, 'ring', True); food.blob(.042, paint('gem%d' % (i % 2), ((.05, .24, .36), (.44, .08, .06))[i % 2], 'metal', src='obj', rough=.3), (x_ + .12, -.03, z + .12), par=e, bump=0); lathe([(.05, 0), (.05, .012), (.012, .02), (.010, .06)], rk.BRASS(), (x_ + .12, -.03, z), par=e, seg=18)
                x_ += .27; k += 1; continue
            t = R.uniform(.030, .066); bh = lim * R.uniform(.72, .98); lean = .16 if R.random() < .10 else 0; bk(Matrix.Translation((x_ + t / 2 + lean * bh * .5, -.03 - R.uniform(0, .02), z + bh / 2)) @ Matrix.Rotation(lean, 4, 'Y'), t, bh, R.randrange(7)); x_ += t + .003 + lean * bh; k += 1
    [B[i].make('books%d' % i, paint('bookc%d' % i, c, 'cloth', src='pc', rough=.55, tone=.10), e) for i, c in enumerate(BC) if B[i].P]; G_.P and G_.make('bookgold', paint('rk_gold_thread', (.85, .60, .10), 'cloth'), e); Pg.make('pages', paint('pages', (.80, .72, .54), 'cloth', src='obj'), e); return e


def ladder(par, x, h=2.2, y=-.55, lean=.20):
    e = empty('LADDER', (x, y, 0), par); e.rotation_euler = (-lean, 0, 0); P = Pieces(4); [P.add((.045, .04, h), (q * .19, 0, h / 2), bev=.010, axis=2) for q in (-1, 1)]; [P.add((.36, .05, .03), (0, 0, .22 + .27 * i), bev=.008) for i in range(int(h / .27))]; P.make('ladder', paint('ladw', (.46, .24, .09), 'wood', tone=.12), e); return e


def shelf(par, x, z, w, seed=1, d=.22):
    """wall board on two carved brackets"""
    P = Pieces(seed); P.add((w, d, .032), (x, -d / 2, z), bev=.007); [P.add((.035, d * .8, .035), (x + q * w * .38, -d * .42, z - .035), bev=.008, axis=1) for q in (-1, 1)]; [P.add((.035, .035, .16), (x + q * w * .38, -.03, z - .10), bev=.010, axis=2) for q in (-1, 1)]; [P.add((.03, .03, .17), Matrix.Translation((x + q * w * .38, -d * .36, z - .10)) @ Matrix.Rotation(-.8, 4, 'X'), bev=.008, axis=2) for q in (-1, 1)]; return P.make('shelf', paint('shelfw', (.30, .14, .05), 'wood', tone=.14), par)


def globe(loc, s=1.0, rz=0.0):
    """floor globe: oak cradle, brass ring, painted seas and lands"""
    e = empty('GLOBE', loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); w = paint('ladw', (.46, .24, .09), 'wood', tone=.12)
    def pat(g, v, col): n = g.noise(v, 3.2, 4, .6, .8); q = g.mix(g.rng(n, .52, .54, 0, 1), col, (.52, .40, .16)); return g.mix(g.rng(n, .60, .64, 0, 1), q, (.30, .36, .10))
    food.blob(.24, paint('globesea', (.10, .32, .40), 'plaster', pattern=pat, src='obj', rough=.35), (0, 0, .72), par=e, bump=0, seg=48); tube([(.28 * math.cos(t), 0, .72 + .28 * math.sin(t)) for t in (6.283 * k / 36 for k in range(36))], .013, rk.BRASS(), e, 'meridian', True); [lathe([(.012, 0), (.012, .05)], rk.BRASS(), (0, 0, z), par=e, seg=12, name='pin') for z in (.45, .945)]; lathe([(.27, 0), (.33, 0), (.33, .035), (.27, .035), (.27, 0)], w, (0, 0, .70), par=e, seg=48, name='horizon'); [lathe([(.022, 0), (.03, .05), (.016, .12), (.028, .40), (.016, .60), (.03, .70)], w, (.30 * math.cos(t), .30 * math.sin(t), 0), par=e, seg=14) for t in (.785 + 1.571 * k for k in range(4))]; lathe([(0, .16), (.31, .16), (.31, .19), (0, .19)], w, par=e, seg=32); return e


def showcase(w=.95, d=.42, h=.42, loc=(0, 0, 0)):
    """brass-edged glass case on an oak plinth with velvet; things stand on z = .062"""
    e = empty('SHOWCASE', loc); P = Pieces(3); P.add((w + .08, d + .08, .045), (0, 0, .0225), bev=.012); P.add((w + .04, d + .04, .02), (0, 0, .052), bev=.008); P.add((w + .06, d + .06, .03), (0, 0, h + .07), bev=.010); P.make('plinth', paint('casew', (.27, .125, .045), 'wood', tone=.14), e); box((w, d, .004), paint('velvet', (.36, .02, .05), 'cloth', src='obj'), (0, 0, .060), par=e, bev=0); br = rk.BRASS(); [tube([(a * w / 2, b * d / 2, .06), (a * w / 2, b * d / 2, h + .06)], .011, br, e, 'edge', order=2) for a in (-1, 1) for b in (-1, 1)]; [tube([(-w / 2, b * d / 2, z), (w / 2, b * d / 2, z)], .009, br, e, 'edge', order=2) for b in (-1, 1) for z in (.068, h + .05)]; [food.blob(.022, br, (a * w / 2, b * d / 2, h + .10), par=e, bump=0) for a in (-1, 1) for b in (-1, 1)]
    g = rk.glass(); lp = lathe([(0, 0), (.028, 0), (.032, .02), (.026, .035), (0, .035)], br, (0, -d / 2 - .028, h + .07), (math.pi / 2, 0, 0), e, 20, 'lockplate'); return e
