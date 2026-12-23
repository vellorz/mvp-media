"""setsb.py: people, props and sets of the Beethoven story (Vienna, Wiener Neustadt, jail, concert hall)."""
from places import *
SM = lambda f, a, n: sm((f - a) / float(n))
iron = lambda: mats.flat('vk_iron', (.045, .055, .055), .5, .3)
gold = lambda: mats.flat('b_gold', (.78, .47, .10), .3, .5)
wood = lambda: mats.planks('b_wood', (.30, .15, .06), .16, 'X')
NIGHT = Vector((-.55, -.55, .62)).normalized()


Actor.OWN['lud'] = dict(sleepy='annoyed', sigh='annoyed', content='annoyed', whistle='annoyed', dazed='annoyed', smug='annoyed', proud='determined', look_down='deadpan', worried='deadpan', look_up='side_eye', skeptical='side_eye', sad='angry', fired_up='angry', panic='angry_teeth', happy='smug_grin', smile='smug_grin', ring_blush_smile='smug_grin', cheesy_grin='happy', laugh='happy')      # Beethoven is cross whatever happens; he leaves it only on the big words


def beet(name='lud', body='oldcoat', size=1.0, a=0, b=99999, back=()):
    """the composer: wild hair is a card that wobbles after the head; back = frames on which we see him from behind"""
    s = Actor(name, 'extra2', body, size=size); cuts = sorted(back); fr = []; q = a - 5
    for x, y in cuts: fr.append((q, x)); q = y
    fr.append((q, b + 5)); s.hat('mane', .74, -.06, stiff=.45, damp=.5, frames=fr)
    if cuts: s.hat('mane_back', .74, -.06, stiff=.45, damp=.5, frames=list(cuts))
    return s


def ball3(r, mat, loc=(0, 0, 0), par=None, sc=(1, 1, 1), name='ball', seg=20):
    o = lathe([(0, -1)] + [(math.cos(u), math.sin(u)) for u in (-1.5708 + 3.1416 * k / 10 for k in range(1, 10))] + [(0, 1)], mat, loc, par=par, seg=seg, name=name, smooth=80); o.scale = [r * q for q in sc]; return o


def note(kind=0, col=(.05, .03, .05)):
    """a solid music note, about .16 high"""
    m = mats.flat('b_note%d' % kind, col, .35); e = empty('NOTE'); ball3(.030, m, (0, 0, 0), e, (1.25, .55, .9)); box((.012, .016, .13), m, (.030, 0, .0), par=e, bev=0)
    if kind % 2: ball3(.030, m, (.11, 0, .012), e, (1.25, .55, .9)); box((.012, .016, .13), m, (.14, 0, .012), par=e, bev=0); box((.124, .018, .028), m, (.085, 0, .118), (0, -.10, 0), par=e, bev=0)
    else: tube([(.032, 0, .13), (.062, 0, .105), (.070, 0, .062)], .008, m, e)
    return e


def duck(par=None, s=1.0):
    e = empty('DUCK', par=par); w = mats.flat('d_body', (.52, .44, .36), .8); g = mats.flat('d_head', (.02, .22, .11), .4); y = mats.flat('d_bill', (.92, .46, .04), .5); wh = mats.flat('d_ring', (.88, .87, .82), .7); k = mats.flat('rp_blk', (.01, .01, .01))
    ball3(.10, w, (0, 0, .13), e, (1.35, .85, .82), 'dbody'); ball3(.045, wh, (-.125, 0, .165), e, (1.2, .7, .7)); tube([(.09, 0, .16), (.125, 0, .20), (.125, 0, .25)], .032, g, e, 'dneck'); tube([(.09, 0, .172), (.110, 0, .186)], .036, wh, e, 'dring'); ball3(.048, g, (.132, 0, .272), e, (1.05, .95, .95), 'dhead'); box((.062, .046, .016), y, (.192, 0, .252), par=e, bev=.006)
    for q in (-1, 1): ball3(.0105, k, (.158, q * .040, .285), e); ball3(.07, mats.flat('d_wing', (.36, .29, .24), .8), (-.02, q * .075, .14), e, (1.25, .35, .7)); tube([(.01, q * .035, .06), (.01, q * .035, .008)], .007, y, e, order=2); box((.05, .035, .008), y, (.03, q * .035, 0), par=e, bev=0)
    e.scale = (s,) * 3; return e


