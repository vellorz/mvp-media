"""sets_a.py: the places of the balloon film with depth: launch yard, siege field with the city behind, food shop, attic, writer's room, Nantes platform, farm country, land from above."""
from places import *
import flora
import places, rk, food, rooms, settings, numpy as np
from rk import Pieces, paint
from rooms import corner, inwall, bookcase, shelf, paper, globe, ladder, showcase
from scenes_city import tower, church, dome


def under(fn, par):
    """run fn; everything new without a parent hangs on `par`"""
    old = set(bpy.data.objects); r = fn(); [setattr(o, 'parent', par) for o in bpy.data.objects if o not in old and o.parent is None]; return r


def scarp(name, w, h, mat, loc, rz, s, seed=1, crenel=.62):
    e = empty(name + '_e', loc); e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; rk.wall(name, w, h, mat, (), .8, loc=(-w / 2, 0, 0), seed=seed, crenel=crenel, bev=.008, jit=.005, row=(.42, .5, .36), bw=(.6, 1.2), par=e); return e


def parisfar(y=34, x=0, s=2.0, rows=4, gate=0.0):
    """the besieged city seen from the guns: wall with round towers, slate roofs climbing behind it, gold dome, cathedral, thin smoke"""
    ws = paint('cw_stone', (.47, .385, .27), 'stone', tone=.24, grain=1.5, bump=1.6); rs = paint('cw_slate', (.115, .155, .25), 'slate', tone=.32, light=(.32, .38, .52)); scarp('farwall', 34, 2.7, ws, (x, y, 0), .10, s * .9, 3)
    for i, u in enumerate((-15.5, -9.2, -3.4, 2.4, 8.6, 15)): e = tower((x + u * s * .9, y + u * s * .09 - .4, 0), .95, 3.4 + .5 * (i % 2), ws, rs, 20 + i); e.scale = (s * .9,) * 3
    H = settings.houses(False, 'paris'); R = random.Random(9)
    for r in range(rows):
        for i in range(-7, 8): rk.place(H[(i * 2 + r) % 3], (x + (i * 2.75 + (r % 2) * 1.3) * s + R.uniform(-.3, .3), y + 5 + r * 5, 1.2 * s * r + .4 * s), .10 + R.uniform(-.12, .12), s * R.uniform(.9, 1.15))
    dome((x + 5.2 * s, y + 20, 4.2 * s), s * 1.05); church((x - 6.5 * s, y + 21, 3.6 * s), .1, s * 1.1); m = paint('hillsoil', (.16, .18, .08), 'plaster', src='obj'); g = ground((60 * s, 30), m, (x, y + 15, 2.0 * s)); g.rotation_euler = (math.atan(.25 * s), 0, .05)
    for i, (u, v, z) in enumerate(((-4, 6, 4.4), (3.0, 11, 6.2), (9, 8, 5.2))): envfx.steam('cs%d' % i, (x + u * s, y + v, z * s), .9 * s, 3.6 * s, 7, .30, (.4, .2), .14, .30, 3 + i)


def backhills(k0=2, near=70, warm=False):
    hz = (.45, .62, .82) if not warm else (.72, .50, .52); rk.hills('bh1', near, 220, 20, k0, ((.05, .13, .03), (.20, .33, .06)), k=.25, z0=0, haze=hz); rk.hills('bh2', near + 55, 380, 38, k0 + 4, ((.04, .12, .05), (.15, .28, .09)), k=.48, z0=0, haze=hz); rk.hills('bh3', near + 130, 600, 58, k0 + 7, ((.05, .12, .09), (.14, .25, .14)), rock=(.55, .50, .48), k=.66, z0=0, haze=hz)


def siege(avoid=(), path=0.0, guns_=True, tents=True, cityx=2.0, seed=3, city=True, sg=1):
    """the besiegers' field at first light: torn grass, muddy cart track, joined cannons, bag walls, tents, the city on its rise behind, hills"""
    dawnsky(); PH = lambda y: path + .45 * math.sin(y * .28) + .045 * y; tr = lambda g, x, y: g.rng(g.m('ABSOLUTE', g.add(x, g.mul(g.add(g.add(g.mul(g.m('SINE', g.mul(g.add(y, 24), .28)), .45), g.mul(g.add(y, 24), .045)), path), -1))), .62, 1.55, 1, 0); ground((130, 70), rk.turf('siege_turf%d' % seed, path=tr, dark=(.035, .085, .012), mid=(.09, .185, .02), light=(.22, .33, .05)), (0, 24, 0), 8)
    AV = list(avoid); LF = [(-4.6, y, PH(y) - .80, y + 1.0) for y in np.arange(-2.8, 7, 1.0) if PH(y) - .80 > -4.4]; RT = [(PH(y) + .80, y, 5.2, y + 1.0) for y in np.arange(-2.8, 7, 1.0)]
    for k, rg in enumerate((LF, RT)): rick_tree.grass('sgA%d' % k, rg, 0, 62, (.05, .16), seed + k, None, AV); rick_tree.grass('sgB%d' % k, [q for q in rg if q[1] < 1.5], 0, 70, (.03, .08), seed + 4 + k, None, AV)
    R = random.Random(seed); st = paint('peb', (.20, .165, .13), 'stone', src='obj', tone=.25)
    for i in range(46): y = R.uniform(-2.4, 9); s = R.uniform(.015, .05); o = food.blob(1.0, st, (PH(y) + R.uniform(-.95, .95), y, s * .2), (s * 1.3, s, s * .5), bump=.12, seg=10, seed=i % 5)
    if guns_:
        rk.cannon((sg * 2.35, 4.3, 0), sg * -.25, 1.0, 14); rk.cannon((sg * -3.0, 5.4, 0), sg * .30, 1.0, 14); rk.cannon((sg * 4.4, 8.0, 0), 0.1, 1.0, 14); rk.bagwall((sg * 1.4, 5.6, 0), (sg * 3.4, 5.9, 0), 3, seed=2); rk.bagwall((sg * -3.9, 6.7, 0), (sg * -1.9, 6.9, 0), 3, seed=3); [rk.shell((sg * 1.55 + .14 * i, 3.7 + .06 * (i % 2), .06), (0, 0, 0), .95) for i in range(4)]
    if tents:
        for x, y, q, rz in ((-4.6, 9.5, 1.5, .5), (6.6, 12, 1.5, -.5), (-7.4, 14, 1.5, .3), (1.8, 16.5, 1.4, -.1)): tent((x, y, 0), q, rz)
    if city: parisfar(30, cityx, 1.6, 3)
    for i in range(16): x = (-1) ** i * R.uniform(9, 26); o = link(bpy.data.objects.new('ft', rick_tree.far_tree_mesh(i))); s = R.uniform(3, 4.6); o.location = (x + cityx, 24 + R.uniform(0, 5), s * .5); o.scale = (s,) * 3
    backhills(3, 78, True); return PH


def yard(bal=True):
    """launch yard of a Paris railway station at first light: the hall runs away at an angle on the left, on the right the roofs of the closed-in city, gold dome, cathedral; planks, hose, spare bags, guns with washing on them"""
    sky((.035, .08, .30), (1.0, .50, .28), 1.0, fill=(.46, .50, .80), fill_strength=.75); sun(DAWN, 3.6, (1, .68, .42), .03); light(0, DAWN, (1.05, .94, .84), (.50, .47, .58), (.80, .76, .84)); A = empty('HALL', (1.75, 8.2, 0)); A.rotation_euler = (0, 0, .50); sw = mats.plaster('y_wall', (.56, .40, .26)); tr = mats.stone('y_trim', (.58, .51, .42)); under(lambda: arcade(-15.4, 0, 0, sw, tr, 5.4, 7, door=5), A); box((.5, 5.0, 5.4), tr, (.12, 2.4, 0), par=A, name='gable'); box((15.6, 5.2, .5), mats.flat('y_roof', (.115, .155, .25), .6), (-7.6, 2.4, 5.6), par=A, bev=.1)
    ground((70, 60), paint('y_far', (.30, .26, .24), 'stone', src='obj'), (0, 24, -.02)); rk.flags('paving', 11, 11, paint('y_sett', (.36, .32, .31), 'stone', tone=.24), (0, 2.6, 0), (.24, .40), (.18, .27), bump=.004, gap=.015, seed=5)
    H = settings.houses(False, 'paris'); R = random.Random(6)
    for r in range(5):
        for i in range(-3, 6): x = 3.2 + i * 3.6 + (r % 2) * 1.7; y = 15 + r * 4.4; (x > 2.2 or r > 0) and rk.place(H[(i + r * 2) % 3], (x, y, -.2 + r * .9), R.choice((0, 0, .25, -.2)), 1.36 + .06 * r)
    dome((5.0, 27, 4.0), 1.5); church((-2.0, 40, 5.0), .15, 1.9); backhills(5, 80, True); ws = paint('cw_stone', (.47, .385, .27), 'stone', tone=.24, grain=1.5, bump=1.6); e = scarp('yardwall', 9, 1.0, ws, (6.2, 10.2, 0), -.18, 1.0, 7, 0)
    lamp_post((2.75, 5.0, 0)); lamp_post((-3.5, 3.4, 0)); crate((.62, .46, .44), (1.72, 1.75, 0), -.18, label='OPTIQUE'); crate((.8, .5, .4), (2.5, 2.5, 0), -.3); crate((.55, .42, .36), (1.70, 1.77, .445), .12); barrel((-2.35, 2.6, 0)); barrel((-2.95, 2.9, 0)); barrel((-2.6, 2.2, 0), .8)
    g = rk.cannon((3.3, 6.4, 0), -.5, 1.0, 20); settings.laundry((2.95, 5.2, 2.0), (6.4, 8.8, 2.5), 4); rk.banner(.66, 1.5, (.80, .78, .72), (.8, .78, .72), par=A, loc=(-3.3, -.22, 3.6), design=tricolor, name='tricolor')      # the washing hangs from the gas lamp
    P = Pieces(12); [P.add((2.3, .19, .045), (.0, 1.2 - .52 + .205 * i, .022), bev=.008, jit=.004) for i in range(6)]; P.make('landing', rk.OAK()); ir = rk.IRON(); hz = tube([(.55, 1.65, .05), (.95, 2.05, .05), (.75, 2.7, .05), (1.4, 3.1, .05), (1.1, 4.2, .05), (1.9, 5.4, .06), (1.6, 6.6, .3)], .055, paint('hose', (.26, .17, .09), 'cloth', src='obj'), None, 'hose'); [lathe([(.060, -.02), (.068, 0), (.060, .02)], ir, p, (math.pi / 2, 0, .6), seg=16, name='clamp') for p in ((.86, 2.32, .05), (1.25, 3.7, .05))]
    for i in range(5): t = i * 1.1; food.blob(.12, paint('bagcl', (.58, .48, .32), 'cloth', src='obj'), (2.05 + .22 * (i % 3), .75 + .10 * (i % 2), .09 + .16 * (i > 2)), (1, .8, .85), bump=.04, seed=i)
    rp = mats.flat('vk_net', (.24, .16, .08), .9)
    for i in range(3): c = [(1.05 + .20 * math.cos(t), .15 + .15 * math.sin(t), .02 + i * .03) for t in (6.283 * k / 14 for k in range(14))]; tube(c, .016, rp, name='coil', closed=True)
    b = empty('BAL', (0, 1.2, 0)); b.rotation_mode = 'XYZ'
    if bal: basket(b); balloon(b, cols=(C1, C2)); sandbags(b)
    return b


