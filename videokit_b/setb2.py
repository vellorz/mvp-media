"""setb2.py: the Beethoven film's places, rebuilt with depth: house fronts one can open, the jail, the house cut open like a doll's house, coach, canal path, theatre, poster shop."""
from setsb import *
import setsb, rk, food, numpy as np
from rk import Pieces, paint
import rooms
from rooms import inwall, paper, shelf


def daylight(warm=0): rk.sky('day'); d = Vector((-.62, -.55, .56)); sun(d, 3.3, (1, .90, .74), .03); light(0, d, (1.05, 1.0, .93), (.56, .54, .62), (.84, .82, .87))


def nightsky(): rk.sky('night', rz=2.2, seed=6, zen=(.004, .010, .060), mid=(.012, .030, .14), hor=(.05, .09, .24), lit=(.20, .26, .44), shade=(.05, .07, .16), fill=(.30, .36, .66), fs=.50); sun(NIGHT, 1.1, (.58, .70, 1.0), .04); light(0, NIGHT, (.90, .92, 1.04), (.42, .46, .66), (.74, .78, .96))


def outwall(w, h, name, loc, rz=0.0, holes=(), col=(.80, .62, .34), shut=(.07, .20, .16), seed=1, door=None, dcol=(.06, .17, .11), base=.42, box_=True, openw=(), lit=(), closed=()):
    """house front one stands close to: stone foot, painted plaster, corner stones, string course, windows with deep casing, bars, slatted shutters and flower boxes. holes = (x0, x1, z0, z1) from the left end; door = index of the hole that is the door"""
    e = empty(name, loc); e.rotation_euler = (0, 0, rz); st = paint('facest', (.62, .57, .47), 'stone', tone=.14); hr = [('rect', *q) for q in holes]; Wp = Pieces(seed); X_ = Pieces(seed + 1); R = random.Random(seed)
    def runs(z):
        X = [(0, w)]
        for x0, x1, z0, z1 in holes:
            if z0 - .01 < z < z1 + .01: X = [s for a, b in X for s in ((a, min(b, x0)), (max(a, x1), b)) if s[1] - s[0] > .02]
        return X
    rk.wall(name + '_foot', w, base, st, [q for q in hr if q[3] < base], .24, (.21,), (.30, .60), e, (0, -.05, 0), seed=seed); zs = sorted({base, h, *[q for hh in holes for q in hh[2:4] if q > base]})
    for z0, z1 in zip(zs, zs[1:]):
        for a, b in runs((z0 + z1) / 2): Wp.add((b - a, .20, z1 - z0), ((a + b) / 2, .10, (z0 + z1) / 2), bev=.0002, axis=0)
    o = Wp.make('plaster', paint('fp%02x%02x' % (int(col[0] * 255), int(col[2] * 255)), col, 'plaster', tone=.12), e); at = o.data.attributes['pc']; v = np.zeros(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); at.data.foreach_set('vector', v)
    for q in (0, 1):
        for i in range(int((h - base) / .24)): L = (.30, .20)[i % 2]; X_.add((L, .05, .228), (L / 2 if q == 0 else w - L / 2, -.012, base + .12 + .24 * i), bev=.012, jit=.003)
    for z, t, d in ((base + .02, .06, .10), (2.62, .07, .09), (2.69, .05, .14)): [X_.add((b - a + .04, d, t), ((a + b) / 2, -d / 2 + .02, z), bev=.012) for a, b in runs(z)] if z < h else 0
    X_.make('trim', st, e); fr = paint('casing', (.70, .62, .46), 'wood', tone=.05, grain=.5); sm_ = paint('sh%02x%02x' % (int(shut[0] * 255), int(shut[1] * 255)), shut, 'wood', tone=.10); dk = rk.DARK()
    for i, (x0, x1, z0, z1) in enumerate(holes):
        c, ww, hh = (x0 + x1) / 2, x1 - x0, z1 - z0
        if i == door:
            P = Pieces(9); [P.add((.17, .13, .27), (x, -.05, .14 + .275 * k), bev=.014, jit=.004) for x in (x0 - .07, x1 + .07) for k in range(int(z1 / .275) + 1)]; n = 7; [P.add(((ww + .20) / n - .004, .14, .24), Matrix.Translation((c + (ww / 2 + .10) * (2 * (k + .5) / n - 1), -.055, z1 + .10)) , bev=.014) for k in range(n)]; P.add((ww + .62, .24, .07), (c, -.10, z1 + .27), bev=.016); P.add((ww + .50, .16, .05), (c, -.07, z1 + .22), bev=.012); P.add((ww + .44, .62, .10), (c, -.28, .05), bev=.018); P.add((ww + .10, .34, .10), (c, -.12, .15), bev=.016); P.make('portal', st, e)
            D = empty('DOOR', (x0, .06, .20), e); H_ = z1 - .20; dm = paint('door%02x' % int(dcol[1] * 255), dcol, 'wood', tone=.13); P = Pieces(3); nb = 5; [P.add((ww / nb - .005, .04, H_), (ww * (k + .5) / nb, 0, H_ / 2), bev=.006, axis=2) for k in range(nb)]
            for zz, hz in ((.30, .36), (.86, .46), (1.30, .20)):
                if zz + hz / 2 < H_: [P.add((ww * .34, .03, hz), (ww * u, -.028, zz), bev=.014, axis=2) for u in (.27, .73)]; [P.add((ww * .22, .02, hz * .66), (ww * u, -.044, zz), bev=.012, axis=2) for u in (.27, .73)]
            P.make('door', dm, D); br = rk.BRASS(); food.blob(.030, br, (ww - .09, -.075, .66), bump=0, par=D); lathe([(.030, 0), (.030, .008), (.012, .012), (.012, .05)], br, (ww - .09, -.02, .66), (math.pi / 2, 0, 0), D, 20); tube([(ww / 2 + .045 * math.cos(t), -.062, 1.08 + .05 * math.sin(t)) for t in (6.283 * k / 20 for k in range(20))], .009, br, D, 'knocker', True); lathe([(0, 0), (.024, 0), (.018, .03), (0, .034)], br, (ww / 2, -.03, 1.13), (math.pi / 2, 0, 0), D, 18); box((.20, .012, .035), br, (ww / 2, -.05, .72), par=D); [tube([(.01, -.03, z), (.24, -.03, z)], .012, rk.IRON(), D, 'hinge', order=2) for z in (.22, H_ - .16)]
            e['door'] = D.name; continue
        P = Pieces(5 + i); [P.add((.09, .10, hh + .12), (x, -.02, (z0 + z1) / 2), bev=.012, axis=2) for x in (x0 - .029, x1 + .029)]; di = .007 * (i % 2); P.add((ww + .24, .13 + di, .11 + di), (c, -.03, z1 + .05), bev=.014); P.add((ww + .30, .07 + di, .05 + di), (c, -.06, z1 + .125), bev=.012); P.add((ww + .28, .22 + di, .05 + di), (c, -.08, z0 - .02), bev=.012)      # neighbours never in one plane: that renders black
        if i not in openw: P.add((.035, .035, hh), (c, .05, (z0 + z1) / 2), bev=.006, axis=2); [P.add((ww, .03, .03), (c, .05, z0 + hh * u), bev=.006) for u in (.02, .35, .67, .98)]
        P.make('casing', fr, e)
        if i not in closed: D_ = box((ww, .01, hh), mats.emit('b_lit1', (1, .60, .22), .95) if i in lit else mats.flat('b_dark', (.030, .045, .080), .15), (c, .20 if i in openw else .085, z0), par=e, bev=0)
        S_ = Pieces(20 + i); sw = ww * .48
        for q in (-1, 1):
            cx = c + q * (ww / 2 + .09 + sw / 2)
            if cx - sw / 2 < .02 or cx + sw / 2 > w - .02 or any(j != i and cx - sw / 2 < b and cx + sw / 2 > a and z0 < d and z1 > c_ for j, (a, b, c_, d) in enumerate(holes)): continue
            [S_.add((.045, .035, hh), (cx + p * (sw / 2 - .022), -.035, (z0 + z1) / 2), bev=.006, axis=2) for p in (-1, 1)]; [S_.add((sw - .006, .029, .05), (cx, -.035, z0 + hh * u), bev=.006) for u in (.03, .5, .97)]; ns = int(hh / .055); [S_.add((sw - .08, .012, .05), Matrix.Translation((cx, -.032, z0 + hh * (k + .5) / ns)) @ Matrix.Rotation(.6, 4, 'X'), bev=.002) for k in range(ns)]
        S_.P and S_.make('shutters', sm_, e)
        if box_ and i not in openw and z0 > base: flowerbox(e, c, z0, ww, seed + i)
    return e


def flowerbox(par, c, z, w, seed=1):
    """wooden box on two iron brackets, leaves hanging over the edge, blossoms of three kinds"""
    P = Pieces(seed); P.add((w * .96, .02, .13), (c, -.26, z + .02), bev=.006); P.add((w * .96, .02, .13), (c, -.10, z + .02), bev=.006); [P.add((.02, .16, .13), (c + q * w * .47, -.18, z + .02), bev=.006, axis=1) for q in (-1, 1)]; P.add((w * .94, .15, .02), (c, -.18, z - .03), bev=.004); P.make('fbox', paint('fbox', (.34, .13, .05), 'wood', tone=.12), par); R = random.Random(seed); g = [food.P_('fleaf%d' % k, col_, light=l) for k, (col_, l) in enumerate((((.10, .24, .04), (.24, .42, .08)), ((.06, .17, .04), (.17, .33, .07))))]
    for k in range(int(w * 46)): x, y = R.uniform(-.47, .47) * w, R.uniform(-.30, -.10); o = food.blob(R.uniform(.026, .040), g[k % 2], (c + x, y, z + (R.uniform(.08, .16) if y > -.26 else R.uniform(.0, .12))), (1, .8, .55), par, (R.uniform(-.7, .7), R.uniform(-.7, .7), 0), .12, k)
    F = [food.P_('fl%d' % k, c_, light=l) for k, (c_, l) in enumerate((((.72, .04, .05), (.95, .28, .20)), ((.86, .42, .55), (1, .72, .78)), ((.90, .62, .08), (1, .85, .35))))]; [food.blob(R.uniform(.022, .032), F[k % 3 if k % 4 else 0], (c + R.uniform(-.46, .46) * w, R.uniform(-.30, -.14), z + R.uniform(.13, .21)), (1, 1, .7), par, bump=.18, seed=k) for k in range(int(w * 26))]