def waddle(o, a, b, pos, per=9, ph=0, face=1):
    """pos(f) -> (x, y, z); hops from foot to foot"""
    hold(o, a, b, lambda f: Matrix.Translation(Vector(pos(f)) + Vector((0, 0, .018 * abs(math.sin(math.pi * (f + ph) / per))))) @ Matrix.Rotation(0 if face > 0 else math.pi, 4, 'Z') @ Matrix.Rotation(math.radians(9 * math.sin(math.pi * (f + ph) / per)), 4, 'X') @ Matrix.Scale(o.scale[0] if False else 1.0, 4))


def lantern(watt=26, col=(1, .60, .24)):
    """hand lantern hanging from its ring at the origin"""
    e = empty('LANT'); ir = iron(); tube([(.05 * math.cos(t), 0, -.05 + .05 * math.sin(t)) for t in (6.283 * k / 12 for k in range(12))], .006, ir, e, closed=True); lathe([(.02, -.10), (.055, -.13), (.055, -.14), (0, -.14)], ir, par=e, seg=12); g = lathe([(.045, -.14), (.045, -.25), (0, -.25)], mats.emit('b_lant', (1, .64, .24), 3.2), par=e, seg=12, smooth=20); g.visible_shadow = False; lathe([(.055, -.25), (.055, -.27), (0, -.27)], ir, par=e, seg=12)
    for k in range(4): t = .785 + 1.5708 * k; tube([(.05 * math.cos(t), .05 * math.sin(t), -.14), (.05 * math.cos(t), .05 * math.sin(t), -.25)], .005, ir, e, order=2)
    l = bpy.data.lights.new('lant', 'POINT'); l.energy = watt; l.color = col; l.shadow_soft_size = .08; o = link(bpy.data.objects.new('lant', l)); o.parent = e; o.location = (0, -.10, -.20); return e


def night(fill=.55, moon=1.1):
    """blue night: characters stay clear, the lamps bring the warmth"""
    sky((.010, .018, .075), (.07, .11, .27), 1.0, fill=(.26, .34, .66), fill_strength=fill); sun(NIGHT, moon, (.58, .70, 1.0), .04); light(0, NIGHT, (.90, .92, 1.04), (.42, .46, .66), (.74, .78, .96))


def moonstars(p=(-14, 80, 52), r=4.2, seed=3, n=46):
    m = mats.emit('b_moon', (1.0, .93, .74), 1.15); o = ball3(r, m, p, sc=(1, .2, 1)); noshadow(o); R = random.Random(seed); s = mats.emit('b_star', (.9, .93, 1), 1.2)
    for i in range(n): q = ball3(R.uniform(.10, .26), s, (R.uniform(-46, 46), 90, R.uniform(16, 92)), seg=6); noshadow(q)


def window(w, h, loc, lit=None, shut=None, bars=1, name='win', flower=False):
    """window on a wall that faces -y; loc = middle of the sill line on the wall face. returns the pane"""
    e = empty(name, loc); fr = mats.flat('b_frame', (.62, .56, .46), .7); pm = mats.emit('b_lit%s' % (lit if isinstance(lit, int) else ''), (1, .60, .22), .95) if lit else mats.flat('b_dark', (.030, .045, .080), .25)
    p = panel(w, h, pm, (0, -.012, h / 2), par=e, name='pane'); box((w + .16, .05, .08), fr, (0, -.03, h), par=e); box((w + .22, .12, .07), fr, (0, -.06, -.07), par=e, name='sill'); [box((.08, .05, h), fr, (q * (w / 2 + .04), -.03, 0), par=e) for q in (-1, 1)]
    if bars: box((.03, .03, h), fr, (0, -.034, 0), par=e, bev=0); box((w, .026, .03), fr, (0, -.030, h * .56), par=e, bev=0)
    if shut:
        sm_ = mats.planks('b_sh%d' % (hash(shut) % 97), shut, .06, 'Z')
        for q in (-1, 1): box((w * .48, .035, h + .04), sm_, (q * (w / 2 + .10 + w * .24), -.035, -.02), par=e)
    if flower:
        box((w * .9, .13, .11), mats.flat('b_box', (.40, .16, .06), .8), (0, -.14, 0), par=e); R = random.Random(len(bpy.data.objects))
        for i in range(12): ball3(R.uniform(.028, .042), mats.flat('b_fl%d' % (i % 3), ((.78, .06, .08), (.12, .34, .06), (.90, .50, .60))[i % 3], .8), (R.uniform(-.42, .42) * w, -.14 + R.uniform(-.05, .05), .13 + R.uniform(0, .07)), e, seg=8)
    return e, p