def tricolor(d, w, h, crest, trim, field): d.rectangle((0, 0, w / 3, h), fill=(38, 58, 122)); d.rectangle((w * 2 / 3, 0, w, h), fill=(178, 42, 46)); d.rectangle((w / 3, 0, w * 2 / 3, h), fill=(232, 228, 216))


def indoorlight(k=120, side=-1, fill=.8, warm=(1, .80, .56)):
    d = Vector((side * .62, -.55, .62)); light(0, d, (1.05, .99, .90), (.52, .48, .54), (.81, .78, .83)); l = bpy.data.lights.new('key', 'AREA'); l.energy = k; l.size = .9; l.color = warm; o = link(bpy.data.objects.new('key', l)); o.location = (side * 2.0, -1.9, 2.5); o.rotation_euler = (Vector(o.location) - Vector((0, 1.6, .7))).to_track_quat('Z', 'Y').to_euler(); return d


def foodshop():
    """the emptiest food shop in Paris: bare shelves with cobwebs, hooks without hams, a real glass case for what is left, the closed-in street behind the window"""
    sky((.10, .18, .42), (.70, .74, .82), 1.0, fill=(.66, .64, .72), fill_strength=1.1); indoorlight(175); L, R_ = corner((-.55, 3.35), .42, 3.6, 4.6, 2.75, holesR=((1.45, 2.95, .85, 2.25),), wain=(.10, .20, .17), pap=paper('shoppap', (.60, .50, .34), (.42, .30, .17), (.72, .62, .44), 'trellis', 4.2), floor=(.27, .135, .055))
    H = settings.houses(False, 'paris'); a = -.42
    for i in range(5): rk.place(H[i % 3], (-1.5 + i * 3.4, 10.0 + .4 * (i % 2), -.3), -.2, 1.4)
    dome((3.4, 21, 2.5), 1.3); ground((40, 20), paint('y_far', (.30, .26, .24), 'stone', src='obj'), (3, 14, -.3)); sh = lambda e, x, z, w, s: shelf(e, x, z, w, s, .26)
    for z in (1.10, 1.52, 1.94): sh(L, 2.55, z, 1.9, int(z * 9))
    sh(R_, .66, 1.16, 1.1, 3); sh(R_, .66, 1.62, 1.1, 5); web = mats.flat('b_note', (.62, .60, .56), .9)
    for e, x, z in ((R_, .16, 1.62), (L, 3.30, 1.94), (R_, .98, 1.16)): [tube([(x, -.03, z - .02), (x + .20 * math.cos(t), -.03 - .02, z - .02 - .20 * math.sin(t))], .0022, web, e, 'web', order=2) for t in (.15, .5, .85, 1.2, 1.5)]; [tube([(x + r * math.cos(t), -.04, z - .02 - r * math.sin(t) * (1 - .08 * (k % 2))) for k, t in enumerate((.15, .5, .85, 1.2, 1.5))], .0020, web, e, 'web', order=2) for r in (.07, .12, .17)]
    for e, x, z, c in ((R_, .42, 1.18, 0), (R_, .90, 1.64, 1), (L, 2.2, 1.12, 2), (L, 2.9, 1.54, 0)): lathe([(0, 0), (.06, 0), (.075, .03), (.075, .16), (.05, .19), (.055, .22), (.045, .22), (0, .20)], paint('cj%d' % c, ((.56, .52, .44), (.16, .30, .34), (.50, .22, .09))[c], 'clay', src='obj', rough=.28), (x, -.13, z), par=e, seg=26, name='crock')
    rail = rk.IRON(); tube([(.2, -.35, 2.38), (1.35, -.35, 2.38)], .014, rail, R_, 'hookrail', order=2); [tube([(x, -.35, 2.38), (x, -.35, 2.26), (x + .03, -.35, 2.20), (x + .05, -.35, 2.25)], .008, rail, R_, 'hook') for x in (.34, .56, .78, 1.0, 1.22)]; b = tube([(.78, -.35, 2.20), (.775, -.36, 2.12), (.785, -.35, 2.04)], .010, mats.flat('stringw', (.70, .60, .40), .9), R_, 'laststring')      # one hook still has the string of a ham
    m = empty('MOUSE', (.70, -.12, 1.64), R_); mm = paint('mousec', (.34, .29, .27), 'cloth', src='obj'); food.blob(.045, mm, (0, 0, .045), (1, .85, 1.15), m, bump=.02); food.blob(.032, mm, (0, -.03, .105), (1, 1, .9), m, bump=.02); [food.blob(.017, paint('mousee', (.62, .36, .34), 'cloth', src='obj'), (q * .026, -.018, .135), (1, .4, 1), m, bump=0) for q in (-1, 1)]; [food.blob(.006, mats.flat('ink', (.01, .01, .01), .2), (q * .012, -.058, .112), par=m, bump=0) for q in (-1, 1)]; tube([(0, .03, .02), (.05, .04, .01), (.10, .02, .015)], .005, paint('mousee', (.62, .36, .34), 'cloth', src='obj'), m); tube([(.05, -.03, 0), (.055, -.035, .20)], .004, rk.OAKR(), m, 'pole', order=2); bm = bmesh.new(); bm.faces.new([bm.verts.new(v) for v in ((.055, -.035, .12), (.055, -.035, .20), (.14, -.045, .19), (.135, -.03, .125))]); obj('whiteflag', bm, paint('linen', (.78, .74, .64), 'cloth', grain=.6), par=m)
    P = Pieces(8); w = paint('counterw', (.36, .175, .065), 'wood', tone=.16); [P.add((2.9, .155, .05), (0, .62 + .16 * i, .775), bev=.007, jit=.0015) for i in range(5)]; [P.add((.21, .035, .60), (-1.28 + .213 * i, .66, .40), bev=.008, axis=2) for i in range(13)]; P.add((2.9, .07, .10), (0, .645, .70), bev=.014); P.add((2.9, .08, .13), (0, .64, .065), bev=.014); P.make('counter', w); D = Pieces(1); D.add((2.85, .5, .72), (0, .98, .37), bev=.001); D.make('counterin', rk.DARK()); [lathe([(0, 0), (.016, 0), (.018, .008), (0, .014)], rk.BRASS(), (-1.28 + .213 * i, .642, .66), (math.pi / 2, 0, 0), seg=14, name='stud') for i in range(13)]; return m