def town(seed=1, night=False, y=6.2, **k): import settings; return settings.vienna(y, seed, night, **k)


def front(y, lit=()):
    """his own house, close, at the left; the lane runs on to the square with the church. returns the open window (0, 2) as before"""
    town(1, False, y + 3.6, gap=1.35); H = {}; x0 = -3.2
    outwall(4.6, 5.4, 'HOME', (x0, y, 0), 0, ((x0 * -1 - .38, x0 * -1 + .38, .0, 1.78), (.55, 1.25, .82, 1.80), (3.72, 4.34, .86, 1.74), (.55, 1.25, 3.05, 4.1), (2.85, 3.55, 3.05, 4.1), (3.72, 4.34, 3.05, 4.1)), door=0, openw=(2,), seed=3); outwall(2.6, 5.4, 'HOMESIDE', (x0 + 4.6, y, 0), math.pi / 2, ((.7, 1.4, .86, 1.74), (.7, 1.4, 3.05, 4.1)), seed=4); H[0, 2] = (None, None, x0 + 4.03, .86, .62, .88)
    [box((.5, .10, .12), rk.OAK(), (x0 + 2.0 + .5 * i, y - .3, 5.30), bev=.01) for i in range(0)]; tubtree((-.92, y - .42, 0), .95, 5); hangsign_((x0 + 4.5, y - .02, 2.15), 0); flagsn(y); bench((-2.0, y - .42, 0)); return H


def hangsign_(p, rz, kind='note'):
    """a treble note cut from sheet brass on an iron arm: the house of a composer"""
    e = empty('SHOPSIGN', p); e.rotation_euler = (0, 0, rz); ir = rk.IRON(); tube([(0, 0, .16), (0, -.62, .16)], .014, ir, e, order=2); tube([(0, 0, -.10), (0, -.22, -.02), (0, -.40, .16)], .010, ir, e); [tube([(0, y, .16), (0, y, .02)], .005, ir, e, order=2) for y in (-.18, -.54)]; tube([(0, -.18, .02), (0, -.36, -.03), (0, -.54, .02)], .006, ir, e, order=2); tube([(0, -.36, -.03), (0, -.40, -.10)], .006, ir, e, order=2); n = note(1, (.62, .36, .06)); n.parent = e; n.location = (0, -.52, -.24); n.rotation_euler = (0, 0, math.pi / 2); n.scale = (2.4, 2.4, 1.8); return e


def flagsn(y, night=False):
    cb = paint('cob' + ('n' if night else ''), (.46, .355, .245) if not night else (.27, .27, .31), 'stone', tone=.24); rk.flags('paving2', 7.5, y + 3.2, cb, (0, (y - 3.2) / 2, .004), (.20, .34), (.18, .26), bump=.004, gap=.014, seed=5)


def bench(loc, rz=0.0):
    e = empty('BENCH', loc); e.rotation_euler = (0, 0, rz); P = Pieces(4); [P.add((1.1, .10, .03), (0, -.11 + .11 * i, .40), bev=.007) for i in range(3)]; [P.add((.05, .32, .38), (q * .45, 0, .19), bev=.01, axis=2) for q in (-1, 1)]; P.add((.86, .04, .05), (0, 0, .16), bev=.008); P.make('bench', rk.OAK(), e); return e


def openwin(e, pane, ww, hh, cx, y, zz):
    """the window stands open: two leaves with bars folded INTO the room, as they do in Vienna, so they never touch the flower box, the shutters or the person at the window"""
    fr = paint('casing', (.70, .62, .46), 'wood', tone=.05, grain=.5); gl = rk.glass()
    for q in (-1, 1):
        l = empty('LEAF', (cx + q * (ww / 2 - .02), y + .10, zz + .02)); w = ww * .48; l.rotation_euler = (0, 0, (math.pi if q > 0 else 0) - q * math.radians(82)); P = Pieces(3); [P.add((.03, .03, hh - .06), (x, 0, hh / 2), bev=.005, axis=2) for x in (.015, w - .015)]; [P.add((w, .03, .03), (w / 2, 0, z), bev=.005) for z in (.03, hh * .35, hh * .67, hh - .04)]; P.make('leaf', fr, l); box((w - .03, .006, hh - .06), gl, (w / 2, 0, .03), par=l, bev=0)
    F = empty('WBOX', (cx, y, zz)); flowerbox(F, 0, .02, ww, 7)


