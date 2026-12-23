"""the dining room behind the window, as one set with the street: street side is -y; the big window is in the wall y = 0 at x -1.0 .. 1.0"""
from setsb import *
import rk, food, envfx, numpy as np
from rk import Pieces, paint
CF = '/home/user/w/cf/charfix'


def portrait(n, head, body, face, bg, view='F', bv='+000'):
    """an ancestor in oil: our own head and coat cards over a dark brushed ground, filtered like paint"""
    import glob, numpy as np, cv2
    from PIL import Image, ImageFilter
    p = f'{rk.HERE}/cards/pics/anc_{n}.png'
    if os.path.exists(p): return p
    g = lambda s, q: Image.open([x for d in [rk.HERE + '/cards'] + sorted(glob.glob(CF + '/kit_*')) for x in glob.glob(f'{d}/{s}/{q}')][0]).convert('RGBA')
    W, H = 760, 960; R = np.random.default_rng(len(n) + 5); a = cv2.GaussianBlur(R.standard_normal((H, W)), (0, 0), 38); a = (a - a.min()) / np.ptp(a); yy, xx = np.mgrid[0:H, 0:W]; v = np.exp(-(((xx - W * .42) / W) ** 2 + ((yy - H * .40) / H) ** 2) * 3.2); c = np.array(bg)[None, None] * (.35 + .95 * v + .35 * a)[..., None]; im = Image.fromarray(np.clip(c, 0, 255).astype('uint8')).convert('RGBA'); b = g('bodycards', f'{body}_btop_y{bv}.png').resize((1200, 1692)); h = g('face2cards', f'{head}_h_{face}@{view}.png').resize((825, 825)); cx, cy = W // 2, 1010; im.alpha_composite(b, (0, 0), (600 - cx, 846 - 460)) if 0 else None
    L = Image.new('RGBA', (1600, 2200)); L.alpha_composite(b, (200, 400)); L.alpha_composite(h, (800 - 412, 400 + 846 - 920 - 412 + 0)) ; L = L.crop((800 - 380, 330 - 330 + 20, 800 + 380, 980)); L.alpha_composite
    x = np.array(L).astype(float); t = x[..., 3:] / 255; k = np.array(im.convert('RGB')).astype(float); o = k * (1 - t) + x[..., :3] * t * np.array([1.0, .93, .80]); o = np.clip(o * (.80 + .25 * v)[..., None], 0, 255).astype('uint8'); o = cv2.bilateralFilter(o, 9, 40, 9); q = Image.fromarray(o).filter(ImageFilter.ModeFilter(7)); o = np.array(q).astype(float); st = cv2.GaussianBlur(R.standard_normal((H, W)), (0, 0), sigmaX=9, sigmaY=1.2); o *= (1 + st / st.std() * .035)[..., None]; Image.fromarray(np.clip(o, 0, 255).astype('uint8')).save(p); return p


def picture(n, w, h, loc, rot=(0, 0, 0), par=None, oval=False):
    """carved gold frame of four rails with inner bead, corner bosses and a hanging cord; the painting fills it"""
    e = empty('PIC_' + n, loc, par); e.rotation_euler = rot; pm = image_mat('anc_' + n, f'{rk.HERE}/cards/pics/anc_{n}.png', rough=.5); panel(w, h, pm, (0, -.012, 0), par=e, name='painting'); g = paint('goldframe', (.62, .36, .07), 'metal', metal=.45, rough=.34, light=(1.0, .78, .32), dark=(.24, .11, .02)); P = Pieces(4)
    for k, (o, d, t) in enumerate(((.055, .050, .055), (.018, .066, .020), (.088, .030, .020))):
        for q in (-1, 1): P.add((w + 2 * o + t * .5, d, t), (0, -d / 2, q * (h / 2 + o / 1.6)), bev=.008, axis=0); P.add((t, d, h + 2 * o - t * .2), (q * (w / 2 + o / 1.6), -d / 2, 0), bev=.008, axis=2)
    [P.add((.085, .075, .085), Matrix.Translation((q * (w / 2 + .038), -.036, r * (h / 2 + .038))) @ Matrix.Rotation(.785, 4, 'Y'), bev=.018) for q in (-1, 1) for r in (-1, 1)]; P.make('frame', g, e); tube([(-w * .3, -.01, h / 2 + .06), (0, .0, h / 2 + .20), (w * .3, -.01, h / 2 + .06)], .004, mats.flat('cord', (.30, .07, .06), .8), e, order=2); lathe([(.014, 0), (.018, .012), (0, .02)], rk.BRASS(), (0, 0, h / 2 + .20), (math.pi / 2, 0, 0), e, 12); return e