def leftovers(par):
    """what is left in the case: a turnip on a cushion, a slice of hard bread with a bite, a single pea under its own dome, a pie with a tail"""
    sg = mats.flat('b_note', (.80, .76, .66), .9); t = empty('TURNIP', (-.33, -.02, .062), par); n0 = len(bpy.data.objects); box((.17, .15, .045), paint('cushb', (.10, .16, .34), 'cloth', src='obj'), (0, 0, 0), par=t, bev=.02); lathe([(0, -.075), (.008, -.05), (.03, -.02), (.062, .02), (.066, .05), (.048, .085), (.012, .10), (0, .10)], paint('turnip', (.86, .80, .70), 'food', src='obj', rough=.4, light=(.95, .92, .84)), (0, 0, .115), par=t, seg=28, smooth=80); lathe([(.0665, .045), (.060, .072), (.049, .0855), (.012, .101), (0, .101)], paint('turnipt', (.42, .10, .30), 'food', src='obj', rough=.4), (0, 0, .1155), par=t, seg=28, smooth=80); [tube([(0, 0, .21), (.02 * math.cos(q), .02 * math.sin(q), .25), (.055 * math.cos(q), .055 * math.sin(q), .27)], .007, paint('leafg', (.14, .34, .06), 'food', src='obj'), t, 'leaf') for q in (.2, 1.7, 3.2, 4.8)]
    TT = Matrix.Translation((0, 0, .094)) @ Matrix.Rotation(1.15, 4, 'Y') @ Matrix.Translation((0, 0, -.135)); bpy.context.view_layer.update()      # it lies on its side, leaves to the right: a turnip, not a spinning top
    for o in list(t.children):
        if not o.name.startswith('box'): o.matrix_local = TT @ o.matrix_local.copy()
    [tube([(.10, 0, .16), (.15 + .01 * k, .012 * (k - 1), .185 + .018 * k), (.20, .03 * (k - 1), .16 + .035 * k)], .011, paint('leafg', (.14, .34, .06), 'food', src='obj'), t, 'leaf') for k in range(3)]
    b = empty('SLICE', (-.10, -.05, .062), par); lathe([(0, 0), (.075, 0), (.08, .004), (.08, .010), (0, .012)], rk.paint('plw', (.76, .74, .68), 'clay', src='obj', rough=.25), par=b, seg=30, name='plate'); bm = bmesh.new(); O = [(.055 * math.copysign(abs(math.cos(t)) ** .7, math.cos(t)), .060 * math.copysign(abs(math.sin(t)) ** .7, math.sin(t))) for t in (6.283 * k / 28 for k in range(28))]; O = [(x, z) if (x - .055) ** 2 + (z - .05) ** 2 > .032 ** 2 else (x - .022, z - .020) for x, z in O]; f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in O]); q = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .028, 0), verts=[v for v in q['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bi = bmesh.new(); f2 = bi.faces.new([bi.verts.new((x * .82, -.0035, z * .82)) for x, z in O]); s = obj('hardbread', bm, paint('crust', (.30, .13, .035), 'food', src='obj', rough=.9), (0, .0, .075), (-.25, 0, .1), b, bev=.004); s.scale = (1.3,) * 3; s.location.z = .092; obj('breadface', bi, paint('breadin', (.80, .62, .34), 'food', src='obj', rough=.95), par=s); [food.blob(.0055, paint('crumbs', (.42, .22, .08), 'food', src='obj'), (x, -.004, z), (1, .3, 1), s, bump=0) for x, z in ((-.02, .02), (.012, -.012), (-.028, -.022), (.0, .012), (.024, -.032), (-.008, -.036))]
    p = empty('PEA', (.09, -.02, .062), par); lathe([(0, 0), (.07, 0), (.075, .012), (.065, .028), (0, .030)], rk.BRASS(), par=p, seg=28); food.blob(.020, paint('pea', (.26, .52, .06), 'food', src='obj', rough=.25, light=(.55, .80, .22)), (0, 0, .055), par=p, bump=0); lathe([(0, .030), (.012, .030), (.018, .038), (0, .038)], paint('velvet', (.36, .02, .05), 'cloth', src='obj'), par=p, seg=18); d = lathe([(.055, .03), (.055, .075)] + [(.055 * math.cos(t), .075 + .05 * math.sin(t)) for t in (1.5708 * i / 7 for i in range(1, 8))], clear(), par=p, seg=28, smooth=80, name='peadome'); d.visible_shadow = False; food.blob(.010, rk.BRASS(), (0, 0, .132), par=p, bump=0)
    y = empty('PIE', (.32, 0, .062), par); lathe([(0, 0), (.080, 0), (.105, .05), (.110, .05), (.110, .056), (0, .052)], paint('tin', (.30, .31, .34), 'metal', src='obj', metal=.5, rough=.35), par=y, seg=36, name='pietin'); cr = paint('piecrust', (.66, .36, .11), 'food', src='obj', rough=.45, light=(.90, .62, .28), dark=(.34, .13, .03)); lathe([(.108, .052), (.106, .075), (.075, .100), (.03, .112), (0, .113)], cr, par=y, seg=36, smooth=80); [food.blob(.020, cr, (.102 * math.cos(q), .102 * math.sin(q), .066), (1, 1, .7), y, bump=0) for q in (6.283 * k / 20 for k in range(20))]; [tube([(.035 * math.cos(q), .035 * math.sin(q), .112), (.075 * math.cos(q), .075 * math.sin(q), .101)], .005, mats.flat('ink2', (.12, .04, .01), .8), y, 'slit', order=2) for q in (.6, 2.2, 3.8, 5.4)]; T_ = tube([(.055, -.045, .104), (.075, -.060, .128), (.105, -.075, .118), (.120, -.090, .080), (.128, -.092, .045), (.150, -.092, .030)], .0065, paint('rattail', (.62, .34, .32), 'cloth', src='obj'), y, 'tail'); fu, pk, wh, bk_ = paint('ratfur', (.30, .28, .31), 'food', src='obj', rough=.95, light=(.46, .43, .46)), paint('rattail', (.62, .34, .32), 'cloth', src='obj'), mats.flat('vk_white', (.90, .88, .82)), mats.flat('rp_blk', (.01, .01, .01))
    # the mouse looks out of the middle of the pie: head, two round ears, eyes, whiskers, both paws on the crust
    food.blob(.046, fu, (.0, -.030, .142), (1, .95, .95), y, bump=.03); food.blob(.020, fu, (.0, -.072, .130), (1.1, 1, .8), y, bump=0); food.blob(.006, pk, (.0, -.093, .134), par=y, bump=0)
    for q in (-1, 1): food.blob(.030, fu, (q * .042, -.024, .186), (1, .35, 1), y, bump=0); food.blob(.021, pk, (q * .042, -.034, .186), (1, .30, 1), y, bump=0); food.blob(.0125, wh, (q * .018, -.070, .156), (1, .6, 1.15), y, bump=0); food.blob(.0060, bk_, (q * .016, -.079, .155), (1, .6, 1.1), y, bump=0); food.blob(.013, pk, (q * .046, -.078, .110), (1.2, 1, .7), y, bump=0); [tube([(q * .014, -.088, .128), (q * .055, -.092, .128 + .010 * w_)], .0012, bk_, y, 'whisker', order=2) for w_ in (-1, 1)]
    return T_


def clear():
    g = bpy.data.materials.get('c_clear')
    if g: return g
    g = bpy.data.materials.new('c_clear'); g.use_nodes = True; N, L = g.node_tree.nodes, g.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); t = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.85, .93, 1, 1); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .10; mx = N.new('ShaderNodeMixShader'); L.new(lw.outputs[1], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0]); return g


def glints(par, w, d, h):
    """two slanted streaks on the front pane: the glass is there"""
    g = bpy.data.materials.new('glint'); g.use_nodes = True; N, L = g.node_tree.nodes, g.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); t = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (.9, .96, 1, 1); mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .22; L.new(t.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
    for x0, q in ((-.44, .07), (.235, .035)): bm = bmesh.new(); bm.faces.new([bm.verts.new(v) for v in ((x0 * w * 2 - .05, -d / 2, .10), (x0 * w * 2 - .05 + q, -d / 2, .10), (x0 * w * 2 + .13 + q, -d / 2, h + .02), (x0 * w * 2 + .13, -d / 2, h + .02))]); noshadow(obj('glint', bm, g, par=par))


def attic():
    """the scientist's room under the roof: sloping beams, a wide window on the slate roofs and the gold dome, star charts, books, globe, desk with papers; the calendar stands on an easel facing us"""
    sky((.06, .12, .36), (1.0, .56, .34), 1.0, fill=(.66, .58, .60), fill_strength=1.05); indoorlight(110); L, R_ = corner((-1.05, 3.55), .40, 3.8, 4.8, 2.9, holesR=((1.55, 2.95, .95, 2.35),), wain=(.24, .115, .045), pap=paper('starpap', (.115, .24, .30), (.17, .32, .37), (.62, .44, .14), 'star', 2.6), floor=(.33, .165, .065), ceil=(.27, .15, .07)); H = settings.houses(False, 'paris')
    for r in range(3): [rk.place(H[(i + r) % 3], (-3 + i * 3.7 + r, 11 + r * 5, -5.2 + r * .5), .1 * (i % 3 - 1), 1.5) for i in range(6)]
    dome((5.2, 24, -1.6), 1.25); backhills(5, 80, True)
    P = Pieces(4); [P.add((.13, 3.1, .15), Matrix.Translation((.45 + 1.0 * i, -1.25, 2.42)) @ Matrix.Rotation(-.30, 4, 'X'), bev=.02, axis=1) for i in range(5)]; P.make('rafter', paint('beam', (.17, .080, .034), 'wood', tone=.12), R_); bookcase(L, 2.75, 1.5, 2.15, .28, 3); ch = paint('chart', (.80, .72, .52), 'plaster', src='obj'); nv = paint('chartb', (.06, .10, .24), 'plaster', src='obj')      # star charts, pinned
    for x, z, w, h, k in ((.62, 1.72, .52, .66, 0), (1.18, 1.30, .36, .44, 1), (1.14, 1.92, .34, .32, 0)):
        e = empty('CHART', (x, -.035, z), R_); e.rotation_euler = (0, .04 * (-1) ** k, 0); box((w, .008, h), ch if k else nv, (0, 0, 0), par=e, bev=0, base=False); c = mats.flat('b_note', (.86, .80, .62) if not k else (.10, .08, .06), .9); [tube([(r * math.cos(t), -.008, r * math.sin(t)) for t in (6.283 * q / 28 for q in range(28))], .003, c, e, 'orbit', True) for r in (.08 * h / .4, .15 * h / .4)]; food.blob(.03 * h / .4, paint('rk_gold_thread', (.85, .60, .10), 'cloth'), (0, -.01, 0), (1, .3, 1), e, bump=0); [food.blob(.011, c, (.15 * h / .4 * math.cos(t), -.01, .15 * h / .4 * math.sin(t)), (1, .4, 1), e, bump=0) for t in (.6, 2.4, 4.4)]; [lathe([(0, 0), (.010, .002), (.008, .010), (0, .012)], rk.BRASS(), (a * w * .45, -.006, b * h * .45), (math.pi / 2, 0, 0), e, 10, 'pin') for a in (-1, 1) for b in (-1, 1)]
    globe((1.06, 2.15, 0), .92, .4); t = table_((1.25, .55, .62), (.98, 3.0, 0), -.40)
    for i, (x, y, rz) in enumerate(((-.3, .05, .2), (-.05, -.08, -.3), (.15, .08, .1))): box((.24, .30, .004), paint('pages', (.80, .72, .54), 'cloth', src='obj'), (x, y, .625 + .004 * i), (0, 0, rz), par=t, bev=0)
    food.candlestick(t, (.42, .06, .62), .18, 0, 1, 1, 7); B = Pieces(9); [B.add((.34 - .03 * (i % 3), .25, .055), Matrix.Translation((-.88, 2.30, .03 + .057 * i)) @ Matrix.Rotation((.1, -.15, .25, 0, .3)[i], 4, 'Z'), bev=.007, mat=i % 3) for i in range(5)]; B.make('pile', [paint('bookc%d' % i, rooms.BC[i], 'cloth', src='pc', rough=.55, tone=.10) for i in range(3)]); food.candlestick(None, (-.88, 2.30, .315), .15, 0, 1, 2, 5)
    w = paint('ladw', (.46, .24, .09), 'wood', tone=.12); P = Pieces(6); [P.add((.05, .045, 2.0), Matrix.Translation((-.60 + q * .30, 2.47, 1.0)) @ Matrix.Rotation(-q * .05, 4, 'Y'), bev=.010, axis=2) for q in (-1, 1)]; P.add((.05, .045, 2.05), Matrix.Translation((-.60, 2.75, .98)) @ Matrix.Rotation(.26, 4, 'X'), bev=.010, axis=2); P.add((.80, .09, .04), (-.60, 2.42, .915), bev=.010); P.add((.66, .035, .80), (-.60, 2.405, 1.32), bev=.010, axis=2); P.make('easel', w); return w, w


def table_(size, loc, rz=0.0):
    e = empty('DESK', loc); e.rotation_euler = (0, 0, rz); w = paint('casew', (.27, .125, .045), 'wood', tone=.14); L, D, h = size; P = Pieces(7); [P.add((L, D / 4 - .004, .045), (0, D * ((i + .5) / 4 - .5), h - .0225), bev=.007, jit=.0012) for i in range(4)]; [P.add((.06, .06, h - .05), (a * (L / 2 - .07), b * (D / 2 - .07), h / 2 - .02), bev=.010, axis=2) for a in (-1, 1) for b in (-1, 1)]; P.add((L - .12, .03, .13), (0, -D / 2 + .06, h - .11), bev=.008); P.add((L - .12, .03, .13), (0, D / 2 - .06, h - .11), bev=.008); P.make('desk', w, e); [lathe([(0, 0), (.018, 0), (.020, .010), (0, .016)], rk.BRASS(), (x * L, -D / 2 + .042, h - .11), (math.pi / 2, 0, 0), e, 14, 'knob') for x in (-.22, .22)]; return e


def ship3(loc, s=1.0, rz=0.0, par=None):
    """three-masted ship, hull with a painted band, square sails"""
    e = empty('SHIP', loc, par); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); bm = bmesh.new(); X = np.linspace(-1, 1, 15); V = []
    for x in X: hw = .20 * (1 - abs(x) ** 3.2) + .012; z1 = .30 + .10 * x * x; V.append([bm.verts.new(v) for v in ((x * .96, 0, 0), (x * .98, -hw * .75, .06), (x, -hw, .18), (x * 1.02, -hw, z1), (x * 1.02, hw, z1), (x, hw, .18), (x * .98, hw * .75, .06))])
    [bm.faces.new((p[i], q[i], q[(i + 1) % 7], p[(i + 1) % 7])) for p, q in zip(V, V[1:]) for i in range(7)]; bm.faces.new(V[0]); bm.faces.new(V[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj('hull', bm, paint('hull', (.24, .10, .035), 'wood', src='obj'), par=e, smooth=40); w = rk.OAKR(); sl = paint('linen', (.78, .74, .64), 'cloth', grain=.6); [tube([(x * 1.0, -.205 * (1 - abs(x) ** 3.2) - .013, .24 + .05 * x * x) for x in np.linspace(-.95, .95, 12)], .014, rk.BRASS(), e, 'band')]
    for x, h in ((-.55, 1.0), (.02, 1.25), (.58, 1.05)):
        lathe([(.022, .2), (.012, h + .2)], w, (x, 0, 0), par=e, seg=10, name='mast')
        for z, sw, sh in ((h * .42, .30, .34), (h * .80, .22, .28)):
            tube([(x, -sw, z + sh * .5 + .1), (x, sw, z + sh * .5 + .1)], .010, w, e, 'yard', order=2); bm = bmesh.new(); G = [[bm.verts.new((x + .10 * math.sin(math.pi * v) * (1 - .3 * abs(u)), u * sw * (1 + .12 * v), z + sh * .5 + .1 - v * sh)) for v in np.linspace(0, 1, 7)] for u in np.linspace(-1, 1, 7)]; [bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])) for i in range(6) for j in range(6)]; obj('sail', bm, sl, par=e, smooth=80)
    [tube([(.02, 0, 1.4), (q * 1.0, 0, .42)], .004, mats.flat('vk_net', (.24, .16, .08), .9), e, 'stay', order=2) for q in (-1, 1)]; tube([(1.0, 0, .40), (1.35, 0, .52)], .014, w, e, 'bowsprit', order=2); return e