def stonecell(a, b, shake=None, gate=None, day=False):
    """the jail from the corridor: bars at y = 0; block walls, vault beams, window with the moon, plank bunk on chains, straw, bucket, days scratched into the wall, a rat's hole with a tiny barred door"""
    rk.sky('night', rz=2.2, seed=6, zen=(.004, .010, .060), mid=(.012, .030, .14), hor=(.05, .09, .24), lit=(.20, .26, .44), shade=(.05, .07, .16), fill=(.62, .52, .50) if day else (.38, .40, .60), fs=.72 if day else .80); st = paint('cellst', (.50, .45, .41), 'stone', tone=.24); R = random.Random(5)
    rk.wall('cback', 3.7, 3.3, st, (('rect', 1.20, 2.50, 1.55, 2.30),), .4, (.26, .34, .22), (.35, .80), loc=(-1.85, 1.95, 0), seed=3); rk.wall('cleft', 2.3, 3.3, st, (), .3, (.26, .34, .22), (.35, .80), loc=(-1.66, -.30, 0), rot=(0, 0, math.pi / 2), seed=4); rk.wall('cright', 2.3, 3.3, st, (), .3, (.26, .34, .22), (.35, .80), loc=(1.66, 2.0, 0), rot=(0, 0, -math.pi / 2), seed=6)
    [rk.wall('pier', 1.4, 3.3, paint('cellst2', (.52, .46, .40), 'stone', tone=.22), (), .30, (.30, .24), (.35, .60), loc=(q * 1.56 - (1.4 if q < 0 else 0), -.12, 0), seed=7 + q) for q in (-1, 1)]; rk.wall('lintel', 3.2, .7, paint('cellst2', (.52, .46, .40), 'stone', tone=.22), (), .3, (.35,), (.4, .7), loc=(-1.6, -.12, 2.72), seed=9)
    rk.flags('cfloor', 5.6, 6.4, paint('cellfl', (.46, .39, .33), 'stone', tone=.26), (0, -.9, 0), (.35, .62), (.30, .42), seed=4); box((6, 7, .02), rk.DARK(), (0, -.9, -.06), bev=0); P = Pieces(3); [P.add((.18, 2.4, .18), (x, .9, 3.0), bev=.02, axis=1) for x in (-1.1, 0, 1.1)]; P.make('cbeams', paint('beam', (.17, .080, .034), 'wood', tone=.12)); box((3.8, 2.6, .1), rk.DARK(), (0, .9, 3.12), bev=0)
    if day: panel(1.5, 1.0, mats.emit('c_day', (.95, .74, .46), 1.0), (0, 2.6, 1.95))
    else: mo = ball3(.15, mats.emit('b_moon', (1.0, .93, .74), 1.15), (.40, 3.2, 2.14), sc=(1, .2, 1)); noshadow(mo); st_ = mats.emit('b_star', (.9, .93, 1), 1.2); [noshadow(ball3(.012, st_, (x, 3.4, z), seg=6)) for x, z in ((-.5, 2.3), (-.2, 2.5), (.05, 2.2), (.7, 2.42), (-.35, 2.05))]
    [lathe([(.022, 0), (.022, .80)], rk.IRON(), (-.45 + .18 * i, 2.02, 1.52), seg=12, name='wbar') for i in range(6)]; P = Pieces(5); P.add((1.50, .22, .07), (0, 1.94, 1.51), bev=.015); P.make('wsill', paint('cellst2', (.52, .46, .40), 'stone', tone=.22))
    B = Pieces(6); [B.add((1.20, .13, .04), (-.98, 1.50 + .135 * i, .42), bev=.007) for i in range(3)]; [B.add((.06, .42, .06), (x, 1.63, .37), bev=.01, axis=1) for x in (-1.45, -.50)]; B.make('bunk', rk.OAK()); [tube([(x, 1.46, .43), (x, 1.92, 1.05)], .011, rk.IRON(), None, 'chain', order=2) for x in (-1.45, -.50)]
    sw = paint('straw', (.72, .52, .18), 'cloth', src='obj')
    for i in range(150):
        near = i < 60; x, y = (R.gauss(1.05, .24), R.gauss(1.35, .22)) if near else (R.uniform(-1.4, 1.4), R.uniform(.25, 1.8)); x = min(1.5, x); t = R.uniform(0, 3.14); l = R.uniform(.06, .15); z = (.03 + max(0, .16 - .35 * math.hypot(x - 1.05, y - 1.35)) * R.random()) if near else .014; tube([(x - l * math.cos(t), y - l * math.sin(t), z), (x, y, z + .02), (x + l * math.cos(t), y + l * math.sin(t), z)], .0045, sw, order=2, res=1)
    w = paint('bucketw', (.38, .19, .07), 'wood', src='obj'); lathe([(.11, 0), (.145, .24), (.13, .24), (.105, .02), (0, .02)], w, (1.30, .85, 0), seg=22, name='bucket'); [lathe([(r, z), (r + .007, z + .012), (r, z + .024)], rk.IRON(), (1.30, .85, 0), seg=22) for r, z in ((.120, .05), (.140, .18))]; tube([(1.30 + .14 * math.cos(t), .85, .24 + .13 * math.sin(t)) for t in (math.pi * k / 10 for k in range(11))], .006, rk.IRON(), None, 'handle')
    ch = mats.flat('chalkw', (.74, .72, .66), .9); [tube([(.98 + .045 * (i % 5) + .30 * (i // 5 % 2), 1.935, 1.20 - .20 * (i // 10)), (.985 + .045 * (i % 5) + .30 * (i // 5 % 2), 1.935, 1.33 - .20 * (i // 10))], .0045, ch, None, 'tally', order=2) for i in range(18)]; [tube([(.96 + .30 * (i % 2), 1.93, 1.22 - .20 * (i // 2)), (1.18 + .30 * (i % 2), 1.93, 1.31 - .20 * (i // 2))], .0045, ch, None, 'tally', order=2) for i in range(3)]
    box((.17, .02, .15), rk.DARK(), (-.05, 1.935, .0), bev=0); [tube([(-.10 + .035 * i, 1.915, 0), (-.10 + .035 * i, 1.915, .15)], .004, rk.IRON(), None, 'ratbar', order=2) for i in range(4)]
    e = empty('BARS'); ir = rk.IRON(); BR = lambda x, h, par, y=0: lathe([(.021, 0), (.021, h)], ir, (x, y, .05), par=par, seg=14, name='bar'); [BR(-1.485 + .27 * i, 2.62, e) for i in range(12) if gate is None or not 4 <= i <= 7]; [box((3.2, .05, .055), ir, (0, 0, z), par=e, bev=.006) for z in (.02, 2.66)]; RV = lambda xs, zs, par, y=-.03: [food.blob(.016, ir, (x, y, z), par=par, bump=0) for x in xs for z in zs]
    if gate is None: [box((3.2, .05, .05), ir, (0, 0, z), par=e, bev=.006) for z in (.55, 1.78)]; RV([-1.485 + .27 * i for i in range(12)], (.575, 1.805), e)
    else:
        [box((1.02, .05, .05), ir, (q * 1.06, 0, z), par=e, bev=.006) for q in (-1, 1) for z in (.55, 1.78)]; g = empty('GATE', (-.60, -.01, 0)); [BR(.06 + .27 * i, 2.46, g) for i in range(5)]; [box((1.18, .05, .05), ir, (.60, 0, z), par=g, bev=.006) for z in (.10, .55, 1.78, 2.46)]; RV([.06 + .27 * i for i in range(5)], (.125, .575, 1.805, 2.485), g); [lathe([(.035, 0), (.035, .12)], ir, (0, 0, z), par=g, seg=14, name='hinge') for z in (.45, 1.95)]
        # the lock: a box with a brass plate and a dark keyhole; its bolt slides into the post when the key turns
        box((.24, .10, .26), ir, (1.06, -.03, .80), par=g, bev=.012, name='lockbox'); lathe([(0, 0), (.075, 0), (.075, .008), (0, .010)], rk.BRASS(), (1.10, -.080, .93), (math.pi / 2, 0, 0), g, 28, 'lockplate'); lathe([(0, 0), (.016, 0), (.016, .004), (0, .004)], rk.DARK(), (1.10, -.0905, .945), (math.pi / 2, 0, 0), g, 16, 'keyhole'); box((.013, .004, .045), rk.DARK(), (1.10, -.0925, .905), par=g, bev=0, name='keyslot'); swing(g, a, b, lambda f: ((0, 0, gate(f)), (-.60, -.01, 0))); box((.10, .09, .22), ir, (.655, -.03, .82), par=e, bev=.01, name='strike')
    if shake: swing(e, a, b, lambda f: ((0, 0, 0), (shake(f), .3 * shake(f), 0)))
    l = bpy.data.lights.new('corr', 'POINT'); l.energy = 190; l.color = (1, .72, .44); l.shadow_soft_size = .14; o = link(bpy.data.objects.new('corr', l)); o.location = (-1.1, -1.5, 2.25); m = bpy.data.lights.new('mo', 'AREA'); m.energy = 95; m.size = .9; m.color = (.52, .66, 1) if not day else (1, .8, .55); q = link(bpy.data.objects.new('mo', m)); q.location = (.3, 2.2, 2.4); q.rotation_euler = (-1.05, 0, .1); light(0, (-.6, -.7, .5), (1.05, .97, .88), (.52, .48, .56), (.80, .76, .84)); return e


def tubtree(*a): import settings; return settings.tubtree(*a)


def cell(a, b, shake=None, gate=None, day=False): return stonecell(a, b, shake, gate, day)


def pillow(name='PIL', w=.52, h=.34, d=.13, col=(.80, .77, .68), stripe=(.30, .42, .58), puff=0.0):
    """a fat feather pillow: puffed middle, pinched corners, ticking stripes, a seam round the edge; centre at the origin, wide along x"""
    def pat(g, v, c): x, y, z = g.xyz(v); w_ = g.m('ABSOLUTE', g.add(g.m('FRACT', g.mul(x, 15.0)), -.5)); return g.mix(g.rng(w_, .40, .43, 0, 1), c, stripe)
    bm = bmesh.new(); n, m = 26, 18; G_ = {}
    for q in (-1, 1):
        for i in range(n + 1):
            for j in range(m + 1):
                u, v = 2 * i / n - 1, 2 * j / m - 1; ed = i in (0, n) or j in (0, m); k = (0, i, j) if ed else (q, i, j)
                if k in G_: continue
                pf = max(0, (1 - u ** 4) * (1 - v ** 4)) ** .55; sx = 1 - .10 * (1 - u * u) * 0 - .09 * (1 - abs(v) ** 2.2) * abs(u) ** 6; sz = 1 - .13 * (1 - abs(u) ** 2.2) * abs(v) ** 6; k_ = puff * (abs(u) * abs(v)) ** 3; sx -= .20 * k_; sz -= .24 * k_; sx += puff * .10 * abs(u) ** 6 * (1 - v * v); sz += puff * .15 * abs(v) ** 6 * (1 - u * u); G_[k] = bm.verts.new((u * w / 2 * sx, q * d * .5 * pf, v * h / 2 * sz))
        for i in range(n):
            for j in range(m):
                f = [G_.get((0, x, y)) or G_[q, x, y] for x, y in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]; bm.faces.new(f if q < 0 else f[::-1])
    return obj(name, bm, paint('ticking', col, 'cloth', src='obj', pattern=pat), smooth=180)


def bentpillow(name='EARPIL', r=.250, w=.46, d=.135):
    """the same pillow bent over a head like a roof: both ends hang down over the ears; origin = middle of the head, wide enough to cover the sides"""
    def pat(g, v, c): x, y, z = g.xyz(v); w_ = g.m('ABSOLUTE', g.add(g.m('FRACT', g.mul(y, 11.0)), -.5)); return g.mix(g.rng(w_, .33, .36, 0, 1), c, (.10, .24, .62))
    bm = bmesh.new(); n, m = 44, 10; V = {}
    for i in range(n + 1):
        t = -1 + 2 * i / n; an = t * 2.02; e_ = max(0, 1 - abs(t) ** 6) ** .5
        for j in range(m * 2):
            c = 6.2832 * j / (m * 2); y = .5 * w * math.cos(c) * (.80 + .20 * e_) * .62; th = d * e_ * (.55 + .45 * abs(math.sin(c))) * math.sin(c) + (.012 * math.sin(an * 7) * e_); R_ = r + d * .55 + th; V[i, j] = bm.verts.new((R_ * math.sin(an) * (1.0 + .06 * abs(t) ** 4), y, R_ * math.cos(an) * 1.0))
    for i in range(n):
        for j in range(m * 2): bm.faces.new([V[i, j], V[i, (j + 1) % (m * 2)], V[i + 1, (j + 1) % (m * 2)], V[i + 1, j]])
    bm.faces.new([V[0, j] for j in range(m * 2)][::-1]); bm.faces.new([V[n, j] for j in range(m * 2)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, paint('tickb', (.98, .97, .94), 'cloth', src='obj', pattern=pat), smooth=180)


def stool(loc, h=.50, r=.17):
    """round oak stool: turned seat, three splayed legs with rungs; the seat top is at z = h"""
    e = empty('STOOL', loc); w = rk.OAKR(); lathe([(0, h - .05), (r * .9, h - .05), (r, h - .035), (r, h - .012), (r * .94, h), (0, h - .004)], w, par=e, seg=32, name='seat', smooth=40); L = [(math.cos(t), math.sin(t)) for t in (.5, 2.6, 4.71)]
    for x, y in L: tube([(x * r * .62, y * r * .62, h - .045), (x * r * .82, y * r * .82, h * .5), (x * r * 1.12, y * r * 1.12, .012)], .019, w, e, 'stoolleg')
    P_ = [(x * r * .92, y * r * .92, h * .34) for x, y in L]; [tube([P_[i], P_[(i + 1) % 3]], .011, w, e, 'rung', order=2) for i in range(3)]; return e


def sit(s, a, b, x, y, h, spread=.13, reach=.17, foot=.02):
    """puts an actor ON a seat whose top is at height h: body bottom on the seat, knees over the front edge, feet flat on the floor"""
    z0 = h - .571 * s.size; s.set(x=[(a, x)], y=[(a, y)], z=[(a, z0)]); k_ = 1 / s.size; s.legpose = [(a, b, {k: ((k * spread, -reach * k_, (h - .015 - z0) * k_), (k * (spread + .02), -(reach + .01) * k_, (foot + .012 - z0) * k_), (k * .55, -1, 0)) for k in (1, -1)})]; return z0


def violin(par=None):
    """a real fiddle: waisted body with a pale edge, f-holes, bridge, four strings, neck, scroll and pegs. chin end at the origin, neck along +z, front to -y"""
    e = empty('VIO', par=par); w = paint('fiddle', (.44, .13, .025), 'wood', src='obj', rough=.25, light=(.78, .30, .06), dark=(.20, .05, .01)); k = mats.flat('rp_blk', (.01, .01, .01)); H_ = [(0, .0), (.050, .004), (.074, .028), (.078, .062), (.062, .094), (.046, .112), (.044, .138), (.056, .160), (.062, .192), (.052, .222), (.026, .238), (0, .241)]
    pts = H_ + [(-x, z) for x, z in H_[-2:0:-1]]; bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x * 1.12, -.018, z)) for x, z in pts]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .036, 0), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj('fbody', bm, w, par=e, bev=.006, smooth=50); tube([(x * 1.10, -.021, z) for x, z in pts], .0045, mats.flat('fedge', (.90, .66, .30), .4), e, 'fedge', closed=True)
    [tube([(q * .024, -.0225, .150), (q * .034, -.0225, .130), (q * .028, -.0225, .105)], .003, k, e, 'fhole') for q in (-1, 1)]; box((.036, .020, .20), k, (0, -.026, .15), par=e, bev=.003); box((.030, .024, .16), w, (0, -.008, .23), par=e, bev=.004); box((.046, .008, .022), mats.flat('fedge', (.90, .66, .30), .4), (0, -.030, .100), par=e, bev=.002); box((.028, .012, .06), k, (0, -.027, .02), par=e, bev=.003)
    [tube([(x, -.036, .06), (x, -.038, .11), (x * .7, -.034, .37)], .0011, mats.flat('string', (.92, .90, .84), .3), e, 'string', order=2) for x in (-.010, -.0033, .0033, .010)]; tube([(0, -.006, .385), (0, -.018, .410), (0, -.030, .402), (0, -.026, .390)], .011, w, e, 'scroll'); [tube([(-.032, -.010, z), (.032, -.010, z)], .0045, k, e, 'peg', order=2) for z in (.365, .385)]; return e


def musicstand(loc, rz=0.0, candle=None, h=.92):
    e = empty('STAND', loc); e.rotation_euler = (0, 0, rz); ir = rk.BRASS(); lathe([(.010, 0), (.010, h - .12)], ir, par=e, seg=10, name='pole'); [tube([(0, 0, .14), (.10 * math.cos(t), .10 * math.sin(t), .05), (.17 * math.cos(t), .17 * math.sin(t), .008)], .009, ir, e, 'foot') for t in (.5, 2.6, 4.7)]; D = empty('DESK', (0, 0, h - .06), e); D.rotation_euler = (-.45, 0, 0); box((.34, .014, .24), rk.OAK(), (0, 0, -.12), par=D, bev=.004); box((.36, .05, .016), rk.OAK(), (0, -.02, -.13), par=D, bev=.004); pg = mats.flat('g_paper', (.86, .82, .70), .8); [box((.145, .004, .20), pg, (q * .076, -.012, -.10), (0, 0, q * .05), par=D, bev=0) for q in (-1, 1)]; return e


def _flameat(p, a, b, s=1.0, par=None): return food.flame(par, p, .055 * s, a, b, int(abs(p[0]) * 97) % 50, 0)


def gilt(): return paint('gilt', (.70, .42, .09), 'metal', src='obj', metal=.4, rough=.32, light=(1.0, .80, .34), dark=(.28, .12, .02))


def balcony(par, w, z, seed=0):
    """one stretch of theatre balcony along x (front face y = 0): moulded cream parapet with gilt ovals, garlands and rails, lamps on brass arms"""
    cr = paint('stucco', (.80, .70, .52), 'plaster', tone=.06, src='pc'); g = gilt(); P = Pieces(seed + 3); n = max(1, round(w / .78)); d = w / n; P.add((w, .9, .10), (0, .45, z + .02), bev=.01); P.add((w, .10, .09), (0, .0, z + .045), bev=.025); P.add((w, .06, .34), (0, .03, z + .25), bev=.006); P.add((w + .02, .16, .06), (0, .0, z + .44), bev=.022); [P.add((.09, .09, .36), (-w / 2 + d * i, .0, z + .25), bev=.012, axis=2) for i in range(n + 1)]; P.make('parapet', cr, par); G_ = Pieces(seed + 9); G_.add((w, .03, .018), (0, -.075, z + .408), bev=.006); G_.add((w, .03, .016), (0, -.045, z + .10), bev=.006); G_.add((w, .05, .02), (0, .0, z + .478), bev=.008); G_.make('giltrail', g, par); lm = mats.emit('h_lamp', (1, .74, .38), 2.4)
    for i in range(n):
        x = -w / 2 + d * (i + .5); tube([(x + .10 * math.cos(t), -.006, z + .25 + .068 * math.sin(t)) for t in (6.283 * k / 20 for k in range(20))], .010, g, par, 'oval', True); food.blob(.030, g, (x, -.004, z + .25), (1.5, .4, 1), par, bump=.16, seed=i); [tube([(x + q * .12, -.010, z + .29), (x + q * .21, -.022, z + .20), (x + q * .30, -.010, z + .30)], .012, g, par, 'garland') for q in (-1, 1)]
    for i in range(n + 1): x = -w / 2 + d * i; tube([(x, -.04, z + .22), (x, -.13, z + .20), (x, -.15, z + .28)], .009, g, par, 'arm'); lathe([(.0, .28), (.030, .285), (.036, .30), (.010, .30)], g, (x, -.15, z), par=par, seg=16); q = food.blob(.032, lm, (x, -.15, z + .345), (.8, .8, 1.35), par, bump=0); q.visible_shadow = False


def hallside(y=3.4):
    """the audience side: three balconies in a horseshoe, columns, red drapes in every box, damask behind, painted ceiling ring and a chandelier"""
    cr = paint('stucco', (.80, .70, .52), 'plaster', tone=.06, src='pc'); g = gilt(); rd = paint('drape', (.44, .030, .040), 'cloth', src='obj', light=(.72, .10, .09), dark=(.18, .01, .02)); pp = paper('hallp', (.34, .035, .045), (.24, .02, .03), (.55, .20, .08), 'leaf', 2.2)
    inwall(9.0, 6.6, 'HALLBACK', (-4.5, y + 1.5, -.6), 0, (), 3, (.20, .07, .035), .9, pp, crown=False); M_ = empty('TIERS', (0, y, 0)); S_ = [empty('TIERS_%d' % q, (q * 2.9, y, 0)) for q in (-1, 1)]; [setattr(e, 'rotation_euler', (0, 0, -q * 1.12)) for e, q in zip(S_, (-1, 1))]
    for i, z in enumerate((1.75, 3.15, 4.55)):
        balcony(M_, 5.8, z, i)
        for e, q in zip(S_, (-1, 1)): t = empty('T', (q * 1.6, 0, 0), e); balcony(t, 3.2, z, i + 5)
    for e, X in ((M_, (-2.9, -1.35, 1.35, 2.9)), (S_[0], (-1.6, -3.1)), (S_[1], (1.6, 3.1))):
        for z0, h in ((-.6, 2.36), (2.24, .92), (3.64, .92)):
            for x in X: lathe([(.085, 0), (.095, .03), (.070, .07), (.062, h * .5), (.056, h - .12), (.085, h - .06), (.09, h)], cr, (x, .16, z0), par=e, seg=24, name='column', smooth=40); lathe([(.060, h - .14), (.092, h - .07), (.075, h - .05), (.060, h - .05)], g, (x, .155, z0), par=e, seg=24, name='capital')
    for z in (2.62, 4.02, 5.42):      # swags of red cloth hang from the floor above into every box
        for x in (-2.12, -.68, .68, 2.12):
            if z > 5: continue
            for q in (-1, 1): bm = bmesh.new(); V = [[bm.verts.new((x + q * (.70 - u * (.52 * (1 - v) ** 1.3 + .10)), .30 + .03 * math.sin(u * 21), z + .44 - .80 * v - .10 * u * (1 - v) * 0)) for v in [k / 14 for k in range(15)]] for u in [k / 24 for k in range(25)]]; [bm.faces.new((V[i][k], V[i + 1][k], V[i + 1][k + 1], V[i][k + 1])) for i in range(24) for k in range(14)]; obj('swag', bm, rd, (0, 0, 0), par=M_, smooth=180)
    box((14, 12, .12), cr, (0, y - 4.2, 6.05), bev=0)
    C_ = empty('CHANDELIER', (0, y - 1.7, 4.35)); [tube([(r * math.cos(t), r * math.sin(t), z) for t in (6.283 * k / 28 for k in range(28))], .016, g, C_, 'ring', True) for r, z in ((.62, 0), (.36, .26))]; tube([(0, 0, -.12), (0, 0, 1.6)], .014, g, C_, order=2); food.blob(.09, g, (0, 0, -.10), (1, 1, 1.2), C_, bump=0); lm = mats.emit('h_lamp', (1, .74, .38), 2.4)
    for r, z, n in ((.62, 0, 12), (.36, .26, 8)):
        for k in range(n): t = 6.283 * k / n; lathe([(.014, 0), (.014, .10), (0, .10)], mats.flat('waxw', (.92, .86, .70)), (r * math.cos(t), r * math.sin(t), z), par=C_, seg=10); q = food.blob(.022, lm, (r * math.cos(t), r * math.sin(t), z + .135), (.8, .8, 1.5), C_, bump=0); q.visible_shadow = False; tube([(0, 0, z + .5), (r * .5 * math.cos(t), r * .5 * math.sin(t), z + .24), (r * math.cos(t), r * math.sin(t), z)], .005, g, C_, 'chain')
    for x, en in ((-2.2, 85), (2.2, 85), (0, 60)): l = bpy.data.lights.new('hl', 'POINT'); l.energy = en; l.color = (1, .74, .44); l.shadow_soft_size = .3; o = link(bpy.data.objects.new('hl', l)); o.location = (x, y - 2.0, 3.6 if x else 4.0)


def drapewall(x0, x1, z0, z1, y, name, amp=.07, tie=None, seed=0, n=90):
    """heavy theatre curtain; tie = (x, z) gathers it to the side"""
    rd = paint('velvet2', (.46, .030, .045), 'cloth', src='obj', light=(.80, .11, .10), dark=(.16, .008, .016)); bm = bmesh.new(); m = 26; V = []
    for i in range(n + 1):
        u = i / n; row = []
        for j in range(m + 1):
            v = j / m; z = z1 + (z0 - z1) * v; x = x0 + (x1 - x0) * u; k = 1.0
            if tie: g_ = math.exp(-((z - tie[1]) / .75) ** 2) if z > tie[1] else math.exp(-((z - tie[1]) / 1.6) ** 2); x = x + (tie[0] - x) * .72 * g_; k = 1 - .35 * g_
            row.append(bm.verts.new((x, y + amp * k * (math.sin(u * n * .52 + seed) + .4 * math.sin(u * n * .21 + 2 * seed)), z)))
        V.append(row)
    [bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1])) for i in range(n) for j in range(m)]; return obj(name, bm, rd, smooth=180)


