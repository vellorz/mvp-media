"""the besieged city as ONE connected set: guns outside, wall with gate, street and houses behind it, hills beyond. u runs along the wall, v into the city."""
from places import *
import rk, numpy as np
from scenes_city import tower, church, dome
ANG = .30; O = Vector((.5, 8.6, 0)); U = Vector((math.cos(ANG), math.sin(ANG), 0)); V_ = Vector((-math.sin(ANG), math.cos(ANG), 0)); WH = 3.3
def W(u, v, z=0): return O + U * u + V_ * v + Vector((0, 0, z))
def rise(v): return 0 if v < 7 else min(11, (v - 7) * .50)


def lion(d, w, h, crest, trim, field):      # emblem of the besiegers: a sausage under a crown, crossed with a fork (our own joke)
    cx, cy = w / 2, h * .46; d.ellipse((cx - 190, cy - 190, cx + 190, cy + 190), outline=trim, width=16)
    d.line((cx - 95, cy + 85, cx + 95, cy - 85), fill=crest, width=74); [d.ellipse((x - 37, y - 37, x + 37, y + 37), fill=crest) for x, y in ((cx - 95, cy + 85), (cx + 95, cy - 85))]; [d.line((cx + q * 44 - 20, cy + q * -40 - 26, cx + q * 44 + 14, cy + q * -40 + 16), fill=field, width=12) for q in (-1.4, 0, 1.4)]
    d.polygon([(cx - 110, 175), (cx - 130, 85), (cx - 60, 130), (cx, 65), (cx + 60, 130), (cx + 130, 85), (cx + 110, 175)], fill=trim)


def fleur(d, w, h, crest, trim, field):
    for cy in (h * .27, h * .66): cx = w / 2; d.ellipse((cx - 34, cy - 130, cx + 34, cy + 60), fill=crest); d.polygon([(cx, cy - 175), (cx - 34, cy - 60), (cx + 34, cy - 60)], fill=crest); [d.arc((cx + s * 78 - 74, cy - 90, cx + s * 78 + 74, cy + 70), 150 if s < 0 else 250, 290 if s < 0 else 30, fill=crest, width=40) for s in (-1, 1)]; d.rounded_rectangle((cx - 100, cy + 35, cx + 100, cy + 66), 12, fill=crest); d.polygon([(cx - 26, cy + 60), (cx + 26, cy + 60), (cx, cy + 140)], fill=crest)


def tricolor(d, w, h, crest, trim, field): d.rectangle((0, 0, w / 3, h), fill=(38, 58, 122)); d.rectangle((w * 2 / 3, 0, w, h), fill=(178, 42, 46)); d.rectangle((w / 3, 0, w * 2 / 3, h), fill=(232, 228, 216))


