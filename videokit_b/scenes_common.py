"""times and small set pieces shared by the scene files"""
from setsb import *
from setb2 import *
import rk, food, rooms
from rk import Pieces, paint
from rooms import inwall, paper
T_ = T; S = {i: T.line(i)[0] - 4 for i in range(1, 21)}; S2, S3, S4 = S[2], S[3] + 1, S[4] + 3; M2 = T.at(2, 'and') - 3; END = 2100


def heart():
    e = empty('HEART'); m = mats.flat('b_heart', (.80, .04, .08), .4); bm = bmesh.new(); P = [(16 * math.sin(t) ** 3 / 17., (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17.) for t in (6.2832 * i / 40 for i in range(40))]; f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in P]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .35, 0), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj('heart', bm, m, par=e, bev=.06); return e


def yell(s, spans, seq=('shout', 'angry_teeth', 'shout', 'fired_up', 'shout', 'determined'), every=4):
    """angry shouting: swaps whole faces, because the talking mouths only come with sleepy eyes"""
    F = [k for k in s.T['face'] if not any(p <= k[0] < q for p, q in spans)]; i = 0
    for p, q in spans:
        f = p
        while f < q: F.append((f, seq[i % len(seq)])); i += 1; f += every + (i % 2)
        F.append((q, 'determined'))
    s.T['face'] = sorted(F, key=lambda t: t[0]); return s


def granny(a, b, cam, act='pillow', loud=()):
    """the old lady on the bunk of the same cell. pillow: she pulls a fat pillow down over both ears; knit: she knits and looks up; spoon: she conducts his shouting with her soup spoon"""
    X, Y_ = (-1.06 if act == 'pillow' else -.98), 1.50; sz = .86; o = Actor('old', 'gran', 'shawl', size=sz); F = {'pillow': [(a, 'squeeze')], 'knit': [(a, 'content'), (a + 6, 'side_eye'), (a + 24, 'annoyed'), (a + 48, 'content')], 'spoon': [(a, 'happy'), (a + 22, 'content'), (a + 42, 'smile')]}[act]; pull = lambda f: sum(ring(f, y, .03, 6, 9) for y in loud)
    o.set(x=[(a, X)], y=[(a, Y_)], z=[(a, .44 - .646 * sz + .075 * sz)], yaw=[(a, 0)], face=F, lean=[(f, (3 if act != 'spoon' else 6) * math.sin(f * (.3 if act != 'spoon' else .42))) for f in range(a, b)], head=[(f, (0, -.012 + .006 * math.sin(f * .3), 0)) for f in range(a, b, 2)]); o.legpose = [(a, b, {k: ((k * .12, -.24, .43), (k * .13, -.25, .065), (k * .4, -1, 0)) for k in (1, -1)})]
    if act == 'pillow': o.arm = {k: [(a, ('at', k * .33, .45))] for k in (1, -1)}
    elif act == 'knit': o.arm = {k: [(f, ('at', k * (.06 + .018 * (i % 2)), .13 + .02 * ((i + (k > 0)) % 2)), 3) for i, f in enumerate(range(a, b, 4))] for k in (1, -1)}
    else: o.arm = {1: [(f, ('at', .24 + .05 * math.cos(f * .42), .46 + .10 * math.sin(f * .84)), 3) for f in range(a, b, 3)], -1: [(a, ('at', -.10, .06))]}
    o.bake(a, b, cam.pos)
    if act == 'pillow': pl = bentpillow(); hold(pl, a, b, lambda f: o.HM[f] @ Matrix.Translation((0, -.035, .175 + pull(f))), fist=False); [grip(o, k, a, b, pl, .20) for k in (1, -1)]
    if act == 'knit':
        w_ = paint('wool', (.62, .10, .07), 'cloth', src='obj', rough=.9); kn = empty('KNIT'); nd = mats.flat('needle', (.80, .72, .52), .4); [tube([(q * .10, 0, -.02), (-q * .05, 0, .13)], .005, nd, kn, 'needle', order=2) for q in (-1, 1)]; [food.blob(.014, nd, (-q * .05, 0, .13), par=kn, bump=0) for q in (-1, 1)]; bm = bmesh.new(); V = [[bm.verts.new((x * .13, -.004 * math.sin(z * 9), -.32 * z)) for x in (-1, -.5, 0, .5, 1)] for z in [i / 16 for i in range(17)]]; [bm.faces.new((V[i][j], V[i][j + 1], V[i + 1][j + 1], V[i + 1][j])) for i in range(16) for j in range(4)]
        def pat(g, v, c): x, y, z = g.xyz(v); return g.mix(g.rng(g.m('ABSOLUTE', g.add(g.m('FRACT', g.mul(z, 9)), -.5)), .25, .27, 0, 1), c, (.86, .72, .44))
        obj('scarf', bm, paint('scarf', (.62, .10, .07), 'cloth', src='obj', pattern=pat), par=kn, smooth=60); hold(kn, a, b, lambda f: Matrix.Translation(o.HW[1][f].lerp(o.HW[-1][f], .5) + Vector((0, -.05, .02))) @ Matrix.Rotation(.10 * math.sin(f * .8), 4, 'Y')); [grip(o, k, a, b, kn, .07) for k in (1, -1)]; food.blob(.075, w_, (-.52, 1.18, .075), bump=.03, name='yarnball')
    if act == 'spoon': sp = food.cutlery('spoon', s=1.5); hold(sp, a, b, lambda f: Matrix.Translation(o.HW[1][f] + Vector((0, -.02, 0))) @ Matrix.Rotation(math.radians(-70 - 22 * math.cos(f * .42)), 4, 'Y')); grip(o, 1, a, b, sp, .06)
    return o