def stage(y=2.6, tiers=True):
    """the stage: worn boards, red curtains tied to both sides, behind them painted scenery in layers (columns, trees, a temple on a hill, sky), steps for the players, kettledrums, a double bass, desks with candles, footlights"""
    rk.boards('stageb', 9, 6.4, paint('stagew', (.36, .18, .075), 'wood', tone=.24), .19, .03, loc=(0, 1.0, 0), along='y', lens=1.7); box((9.2, 6.5, .02), rk.DARK(), (0, 1.0, -.06), bev=0); g = gilt()
    drapewall(-2.6, -.55, 0, 4.7, y + .30, 'curtL', tie=(-1.95, 1.35), seed=1); drapewall(.55, 2.6, 0, 4.7, y + .30, 'curtR', tie=(1.95, 1.35), seed=3); V_ = drapewall(-2.6, 2.6, 3.25, 4.7, y + .10, 'pelmet', .06, seed=2); [tube([(q * 1.45, y + .16, 1.42), (q * 1.9, y + .12, 1.30), (q * 2.35, y + .16, 1.42)], .030, g, None, 'tieback') for q in (-1, 1)]; [food.blob(.05, g, (-2.55 + .30 * i, y + .02, 3.22), (.6, .6, 1.5), bump=0) for i in range(18)]
    sk = rk.hills; panel(9, 6, mats.emit('backsky', (.52, .66, .74), .62), (0, y + 3.6, 2.4)); [cloud((x, y + 3.4, z), s, 70 + i) for i, (x, z, s) in enumerate(((-1.0, 3.0, .8), (.9, 2.5, .6), (.1, 3.6, .7)))] if 0 else None
    def flat(name, pts, col, yy, li=None): bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .03, 0), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, paint(name, col, 'plaster', src='obj', tone=.22, light=li), (0, yy, 0), bev=.004)
    flat('hillflat', [(-3, 0), (3, 0), (3, 1.3), (1.9, 1.75), (1.0, 1.55), (.2, 1.95), (-.8, 1.6), (-1.7, 1.95), (-3, 1.4)], (.24, .40, .30), y + 3.0, (.46, .60, .42)); flat('hillflat2', [(-3, 0), (3, 0), (3, 1.0), (2.0, .85), (.9, 1.25), (-.2, .95), (-1.2, 1.3), (-3, .9)], (.16, .32, .12), y + 2.4, (.36, .50, .18))
    T_ = empty('TEMPLE', (.22, y + 2.75, 1.72)); T_.scale = (.8,) * 3; st = paint('tempst', (.80, .74, .60), 'stone', src='obj'); box((1.1, .12, .08), st, (0, 0, 0), par=T_); [lathe([(.045, 0), (.036, .50)], st, (-.42 + .21 * i, 0, .08), par=T_, seg=14) for i in range(5)]; box((1.1, .12, .08), st, (0, 0, .58), par=T_); bm = bmesh.new(); V = [bm.verts.new(p) for p in ((-.58, -.06, .66), (.58, -.06, .66), (0, -.06, .92))]; bm.faces.new(V); obj('gable', bm, st, par=T_)
    W_ = paint('prosc', (.74, .62, .44), 'plaster', tone=.06, src='obj'); dm = paper('hallp', (.34, .035, .045), (.24, .02, .03), (.55, .20, .08), 'leaf', 2.2)      # the front wall of the stage: columns, damask, gilt; closes the view at both sides
    for q in (-1, 1): inwall(5.0, 6.4, 'PROSC%d' % q, (q * 5.05 - 2.5, y + .55, 0), 0, (), 7, (.20, .07, .035), .9, dm, crown=False); [lathe([(.15, 0), (.16, .10), (.12, .18), (.105, 2.6), (.10, 4.4), (.15, 4.5), (.16, 4.65)], W_, (q * x, y + .22, 0), seg=32, name='bigcol', smooth=40) for x in (2.72, 4.3)]; [lathe([(.101, z), (.13, z + .04), (.101, z + .08)], g, (q * x, y + .22, 0), seg=32, name='colring') for x in (2.72, 4.3) for z in (.30, 4.2)]
    box((16, .5, 1.6), W_, (0, y + .40, 4.65), bev=.03); box((16, 9, .1), W_, (0, y - 3.5, 6.2), bev=0)
    R = random.Random(4)
    for q in (-1, 1):
        for j, (yy, k) in enumerate(((1.0, 1.0), (1.7, .8))): x = q * (1.45 - .35 * j); tube([(x, y + yy, 0), (x + .04, y + yy, .9), (x - q * .05, y + yy, 1.6)], .06 * k, paint('flattrunk', (.30, .17, .08), 'wood', src='obj'), None, 'trunk'); [food.blob(.30 * k * R.uniform(.7, 1.1), food.P_('flatleaf%d' % (i % 2), ((.10, .27, .09), (.20, .38, .10))[i % 2], light=((.24, .42, .14), (.42, .56, .18))[i % 2]), (x + R.uniform(-.38, .38) * k, y + yy + R.uniform(-.05, .05), 1.75 + R.uniform(-.25, .75)), (1, .25, .85), bump=.2, seed=i + 9 * j) for i in range(9)]
    l = bpy.data.lights.new('scenery', 'AREA'); l.energy = 80; l.size = 3; l.color = (1, .90, .70); o = link(bpy.data.objects.new('scenery', l)); o.location = (0, y + .9, 4.6); o.rotation_euler = (.35, 0, 0)
    if tiers:
        P = Pieces(5); P.add((4.4, 1.0, .02), (0, y - .48, .26), bev=.004); [P.add((4.4 / 14 - .006, .03, .25), (-2.2 + 4.4 / 14 * (i + .5), y - .98, .125), bev=.004, axis=2) for i in range(14)]; P.make('riser', paint('riserw', (.28, .13, .05), 'wood', tone=.16)); cu = paint('copperk', (.72, .30, .12), 'metal', src='obj', metal=.6, rough=.3, light=(1, .62, .34))
        for q, x in ((0, -1.42), (1, -1.02)): lathe([(.05, .10), (.17, .20), (.235, .40), (.235, .46)], cu, (x, y - .45, .27), seg=36, name='kettle', smooth=50); lathe([(0, .475), (.236, .470), (.246, .455), (.236, .44)], mats.flat('drumskin', (.88, .82, .68), .6), (x, y - .45, .27), seg=36); [tube([(x + .24 * math.cos(t), y - .45 + .24 * math.sin(t), .73), (x + .24 * math.cos(t), y - .45 + .24 * math.sin(t), .60)], .009, rk.BRASS(), None, 'lug', order=2) for t in (6.283 * k / 8 for k in range(8))]; [tube([(x + .13 * math.cos(t), y - .45 + .13 * math.sin(t), .46), (x + .20 * math.cos(t), y - .45 + .20 * math.sin(t), .275)], .012, rk.IRON(), None, 'dleg', order=2) for t in (.5, 2.6, 4.7)]
        B = violin(); B.scale = (3.9, 3.9, 3.9); B.location = (1.46, y - .35, .30); B.rotation_euler = (-.12, .10, .15)
    for i in range(11): x = -2.0 + .40 * i; lathe([(.07, 0), (.07, .02), (.055, .10), (.04, .10), (.05, .02), (0, .02)], rk.BRASS(), (x, -.78, 0), seg=18, name='footlight'); q = food.blob(.032, mats.emit('h_foot', (1, .72, .34), 2.0), (x, -.76, .10), bump=0); q.visible_shadow = False
    for x in (-1.6, 1.6): l = bpy.data.lights.new('sl', 'POINT'); l.energy = 78; l.color = (1, .78, .50); l.shadow_soft_size = .25; o = link(bpy.data.objects.new('sl', l)); o.location = (x, -1.6, 2.9)