def ground_():
    tr = lambda g, x, y: g.rng(g.m('ABSOLUTE', g.m('SUBTRACT', g.add(x, g.mul(g.m('SINE', g.mul(y, .5)), .35)), g.m('SUBTRACT', .45, g.mul(y, -.02)))), .55, 1.45, 1, 0)
    ground((70, 34), rk.turf('city_turf', path=tr), (0, 2, 0), 8); FO = coll('GRASS'); PATH = lambda x, y, m: abs(x + .35 * math.sin(.5 * y) - .45 - .02 * y) < m
    bare = [(.35 - .35 * math.sin(.5 * y) + .02 * y - 1.0, y, .55 - .35 * math.sin(.5 * y) + .02 * y + 1.0, y + .5) for y in [-6 + .5 * i for i in range(36)]]
    LAWN = [(.55 - .35 * math.sin(.5 * y) + .02 * y - .95, y, .35 - .35 * math.sin(.5 * y) + .02 * y + .95, y + .5) for y in [-6 + .5 * i for i in range(36)]]
    rick_tree.grass('g_tall', [(-3.6, -4.6, 3.8, -2.2)], 0, 70, (.10, .25), 3, FO, bare + AVOID); rick_tree.grass('g_mid', [(-7, -2.2, 8, 7.5)], 0, 24, (.08, .20), 4, FO, bare + AVOID)
    for i in range(3): rick_tree.grass(f'g_low{i}', [(-3.8, -4.6, 3.8, 2.5)], 0, 130, (.025, .085), 5 + i, FO, LAWN)
    rick_tree.grass('g_lowfar', [(-9, 2.5, 10, 8.4)], 0, 60, (.04, .10), 9, FO, LAWN)
    R = random.Random(4); st = rk.paint('peb', (.20, .165, .13), 'stone', src='obj', tone=.25); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); [setattr(v, 'co', v.co * (1 + .22 * math.sin(v.co.x * 3 + v.co.y * 4))) for v in bm.verts]; me = bpy.data.meshes.new('pebble'); bm.to_mesh(me); bm.free(); me.materials.append(st)
    for i in range(260): y = R.uniform(-4.5, 7); x = .45 - .35 * math.sin(.5 * y) + .02 * y + (R.choice((-1, 1)) * R.uniform(.60, 1.2) if i % 3 else R.uniform(-.9, .9)); s = R.uniform(.012, .05 if i % 3 else .024) * (1.5 if i % 9 == 0 else 1); o = link(bpy.data.objects.new('peb', me)); o.location = (x, y, s * .2); o.scale = (s * R.uniform(.9, 1.5), s, s * .38); o.rotation_euler = (0, 0, R.uniform(0, 6))
    cols = [rk.paint(f'fl{i}', c, 'food', src='obj', rough=.8) for i, c in enumerate(((.85, .04, .03), (.95, .80, .75), (.95, .60, .03)))]; pm = []
    for i, m in enumerate(cols): bm = bmesh.new(); [bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=5, radius=.5, matrix=Matrix.Rotation(6.283 * k / 5, 4, 'Z') @ Matrix.Translation((.55, 0, 0)) @ Matrix.Scale(.35, 4, (0, 0, 1))) for k in range(5)]; q = bpy.data.meshes.new(f'flower{i}'); bm.to_mesh(q); bm.free(); q.materials.append(m); pm.append(q)
    for i in range(240):
        c = R.randrange(12); x, y = ((-2.6, -1.9, 1.9, 2.6, -3.4, -2.2, 3.0, -1.6, -4.4, -2.9, 4.4, -1.2)[c] + R.gauss(0, .25), (-2.9, -3.3, -1.6, -.6, .4, 1.2, 2.6, 4.6, 3.6, 5.6, 4.0, 6.2)[c] + R.gauss(0, .3))
        if PATH(x, y, .95) or any(a[0] < x < a[2] and a[1] < y < a[3] for a in AVOID): continue
        o = link(bpy.data.objects.new('flower', pm[(c + (i % 7 == 0)) % 3])); o.location = (x, y, R.uniform(.17, .29)); s = R.uniform(.016, .026); o.scale = (s,) * 3; o.rotation_euler = (R.uniform(-.5, .8), R.uniform(-.5, .5), R.uniform(0, 6))


AVOID = []