def harbour(y=9, z=-3.2, x=0):
    """river port of Nantes behind a window: ships, quay houses, castle towers"""
    box((90, 60, .1), mats.water('hb_w', (.05, .22, .32)), (x, y + 32, z - .1), bev=0); ship3((x + .6, y + 1.5, z), 2.6, .3); ship3((x + 5.4, y + 7, z), 3.0, -.5); ship3((x - 5.5, y + 6, z), 2.6, .8); H = settings.houses(False, 'paris'); [rk.place(H[i % 3], (x - 13 + 3.32 * i, y + 17 + .5 * (i % 2) + .011 * i, z + .25 - .006 * i), .006 * (i % 3 - 1), 1.35 + .003 * i) for i in range(9)]; ws = paint('cw_stone', (.47, .385, .27), 'stone', tone=.24, grain=1.5, bump=1.6); box((36, 6, .55), ws, (x, y + 16.6, z), bev=.03, name='quay');      # straight and close together: no strip of sea between two houses, a quay under them
    [tower((x + u, y + 24, z), 1.9, h, ws, ws, 5 + i) for i, (u, h) in enumerate(((3.0, 9.5), (8.2, 8.5)))]; backhills(4, 90)


def study():
    """the writer's room in Nantes: a corner of full bookcases with a ladder, the port with its ships behind a tall window, globe, model ship, lamp, crumpled drafts on the boards"""
    sky((.05, .14, .40), (.80, .78, .76), 1.0, fill=(.70, .62, .60), fill_strength=1.05); indoorlight(120); L, R_ = corner((-.62, 3.05), .36, 3.4, 4.8, 2.9, holesR=((.62, 1.50, .85, 2.45),), wain=(.21, .095, .035), pap=paper('redpap', (.40, .085, .065), (.30, .05, .045), (.62, .38, .14), 'leaf', 3.4), floor=(.28, .135, .055)); harbour(8, -3.4, 1.6); bookcase(L, 2.62, 1.45, 2.45, .28, 7); bookcase(L, 1.10, 1.45, 2.45, .28, 17); bookcase(R_, 2.45, 1.45, 2.45, .28, 11); ladder(L, 2.35, 2.35); bookcase(R_, .30, .44, 2.43, .24, 5)
    P = Pieces(3); w = paint('casew', (.27, .125, .045), 'wood', tone=.14); [P.add((2.0, .15, .05), (0, .72 + .155 * i, .645), bev=.007, jit=.0012) for i in range(4)]; P.add((2.06, .05, .055), (0, .635, .645), bev=.014); P.add((1.1, .04, .10), (0, .68, .57), bev=.010); [P.add((.174, .03, .50), (-.44 + .176 * i, .70, .27), bev=.008, axis=2) for i in range(6)]
    for q in (-1, 1): [P.add((.44, .04, .17), (q * .74, .67, .10 + .185 * k), bev=.012) for k in range(3)]; [P.add((.04, .52, .60), (q * .74 + s * .23, .96, .31), bev=.008, axis=2) for s in (-1, 1)]; [lathe([(0, 0), (.018, 0), (.020, .010), (0, .016)], rk.BRASS(), (q * .74, .65, .10 + .185 * k), (math.pi / 2, 0, 0), seg=14, name='knob') for k in range(3)]
    P.make('desk', w); globe((.72, 1.72, 0), .85, .5); ship3((.62, 1.08, .67), .17, .35); pp = paint('pages', (.80, .72, .54), 'cloth', src='obj'); R = random.Random(4)
    [food.blob(R.uniform(.035, .055), pp, (R.uniform(-1.2, 1.2), R.uniform(.1, .58), .04), (1, .9, .8), bump=.30, seed=i, seg=10) for i in range(7)]; iw = lathe([(.05, 0), (.055, .03), (.03, .06), (.03, .075), (.022, .075), (.022, .05), (0, .05)], mats.flat('w_ink', (.05, .10, .28), .15), (.36, .84, .67), seg=24, name='inkwell'); food.candlestick(None, (-.72, .98, .67), .20, 0, 1, 3, 8); [box((.20, .27, .004), pp, (-.44 + .02 * i, .86, .673 + .004 * i), (0, 0, .2 - .12 * i), bev=0, name='page') for i in range(4)]


def cow(loc, rz=0.0, s=1.0, seed=0):
    """a brown and white cow, grazing or looking up; faces +x, one closed skin"""
    from beast import skin, between
    e = empty('COW', loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); up_ = seed % 3 == 1; hx = Vector((.78, 0, .98)) if up_ else Vector((.86, 0, .22))
    def pat(g, v, c): return g.mix(g.rng(g.noise(v, 2.6, 1, .4), .50, .53, 0, 1), c, (.30, .11, .04))
    B = between((-.48, 0, .66), (.42, 0, .68), .25, .24, 9, (1, .80, 1)) + between((.46, 0, .72), hx, .17, .10, 7, (1, .75, 1)) + between(hx, hx + Vector((.20, 0, -.09)), .105, .080, 4, (1, .85, 1)) + [((-.62, 0, .72), .13, (.8, 1, 1)), ((-.28, 0, .43), .10, (1, .9, .8))]
    for x, y in ((-.48, -.11), (-.44, .11), (.36, -.11), (.42, .11)): B += between((x, y, .55), (x + .02, y, .05), .075, .042, 7)
    skin(B, paint('cowhide', (.86, .80, .70), 'food', src='obj', rough=.9, pattern=pat, bump=.2), e, 'cow', .022, 6); ink = mats.flat('b_ink', (.012, .010, .014), .5); mu = paint('cownose', (.70, .42, .36), 'food', src='obj'); food.blob(.078, mu, tuple(hx + Vector((.235, 0, -.105))), (.7, .9, .8), e, bump=0)
    [food.blob(.017, ink, tuple(hx + Vector((.09, q * .075, .045))), par=e, bump=0) for q in (-1, 1)]; [lathe([(0, -.06), (.03, -.02), (.026, .03), (0, .07)], paint('cowear', (.30, .11, .04), 'cloth', src='obj'), tuple(hx + Vector((-.05, q * .13, .04))), (q * -1.4, 0, 0), e, 12, 'ear') for q in (-1, 1)]; [tube([hx + Vector((-.02, q * .06, .09)), hx + Vector((-.01, q * .13, .15)), hx + Vector((.03, q * .13, .22))], .014, paint('horn', (.82, .74, .56), 'food', src='obj'), e, 'horn') for q in (-1, 1)]; [lathe([(.046 - .004 * k, .0 + .05 * k) for k in (0, 1)], ink, (x + .02, y, .0), par=e, seg=12, name='hoof') for x, y in ((-.48, -.11), (-.44, .11), (.36, -.11), (.42, .11))]; tube([(-.70, 0, .80), (-.80, 0, .62), (-.77, 0, .34)], .014, paint('cowear', (.30, .11, .04), 'cloth', src='obj'), e, 'cowtail'); return e