def wallpaper(name, a, b, c):
    """damask: columns of leaves and buds between stripes"""
    def pat(g, v, col):
        x, y, z = g.xyz(v); s = 3.2; fx = g.add(g.m('FRACT', g.mul(x, s)), -.5); row = g.m('FLOOR', g.mul(x, s)); fz = g.add(g.m('FRACT', g.add(g.mul(z, s * .8), g.mul(row, .5))), -.5); r = g.m('SQRT', g.add(g.mul(fx, fx), g.mul(g.mul(fz, fz), .55))); th = g.m('ARCTAN2', fz, fx); pet = g.add(.20, g.mul(g.m('COSINE', g.mul(th, 6.0)), .085)); m1 = g.rng(g.add(r, g.mul(pet, -1)), -.012, .012, 1, 0); m2 = g.rng(r, .055, .070, 1, 0); st = g.rng(g.m('ABSOLUTE', fx), .455, .465, 0, 1); d = g.rng(g.m('ABSOLUTE', g.add(g.m('ABSOLUTE', fx), g.mul(g.m('ABSOLUTE', fz), .9))), .47, .485, 0, 1); q = g.mix(m1, col, b); q = g.mix(m2, q, c); return g.mix(g.mul(st, .8), q, b)
    return paint(name, a, 'plaster', pattern=pat, src='pc', grain=.35, tone=.02, hue=0, edge=0, bump=.3)


def panelled(w, h, name, loc, rz, holes=(), seed=1):
    """wall seen from inside: plank wainscot with rail and raised panels, damask above, crown moulding. local x along the wall, room is on -y"""
    e = empty(name, loc); e.rotation_euler = (0, 0, rz); wd = paint('wain', (.085, .20, .165), 'wood', tone=.12, light=(.26, .42, .34), dark=(.028, .075, .065)); dk = paint('trimwood', (.24, .115, .045), 'wood', tone=.10); P = Pieces(seed); T = Pieces(seed + 1); Wp = Pieces(3); H1 = .86; cut = [(q[1], q[2]) for q in holes]
    def runs(z): 
        X = [(0, w)]
        for _, x0, x1, z0, z1 in holes:
            if z0 - .01 < z < z1 + .01: X = [s for a, b in X for s in ((a, min(b, x0)), (max(a, x1), b)) if s[1] - s[0] > .02]
        return X
    for a, b in runs(H1 / 2):
        n = max(1, round((b - a) / .17)); [P.add(((b - a) / n - .006, .03, H1 - .12), (a + (b - a) * (i + .5) / n, .015, .06 + H1 / 2), bev=.006, axis=2) for i in range(n)]
        T.add((b - a, .05, .13), ((a + b) / 2, 0, .065), bev=.012); T.add((b - a, .035, .03), ((a + b) / 2, .0, .145), bev=.010)
    for a, b in runs(H1): T.add((b - a, .08, .035), ((a + b) / 2, -.02, H1 + .02), bev=.012); T.add((b - a, .045, .05), ((a + b) / 2, -.004, H1 - .02), bev=.012)
    zs = sorted({H1, h, *[q[3] for q in holes if q[3] > H1], *[q[4] for q in holes]})
    for z0, z1 in zip(zs, zs[1:]):
        for a, b in runs((z0 + z1) / 2): Wp.add((b - a, .02, z1 - z0), ((a + b) / 2, .02, (z0 + z1) / 2), bev=.0002, axis=0)
    for o, d, t in ((0, .10, .05), (.05, .07, .05), (.11, .045, .06)): T.add((w, d, t), (w / 2, -d / 2 + .03, h - .03 - o), bev=.014)
    P.make('wain', wd, e); T.make('trim', dk, e)
    o = Wp.make('paper', wallpaper('damask', (.50, .37, .20), (.33, .17, .085), (.74, .60, .34)), e); at = o.data.attributes['pc']; v = np.zeros(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); at.data.foreach_set('vector', v); return e


