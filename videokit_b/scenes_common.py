"""times and small set pieces shared by the scene files"""
from setsb import *
T_ = T; S = {i: T.line(i)[0] - 4 for i in range(1, 21)}; S2, S3, S4 = S[2], S[3] + 1, S[4] + 3; M2 = T.at(2, 'and') - 3; END = 2095


def heart():
    e = empty('HEART'); m = mats.flat('b_heart', (.80, .04, .08), .4); bm = bmesh.new(); P = [(16 * math.sin(t) ** 3 / 17., (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17.) for t in (6.2832 * i / 40 for i in range(40))]; f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in P]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .35, 0), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj('heart', bm, m, par=e, bev=.06); return e


def front(y, lit=()):
    """his own house, close: green door in the middle, windows with flower boxes, plaster peeling"""
    ground((40, 12), mats.setts('b_sett', (.40, .36, .33), (.29, .27, .26), (.10, .09, .08)), (0, 1, 0)); H = facade(0, 3.4, 5.2, y, COL[0], 3, lit, door=1, floors=2, cols=3, flowers=True); facade(-3.0, 2.6, 4.7, y + .15, COL[4], 2, floors=3, flowers=True); facade(3.0, 2.6, 5.6, y + .15, COL[2], 4, floors=3); return H


def yell(s, spans, seq=('shout', 'angry_teeth', 'shout', 'fired_up', 'shout', 'determined'), every=4):
    """angry shouting: swaps whole faces, because the talking mouths only come with sleepy eyes"""
    F = [k for k in s.T['face'] if not any(p <= k[0] < q for p, q in spans)]; i = 0
    for p, q in spans:
        f = p
        while f < q: F.append((f, seq[i % len(seq)])); i += 1; f += every + (i % 2)
        F.append((q, 'determined'))
    s.T['face'] = sorted(F, key=lambda t: t[0]); return s