def facade(x, w, h, y, col, seed=1, lit=(), door=None, floors=3, cols=3, shut=(.10, .26, .22), flowers=False, z0=0.0, roof=True):
    """one town house front, centre x, front face at y. lit = set of (row, col) that glow. returns {(row, col): (empty, pane, x, z)}"""
    wl = mats.plaster('b_wall%d' % (int(col[0] * 1000) + int(col[2] * 100)), col); st = mats.flat('b_trim', (.74, .68, .56), .85); box((w, 1.2, h), wl, (x, y + .6, z0), name='house', bev=.02); box((w + .04, .14, .34), st, (x, y - .03, z0), name='base'); box((w + .16, .30, .14), st, (x, y - .05, z0 + h), name='cornice'); W = {}; fh = (h - .7) / floors
    if roof: r = box((w + .10, 1.7, .10), mats.tiles_roof('b_roof'), (x, y + .62, z0 + h + .42), (.62, 0, 0), name='roof', bev=.01)
    for i in range(floors):
        box((w + .02, .06, .06), st, (x, y - .01, z0 + .52 + i * fh + fh - .16), name='band', bev=0) if i < floors - 1 else None
        for j in range(cols):
            cx = x + w * ((j + .5) / cols - .5)
            if door is not None and i == 0 and j == door: continue
            ww, hh = w / cols * .42, fh * .56; zz = z0 + .74 + i * fh; W[i, j] = (*window(ww, hh, (cx, y, zz), (1 if (i, j) in lit else None), shut, flower=flowers and i > 0 and (i + j + seed) % 2 == 0), cx, zz, ww, hh)
    if door is not None:
        cx = x + w * ((door + .5) / cols - .5); dm = mats.planks('b_door%d' % seed, (.10, .20, .12) if seed % 2 else (.32, .12, .05), .11, 'Z'); box((.92, .10, 1.62), st, (cx, y - .02, z0), name='dframe'); W['door'] = (cx, z0)
        box((.72, .06, 1.48), dm, (cx, y - .06, z0), name='door'); ball3(.026, gold(), (cx + .27, y - .13, z0 + .72)); box((1.0, .44, .10), st, (cx, y - .24, z0), name='step')
    return W


COL = ((.72, .52, .26), (.70, .40, .30), (.42, .52, .46), (.66, .60, .46), (.50, .46, .58), (.74, .62, .40))


def street(y=2.6, lit=None, seed=0, n=5, doors=True, floors=3, flowers=True, **k):
    """old name, new place: the angled street with square, church and hills"""
    import settings; return settings.vienna(y, seed, bool(lit is not None), **k)