def podium(loc, w=1.0, d=.66, h=.20):
    """conductor's box: two steps of oak panels, red carpet on top held by brass strips"""
    e = empty('PODIUM', loc); P = Pieces(3); [P.add((w / 4 - .01, .03, h - .05), (-w / 2 + w / 4 * (i + .5), -d / 2, h / 2), bev=.010, axis=2) for i in range(4)]; P.add((w, d, .05), (0, 0, h - .03), bev=.010); P.add((w + .06, d + .06, .05), (0, 0, .025), bev=.012); P.add((w - .02, d - .06, h - .06), (0, .01, h / 2), bev=.004); P.make('podium', rk.OAK(), e); box((w - .10, d - .06, .008), paint('carpet', (.42, .03, .05), 'cloth', src='obj'), (0, 0, h - .006), par=e, bev=.002); [box((w - .08, .014, .010), rk.BRASS(), (0, q * (d / 2 - .035), h - .004), par=e, bev=.002) for q in (-1, 1)]; return e


def dinnerwall(curtain=False, lit=True, seed=6):
    """the house of the family from the street: one tall window, 2 metres wide (x -1..1, z .56..2.16); with `curtain` the red curtain behind it is shut and glows"""
    w = 6.4; H = ((w / 2 - 1.0, w / 2 + 1.0, .56, 2.16), (.30, .95, .86, 1.80), (w - .95, w - .30, .86, 1.80), (1.0, 1.7, 3.1, 4.2), (w / 2 - .35, w / 2 + .35, 3.1, 4.2), (w - 1.7, w - 1.0, 3.1, 4.2)); e = outwall(w, 5.6, 'TOWNWALL', (-w / 2, -.30, 0), 0, H, (.60, .50, .42), (.36, .10, .06), seed, None, openw=(0,), closed=(0,), lit=(3,)); P = Pieces(4); [P.add((2.10, .05, .10), (w / 2, .05, z), bev=.008) for z in (.585, 2.135)]; [P.add((.10, .045, 1.70), (x, .055, 1.36), bev=.008, axis=2) for x in (w / 2 - .985, w / 2 + .985)]; P.make('winframe', paint('casing', (.70, .62, .46), 'wood', tone=.05, grain=.5), e)
    if curtain:
        c = drapewall(-1.12, 1.12, .50, 2.40, .06, 'shutcurt', .035, seed=2); c.data.materials.clear(); m = paint('curtglow', (.86, .16, .07), 'cloth', src='obj', light=(1, .44, .16)); c.data.materials.append(m); l = bpy.data.lights.new('cg', 'AREA'); l.energy = 30; l.size = 1.4; l.color = (1, .55, .25); o = link(bpy.data.objects.new('cg', l)); o.location = (0, -.28, 1.4); o.rotation_euler = (math.pi / 2, 0, math.pi)
    l = bpy.data.lights.new('wg', 'AREA'); l.energy = 34; l.size = 1.6; l.color = (1, .62, .28); o = link(bpy.data.objects.new('wg', l)); o.location = (0, -.34, 1.5); o.rotation_euler = (-1.15, 0, 0); flagsn(1.6, True); [bench((x, -.62, 0)) for x in ()]; settings_tub((-1.62, -.62, 0)); barrel((1.52, -.62, 0), .9); return e


def settings_tub(loc): return tubtree(loc, 1.05, 6)