def build(a, b, night=False, shots=None):
    rk.sky('day', rz=2.2, strength=1.0, seed=3, fill=(.45, .58, .92), fs=.55); sun((-.80, -.34, .46), 4.6, (1, .86, .66), .015); light(0, Vector((-.80, -.34, .46)), (1.06, 1.0, .94), (.60, .58, .68), (.86, .85, .90)); ws = rk.paint('cw_stone', (.47, .385, .27), 'stone', tone=.24, grain=1.5, bump=1.6); rs = rk.paint('cw_slate', (.115, .155, .25), 'slate', tone=.32, light=(.32, .38, .52))
    for u, w, hs, s in ((-13, 11.6, (), 1), (-1.4, 2.8, (('arch', 1.4, 1.05, 1.35),), 2), (1.4, 2.7, (), 4), (4.1, 12, (), 3)):
        e = rk.wall(f'wall{s}', w, WH, ws, hs, .8, loc=W(u, 0), rot=(0, 0, ANG), seed=s, crenel=.62, bev=.006, jit=.005)
    for u, r, h in ((-1.75, .78, 4.5), (1.75, .78, 4.5), (9.5, 1.15, 4.0), (-9.5, 1.15, 4.2)): tower(W(u, .2), r, h, ws, rs, int(u * 4) + 50)
    pc = rk.paint('portc', (.13, .075, .035), 'wood', tone=.2); P = rk.Pieces(3); [P.add((.09, .08, 1.5), (x * .26, .5, 1.75), bev=.015, axis=2) for x in range(-4, 5)]; [P.add((2.2, .06, .09), (0, .47, z), bev=.015) for z in (1.25, 1.7, 2.15)]; [P.add((.09, .08, .22), (x * .26, .5, .95), bev=.01, axis=2, taper=.12) for x in ()]; P.make('portcullis', pc, loc=W(0, 0), rot=(0, 0, ANG))
    for u in (-2.95, 3.0): rk.banner(.78, 1.75, (.80, .78, .72), (.8, .78, .72), loc=W(u, -.09, 2.15), rot=(0, 0, ANG), design=tricolor, name='tricolor')
    # the street behind the gate and the houses that climb behind the wall
    H = [rk.housemesh(k, w, d, f, c, s, r, sd, shop=sh) for k, w, d, f, c, s, r, sd, sh in (('a', 2.3, 1.8, 3, (.70, .55, .36), (.05, .22, .30), (.115, .155, .25), 1, 0), ('b', 1.9, 1.7, 4, (.74, .43, .30), (.10, .26, .10), (.13, .15, .21), 2, 0), ('c', 2.8, 1.8, 3, (.78, .68, .50), (.42, .07, .05), (.30, .105, .055), 3, 0), ('d', 2.1, 1.8, 4, (.55, .56, .55), (.55, .30, .06), (.115, .155, .25), 4, 0), ('e', 2.4, 1.9, 2, (.80, .60, .33), (.07, .16, .36), (.34, .13, .07), 5, 0))]
    R = random.Random(11); C = coll('HOUSES')
    for v in range(3, 34, 3):
        for u in np.arange(-15, 17, 2.65):
            u_ = u + R.uniform(-.25, .25) + (v % 2) * 1.3
            if abs(u_) < 2.3 and v < 20: continue
            if (abs(u_ + 5.5) < 3.4 and 13 < v < 21) or (abs(u_ - 8) < 3.2 and 13 < v < 20): continue
            o = rk.place(H[R.randrange(5)], W(u_, v + R.uniform(-.3, .3), rise(v)), ANG + R.choice((0, 0, 0, 1.5708, -1.5708)) + R.uniform(-.06, .06), R.uniform(1.12, 1.36))
    for v in range(4, 20, 3): [rk.place(H[(v + s) % 5], W(s * 2.5, v, 0), ANG + s * math.pi / 2, 1.25) for s in (-1, 1)]
    church(W(-5.5, 14, rise(14) - .2), ANG, 1.28); dome(W(8, 16, rise(16) - .2), 1.25); rk.flags('street', 3.4, 22, rk.paint('cobst', (.34, .31, .31), 'stone', tone=.25), W(0, 11, .01), (.22, .38), (.2, .3), rot=(0, 0, ANG))
    g = ground((90, 26), rk.turf('city_soil', scale=1), W(0, 17, 5.0), 1); g.rotation_euler = (math.atan(.5), 0, ANG); g.scale.y = 1; st = envfx.steam
    for i, (u, v, z) in enumerate(((-7, 6, 5.8), (3.4, 9, 7), (6, 12, 9.0), (-2, 15, 11), (12, 9, 7.6))): st(f'chim{i}', W(u, v, z), .5, 2.2, 7, .20, (.35, .2), .14, .32, 3 + i)
    # far land
    rk.hills('hill1', 62, 170, 21, 2, ((.035, .15, .025), (.20, .40, .045)), k=.22, z0=1); rk.hills('hill2', 110, 300, 40, 5, ((.03, .13, .04), (.16, .33, .06)), k=.45, z0=1); rk.hills('hill3', 190, 520, 62, 9, ((.05, .12, .09), (.14, .25, .14)), rock=(.55, .50, .48), k=.62, z0=1)
    for i in range(46): x = R.uniform(-50, 50); o = link(bpy.data.objects.new('ft', rick_tree.far_tree_mesh(i))); o.location = (x, 60 + R.uniform(0, 9), 3.0 + R.uniform(0, 3)); s = R.uniform(3, 5.5); o.scale = (s,) * 3
    guns(a, b); ground_(); rk.grade()
    cam = Cam().shot(a, b, shots or [(a, (-1.25, -4.7, 1.28), (.62, 6.0, 2.30), 22), (b, (-1.05, -4.2, 1.34), (.65, 6, 2.4), 22)]); people(a, b, cam); cam.bake(); return cam