def cell(a, b, shake=None, gate=None, day=False):
    """jail seen from the corridor: bars at y = 0, the cell behind them. shake(f) metres; gate(f) degrees of the barred gate (0 shut)"""
    sky((.01, .015, .05), (.05, .07, .16), 1.0, fill=(.60, .52, .50) if day else (.40, .40, .56), fill_strength=.60 if day else .46); st = mats.stone('c_stone', (.34, .33, .34)); fl = mats.setts('c_floor', (.30, .28, .27), (.20, .19, .20), (.06, .05, .05), .42, .30); ground((9, 9), fl, (0, 0, 0)); jn = mats.flat('c_jn', (.10, .09, .10), .95)
    for sz, lo in (((2.05, .4, 3.4), (-1.66, 2.1, 0)), ((2.05, .4, 3.4), (1.66, 2.1, 0)), ((1.3, .4, 1.55), (0, 2.1, 0)), ((1.3, .4, 1.1), (0, 2.1, 2.3)), ((.4, 2.4, 3.4), (-1.75, .95, 0)), ((.4, 2.4, 3.4), (1.75, .95, 0))): box(sz, st, lo, bev=.02, name='cwall')
    for r in range(9):
        z = .36 * (r + 1); box((3.2, .012, .014), jn, (0, 1.898, z), bev=0) if not 1.5 < z < 2.3 else [box((1.0, .012, .014), jn, (q * 1.1, 1.898, z), bev=0) for q in (-1, 1)]
        for k in range(5): xx = -1.4 + .70 * k + .35 * (r % 2); box((.014, .012, .36), jn, (xx, 1.898, .36 * r), bev=0) if not (abs(xx) < .68 and 1.3 < .36 * r + .3 < 2.5) else None
    panel(1.3, .75, mats.emit('c_sky', (.10, .16, .40) if not day else (.95, .74, .46), 1.0), (0, 2.28, 1.93)); mo = ball3(.10, mats.emit('b_moon', (1.0, .93, .74), 1.15), (.24, 2.24, 2.04), sc=(1, .2, 1)) if not day else None; [cyl(.022, .75, iron(), (-.40 + .20 * i, 2.02, 1.55)) for i in range(5)]
    box((1.35, .46, .07), wood(), (-.72, 1.62, .42), name='bench'); [box((.08, .40, .42), wood(), (x, 1.62, 0)) for x in (-1.25, -.20)]; R = random.Random(5); sw = mats.flat('vk_straw', (.72, .50, .14), .9)
    for i in range(70): x, y = R.uniform(-1.45, 1.45), R.uniform(.25, 1.7); t = R.uniform(0, 3.14); l = R.uniform(.05, .13); tube([(x - l * math.cos(t), y - l * math.sin(t), .012 + .01 * (i % 3)), (x + l * math.cos(t), y + l * math.sin(t), .016)], .0045, sw, order=2, res=2)
    lathe([(.10, 0), (.13, .22), (.12, .22), (.095, .02), (0, .02)], mats.planks('c_bucket', (.32, .17, .07), .05, 'Z'), (1.22, 1.45, 0), seg=18, name='bucket')
    e = empty('BARS'); [cyl(.020, 2.75, iron(), (-1.485 + .27 * i, 0, 0), par=e, seg=14, name='bar') for i in range(12) if gate is None or not 4 <= i <= 7]; [box((3.2, .05, .055), iron(), (0, 0, z), par=e, bev=.004) for z in (.0, 2.66)]
    if gate is None: [box((3.2, .05, .045), iron(), (0, 0, z), par=e, bev=.004) for z in (.55, 1.78)]
    else:
        [box((1.02, .05, .045), iron(), (q * 1.06, 0, z), par=e, bev=.004) for q in (-1, 1) for z in (.55, 1.78)]; g = empty('GATE', (-.60, -.01, 0)); [cyl(.020, 2.5, iron(), (.06 + .27 * i, 0, .08), par=g, seg=14, name='gbar') for i in range(5)]; [box((1.18, .05, .05), iron(), (.59, 0, z), par=g, bev=.004) for z in (.08, .55, 1.78, 2.5)]; box((.14, .08, .20), iron(), (1.10, -.02, .92), par=g); swing(g, a, b, lambda f: ((0, 0, gate(f)), (-.60, -.01, 0)))
    if shake: swing(e, a, b, lambda f: ((0, 0, 0), (shake(f), .3 * shake(f), 0)))
    l = bpy.data.lights.new('corr', 'POINT'); l.energy = 62; l.color = (1, .66, .34); l.shadow_soft_size = .16; o = link(bpy.data.objects.new('corr', l)); o.location = (-1.1, -1.5, 2.25); m = bpy.data.lights.new('mo', 'AREA'); m.energy = 34; m.size = .9; m.color = (.55, .70, 1) if not day else (1, .82, .55); o = link(bpy.data.objects.new('mo', m)); o.location = (0, 1.9, 2.2); o.rotation_euler = (-.75, 0, 0); light(0, (-.6, -.7, .5), (1.05, .97, .88), (.52, .48, .56), (.80, .76, .84)); return e