def bed(loc, w=1.25, l=.80, h=.40, quilt=((.60, .10, .08), (.84, .76, .58)), rz=0.0):
    """oak bed seen from the long side... the foot end faces the lens: posts with balls, panelled foot board, thick mattress, patchwork quilt hanging over"""
    e = empty('BED', loc); e.rotation_euler = (0, 0, rz); P = Pieces(4); [P.add((.07, .07, H_), (q * w / 2, y, H_ / 2), bev=.012, axis=2) for q in (-1, 1) for y, H_ in ((-l / 2, .50), (l / 2, .95))]; [P.add((w - .08, .035, .30), (0, y, z), bev=.012) for y, z in ((-l / 2, .25), (l / 2, .62))]; P.add((w, .05, .05), (0, l / 2, .82), bev=.014); [P.add((.045, l, .12), (q * w / 2, 0, .28), bev=.01, axis=1) for q in (-1, 1)]; P.make('bed', rk.OAK(), e); [food.blob(.045, rk.OAK(), (q * w / 2, y, H_ + .03), par=e, bump=0) for q in (-1, 1) for y, H_ in ((-l / 2, .50), (l / 2, .95))]; box((w - .06, l - .06, .16), paint('sheet', (.82, .78, .68), 'cloth', src='obj'), (0, 0, .24), par=e, bev=.05)
    def pat(g, v, c): x, y, z = g.xyz(v); k = g.m('FLOOR', g.mul(x, 7)); j = g.m('FLOOR', g.mul(g.add(y, g.mul(z, -1)), 7)); m = g.m('ABSOLUTE', g.m('FRACT', g.mul(g.add(k, j), .5))); return g.mix(g.rng(m, .2, .3, 0, 1), c, quilt[1])
    bm = bmesh.new(); n, m = 30, 24; V = [[bm.verts.new((-w / 2 - .02 + (w + .04) * i / n, -l / 2 - .02 + (l * .82) * j / m, h + .045 + .020 * math.sin(i * .9) * math.sin(j * .8) + .05 * math.sin(math.pi * i / n) ** .5)) for j in range(m + 1)] for i in range(n + 1)]
    for i in range(n + 1): t = bm.verts.new((V[i][0].co.x, -l / 2 - .055 + .012 * math.sin(i * 1.3), h - .20)); V[i].insert(0, t)
    [bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1])) for i in range(n) for j in range(m + 1)]; obj('quilt', bm, paint('quilt%02x' % int(quilt[0][0] * 255), quilt[0], 'cloth', src='obj', pattern=pat), par=e, smooth=180); return e


FL = (0.0, 1.66, 3.32, 4.98)      # floor levels of the cut-open house


def dollhouse():
    """the jail house cut open like a doll's house: cell in the cellar, two bedrooms above it, tiled roof with the chimney, the moon behind, the town around"""
    W_ = 2.2; D_ = 1.5; st = paint('jailst', (.42, .39, .37), 'stone', tone=.24); br = paint('cutbrick', (.52, .19, .10), 'stone', tone=.22); pl = paint('cutplaster', (.74, .66, .50), 'plaster')
    for q in (-1, 1):
        x = q * (W_ / 2 + .12); P = Pieces(5 + q); n = int(FL[3] / .115); [P.add((.105, .22, .10), (x + (.055 if (i + j) % 2 else -.055) * 1.0, .11, .055 + .115 * i), bev=.008, jit=.003) for i in range(n) for j in (0, 1)]; P.make('cutbricks', br); rk.wall('sidew', D_, FL[3], st, (), .24, (.26, .32), (.35, .7), loc=(x + q * .11, .02 if q > 0 else D_, 0), rot=(0, 0, q * math.pi / 2), seed=9 + q); box((.03, D_, FL[3]), pl, (q * W_ / 2, D_ / 2 + .02, 0), bev=0)
    wd = paint('joist', (.34, .17, .07), 'wood', tone=.16)
    for i, z in enumerate(FL[1:]): P = Pieces(i); [P.add((.13, D_, .12), (-W_ / 2 + .12 + (W_ - .24) * k / 5, D_ / 2, z - .10), bev=.012, axis=1) for k in range(6)]; [P.add((W_ + .44, .20, .035), (0, .10 + .205 * k, z - .02), bev=.006) for k in range(7)]; P.make('floor%d' % i, wd)
    rk.wall('cellback', W_, 1.6, paint('cellst', (.36, .34, .35), 'stone', tone=.24), (), .2, (.26, .32, .22), (.35, .7), loc=(-W_ / 2, D_, 0), seed=3); rk.flags('cellfloor', W_, D_, paint('cellfl', (.36, .32, .30), 'stone', tone=.26), (0, D_ / 2, .02), (.3, .5), (.25, .4), seed=4)
    inwall(W_, 1.62, 'ROOM1', (-W_ / 2, D_, FL[1]), 0, ((1.35, 1.95, .70, 1.30),), 3, (.20, .11, .05), .55, paper('jp1', (.36, .46, .42), (.24, .34, .32), (.66, .62, .42), 'trellis', 3.0), crown=False); inwall(W_, 1.62, 'ROOM2', (-W_ / 2, D_, FL[2]), 0, ((.22, .82, .70, 1.30),), 4, (.22, .10, .05), .55, paper('jp2', (.62, .44, .30), (.48, .28, .20), (.86, .70, .42), 'star', 3.0), crown=False)
    # roof: rows of clay tiles, gutter board to walk on, dormer, chimney
    T_ = Pieces(11); n = 13; sl = .92
    for r in range(11):
        for k in range(n + r % 2): T_.add(((W_ + .9) / n - .010, .20, .028), Matrix.Translation((-(W_ + .9) / 2 + (W_ + .9) / n * (k + .5 - .5 * (r % 2)), -.02 + .14 * r * math.cos(sl), FL[3] + .10 + .14 * r * math.sin(sl))) @ Matrix.Rotation(sl - .10, 4, 'X'), bev=.010, jit=.006, axis=1)
    box((W_ + .86, 1.66, .02), rk.DARK(), (0, -.02 + .72 * math.cos(sl) + .04 * math.sin(sl), FL[3] + .10 + .72 * math.sin(sl) - .055 * math.cos(sl)), (sl, 0, 0), bev=0, base=False, name='roofboard'); box((W_ + .86, .03, .16), rk.DARK(), (0, -.02, FL[3] - .10), bev=0, name='eaves')      # no night sky between the tiles
    T_.make('tiles', paint('claytile', (.50, .155, .070), 'clay', tone=.26)); G_ = Pieces(2); G_.add((W_ + 1.0, .24, .05), (0, -.20, FL[3] + .035), bev=.012); [G_.add((.08, .20, .14), (-W_ / 2 - .3 + .28 * i, -.14, FL[3] - .06), bev=.012, axis=1) for i in range(11)]; G_.make('gutter', wd); P = Pieces(6); cx, cy, z0, n = .62, .62, FL[3] + .46, 13; box((.36, .26, n * .078), rk.DARK(), (cx, cy, z0), bev=0, name='chimcore')
    for r in range(n):
        for sx, sy, lx, ly in ((0, -1, .42, .05), (0, 1, .42, .05), (1, 0, .05, .30), (-1, 0, .05, .30)):
            L_ = max(lx, ly); m_ = 3 if r % 2 else 2; ed_ = L_ / m_
            for q in range(m_): t_ = -L_ / 2 + ed_ * (q + .5); P.add((ed_ - .010, .055, .068) if lx > ly else (.055, ed_ - .010, .068), (cx + sx * .185 + (t_ if lx > ly else 0), cy + sy * .135 + (0 if lx > ly else t_), z0 + .039 + r * .078), bev=.007, jit=.002)
    P.add((.52, .40, .07), (cx, cy, z0 + n * .078 + .035), bev=.014); P.make('chimney', br); [lathe([(.070, 0), (.085, .02), (.068, .18), (.082, .20), (.055, .20), (.045, .05)], paint('pot', (.60, .24, .10), 'clay', src='obj'), (cx + q * .11, cy, z0 + n * .078 + .068), seg=22, name='pot') for q in (-1, 1)]
    import settings; H = settings.houses(True)
    for i, (x, y, z, s, k) in enumerate(((-3.6, 3.4, 0, 1.25, 0), (3.7, 3.0, 0, 1.3, 2), (-1.0, 6.5, 0, 1.3, 3), (1.9, 7.5, 0, 1.35, 1), (-5.6, 7.0, 0, 1.4, 4), (5.4, 8.0, 0, 1.4, 0))): rk.place(H[k], (x, y, z), 0, s)
    from scenes_city import church; church(Vector((-3.4, 17, 0)), .2, 1.05, True); flagsn(1.0, True); mo = ball3(1.5, mats.emit('b_moon', (1.0, .93, .74), 1.15), (3.4, 24, 9.0), sc=(1, .2, 1)); noshadow(mo)
    for z, e_, c in ((FL[0] + 1.35, 16, (1, .62, .30)), (FL[1] + 1.35, 22, (1, .74, .44)), (FL[2] + 1.35, 22, (1, .70, .40))): l = bpy.data.lights.new('rm', 'POINT'); l.energy = e_; l.color = c; l.shadow_soft_size = .12; o = link(bpy.data.objects.new('rm', l)); o.location = (-.25, .30, z)


def boat(loc, rz=0.0, s=1.0):
    """rowing boat: planked hull with a red rim, two thwarts, oars laid in"""
    e = empty('BOAT', loc); e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; n = 20; bm = bmesh.new(); V = []
    for i in range(n + 1):
        u = 2 * i / n - 1; w = .40 * (1 - abs(u) ** 2.6) + .015; k = .06 * u * u + .10 * abs(u) ** 4; row = [bm.verts.new((u * 1.15, w * q, z + k)) for q, z in ((-1, .36), (-.94, .24), (-.80, .12), (-.5, .03), (0, 0), (.5, .03), (.80, .12), (.94, .24), (1, .36))]; V.append(row)
    [bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1])) for i in range(n) for j in range(8)]; o = obj('hull', bm, paint('boatw', (.16, .34, .30), 'wood', src='obj', tone=.14), par=e, smooth=40); m = o.modifiers.new('sol', 'SOLIDIFY'); m.thickness = .025; [tube([(2.3 * i / n - 1.15, q * (.40 * (1 - abs(2 * i / n - 1) ** 2.6) + .015), .37 + .06 * (2 * i / n - 1) ** 2 + .10 * abs(2 * i / n - 1) ** 4) for i in range(n + 1)], .020, paint('boatrim', (.62, .10, .06), 'wood', src='obj'), e, 'rim') for q in (-1, 1)]; P = Pieces(3); [P.add((.16, .70, .03), (x, 0, .27), bev=.006, axis=1) for x in (-.45, .30)]; P.make('thwart', rk.OAK(), e); [tube([(-.9, q * .15, .33), (.85, q * .18, .36)], .013, rk.OAKR(), e, 'oar', order=2) for q in (-1, 1)]; return e