def guns(a, b):
    """the besiegers' battery on both sides of the track"""
    AVOID[:] = [(.35, -1.9, 2.4, 2.0), (-4.2, 1.1, -1.5, 3.6), (1.9, 1.5, 5.4, 6.0), (-2.4, -2.2, -.6, -.4)]
    rk.cannon((1.34, .35, 0), .42, 1.0, 17); rk.cannon((-2.75, 2.7, 0), -.18, 1.0, 12); rk.cannon((3.9, 4.9, 0), .16, 1.0, 13); rk.cannon((-5.2, 4.0, 0), -.25, 1.0, 13); None
    rk.bagwall((.25, 1.75, 0), (2.4, 2.0, 0), 3, seed=1); rk.bagwall((-3.9, 4.15, 0), (-1.75, 4.0, 0), 3, seed=2); rk.bagwall((2.6, 5.0, 0), (4.9, 5.2, 0), 3, seed=3)
    rk.crate((.62, .44, .36), (-2.35, -1.05, 0), .35, label='BOOM', open_=True); [rk.shell((-2.5 + .15 * i, -1.00 + .055 * i + (.10 if i % 2 else 0), .06), (0, 0, 0), .92) for i in range(4)]; rk.crate((.62, .46, .42), (-1.12, -1.02, 0), -.22, label='LUNCH', seed=4)
    rk.shell((-1.28, -1.85, .06), (0, math.pi / 2, .5), 1.0); rk.shell((-1.50, -2.0, .06), (0, math.pi / 2, .9), 1.0); P = rk.Pieces(6); [P.add((.9, .13, .03), (0, i * .16 - .3, .09), bev=.005) for i in range(5)]; [P.add((.08, .8, .075), (x, 0, .037), bev=.006) for x in (-.38, 0, .38)]; P.make('pallet', rk.OAK(), loc=(3.5, 1.7, 0), rot=(0, 0, .3))
    for i in range(3):
        for k in range(3 - i): rk.shell((3.25 + .16 * k + .08 * i, 1.35, .17 + .11 * i), (-math.pi / 2, 0, .3), 1.0)
    o = empty('POLE', (-3.55, 1.2, 0)); lathe([(.045, 0), (.035, 3.1), (0, 3.12)], rk.OAKR(), par=o, seg=14); lathe([(0, 3.1), (.07, 3.16), (.05, 3.24), (0, 3.34)], rk.BRASS(), par=o, seg=16); box((.78, .05, .05), rk.OAK(), (.34, 0, 2.95), par=o); rk.banner(.70, 1.25, (.42, .02, .03), (.95, .70, .34), (.95, .66, .16), o, (.36, -.05, 2.27), design=lion, name='enemy')
    tent((-7.0, 6.2, 0), 1.6, .5); tent((8.8, 4.6, 0), 1.6, -.6); None


def sausage(par=None):
    """fat grilled sausage pushed lengthwise on a two-tine toasting fork that points along +z; the fist sits at the origin"""
    e = empty('SAUSAGE', (0, 0, 0), par); lathe([(.016, -.13), (.020, -.10), (.014, .02), (.012, .10)], rk.OAKR(), par=e, seg=12, name='forkhandle'); [tube([(0, 0, .09), (q * .022, 0, .14), (q * .022, 0, .62)], .0055, rk.IRON(), e, 'tine') for q in (-1, 1)]
    m = rk.paint('sausage', (.46, .13, .045), 'food', src='obj', rough=.24, light=(.80, .36, .14), dark=(.17, .04, .015)); X = lambda t: .040 * math.sin(3.1416 * t); b = tube([(X(i / 14), -.004, .20 + .36 * i / 14) for i in range(15)], .058, m, e, 'sausage'); b.data.bevel_resolution = 6
    [lathe([(0, 0), (.056, .012), (.030, .035), (.012, .055), (.022, .075), (0, .07)], m, (0, -.004, z), (r, 0, 0), e, 16, 'end', 70) for z, r in ((.56, 0), (.20, math.pi))]; dk = mats.flat('grillmark', (.08, .018, .008), .5); [tube([(X(t) + .0595 * math.sin(u), -.004 - .0595 * math.cos(u), .20 + .36 * t + .022 * math.sin(u)) for u in (-1.2, -.6, 0, .6, 1.2)], .0045, dk, e, 'mark') for t in (.12, .31, .5, .69, .88)]; return e