def table(L, D, h, loc, rz=0.0, name='TABLE'):
    """oak table: 5 boards with breadboard ends, apron with a drawer line, turned legs with rings, stretcher"""
    e = empty(name, loc); e.rotation_euler = (0, 0, rz); w = paint('tableoak', (.40, .195, .070), 'wood', tone=.14); wr = paint('tableoak_r', (.34, .160, .056), 'wood', src='obj'); P = Pieces(7); n = 5; [P.add((L - .20, D / n - .004, .045), (0, D * ((i + .5) / n - .5), h - .0225), bev=.006, jit=.0012) for i in range(n)]; [P.add((.095, D + .02, .048), (q * (L / 2 - .048), 0, h - .023), bev=.008, axis=1) for q in (-1, 1)]
    for q in (-1, 1): P.add((L - .34, .03, .10), (0, q * (D / 2 - .10), h - .095), bev=.006); P.add((.03, D - .24, .10), (q * (L / 2 - .15), 0, h - .095), bev=.006, axis=1)
    P.add((L - .08, D - .02, .012), (0, 0, h - .050), bev=.001); P.add((.36, .02, .07), (.25, -D / 2 + .082, h - .095), bev=.008); P.make('tabletop', w, e); lathe([(.012, 0), (.018, .012), (.008, .026), (0, .028)], rk.BRASS(), (.25, -D / 2 + .072, h - .095), (math.pi / 2, 0, 0), e, 14)
    for a in (-1, 1):
        for b in (-1, 1): P2 = lathe([(.030, 0), (.040, .02), (.040, .05), (.022, .07), (.030, .11), (.036, h * .45), (.024, h * .62), (.040, h * .66), (.040, h * .69), (.028, h * .71), (.042, h - .15), (.042, h - .04)], wr, (a * (L / 2 - .15), b * (D / 2 - .11), 0), par=e, seg=22, name='leg', smooth=45)
    return e


def chair(loc, rz=0.0, name='CHAIR', seat=.36):
    """back toward +y; seat top at z = seat"""
    e = empty(name, loc); e.rotation_euler = (0, 0, rz); w = paint('chairw', (.30, .125, .045), 'wood', tone=.12); P = Pieces(5); [P.add((.105, .36, .03), ((i - 1) * .108, 0, seat - .015), bev=.007, axis=1) for i in range(3)]; [P.add((.036, .036, seat - .03), (a * .14, b * .15, (seat - .03) / 2), bev=.007, axis=2) for a in (-1, 1) for b in (-1, 1)]; [P.add((.036, .034, .52), (a * .14, .165, seat + .25), bev=.007, axis=2) for a in (-1, 1)]; [P.add((.28, .024, t), (0, .165, seat + z), bev=.007) for z, t in ((.20, .05), (.34, .05), (.49, .09))]; [P.add((.27, .022, .03), (0, b * .15, .12), bev=.006) for b in (-1, 1)]; P.make('chair', w, e); return e