def canal():
    """tow path: earth with two cart ruts, stones and puddles, grass and flowers on both sides, cut quay stones, a boat, on the far bank a quay wall, fence, trees, houses, laundry, church and hills. he walks at y = .95"""
    import settings; tr = lambda g, x, y: g.rng(g.m('ABSOLUTE', g.add(g.add(y, -1.95), g.mul(g.m('SINE', g.mul(x, 1.7)), .06))), .48, .72, 1, 0); ground((40, 6), rk.turf('tow_turf', path=tr, dark=(.045, .11, .012), mid=(.12, .25, .02), light=(.32, .44, .06)), (0, -1.0, 0), 8); R = random.Random(8); so = paint('rutsoil', (.17, .090, .042), 'plaster', src='obj', tone=.05)
    AV = [(x + .20, 1.60, x + .72, 1.95) for x in (-2.0, -.05, 2.0)]; rick_tree.grass('tw0', [(-4, -1.6, 4.5, .28)], 0, 60, (.04, .12), 4); rick_tree.grass('tw1', [(-4, 1.58, 4.5, 1.84)], 0, 80, (.05, .15), 5, None, AV); P = Pieces(3)
    stp = [paint('pebble%d' % i, c, 'stone', src='obj') for i, c in enumerate(((.46, .42, .36), (.34, .31, .29), (.60, .54, .44)))]; [food.blob(R.uniform(.014, .045), stp[i % 3], (R.uniform(-4, 4.4), R.uniform(.34, 1.58) if i % 3 else R.choice((.36, 1.56)) + R.uniform(-.06, .06), .008), (1.2, 1, .6), bump=.14, seed=i, seg=10) for i in range(110)]
    for x, y, r in ((-1.1, 1.24, .20), (1.35, .70, .24), (3.0, 1.22, .20)): bm = bmesh.new(); bm.faces.new([bm.verts.new((x + r * (1 + .22 * math.sin(3 * t + x) + .1 * math.sin(5 * t)) * 1.5 * math.cos(t), y + r * .42 * (1 + .2 * math.sin(2 * t + x)) * math.sin(t), .006)) for t in (6.283 * k / 30 for k in range(30))]); obj('puddle', bm, __import__('flora').stillwater('puddlew', (.12, .10, .08), (.26, .27, .27), 2.0, 5.0))
    import flora; flora.meadow([(R.uniform(-4, 4.4), R.uniform(-1.4, .15) if i % 3 else R.uniform(1.62, 1.8)) for i in range(120)], 1.0)
    st = paint('quayst', (.62, .57, .48), 'stone', tone=.20); Q = Pieces(6); [Q.add((.58 + .03 * (i % 3), .26, .14), (-6 + .62 * i, 1.99, -.02), bev=.022, jit=.005) for i in range(20)]; Q.make('quay', st); rk.wall('quaywall', 12, .5, st, (), .2, (.2, .24), (.4, .7), loc=(-6, 2.08, -.60)); ground((60, 5.4), flora.stillwater('b_wat2'), (0, 4.7, -.24)); boat((1.5, 3.25, -.36), .22, 1.0); boat((-2.7, 5.6, -.36), -.12, 1.0)
    rk.wall('farquay', 40, .75, st, (), .3, (.25,), (.5, .9), loc=(-20, 7.2, -.45), seed=5); ground((90, 50), rk.turf('bank_turf', dark=(.045, .11, .012), mid=(.12, .25, .02), light=(.32, .44, .06)), (0, 32.3, .28), 8); fw = Pieces(5); [fw.add((.09, .09, .70), (-10 + 1.2 * i, 7.8, .60), bev=.016, axis=2) for i in range(18)]; [fw.add((1.24, .05, .08), (-9.4 + 1.2 * i, 7.75, z), bev=.014, jit=.01) for i in range(17) for z in (.58, .84)]; fw.make('fence', paint('ladw', (.46, .24, .09), 'wood', tone=.12))
    H = settings.houses(False, 'wien'); [rk.place(H[(i * 2 + 1) % 5], (x, 11.4 + .8 * (i % 2), .28), .12 * (i % 3 - 1), 1.25) for i, x in enumerate((-8.6, -4.9, -.4, 3.5, 7.4, 11.2))]; [settings.laundry((x, 9.6, 2.4), (x + 2.6, 9.4, 2.5), i) for i, x in enumerate((-3.4, 1.6))]
    for i, (x, y, s) in enumerate(((-6.6, 9.2, 1.5), (-2.6, 9.6, 1.3), (1.7, 9.0, 1.5), (5.4, 9.4, 1.4), (9.3, 9.0, 1.5))): o = link(bpy.data.objects.new('ft', rick_tree.far_tree_mesh(i))); k_ = s * 1.9; o.location = (x, y, .28 + k_ * .5); o.scale = (k_,) * 3
    from scenes_city import church; church(Vector((-1.8, 27, .3)), .15, 1.1); rk.hills('ch1', 48, 170, 13, 3, ((.05, .13, .04), (.20, .32, .08)), k=.25, z0=0); rk.hills('ch2', 100, 320, 27, 7, ((.05, .12, .06), (.16, .27, .12)), k=.5, z0=0)


def coach():
    """the mayor's town coach, front at +x: crimson body with gilt frames hung on leather straps between four C-springs, iron axles through all hubs, big spoked wheels, driver's bench, lamps, crest, footboard, shafts. returns (root, body, wheels, radii)"""
    C = empty('COACH'); B = empty('CBODY', (0, 0, 0), C); rd = paint('lacquer', (.46, .020, .035), 'plaster', src='obj', tone=.03, rough=.18, light=(.80, .12, .10), dark=(.20, .005, .012)); g = gilt(); ir = rk.IRON(); cu = paint('coachcu', (.12, .20, .34), 'cloth', src='obj'); W = .84; y0 = W / 2
    prof = [(-.60, .98), (-.56, .74), (-.42, .60), (-.16, .54), (.16, .54), (.38, .62), (.50, .78), (.54, .98)]
    for q in (-1, 1):
        bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in prof]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .04, 0), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj('cside', bm, rd, (0, q * y0 - .02, 0), par=B, bev=.01, smooth=30); tube([(x * .985, q * (y0 + .024), z) for x, z in prof], .014, g, B, 'trim', order=2)
        [box((.055, .045, .66), rd, (x, q * y0, .97), par=B, bev=.012) for x in (-.575, -.20, .15, .515)]; box((1.18, .05, .05), g, (-.03, q * (y0 + .005), .965), par=B, bev=.012); box((1.18, .045, .05), rd, (-.03, q * y0, 1.59), par=B, bev=.01)
        for x0, x1 in ((-.545, -.23), (-.17, .12), (.18, .485)): tube([(x0, q * (y0 + .03), 1.02), (x0, q * (y0 + .03), 1.50), ((x0 + x1) / 2, q * (y0 + .03), 1.57), (x1, q * (y0 + .03), 1.50), (x1, q * (y0 + .03), 1.02)], .010, g, B, 'wframe', True, 2)
        tube([(-.185, q * (y0 + .026), .985), (-.185, q * (y0 + .026), .62), (.135, q * (y0 + .026), .62), (.135, q * (y0 + .026), .985)], .008, g, B, 'doorline', order=2); food.blob(.022, g, (.10, q * (y0 + .045), .90), par=B, bump=0); lathe([(0, 0), (.075, 0), (.070, .014), (0, .018)], g, (-.025, q * (y0 + .02), .80), (q * -math.pi / 2, 0, 0), B, 28, 'crest'); [tube([(-.025 + p * .025, q * (y0 + .042), .77), (-.025 + p * .04, q * (y0 + .042), .81), (-.025, q * (y0 + .042), .845)], .007, rd, B, 'crestmark') for p in (-1, 1)]
        for x in (-.40, .36): tube([(x - .09, q * (y0 + .026), .80), (x - .03, q * (y0 + .026), .87), (x + .05, q * (y0 + .026), .80), (x, q * (y0 + .026), .75), (x - .02, q * (y0 + .026), .80)], .009, g, B, 'curl')
        L = empty('CLAMP', (.60, q * (y0 + .06), 1.20), B); tube([(-.08, 0, -.02), (0, 0, -.06), (0, 0, 0)], .011, ir, L); lathe([(.030, 0), (.045, .03), (.055, .16), (.030, .19), (.012, .24), (0, .25)], g, par=L, seg=8, smooth=10); lathe([(.040, .04), (.049, .15)], mats.emit('p_lamp', (1, .70, .32), .95), par=L, seg=8); box((.20, .20, .02), ir, (-.02, q * (y0 + .12), .42), par=B, bev=.004); [tube([(x, q * (y0 + .06), .43), (x, q * (y0 - .02), .56)], .009, ir, B, order=2) for x in (-.10, .06)]
    box((.04, W, .66), rd, (-.575, 0, .97), par=B, bev=.01); box((.04, W, .24), rd, (-.555, 0, .74), par=B, bev=.01); box((.04, W, .66), rd, (.515, 0, .97), par=B, bev=.01); box((1.04, W - .04, .04), rk.OAK(), (0, 0, .56), par=B); box((1.02, .02, .60), cu, (-.03, y0 - .04, 1.0), par=B, bev=0); box((1.0, W - .1, .02), mats.flat('o_in', (.10, .04, .035), .9), (-.03, 0, .98), par=B, bev=0)
    P = empty('ROOF', (0, 0, 1.64), B); box((1.30, W + .14, .05), rd, (-.03, 0, 0), par=P, bev=.020); box((1.20, W + .02, .07), rd, (-.03, 0, .045), par=P, bev=.035); [tube([(-.64, q * (y0 + .06), .06), (-.03, q * (y0 + .075), .09), (.58, q * (y0 + .06), .06)], .016, g, P, 'cornice') for q in (-1, 1)]; [lathe([(.02, 0), (.045, .03), (.03, .06), (.05, .10), (.03, .15), (0, .19)], g, (x, q * (y0 + .02), .06), par=P, seg=16, name='finial') for x in (-.60, .54) for q in (-1, 1)]; food.blob(.07, g, (-.03, -y0 - .02, .13), (1.4, .4, 1), P, bump=.2); [tube([(-.03 + p * .06, -y0 - .02, .10), (-.03 + p * .17, -y0 - .02, .17), (-.03 + p * .27, -y0 - .02, .08)], .014, g, P) for p in (-1, 1)]
    S_ = empty('BENCHBOX', (.84, 0, 0), C); box((.36, .80, .16), paint('velvet', (.36, .02, .05), 'cloth', src='obj'), (0, 0, .98), par=S_, bev=.04); box((.34, .76, .16), rd, (0, 0, .82), par=S_, bev=.02); [tube([(q * .10, p * .30, .82), (q * .16, p * .26, .50)], .016, ir, S_, order=2) for p in (-1, 1) for q in (-1, 1)]; box((.30, .74, .03), rk.OAK(), (.36, 0, .66), (0, -.35, 0), par=S_, bev=.006); [tube([(.10, p * .34, .84), (.34, p * .34, .68)], .012, ir, S_, order=2) for p in (-1, 1)]; [tube([(-.16, p * .40, .98), (-.16, p * .42, 1.16), (.14, p * .42, 1.14), (.16, p * .40, .98)], .014, g, S_, 'arm') for p in (-1, 1)]
    WH, RR = [], []
    for x, r in ((-.78, .50), (.86, .36)):
        tube([(x, -.60, r), (x, .60, r)], .024, ir, C, 'axle', order=2); [WH.append(rk.wheel(r, 12 if r > .4 else 10, C, (x, q * .56, r), wood=paint('wheelgold', (.66, .36, .07), 'wood', src='obj', tone=.10), width=.055, hub=.08)) or RR.append(r) for q in (-1, 1)]
    box((1.66, .09, .08), rk.OAK(), (.04, 0, .43), par=C, bev=.012); [box((.12, .76, .08), rk.OAK(), (x, 0, r + .01), par=C, bev=.012) for x, r in ((-.78, .50), (.86, .36))]
    for q in (-1, 1):      # C-springs and the straps the body hangs on
        for x, d, r in ((-.78, 1, .50), (.70, -1, .36)): tube([(x + d * .04, q * .30, r + .06), (x - d * .10, q * .30, r + .18), (x - d * .12, q * .30, r + .42), (x - d * .0, q * .30, r + .56), (x + d * .12, q * .30, r + .50)], .021, ir, C, 'cspring'); tube([(x + d * .12, q * .30, r + .50), (x + d * .20, q * .30, .74), (x + d * .32, q * .30, .58)], .013, paint('strap', (.22, .08, .03), 'cloth', src='obj'), C, 'strap')
        tube([(.90, q * .30, .40), (1.3, q * .34, .56), (2.75, q * .34, .62)], .026, rk.OAKR(), C, 'shaft'); [lathe([(.031, 0), (.031, .05)], g, (xx, q * .34, zz), (0, math.pi / 2, 0), C, 16, 'ferrule') for xx, zz in ((1.45, .575), (2.70, .617))]
    return C, B, WH, RR