def violin(par=None):
    e = empty('VIO', par=par); w = mats.flat('b_vio', (.46, .15, .03), .3); k = mats.flat('rp_blk', (.01, .01, .01)); [ball3(r, w, (0, 0, z), e, (1, .28, 1)) for r, z in ((.082, .08), (.056, .155), (.068, .215))]; box((.020, .022, .22), k, (0, -.012, .24), par=e, bev=0); ball3(.018, w, (0, -.01, .47), e); box((.045, .03, .012), k, (0, -.026, .13), par=e, bev=0); return e


def bow(par=None):
    e = empty('BOW', par=par); tube([(0, 0, 0), (.0, .0, .25), (0, 0, .52)], .0055, mats.flat('b_vio', (.46, .15, .03), .3), e); tube([(.022, 0, .01), (.022, 0, .51)], .0025, mats.flat('d_ring', (.88, .87, .82), .7), e, order=2); return e


def hallside(y=3.4):
    """the audience side of the theatre: two gold balconies and red walls"""
    cr = mats.flat('h_cream', (.78, .68, .50), .8); rd = mats.cloth('h_red', (.36, .03, .035)); box((14, .3, 8), rd, (0, y + 1.6, -.6)); gm = mats.emit('h_lamp', (1, .70, .34), 2.6)
    for k, z in enumerate((1.75, 3.15)):
        box((14, 1.6, .12), cr, (0, y + .8, z)); box((14, .10, .42), cr, (0, y, z), bev=.02); box((14, .13, .05), gold(), (0, y, z + .42), bev=0); box((14, .13, .04), gold(), (0, y, z), bev=0)
        for i in range(15): ball3(.055, gold(), (-4.9 + .7 * i, y - .055, z + .21), sc=(1.5, .4, 1.0)); q = ball3(.045, gm, (-4.55 + .7 * i, y - .10, z + .30)); q.visible_shadow = False
        for i in range(8): cyl(.07, 1.4 if k else 2.35, cr, (-4.9 + 1.4 * i, y + .15, z + .12 if k else -.6), seg=16)
    for x, en in ((-2.2, 95), (2.2, 95)): l = bpy.data.lights.new('hl', 'POINT'); l.energy = en; l.color = (1, .74, .44); l.shadow_soft_size = .3; o = link(bpy.data.objects.new('hl', l)); o.location = (x, y - 2.0, 3.6)


def stage(y=2.6):
    """the stage side: boards, red curtain in folds, gold arch"""
    ground((12, 6), mats.planks('h_board', (.34, .18, .08), .17, 'Y'), (0, .8, 0)); rd = mats.cloth('h_curt', (.44, .03, .035)); n = 90; bm = bmesh.new(); V = [[bm.verts.new((-5 + 10. * i / n, .11 * math.sin(i * .86) + .03 * math.sin(i * 2.3 + r), 4.6 * r / 6.)) for i in range(n + 1)] for r in range(7)]
    for r in range(6):
        for i in range(n): bm.faces.new([V[r][i], V[r][i + 1], V[r + 1][i + 1], V[r + 1][i]])
    obj('curtain', bm, rd, (0, y, 0), smooth=80)
    for q in (-1, 1): cyl(.20, 4.2, mats.flat('h_cream', (.78, .68, .50), .8), (q * 1.95, y - .5, 0), seg=28); lathe([(.24, 0), (.28, .05), (.24, .12)], gold(), (q * 1.95, y - .5, 0), seg=28)
    for x in (-1.6, 1.6): l = bpy.data.lights.new('sl', 'POINT'); l.energy = 70; l.color = (1, .78, .50); l.shadow_soft_size = .25; o = link(bpy.data.objects.new('sl', l)); o.location = (x, -1.6, 2.9)
    for i in range(9): q = ball3(.05, mats.emit('h_foot', (1, .72, .34), 2.0), (-1.8 + .45 * i, -.75, .04)); q.visible_shadow = False


def warm(): sky((.03, .015, .02), (.12, .06, .05), 1.0, fill=(.74, .58, .48), fill_strength=.55); light(0, (-.5, -.75, .55), (1.05, .99, .90), (.54, .48, .54), (.82, .78, .84))