def room(a, b, H=2.75, watt=1.0):
    """x -2.3 .. 2.3, y 0 .. 3.9; returns the table empty"""
    HL = (('rect', 1.3, 3.3, .56, 2.16),); panelled(4.6, H, 'BACKWALL', (-2.3, 3.9, 0), 0); panelled(3.9, H, 'LEFTWALL', (-2.3, 0, 0), math.pi / 2, seed=2); panelled(3.9, H, 'RIGHTWALL', (2.3, 3.9, 0), -math.pi / 2, seed=4); panelled(4.6, H, 'STREETWALL', (2.3, 0, 0), math.pi, HL, seed=5)
    rk.boards('floor', 4.6, 3.9, paint('floorb', (.30, .150, .060), 'wood', tone=.22), .20, .03, loc=(0, 1.95, 0), along='y', lens=1.5); cb = paint('beam', (.17, .080, .034), 'wood', tone=.12); P = Pieces(2); [P.add((.17, 3.9, .16), (x, 1.95, H - .08), bev=.02, axis=1) for x in (-1.7, -.85, 0, .85, 1.7)]; P.make('beams', cb); rk.boards('ceil', 4.6, 3.9, paint('ceilb', (.36, .22, .11), 'wood', tone=.12), .26, .02, loc=(0, 1.95, H + .02), rot=(math.pi, 0, 0), nails=False)
    D = Pieces(1); [D.add(q, p, bev=.001) for q, p in (((5.2, .1, H + .6), (0, 4.02, H / 2)), ((.1, 4.4, H + .6), (-2.42, 1.95, H / 2)), ((.1, 4.4, H + .6), (2.42, 1.95, H / 2)), ((5.2, 4.4, .1), (0, 1.95, H + .12)))]; D.make('shell', rk.DARK())
    P = Pieces(9)      # window casing inside, sill board
    for x in (-1, 1): P.add((.12, .07, 1.80), (x * 1.06, .045, 1.36), bev=.012, axis=2); P.add((.07, .05, 1.60), (x * .965, -.02, 1.36), bev=.006, axis=2)
    P.add((2.44, .09, .14), (0, .05, 2.29), bev=.015); P.add((2.36, .20, .05), (0, .07, .535), bev=.012); [P.add((1.94, .04, .055), (0, -.02, z), bev=.006) for z in (.59, 2.13)]; P.make('casing', paint('casing', (.70, .62, .46), 'wood', tone=.05, grain=.5)); cu = paint('curtain', (.50, .045, .06), 'cloth', src='obj', light=(.78, .16, .14))
    for q in (-1, 1):      # curtain drawn aside: deep folds, gold band, tied back
        bm = bmesh.new(); V = [[bm.verts.new((q * (1.32 - (.30 * (1 - .62 * math.exp(-((z - .95) / .30) ** 2))) * (1 - u) * 2 + .06 * 0) + 0, .10 + .035 * math.sin(u * 26), z)) for z in [2.42 - 1.98 * k / 24 for k in range(25)]] for u in [i / 40 for i in range(41)]]; [bm.faces.new((V[i][k], V[i + 1][k], V[i + 1][k + 1], V[i][k + 1])) for i in range(40) for k in range(24)]; obj('curtain', bm, cu, smooth=180); tube([(q * (1.33 - .30), .075, .97), (q * 1.20, .055, .92), (q * 1.36, .075, .99)], .018, paint('rk_gold_thread', (.85, .60, .10), 'cloth'), None, 'tie')
    lathe([(.022, -1.5), (.022, 1.5)], rk.BRASS(), (0, .12, 2.45), (0, math.pi / 2, 0), seg=14); [food.blob(.045, rk.BRASS(), (q * 1.52, .12, 2.45), bump=0) for q in (-1, 1)]
    r = lathe([(0, .012), (1.42, .012), (1.42, 0)], stripes('rug', ((.36, .05, .045), (.72, .50, .22), (.06, .15, .26), (.36, .05, .045), (.72, .50, .22), (.10, .22, .16)), 1, 'RADIAL') if 0 else paint('rug0', (.36, .05, .045), 'cloth', src='obj'), (0, 2.1, 0), seg=72); r.scale = (1, .78, 1)
    for k, c in enumerate(((.74, .50, .20), (.05, .14, .26), (.74, .50, .20), (.42, .07, .05), (.10, .24, .16))): q = lathe([(1.36 - k * .13, .0125 + k * .0004), (1.36 - k * .13 - (.035 if k % 2 == 0 else .09), .0129 + k * .0004), (1.36 - k * .13 - (.035 if k % 2 == 0 else .09), .0005), (1.36 - k * .13, .0005), (1.36 - k * .13, .0125 + k * .0004)], paint(f'rug{k + 1}', c, 'cloth', src='obj'), (0, 2.1, 0), seg=72); q.scale = (1, .78, 1)
    A = (('gran', 'gran', 'mumB', 'stern', (90, 70, 40)), ('opa', 'shopman', 'dadB', 'stern', (60, 70, 50)), ('general', 'crowd4', 'emperorB', 'side_eye', (90, 50, 40)), ('kid', 'kid1', 'kidB', 'stern', (60, 80, 90)), ('aunt', 'mum', 'ladyB', 'annoyed', (80, 60, 70)))
    for n, h, bd, fc, bg in A: portrait(n, h, bd, fc, bg)
    picture('opa', .50, .64, (-.10, 3.86, 1.68)); picture('gran', .38, .48, (-.82, 3.86, 1.62)); picture('general', .40, .52, (.66, 3.86, 1.66)); picture('kid', .26, .33, (1.18, 3.86, 1.92)); picture('aunt', .28, .35, (1.24, 3.86, 1.40)); picture('kid', .26, .33, (-1.36, 3.86, 1.78))
    P = Pieces(6); sh = paint('shelfw', (.30, .14, .05), 'wood', tone=.1)      # shelf on the left wall: plates standing, jugs, a clock, books
    P.make('x', sh) if P.P else None
    for z in (1.42, 1.86): S = Pieces(int(z * 10)); S.add((.20, 1.3, .03), (-2.16, 2.3, z), bev=.006, axis=1); [S.add((.12, .03, .14), (-2.20, y, z - .08), bev=.01, axis=2) for y in (1.8, 2.8)]; S.make('shelf', sh)
    for i in range(4): q = food.plate(None, (-2.17, 1.86 + i * .30, 1.565 + .44 * (i % 2)), .12); q.rotation_euler = (0, math.radians(76), 0)
    for i, (y, z, c) in enumerate(((2.02, 1.875, (.10, .30, .34)), (2.62, 1.875, (.60, .22, .07)), (2.30, 1.435, (.70, .52, .20)), (2.90, 1.435, (.12, .22, .42)))): lathe([(0, 0), (.05, 0), (.075, .05), (.07, .10), (.040, .145), (.052, .175), (.046, .175), (0, .14)], paint(f'jug{i}', c, 'clay', src='obj', rough=.3), (-2.16, y, z), seg=26); tube([(-2.10, y, z + .15), (-2.05, y, z + .12), (-2.09, y, z + .05)], .010, paint(f'jug{i}', c, 'clay', src='obj'), None, 'jughandle')
    T = table(1.95, .98, .60, (-.02, 2.02, 0), 0.0); rn = Pieces(1); rn.add((.52, .984, .004), (0, 0, .602), bev=.001, axis=1); [rn.add((.52, .004, .16), (0, q * .494, .524), bev=.001, axis=0) for q in (-1, 1)]; rn.make('runner', paint('linen', (.78, .74, .64), 'cloth', grain=.6), T); st = Pieces(2); [st.add((.030, .030, .0015), Matrix.Translation((x, q * y, .6045)) @ Matrix.Rotation(.785, 4, 'Z'), bev=.0004) for x in np.arange(-.23, .24, .046) for y in (.42, .465) for q in (-1, 1)]; [st.add((.012, .003, .05), (x, -.497, .43), bev=.001) for x in np.arange(-.25, .26, .02)]; st.make('stitch', paint('stitch', (.55, .05, .06), 'cloth'), T); R = food.roast(T, (.02, .12, .60), 1.15, .25); food.dumplings(T, (-.52, .16, .60)).scale = (1.2,) * 3; food.bread(T, (.56, .16, .60), -.35).scale = (1.15,) * 3; food.candlestick(T, (-.30, .39, .60), .20, a, b, 1, 9 * watt); food.candlestick(T, (.34, .40, .60), .24, a, b, 4, 9 * watt); food.cheese(T, (.70, -.15, .60), 2.3); food.shaker(T, (-.20, -.06, .60)); food.shaker(T, (-.135, -.09, .60)); return T


def settings(T):
    """places at the table: (x, y, turn) -> plate or soup with real cutlery"""
    for i, (x, y) in enumerate(((-.60, -.27), (-.05, -.30), (.52, -.30))): (food.serving(T, (x, y, .60), i) if i != 1 else food.soup(T, (x, y, .60))); food.cutlery('knife', T, (x + .17, y - .02, .605), (0, 0, math.pi / 2)); food.cutlery('fork' if i != 1 else 'spoon', T, (x - .17, y - .02, .605), (0, 0, math.pi / 2))