def squash(o, dent=(.02, 0, .0), depth=.075, sag=.10):
    """a pillow somebody hugs: a deep dent under the arm, the ends droop, the outline gets uneven"""
    me = o.data; W = max(abs(v.co.x) for v in me.vertices); D_ = max(abs(v.co.y) for v in me.vertices)
    for v in me.vertices:
        x, y, z = v.co; u = x / W; g = math.exp(-((z - dent[2] - .10 * u) / .055) ** 2) * math.exp(-(u / .75) ** 4)
        v.co.y += (depth if y < 0 else 0) * g * min(1, abs(y) / (.35 * D_)); v.co.z += -sag * u * u + .022 * math.sin(7 * u + 1) * abs(z) / .2 + (.028 * (1 - g) * math.copysign(1, z) * abs(z) / .2); v.co.x *= 1 - .10 * g


def plume(par, loc, s=1.0):
    """a parade horse's plume: one tall ostrich feather in a gold cup that curls over at the tip, two short ones beside it; each feather is one soft leaf with a notched edge and a pale quill"""
    e = empty('PLUME', loc, par); e.scale = (s,) * 3; m = [paint('plumer%d' % i, c, 'cloth', src='obj', light=(1, .34, .22)) for i, c in enumerate(((.62, .025, .035), (.80, .07, .05)))]; qm = mats.flat('quillr', (.95, .80, .62)); lathe([(0, -.02), (.030, -.02), (.034, .0), (.024, .03), (.040, .075), (.034, .075), (0, .05)], gilt(), par=e, seg=18, name='plumecup')
    for n, (q, h, w0, cu) in enumerate(((-.05, .23, .050, .10), (.045, .20, .046, -.06), (0, .47, .072, .17))):
        P = lambda u: Vector((q * u - cu * max(0, u - .45) ** 2 * 2.6, -.010 * n, .06 + h * (math.sin(min(1.32, u * 1.32) * math.pi / 2 * .93) if u < 1 else .9))); N = 34; L, R = [], []
        for k in range(N + 1):
            u = k / N; t = (P(min(1, u + .02)) - P(max(0, u - .02))).normalized(); nm = Vector((t.z, 0, -t.x)); w = w0 * math.sin(math.pi * (.10 + .86 * u)) ** .6 * (1 if k % 3 else .80); dn = t * (-.018 if k % 3 else .0); L.append(P(u) - nm * w + dn); R.append(P(u) + nm * w + dn)
        bm = bmesh.new(); VL, VC, VR = [[bm.verts.new(p + Vector((0, y, 0))) for p in Q] for Q, y in ((L, 0), ([P(k / N) for k in range(N + 1)], -.016), (R, 0))]
        for A_, B_ in ((VL, VC), (VC, VR)): [bm.faces.new((A_[k], B_[k], B_[k + 1], A_[k + 1])) for k in range(N)]
        o = obj('feather', bm, m[n % 2], par=e, smooth=60); md = o.modifiers.new('S', 'SOLIDIFY'); md.thickness = .010; tube([P(k / 10.) + Vector((0, -.022, 0)) for k in range(10)], .0035, qm, e, 'quill')
    return e


def shopfront(y=2.0):
    """poster shop: dark green wooden front with gilt lettering, one big window with the framed poster on show under two brass lamps, rolls in a basket, a globe and a suitcase; street with depth to the right"""
    w = 3.1; e = outwall(w, 6.4, 'SHOPWALL', (-1.72, y, 0), 0, ((1.72 - 1.08, 1.72 + 1.08, .50, 3.30), (.5, 1.1, 4.7, 5.8), (1.9, 2.5, 4.7, 5.8)), (.78, .60, .40), (.34, .10, .06), 8, None, openw=(0,), closed=(0,)); gn = paint('shopgreen', (.045, .15, .11), 'wood', tone=.12, light=(.14, .32, .24)); P = Pieces(4); g = gilt()
    for q in (-1, 1): x = q * 1.20; P.add((.22, .12, 3.30), (x, y - .10, 1.65), bev=.014, axis=2); P.add((.15, .05, 1.0), (x, y - .17, 2.6), bev=.012, axis=2); P.add((.15, .05, 1.2), (x, y - .17, 1.3), bev=.012, axis=2); P.add((.28, .18, .10), (x, y - .11, 3.30), bev=.016); P.add((.28, .18, .22), (x, y - .11, .11), bev=.016)
    P.add((2.72, .16, .46), (0, y - .10, 3.60), bev=.014); P.add((2.86, .26, .07), (0, y - .14, 3.87), bev=.018); P.add((2.80, .22, .05), (0, y - .12, 3.36), bev=.014); [P.add((.42, .06, .32), (-.90 + .45 * i, y - .07, .27), bev=.012) for i in range(5)]; P.add((2.24, .24, .06), (0, y - .10, .47), bev=.014); P.make('shopfront', gn); text('TRAVEL POSTERS', .27, g, (0, y - .195, 3.52)); tube([(-1.22, y - .185, 3.44), (1.22, y - .185, 3.44), (1.22, y - .185, 3.77), (-1.22, y - .185, 3.77)], .008, g, None, 'signline', True, 2)
    F = Pieces(5); [F.add((.05, .05, 2.8), (x, y + .06, 1.9), bev=.008, axis=2) for x in (-1.055, 1.055)]; F.add((2.16, .05, .05), (0, y + .06, 3.27), bev=.008); F.make('glassframe', rk.BRASS()); rm = paint('showback', (.52, .16, .09), 'cloth', src='obj', tone=.06); box((2.5, .05, 3.0), rm, (0, y + 1.0, .45), bev=0); [box((.05, 1.0, 3.0), rm, (q * 1.16, y + .55, .45), bev=0) for q in (-1, 1)]; rk.boards('showfloor', 2.4, 1.0, rk.OAK(), .16, .03, loc=(0, y + .55, .52)); box((2.4, 1.0, .05), rk.DARK(), (0, y + .55, 3.38), bev=0)
    W_, H_ = 1.16, 1.74; pz = 2.24; Y = y + .50; pic('poster_vienna', W_, H_, None, (0, Y - .012, pz)); box((W_ + .02, .03, H_ + .02), mats.flat('p_bk', (.60, .48, .30), .8), (0, Y + .01, pz), base=False, bev=0); Fr = Pieces(8); [Fr.add((W_ + .15, .06, .07), (0, Y - .01, pz + q * (H_ / 2 + .037)), bev=.014) for q in (-1, 1)]; [Fr.add((.07, .06, H_ + .02), (q * (W_ / 2 + .037), Y - .01, pz), bev=.014, axis=2) for q in (-1, 1)]; Fr.make('posterframe', paint('pframe', (.20, .085, .03), 'wood', tone=.14)); [tube([(q * .40, Y, pz + H_ / 2 + .06), (q * .46, Y + .2, 3.36)], .006, rk.BRASS(), None, 'wire', order=2) for q in (-1, 1)]
    for q in (-1, 1): tube([(q * .90, Y - .10, 3.36), (q * .90, Y - .22, 3.24), (q * .84, Y - .24, 3.16)], .010, rk.BRASS(), None, 'lamp'); lathe([(.02, 0), (.07, -.09), (.062, -.09), (.012, -.01)], rk.BRASS(), (q * .83, Y - .24, 3.17), seg=24); l = bpy.data.lights.new('shopl', 'AREA'); l.energy = 33; l.size = .7; l.color = (1, .84, .62); o = link(bpy.data.objects.new('shopl', l)); o.location = (q * .8, y + .12, 3.2); o.rotation_euler = (Vector((q * .8, y + .12, 3.2)) - Vector((0, Y, 2.0))).to_track_quat('Z', 'Y').to_euler()
    sh = box((2.3, .01, 3.0), rk.DARK(), (0, y + .035, .42), bev=0, name='sunstop'); [setattr(sh, 'visible_' + k, False) for k in ('camera', 'diffuse', 'glossy', 'transmission', 'volume_scatter')]      # unseen: keeps the hard sun patch off the poster, the shop lamps light it
    import settings; settings.vienna(y + 4.0, 0, False, side=1, gap=1.9); return e


def atwindow(dx=0.0, y=1.80):
    """the street outside the family's window, curtain now shut and glowing: the house front stands at y, the lane runs on at its right"""
    old = set(bpy.data.objects); dinnerwall(True); bpy.context.view_layer.update(); [setattr(o, 'location', o.location + Vector((dx, y + .30, 0))) for o in bpy.data.objects if o not in old and o.parent is None and not o.name.startswith('b_floor') and not (o.dimensions.x > 12)]
    import settings; settings.vienna(y + 4.4, 2, True, side=1, gap=1.7)
