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


def granny(a, b, cam, shake=None):
    """the old lady who shares the cell: pillow over her ears, always in the same corner"""
    o = Actor('old', 'gran', 'plum', size=.86); o.set(x=[(a, -.80)], y=[(a, 1.30)], z=[(a, 0)], yaw=[(a, 0)], face=[(a, 'squeeze')], lean=[(f, 3 + 3 * math.sin(f * .3)) for f in range(a, b)]); o.arm = {1: [(a, ('at', .20, .60))], -1: [(a, ('at', -.20, .60))]}; o.bake(a, b, cam.pos)
    pl = ball3(.2, mats.cloth('b_pil', (.78, .76, .70)), sc=(1, .6, .5)); hold(pl, a, b, lambda f: o.HM[f] @ Matrix.Translation((0, -.05, .40 + .01 * math.sin(f * .5))) @ Matrix.Diagonal((.29, .12, .085, 1))); return o


def openwin(e, pane, ww, hh, cx, y, zz):
    """turns a shut window into an open one: glass bars gone, dark room behind, two glazed leaves swung out, a flower box that hides where the body ends"""
    fr = mats.flat('b_frame', (.62, .56, .46), .7); gl = mats.flat('b_glass', (.30, .42, .52), .15)
    for c in list(e.children):
        d = c.dimensions; 
        if c is not pane and ((d.x < .035 and d.z > hh * .8) or (d.z < .035 and d.x > ww * .9)): bpy.data.objects.remove(c)
    for q in (-1, 1):
        l = empty('LEAF', (cx + q * ww / 2, y - .06, zz)); w = ww * .50; l.rotation_euler = (0, 0, q * math.radians(-138)); box((w, .012, hh - .02), gl, (q * w / 2, 0, .01), par=l, bev=0); [box((.03, .03, hh - .02), fr, (q * x, 0, .01), par=l, bev=0) for x in (.015, w - .015)]; [box((w, .03, .03), fr, (q * w / 2, 0, z), par=l, bev=0) for z in (.01, hh * .56, hh - .04)]
    box((ww * .98, .15, .17), mats.flat('b_box', (.40, .16, .06), .8), (cx, y - .20, zz - .04)); [ball3(.036, mats.flat('b_fl%d' % (q % 3), ((.78, .06, .08), (.12, .34, .06), (.90, .50, .60))[q % 3], .8), (cx + (-.40 + .8 * q / 9.) * ww, y - .20, zz + .15 + .02 * (q % 2)), None, seg=8) for q in range(10)]