def farmyard(loc, s=1.0, seed=1, rz=0.0):
    """stone farmhouse with a barn, dung heap, wood pile and a tree"""
    e = empty('FARM', loc); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rz); H = [rk.housemesh('fm%d' % i, w, 2.2, f, c, sh, (.34, .12, .06), 30 + i, lit=0, door=1, fh=1.1) for i, (w, f, c, sh) in enumerate(((3.4, 2, (.74, .66, .50), (.08, .24, .40)), (2.6, 1, (.62, .52, .38), (.30, .13, .05))))]; rk.place(H[seed % 2], (0, 0, 0), 0, 1.0, par=e); rk.place(H[(seed + 1) % 2], (3.3, .5, 0), -.3, 1.0, par=e); R = random.Random(seed); P = Pieces(seed); [P.add((.11, .5, .11), (-2.5 + .12 * (i % 6) + .06 * ((i // 6) % 2), -.9, .06 + .105 * (i // 6)), bev=.03, axis=1) for i in range(24)]; P.make('woodpile', rk.OAKR(), e); return e


def country(PX=None, hay=True):
    """fields near Nantes: cart track, split-rail fence, stooks, farm with barn, village church, rows of poplars, soft hills"""
    PH = lambda y: -1.55 + .16 * y + .3 * math.sin(y * .5); tr = lambda g, x, y: g.rng(g.m('ABSOLUTE', g.add(x, g.mul(g.add(g.add(g.mul(g.m('SINE', g.mul(g.add(y, 24), .5)), .3), g.mul(g.add(y, 24), .16)), -1.55), -1))), .40, 1.0, 1, 0); ground((130, 70), rk.turf('cy_turf', path=tr, dark=(.045, .11, .012), mid=(.12, .25, .02), light=(.32, .44, .06)), (0, 24, 0), 8)
    LF = [(-4.5, y, PH(y) - .55, y + 1.0) for y in np.arange(-2.6, 7, 1.0) if PH(y) > -3.8]; RT = [(PH(y) + .55, y, 4.8, y + 1.0) for y in np.arange(-2.6, 7, 1.0)]; AV = [(-1.1, .9, .4, 1.9), (.35, 1.2, 1.6, 2.4)]; [rick_tree.grass('cy%d' % k, rg, 0, 62, (.05, .15), 4 + k, None, AV) for k, rg in enumerate((LF, RT))]; R = random.Random(3)
    flora.meadow([(x, y) for x, y in ((R.uniform(-4, 4.4), R.uniform(-1.6, 6.5)) for _ in range(170)) if abs(x - PH(y)) > .7 and not any(q[0] < x < q[2] and q[1] < y < q[3] for q in AV)], 1.25)
    fw = Pieces(5); [fw.add((.09, .09, .85), Matrix.Translation((-7 + i * 1.25, 5.7 + .12 * i, .36)) @ Matrix.Rotation(.07 * math.sin(i * 2.3), 4, 'Y'), bev=.016, axis=2) for i in range(14)]; [fw.add((1.42, .05, .085), Matrix.Translation((-6.4 + i * 1.25, 5.66 + .12 * i + .06, z)) @ Matrix.Rotation(.096, 4, 'Z') @ Matrix.Rotation(.05 * math.sin(i * 3.1 + z * 9), 4, 'Y'), bev=.014) for i in range(13) for z in (.30, .60)]; fw.make('fence', paint('ladw', (.46, .24, .09), 'wood', tone=.12))
    farmyard((-5.2, 12.5, 0), 1.35, 1, .35); farmyard((6.2, 17, 0), 1.35, 2, -.30); [haystack((x, y, 0), s_, i + 3) for i, (x, y, s_) in enumerate(((3.3, 7.4, 1.05), (-1.9, 9.8, 1.0), (1.6, 12.5, 1.0), (.2, 16, 1.0)))]; c = church((1.4, 44, .8), .12, 1.0); H = settings.houses(False, 'wien'); [rk.place(H[i % 5], (-9 + 3.6 * i, 42 + 1.6 * (i % 3), .3), .1 * (i % 3 - 1), 1.1) for i in range(9) if abs(-9 + 3.6 * i - 1.4) > 2.6]; settings.cart((2.5, 4.4, 0), 2.6, 1.1)
    for i in range(7): x = 9.5 + 1.1 * i; o = link(bpy.data.objects.new('poplar', rick_tree.far_tree_mesh(i))); o.location = (x, 22 + 2.4 * i, 2.6); o.scale = (1.4, 1.4, 4.6)
    for i in range(18): x = R.uniform(-30, 32); o = link(bpy.data.objects.new('ft', rick_tree.far_tree_mesh(i))); s = R.uniform(2.6, 4.2); o.location = (x, 40 + R.uniform(0, 9), s * .55); o.scale = (s,) * 3
    backhills(6, 78)


def crashsite(rest=True): daysky(); country(); return haystack((.95, 1.75, 0), 1.0, 1)


def seamat(hz=(.50, .66, .82)):
    """open sea from the air: long soft swells, a few light streaks, melts into the haze at the horizon"""
    m = bpy.data.materials.get('fl_sea2')
    if m: return m
    m = bpy.data.materials.new('fl_sea2'); m['rick_matched'] = 1; m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); p.inputs['Roughness'].default_value = .55; p.inputs['Specular IOR Level'].default_value = .25
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.035, .16, 1); L.new(tc.outputs['Object'], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.0; n.inputs['Detail'].default_value = 3; L.new(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); E = r.color_ramp.elements; E[0].position = .34; E[0].color = (.012, .12, .26, 1); E[1].position = .72; E[1].color = (.07, .33, .46, 1); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs['Base Color'])
    cd = N.new('ShaderNodeCameraData'); mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 90; mr.inputs['From Max'].default_value = 620; mr.inputs['To Max'].default_value = .93; mr.interpolation_type = 'SMOOTHSTEP'; L.new(cd.outputs['View Distance'], mr.inputs[0]); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (*hz, 1); em.inputs[1].default_value = 1.0; mx = N.new('ShaderNodeMixShader'); L.new(mr.outputs[0], mx.inputs[0]); L.new(p.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0]); return m


def farland(z=-60, sea_x=None):
    """country from the air: strips of ploughed land, wheat and meadow with hedges, woods, a winding river, villages with a church; from sea_x on beach, surf and ocean"""
    R = random.Random(11); C = []
    for i, (c, ln) in enumerate((((.20, .36, .06), 0), ((.62, .48, .14), 1), ((.13, .27, .045), 0), ((.36, .22, .10), 1), ((.42, .46, .10), 1), ((.24, .40, .08), 0))):
        def pat(g, v, col, ln=ln): x, y, q = g.xyz(v); n = g.noise(v, .10, 4, .6); a = g.mix(g.rng(n, .42, .60, 0, 1), tuple(q_ * .72 for q_ in c), c); return g.mix(g.mul(g.rng(g.m('ABSOLUTE', g.add(g.m('FRACT', g.mul(x, .55)), -.5)), .28, .40, 0, 1), .45), a, tuple(q_ * .45 for q_ in c)) if ln else a
        C.append(paint('field%d' % i, c, 'plaster', pattern=pat, src='obj', grain=.5, tone=.05))
    hd = paint('hedge', (.055, .13, .025), 'food', src='obj', rough=.9, light=(.14, .26, .05), dark=(.02, .05, .01)); X1 = (sea_x - 8) if sea_x is not None else 260; hm = bpy.data.meshes.new('hb'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); [setattr(v, 'co', v.co * (1 + .20 * math.sin(v.co.x * 5 + v.co.z * 4) * math.cos(v.co.y * 5))) for v in bm.verts]; bm.to_mesh(hm); bm.free(); hm.materials.append(hd); H = settings.houses(False, 'wien'); riv = lambda y: -34 + 15 * math.sin(y * .035) + 6 * math.sin(y * .09)
    for j in range(0, 17):
        y = -30 + j * 20; x = -230 + R.uniform(0, 12)
        while x < X1:
            w = R.uniform(14, 34); w = min(w, X1 - x + 4); box((w - .8, 19.2, 1), C[R.randrange(6)], (x + w / 2, y, z - 1 - R.uniform(0, .15)), (0, 0, R.uniform(-.03, .03)), bev=0)
            if abs(x) < 130 and y < 230:
                for k in range(int(20 / 2.2)): o = link(bpy.data.objects.new('hdg', hm)); s = R.uniform(.7, 1.25); o.location = (x, y - 9 + 2.2 * k, z + .5); o.scale = (s, s * 1.2, s)
                for k in range(int(w / 2.6)): o = link(bpy.data.objects.new('hdg', hm)); s = R.uniform(.7, 1.2); o.location = (x + 2.6 * k, y - 9.8, z + .5); o.scale = (s * 1.2, s, s)
            x += w
    [(lambda s: (setattr(o, 'location', (cx + R.gauss(0, 7), cy + R.gauss(0, 7), z + s * .7)), setattr(o, 'scale', (s,) * 3)))(R.uniform(1.6, 3.0)) for cx, cy in ((-14, 26), (16, 62), (-62, 58), (4, 120), (-30, 130)) for o in [link(bpy.data.objects.new('wood', hm)) for _ in range(46)] if cx < X1]
    for cx, cy in ((9, 30), (-58, 92), (22 if sea_x is None else 8, 108)): church((cx, cy + 5, z), .4, 1.0); [rk.place(H[(i * 2) % 5], (cx + 9 * math.cos(i * .9) + R.uniform(-1, 1), cy + 7 * math.sin(i * .9), z), i * .9 + 1.57, 1.15) for i in range(9)]
    bm = bmesh.new(); V = [(bm.verts.new((riv(y) - 5.5, y, z + .16)), bm.verts.new((riv(y) + 5.5 + 2 * math.sin(y * .2), y, z + .16))) for y in range(-60, 330, 5)]; [bm.faces.new((p[0], p[1], q[1], q[0])) for p, q in zip(V, V[1:])]; obj('river', bm, mats.water('fl_riv', (.06, .26, .36))); ground((1400, 1400), C[2], (-700 + (X1 if sea_x is not None else 700), 500, z - 1.3))
    if sea_x is not None:
        box((900, 1100, .6), seamat(), (sea_x + 450, 400, z - .7), bev=0); m = mats.flat('fl_surf', (.92, .94, .94), .6); s = paint('fl_sand', (.76, .62, .38), 'stone', src='obj'); q = paint('fl_shal', (.10, .42, .46), 'plaster', src='obj'); edge = lambda y, k=0: sea_x + 2.6 * math.sin(y * .078 + k * .2) + 1.3 * math.sin(y * .21 + k * .5)
        for nm, mt, o0, o1, h in (('sand', s, -12, .8, .06), ('shallow', q, .6, 13, .02), ('surf1', m, .7, 2.3, .10), ('surf2', m, 5.4, 6.3, .11), ('surf3', m, 9.6, 10.1, .12)): bm = bmesh.new(); V = [[bm.verts.new((edge(y, o) + o, y, z + h)) for o in (o0, o1)] for y in range(-90, 460, 4)]; [bm.faces.new((p[0], p[1], q_[1], q_[0])) for p, q_ in zip(V, V[1:])]; obj(nm, bm, mt)
        [ship3((sea_x + x, y, z), s_, rz) for x, y, s_, rz in ((30, 40, 5.5, .4), (74, 96, 6, -.6))]
    else: rk.hills('fh', 240, 700, 40, 3, k=.5, z0=z, haze=(.72, .50, .52))


def parisbelow(z=-15):
    """the closed-in city straight under the basket: roofs, chimneys, dome, cathedral, the ring wall, tents and guns outside"""
    H = settings.houses(False, 'paris'); R = random.Random(2); ground((400, 400), rk.turf('pb_t'), (0, 150, z - .1)); ground((90, 62), paint('y_far', (.30, .26, .24), 'stone', src='obj'), (0, 22, z))
    for j in range(13):
        for i in range(-10, 11):
            x, y = i * 3.7 + (j % 2) * 1.7 + R.uniform(-.3, .3), -4 + j * 4.3
            if abs(x - 3.5 - .2 * y) < 1.6 or (abs(x + 9) < 5 and abs(y - 26) < 7) or (abs(x - 11) < 4 and abs(y - 22) < 5): continue
            rk.place(H[(i * 2 + j) % 3], (x, y, z), R.choice((0, 0, 1.57, -1.57)) + R.uniform(-.08, .08), 1.35 * R.uniform(.92, 1.1))
    dome((11, 22, z), 1.5); church((-9, 24, z), .1, 1.6); ws = paint('cw_stone', (.47, .385, .27), 'stone', tone=.24, grain=1.5, bump=1.6); scarp('pbwall', 52, 2.6, ws, (0, 55, z), -.05, 1.6, 5); [tower((-40 + 16 * i, 55 - .8 * i, z), 2.0, 6.6, ws, ws, i) for i in range(6)]; [tent((-34 + 9 * i, 66 + 3 * (i % 2), z), 2.6, .3 * i) for i in range(8)]; ground((1600, 1400), rk.turf('pb_far'), (0, 760, z - .5))
    C = [paint('pbf%d' % i, c, 'plaster', src='obj', grain=.5, tone=.05) for i, c in enumerate(((.16, .26, .06), (.46, .34, .12), (.11, .21, .05), (.28, .18, .09), (.33, .35, .10)))]; hd = [rick_tree.far_tree_mesh(i) for i in range(4)]
    for j in range(12):
        x = -190 + R.uniform(0, 12); y = 82 + j * 17
        while x < 200:
            w = R.uniform(16, 38); box((w - .8, 16, .5), C[R.randrange(5)], (x + w / 2, y, z - .22 - R.uniform(0, .08)), (0, 0, R.uniform(-.03, .03)), bev=0); x += w
            for k in range(5): o = link(bpy.data.objects.new('hedgetree', hd[(k + j) % 4])); s = R.uniform(2.0, 4.0); o.location = (x - w * k / 5., y - 8.5, z - .53 - s * min(v.co.z for v in o.data.vertices)); o.scale = (s,) * 3      # trunk foot in the strip between two fields, which lies .5 lower
    rk.hills('pbh1', 285, 520, 26, 4, k=.38, z0=z - 1, haze=(.72, .50, .52)); rk.hills('pbh2', 400, 760, 58, 8, rock=(.55, .50, .48), k=.60, z0=z - 1, haze=(.72, .50, .52))


def desert(cov=None, ruins=True, sea=True, seed=8, lane=(-1.4, 0, 1.4, 2.6)):
    """above the white town: cracked warm earth with stones, prickly pears, dry tufts, a broken old wall and columns, domes, palms, minaret, boats on the bay, blue mountains"""
    R = random.Random(seed); H_ = lambda x, y: hillz(x, y) - 6.6 * sm((y - 9) / 15.); ln = rk.turf('af_turf', dark=(.40, .235, .085), mid=(.56, .35, .14), light=(.68, .46, .20), soil=(.30, .155, .065)); land(60, 60, lambda x, y: H_(x, y + 20), ln, (0, 20, 0), 110); st = paint('af_st', (.52, .36, .19), 'stone', src='obj', tone=.2); lane = [lane]
    for i in range(60):
        x, y = R.uniform(-5.5, 5.5), R.uniform(-1.2, 10); s = R.uniform(.02, .15) * (1 + y * .10)
        if abs(x) < 1.6 and y < 3.6: s = min(s, .03)
        food.blob(1.0, st, (x, y, hillz(x, y) + s * .2), (s * 1.3, s, s * .7), rot=(0, 0, R.uniform(0, 6)), bump=.18, seg=10, seed=i % 6)
    g = paint('af_tuft', (.50, .46, .14), 'food', src='obj', rough=.9)
    for i in range(34):
        x, y = R.uniform(-5, 5), R.uniform(-1.0, 8)
        if abs(x) < 1.5 and y < 3.4: continue
        z = hillz(x, y); [tube([(x, y, z), (x + .05 * math.cos(q), y + .05 * math.sin(q), z + .11), (x + .13 * math.cos(q), y + .13 * math.sin(q), z + R.uniform(.12, .22))], .005, g, None, 'tuft') for q in (.4 + .7 * k for k in range(9))]
    cg = paint('cactus', (.16, .36, .10), 'food', src='obj', rough=.5, light=(.36, .56, .20), dark=(.05, .16, .03)); cr = paint('cactusf', (.80, .12, .16), 'food', src='obj')
    for x, y, s in ((-2.7, 2.9, 1.0), (3.1, 3.5, 1.25), (-3.8, 5.4, 1.3), (4.6, 6.4, 1.3)):
        e = empty('PEAR', (x, y, hillz(x, y) - .03)); e.scale = (s,) * 3
        for px, pz, r, a in ((0, .16, .17, 0), (-.13, .42, .14, -.5), (.14, .44, .15, .45), (-.24, .64, .11, -.8), (.03, .66, .12, .1), (.29, .66, .11, .8)): food.blob(r, cg, (px, .02 * math.sin(px * 30), pz), (.82, .28, 1.12), e, (0, a, 0), bump=.03); [food.blob(.022, cr, (px + r * 1.0 * math.sin(a + q), -.01, pz + r * 1.08 * math.cos(a + q)), (1, 1, 1.4), e, bump=0) for q in (-.4, .1, .5)]
    if ruins:
        ws = paint('af_wall', (.66, .50, .30), 'stone', tone=.18, grain=1.3); e = empty('RUIN', (4.4, 7.6, hillz(4.4, 7.6) - .1)); e.rotation_euler = (0, 0, -.45); rk.wall('ruinwall', 3.6, 1.35, ws, (), .4, loc=(-1.8, 0, 0), seed=4, crenel=.45, bev=.02, jit=.012, par=e); [lathe([(.26, 0), (.26, .10), (.20, .14), (.185, h), (.26, h + .08), (.28, h + .18), (0, h + .18)], ws, (-2.5 - .95 * i, .1, 0), par=e, seg=20, name='column') for i, h in enumerate((1.7, 1.0, 2.0))]
    [palm((x, y, hillz(x, y) - .02), 2.1 * s, int(x * 7) + 30) for x, y, s in ((-2.35, 4.4, 1.05), (2.95, 5.4, 1.25), (-5.2, 8, 1.3), (6.5, 10, 1.4))[(2 - places.NPALM[0]):]]
    ground((900, 600), mats.water('af_sea', (.03, .24, .40)), (0, 330, -6.0)) if sea else 0; T_ = [paint('af_t%d' % i, c, 'plaster', src='obj', grain=.8, tone=.05) for i, c in enumerate(((.86, .80, .68), (.78, .66, .50), (.88, .84, .76)))]; dk = mats.flat('af_win', (.05, .06, .10), .5); bl = paint('af_blue', (.08, .30, .50), 'wood', src='obj'); Bx = [Pieces(i) for i in range(3)]; Dk = Pieces(4); Bl = Pieces(5)
    for i in range(80):
        x, y = R.uniform(-30, 30), R.uniform(24, 50); wd, h = R.uniform(1.6, 3.0), R.uniform(1.4, 3.6); z = -4.9 + (50 - y) * .05; B = Bx[i % 3]; B.add((wd, wd * .8, h + 1), (x, y, z + (h - 1) / 2), bev=.04); [B.add((wd + .12, .12, .22), (x, y + q * wd * .4, z + h), bev=.02) for q in (-1, 1)]; [Dk.add((.26, .05, .45), (x + (k - .5) * wd * .5, y - wd * .4, z + h * .62), bev=.01) for k in (0, 1)]; [Bl.add((.07, .06, .5), (x + (k - .5) * wd * .5 + q * .19, y - wd * .4, z + h * .62), bev=.01) for k in (0, 1) for q in (-1, 1)]; Bl.add((.4, .05, .8), (x, y - wd * .4, z + .4), bev=.01) if i % 2 else 0
        if i % 7 == 0: lathe([(wd * .36, 0), (wd * .34, .3), (wd * .2, .62), (0, .75)], T_[2], (x, y, z + h), seg=24, name='dome', smooth=70)
    [B.make('town%d' % i, T_[i]) for i, B in enumerate(Bx)]; Dk.make('twin', dk); Bl.make('tshut', bl)
    [ship3((x, y, -6.0), s, rz) for x, y, s, rz in ((-20, 74, 5, .3), (13, 90, 6, -.4), (34, 82, 5, .7))] if sea else 0; rk.hills('afm', 150, 520, 30, 5, ((.20, .16, .10), (.34, .28, .17)), rock=(.50, .42, .34), k=.42, z0=-6)


def africa(a, b, moon=None, day=1.0, dark=None, green=False):
    """the hill above the white town; the sun hangs in front of the lens. moon = [(frame, -1 far .. 0 centred)], the light goes down with it"""
    if moon is None: moon = [(a, -3.0)]
    cov = lambda f: max(0.0, 1 - abs(track(moon, f)) / .75) ** 1.0
    sky((.030, .12, .42), (.62, .74, .86), 1.0, fill=(.60, .66, .82), fill_strength=.55); w = bpy.context.scene.world.node_tree; bg = [n for n in w.nodes if n.type == 'BACKGROUND']; d = Vector((-.62, -.30, .50)); sn = sun(d, 4.0, (1, .86, .64), .02)
    for f in range(a, b):
        k = 1 - .80 * cov(f)
        for n, q in zip(bg, (1.0, .55)): n.inputs[1].default_value = q * k; n.inputs[1].keyframe_insert('default_value', frame=f)
        sn.data.energy = 4.0 * k; sn.data.keyframe_insert('energy', frame=f)
        if f % 2 == a % 2: light(f, d, tuple(c * (.40 + .60 * k) for c in (1.05, 1.0, .93)), tuple(c * (.45 + .55 * k) for c in (.58, .56, .62)), tuple(c * (.55 + .45 * k) for c in (.84, .82, .86)))
    desert(); glow = bpy.data.materials.new('af_glow'); glow.use_nodes = True; N, L = glow.node_tree.nodes, glow.node_tree.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .86, .50, 1); t = N.new('ShaderNodeBsdfTransparent'); m = N.new('ShaderNodeMixShader'); tc = N.new('ShaderNodeTexCoord'); ln = N.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L.new(tc.outputs['Object'], ln.inputs[0]); mr = N.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs[1].default_value = 7; mr.inputs[2].default_value = 25; mr.inputs[3].default_value = .75; mr.inputs[4].default_value = 0; L.new(ln.outputs['Value'], mr.inputs[0]); L.new(mr.outputs[0], m.inputs[0]); L.new(t.outputs[0], m.inputs[1]); L.new(e.outputs[0], m.inputs[2]); L.new(m.outputs[0], o.inputs[0])
    disc(25, glow, SUNP * 1.01, 'halo'); disc(10.5, mats.emit('af_sun', (1, .80, .26), 1.7), SUNP, 'sun'); mo = disc(10.7, mats.emit('af_moon', (.035, .035, .075), 1.0), SUNP * .98, 'moon'); keyxyz(mo, 'location', {f: tuple(SUNP * .98 + Vector((track(moon, f) * 30, 0, track(moon, f) * 9))) for f in range(a, b)}); return cov


def station(a, b, go=None):
    """Nantes platform: green carriage running away at an angle, iron columns with brackets, glass roof on ribs, trolley with trunks, clock; at the open end the castle towers"""
    sky((.05, .14, .40), (.86, .80, .72), 1.0, fill=(.66, .66, .78), fill_strength=.75); d = Vector((-.60, -.55, .48)); sun(d, 4.2, (1, .84, .60), .03); light(0, d, (1.05, .99, .91), (.55, .53, .60), (.83, .81, .87)); W = empty('TRAIN', (.1, 3.0, 0)); W.rotation_euler = (0, 0, .62); gn = paint('st_gn', (.05, .20, .12), 'wood', tone=.12, rough=.35); cr = paint('st_cr', (.80, .66, .38), 'wood', src='obj', rough=.5); ir = paint('st_ir', (.045, .13, .15), 'metal', src='obj', metal=.3, rough=.4); br = rk.BRASS(); P = Pieces(4); Q = Pieces(5); G_ = Pieces(6); Y = -.45
    for i in range(-9, 2):
        x = i * .95; G_.add((.62, .02, .74), (x, Y + .05, 1.36), bev=.01); P.add((.30, .05, .86), (x + .475, Y, 1.36), bev=.014, axis=2); [P.add((.147, .05, .92), (x - .40 + .158 * k, Y, .50), bev=.010, axis=2) for k in range(6)]; P.add((.95, .05, .30), (x, Y, 1.94), bev=.012); Q.add((.66, .03, .035), (x, Y - .03, .985), bev=.008); Q.add((.66, .03, .035), (x, Y - .03, 1.73), bev=.008)
        [Q.add((.030, .03, .76), (x + q * .32, Y - .03, 1.36), bev=.008, axis=2) for q in (-1, 1)]
    P.add((10.6, .12, .10), (-3.8, Y - .02, .04), bev=.02); P.add((10.6, .10, .09), (-3.8, Y - .02, 2.14), bev=.02); [P.add((.05, .24, 2.0), (1.45, Y + .12 + .235 * k, 1.05), bev=.01, axis=2) for k in range(5)]; [Q.add((.30, .10, .10), (1.62, Y + .25 + .5 * k, .35), bev=.02) for k in (0, 1)]; P.make('carr', gn, W); Q.make('carrtrim', cr, W); G_.make('carrglass', rk.glass(), W); box((10.7, 1.3, .16), paint('st_rf', (.17, .16, .18), 'metal', src='obj', rough=.6), (-3.8, .1, 2.20), par=W, bev=.05); D = Pieces(1); D.add((10.3, .8, 2.1), (-3.8, .16, 1.05), bev=.001); D.make('carrin', rk.DARK(), W)
    for x in (-1.9, .95):
        e = empty('DOOR', (x, Y - .035, .06), W); q = Pieces(3); q.add((.58, .05, .90), (0, 0, .47), bev=.014, axis=2); [q.add((.09, .05, .94), (s_ * .245, 0, 1.38), bev=.012, axis=2) for s_ in (-1, 1)]; q.add((.58, .05, .09), (0, 0, 1.84), bev=.012); q.make('cdoor', paint('st_dr', (.34, .07, .045), 'wood', tone=.12, rough=.35), e); box((.42, .02, .82), rk.glass(), (0, .01, .96), par=e, bev=.004); tube([(.20, -.05, .78), (.20, -.075, .84), (.20, -.075, 1.0), (.20, -.05, 1.06)], .012, br, e, 'handle'); [box((.66, .26, .045), rk.OAK(), (0, -.18 - .12 * k, .02 - .10 * k), par=e, bev=.01) for k in (0,)]; text('2', .16, br, (0, -.03, .52), par=e)
    rk.flags('platform', 12, 7, paint('st_fl', (.44, .38, .33), 'stone', tone=.2), (0, .6, 0), (.40, .62), (.30, .44), bump=.003, gap=.014, seed=4); ground((60, 60), paint('farcob', (.30, .27, .25), 'stone', src='obj', tone=.05), (0, 26, -.02))
    for i, (x, y) in enumerate(((-1.55, 1.75), (1.55, 1.25), (3.6, 5.4), (5.4, 9.2))):
        lathe([(.15, 0), (.15, .10), (.10, .14), (.115, .30), (.07, .36), (.058, .6), (.050, 2.45), (.09, 2.52), (.07, 2.58), (.12, 2.68), (.12, 2.74), (0, 2.74)], ir, (x, y, 0), seg=26, name='col', smooth=50); [tube([(x, y, 2.30), (x + q * .20, y, 2.42), (x + q * .42, y, 2.72), (x + q * .62, y, 2.92)], .022, ir, None, 'brace') for q in (-1, 1)]; [tube([(x + q * .24 + .075 * math.cos(t), y, 2.66 + .075 * math.sin(t)) for t in (6.283 * k / 18 for k in range(18))], .010, ir, None, 'scroll', True) for q in (-1, 1)]
    R2 = Pieces(7); [R2.add((9.5, .10, .16), (1.2, .95 + 1.9 * i, 2.98), bev=.012) for i in range(6)]; [R2.add((.05, 11, .07), (-3.2 + .80 * i, 5.0, 3.12), bev=.01, axis=1) for i in range(12)]; R2.make('ribs', ir); pic('nantes_sign', 1.30, .483, None, (-.05, .86, 2.30)); [tube([(x, .87, 2.95), (x, .87, 2.52)], .008, ir, None, 'chain', order=2) for x in (-.55, .45)]
    c = empty('CLOCK', (1.55, 1.10, 2.02)); lathe([(0, 0), (.19, 0), (.20, .03), (.17, .05), (.17, .035), (0, .035)], ir, (0, 0, 0), (math.pi / 2, 0, 0), c, 36, 'clock'); lathe([(.17, .037), (0, .038)], mats.flat('vk_white', (.90, .88, .82)), (0, 0, 0), (math.pi / 2, 0, 0), c, 36, 'cdial'); k = mats.flat('rp_blk', (.01, .01, .01)); [box((.010, .006, .03), k, (.145 * math.sin(t), -.045, .145 * math.cos(t)), (0, t, 0), c, 0, base=False) for t in (6.283 * i / 12 for i in range(12))]; box((.014, .006, .13), k, (0, -.045, 0), par=c, bev=0); box((.016, .006, .09), k, (0, -.047, 0), (0, 1.9, 0), par=c, bev=0)
    crate((.62, .42, .44), (-.92, .84, .22), .25, label='OPTIQUE'); crate((.42, .32, .28), (-.94, .86, .66), -.15, label='FRAGILE'); t = empty('TROLLEY', (-.92, .84, 0)); t.rotation_euler = (0, 0, .25); q = Pieces(3); [q.add((.80, .105, .035), (0, -.22 + .11 * i, .20), bev=.007) for i in range(5)]; [q.add((.045, .045, .70), Matrix.Translation((-.42, y, .52)) @ Matrix.Rotation(-.12, 4, 'Y'), bev=.01, axis=2) for y in (-.2, .2)]; q.add((.045, .46, .045), (-.46, 0, .84), bev=.01, axis=1); q.make('trolley', rk.OAK(), t); [rk.wheel(.11, 6, t, (x, y, .11), width=.035, hub=.03) for x in (-.26, .26) for y in (-.24, .24)]
    ws = paint('cw_stone', (.47, .385, .27), 'stone', tone=.24, grain=1.5, bump=1.6); rs = paint('cw_slate', (.115, .155, .25), 'slate', tone=.32, light=(.32, .38, .52)); [tower((x, y, 0), 1.7, h, ws, rs, i) for i, (x, y, h) in enumerate(((5.6, 24, 6.8), (10.4, 25, 6.4)))]; scarp('castle', 8, 4.6, ws, (8, 25.4, 0), .1, 1.0, 4); H = settings.houses(False, 'paris'); [rk.place(H[i % 3], (2.0 + 3.4 * i, 32 + (i % 2) + .013 * i, 0), .1 * (i % 3 - 1), 1.4 + .006 * i) for i in range(5)]; settings.tubtree((2.35, 2.4, 0), 1.1, 3); backhills(5, 80); return W


def deckchair(loc, rz=0.0, c=((.70, .08, .06), (.86, .80, .66)), s=1.0):
    """striped canvas deck chair on a beech frame, sitter looks to +y; the canvas sags"""
    e = empty('DECK', loc); e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; w = rk.OAK(); wr = paint('ladw', (.46, .24, .09), 'wood', tone=.12); P = Pieces(4)
    for q in (-1, 1): P.add((.035, 1.02, .05), Matrix.Translation((q * .27, -.12, .42)) @ Matrix.Rotation(-.92, 4, 'X'), bev=.010, axis=1); P.add((.035, .92, .05), Matrix.Translation((q * .235, .02, .22)) @ Matrix.Rotation(.36, 4, 'X'), bev=.010, axis=1); P.add((.03, .50, .035), Matrix.Translation((q * .30, -.02, .50)) @ Matrix.Rotation(.05, 4, 'X'), bev=.012, axis=1)
    [P.add((.60, .04, .04), p, bev=.012) for p in ((0, -.42, .81), (0, .42, .36), (0, -.38, .06), (0, .18, .06))]; P.make('deck', wr, e); n = 11
    for k in range(n):
        x0, x1 = -.235 + .47 * k / n, -.235 + .47 * (k + 1) / n; bm = bmesh.new(); V = []
        for u in np.linspace(0, 1, 13): y = -.42 + .84 * u; z = .81 - .45 * u - .20 * math.sin(math.pi * u); V.append((bm.verts.new((x0, y, z)), bm.verts.new((x1, y, z))))
        [bm.faces.new((p[0], p[1], q[1], q[0])) for p, q in zip(V, V[1:])]; obj('canvas', bm, paint('dk%d' % (sum(int(v * 9) for v in c[k % 2]) + k % 2 * 50), c[k % 2], 'cloth', src='obj'), par=e, smooth=80)
    return e


def bulbs(p, q, n=9, sag=.35, cols=((1, .62, .22), (1, .36, .20), (.40, .75, 1))):
    p, q = Vector(p), Vector(q); S = lambda u: p.lerp(q, u) - Vector((0, 0, sag * 4 * u * (1 - u))); tube([S(i / 20) for i in range(21)], .007, mats.flat('ink', (.01, .01, .01)), None, 'wire')
    for i in range(n): c = S((i + .5) / n); lathe([(0, 0), (.014, 0), (.014, .03), (0, .03)], rk.BRASS(), c - Vector((0, 0, .035)), seg=10); food.blob(.030, mats.emit('bulb%d' % (i % 3), cols[i % 3], 2.2), c - Vector((0, 0, .062)), (1, 1, 1.25), bump=0)


def ivy(p, w, h, seed=1, par=None):
    """climbing leaves on a wall patch: tangle of stems and pointed leaves"""
    R = random.Random(seed); e = empty('IVY', p, par); m = [paint('ivy%d' % i, c, 'food', src='obj', rough=.6) for i, c in enumerate(((.07, .24, .04), (.14, .36, .06), (.05, .17, .05)))]; B = [bmesh.new() for _ in m]
    for i in range(int(w * h * 420)):
        u, v = R.random(), R.random() ** 1.4
        if abs(u - .5) > .5 - .32 * v + .10 * math.sin(v * 9 + seed): continue
        x, z = (u - .5) * w, v * h; s = R.uniform(.030, .062); a = R.uniform(-1.2, 1.2); T_ = Matrix.Translation((x, -.02 - R.random() * .07, z)) @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Rotation(R.uniform(-.8, .2), 4, 'X'); q = R.randrange(3); B[q].faces.new([B[q].verts.new(T_ @ Vector(k)) for k in ((0, 0, -s * 1.2), (s * .55, -.008, -s * .35), (s, 0, s * .15), (s * .45, -.008, s * .45), (0, -.012, s * .95), (-s * .45, -.008, s * .45), (-s, 0, s * .15), (-s * .55, -.008, -s * .35))])
    [obj('ivy', b, mm, par=e) for b, mm in zip(B, m)]; [tube([((u - .5) * w * .6, -.01, 0), ((u - .5) * w * .4 + .05, -.02, h * .4), ((u - .5) * w * .3 - .04, -.01, h * .8)], .010, rk.OAKR(), e, 'stem') for u in (.25, .5, .72)]; return e


def courtyard():
    """old court of the Nantes travel club: house wall of stone with the framed poster, a wing with door and shutters on the left, arch to the street and castle on the right, plane tree, washing, coloured bulbs, buffet with a sun cake"""
    d = Vector((-.62, -.52, .52)); sky((.05, .14, .42), (.80, .82, .84), 1.0, fill=(.62, .66, .80), fill_strength=.8); sun(d, 4.2, (1, .86, .62), .02); light(0, d, (1.05, 1.0, .93), (.56, .55, .62), (.83, .82, .88)); st = paint('ct_stone', (.68, .57, .41), 'stone', tone=.13, grain=1.0); A = empty('COURT', (0, 2.25, 0)); A.rotation_euler = (0, 0, -.10); rk.wall('posterwall', 2.92, 4.6, st, (), .3, loc=(-1.95, 0, 0), seed=4, row=(.30, .24, .34), bw=(.42, .85), par=A, bev=.006, jit=.003); P = Pieces(2); P.add((3.0, .16, .12), (-.49, -.04, 4.66), bev=.03); P.add((2.94, .12, .32), (-.49, -.05, .16), bev=.02); P.make('cornice', paint('rk_trim', (.72, .64, .50), 'stone', tone=.08, grain=.7), A); Q = Pieces(8); [Q.add(((.40, .28)[i % 2], .40, .296), (.985 - (.40, .28)[i % 2] / 2, .14, .47 + .302 * i), bev=.014, jit=.004) for i in range(14)]; Q.make('quoins', paint('ct_quoin', (.72, .62, .46), 'stone', tone=.12, grain=1.0), A)      # cornerstones: a row of the wall may end short of its edge
    B = empty('WING', (-1.92, 2.3, 0)); B.rotation_euler = (0, 0, 1.22); H = rk.housemesh('ctw', 4.4, 2.0, 4, (.78, .62, .42), (.10, .30, .28), (.115, .155, .25), 8, lit=.05, door=1, fh=1.15); rk.place(H, (-2.2, 1.0, 0), 0, 1.0, par=B); H2 = settings.houses(False, 'paris'); rk.place(H2[1], (5.6, 8.4, 0), -1.1, 1.35); [rk.place(H2[i % 3], (2.6 + 3.3 * i, 13 + .5 * i, 0), .1, 1.35) for i in range(4)]
    ws = paint('cw_stone', (.47, .385, .27), 'stone', tone=.24, grain=1.5, bump=1.6); rk.wall('archwall', 3.4, 2.7, st, (('arch', .95, 1.25, 1.55),), .4, loc=(.98, 2.45, 0), rot=(0, 0, -.30), seed=6, crenel=0, bev=.006, jit=.003); tower((6.6, 21, 0), 2.0, 9.5, ws, ws, 5); ivy((-1.50, 2.36, 0), .55, 3.1, 5)
    rk.flags('courtfl', 9, 8, paint('c_setts', (.46, .40, .34), 'stone', tone=.22), (0, -.2, 0), (.30, .52), (.24, .36), bump=.004, gap=.018, seed=3); ground((50, 50), paint('farcob', (.30, .27, .25), 'stone', src='obj', tone=.05), (0, 22, -.02)); bulbs((-1.75, 1.6, 3.85), (2.4, 2.0, 3.70), 11, .22); settings.tubtree((1.62, 1.95, 0), 1.0, 3); W_, H_ = 1.14, 1.71; pz = 2.30; fr = paint('casew', (.27, .125, .045), 'wood', tone=.14); q = Pieces(3)
    p = pic('poster_nantes', W_, H_, A, (0.06, -.215, pz)); [q.add((W_ + .17, .07, .075), (.06, -.215, pz + s_ * (H_ / 2 + .045)), bev=.012) for s_ in (-1, 1)]; [q.add((.075, .07, H_ + .02), (.06 + s_ * (W_ / 2 + .045), -.215, pz), bev=.012, axis=2) for s_ in (-1, 1)]; q.make('pframe', fr, A); box((W_ + .02, .03, H_ + .02), mats.flat('p_bk', (.60, .48, .30), .8), (.06, -.19, pz), par=A, base=False, bev=0); return A


def facecloud(name, mood='sly', s=1.0):
    """the same fat little cloud in all scenes: soft lumps, two eyes, brows, mouth. s = half width"""
    m = mats.flat('fat', (.86, .86, .92), 1.0); m = bpy.data.materials.get('fatC') or bpy.data.materials.new('fatC'); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value = (.80, .81, .88, 1); bs.inputs['Roughness'].default_value = 1; bs.inputs['Emission Color'].default_value = (.50, .54, .72, 1); bs.inputs['Emission Strength'].default_value = .30; e = empty(name); k = mats.flat('ink', (.01, .01, .01), .4); R = random.Random(4)
    for x, z, r in ((0, .1, 1.0), (-.95, -.05, .78), (.98, -.02, .80), (-.48, .62, .72), (.50, .66, .70), (-1.62, -.28, .48), (1.66, -.26, .50), (-.5, -.35, .72), (.55, -.36, .74), (0, .92, .50)):
        o = food.blob(r * .55 * s, m, (x * .55 * s, .12 * R.random() * s, z * .55 * s), (1, .8, .94), e, bump=.03, seed=int(r * 50), seg=26); noshadow(o)
    for q in (-1, 1): o = food.blob(.052 * s, k, (q * .17 * s, -.50 * s, .10 * s), (1, .4, 1.45), e, bump=0); noshadow(o); a = {'sly': .35, 'sulk': -.42, 'shock': .15}[mood]; noshadow(tube([(q * .08 * s, -.50 * s, (.24 + a * .10 * -1) * s), (q * .27 * s, -.49 * s, (.24 + a * .22) * s)], .020 * s, k, e, 'brow', order=2))
    M = {'sly': [(-.10, -.10), (.02, -.15), (.16, -.08)], 'sulk': [(-.12, -.18), (0, -.10), (.12, -.18)], 'shock': [(.045 * math.cos(t), -.16 + .06 * math.sin(t)) for t in (6.283 * i / 12 for i in range(12))]}[mood]; noshadow(tube([(x * s, -.52 * s, z * s) for x, z in M], .020 * s, k, e, 'mouth', mood == 'shock')); return e


def vacuum(loc, rz=0.0, s=1.0):
    """fat old canister cleaner: red drum on wheels, chrome bands, dial, clear bell on top that shows what it swallowed. bell centre at z = .62"""
    e = empty('VAC', loc); e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; rd = paint('vacred', (.60, .06, .045), 'metal', src='obj', rough=.25, metal=.1); br = paint('chrome', (.62, .64, .68), 'metal', src='obj', metal=.8, rough=.2); k = paint('rubber', (.05, .05, .055), 'metal', src='obj', rough=.8); lathe([(0, .07), (.20, .07), (.235, .10), (.245, .20), (.235, .33), (.21, .37), (0, .37)], rd, par=e, seg=48, smooth=50, name='drum'); [lathe([(r, z), (r + .010, z + .006), (r + .010, z + .024), (r, z + .03)], br, par=e, seg=48, name='band') for r, z in ((.236, .11), (.236, .30), (.205, .372))]
    [lathe([(0, -.022), (.05, -.022), (.058, 0), (.05, .022), (0, .022)], k, (.17 * math.cos(t), .17 * math.sin(t), .055), (math.pi / 2, 0, t), e, 20, 'caster') for t in (.785, 2.356, 3.927, 5.498)]; [food.blob(.010, br, (.247 * math.cos(t), .247 * math.sin(t), .215), par=e, bump=0) for t in (6.283 * i / 14 for i in range(14))]; lathe([(0, 0), (.045, 0), (.048, .012), (.040, .018), (0, .018)], br, (0, -.243, .215), (math.pi / 2, 0, 0), e, 28, 'dial'); box((.008, .004, .036), k, (.006, -.264, .222), (0, .5, 0), e, 0, base=False); lathe([(.05, 0), (.05, .06), (.042, .06), (.042, 0)], br, (-.232, 0, .22), (0, -math.pi / 2, 0), e, 24, 'inlet')
    dm = lathe([(.195, .40), (.205, .46)] + [(.205 * math.cos(t), .60 + .205 * math.sin(t)) for t in (1.5708 * i / 9 for i in range(10))], clear(), par=e, seg=40, smooth=80, name='bell'); dm.visible_shadow = False; lathe([(0, .80), (.03, .80), (.035, .82), (.02, .85), (0, .86)], br, par=e, seg=20, name='knob'); return e