def people(a, b, cam):
    """a gunner on the lunch box grills a sausage at the fire, downwind of a starving city; behind the battlement the hungry townspeople follow the smell"""
    s = Actor('eater', 'shopman', 'pruss', size=1.06, girth=1.10); s.hat('spike', .50, .255); s.set(x=[(a, -1.18)], y=[(a, -1.16)], z=[(a, .06)], hip=[(a, -.17)], yaw=[(a, 45)], face=[(a, 'smug_grin')], lean=[(a, 3)]); s.legpose = [(a, b, {1: ((.30, -.22, .33), (.33, -.32, -.04), (1, 0, 0)), -1: ((.26, -.22, .30), (.25, -.36, -.04), (1, 0, 0))})]; s.arm = {-1: [(a, ('at', .30, .07))]}; s.bake(a, b, cam.pos)
    hold(sausage(), a, b, lambda f: Matrix.Translation(s.HW[-1][f]) @ Matrix.Rotation(math.radians(74 + 2 * math.sin(f * .2)), 4, 'Y')); rk.fire((-.22, -1.10, 0), .44, a, b, watt=22, seed=2); envfx.steam('sauce_steam', (-.38, -1.12, 1.0), .15, .9, 7, .04, (.20, .10), .05, .22, 5)
    q = Actor('gunner', 'crowd6', 'pruss'); q.hat('spike', .50, .255); q.set(x=[(a, .50)], y=[(a, 1.12)], yaw=[(a, -45)], face=[(a, 'side_eye'), (a + 40, 'smug_grin')], lean=[(a, 0), (a + 16, 5), (a + 34, 5), (a + 46, -5), (a + 66, -4), (a + 80, 4)], head=[(a, (0, 0, 0)), (a + 14, (0, -.02, 7)), (a + 34, (0, -.02, 6)), (a + 46, (0, .01, -6)), (a + 70, (0, 0, 3))]); q.arm = {1: [(a, ('at', .22, .10)), (a + 20, ('at', .22, .10)), (a + 28, ('at', .20, .42), 7), (a + 44, ('at', .20, .42)), (a + 54, ('hip',), 7)]}; q.bake(a, b, cam.pos)
    for i, (n, h, bd, u, fc) in enumerate((('w1', 'mum', 'shawl', -.86, 'hope'), ('w2', 'crowd4', 'beggar', -.30, 'tongue'), ('w3', 'boyL', 'beggar', .27, 'lick'), ('w4', 'extra1', 'oldsuit', .84, 'starstruck'))):
        w = Actor(n, h, bd, size=1.0); p = W(u, .95, WH + .22); w.set(x=[(a, p.x)], y=[(a, p.y)], z=[(a, p.z)], yaw=[(a, 0)], face=[(a, fc)], lean=[(f, (-6, 5, -4, 6)[i] + 5 * math.sin(f * .16 + i * 1.9)) for f in range(a, b, 2)], head=[(f, (0, .008 * math.sin(f * .2 + i), 7 * math.sin(f * .12 + i * 2.1))) for f in range(a, b, 3)]); w.arm = {k: [(a, ('r', p + Vector((k * .22, -.42, .80))))] for k in (1, -1)}; w.arm.update([{}, {1: [(a, ('at', .09, .16))]}, {-1: [(f, ('at', -.24 + .07 * (j % 2 * 2 - 1), .56), 5) for j, f in enumerate(range(a, b, 6))]}, {-1: [(a, ('hip',))]}][i]); w.bake(a, b, cam.pos)
