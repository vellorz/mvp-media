"""test scenes for the owner's notes of Dec 23 (never part of a film): p90a = three soldiers fire at the balloon"""
import rig, act, use
from places import *


@seg('p90a', 9000, 9075)
def p90a(a, b):
    siege(path=.3, cityx=1.0, seed=6, sg=-1); B = empty('BAL', (0, 0, 0)); basket(B); balloon(B, cols=(C1, C2)); sandbags(B); swing(B, a, b, lambda f: ((0, 4 * math.sin(f / 13.), 0), (3.1 + .02 * (f - a), 12, 4.6 + .03 * (f - a))))
    cam = Cam().shot(a, b, [(a, (-.35, -3.9, 1.05), (.25, 3.0, 1.75), 33), (b, (-.25, -3.6, 1.05), (.30, 3.0, 1.85), 33)])
    for i, (n, h, x, y, sz) in enumerate((('e3', 'crowd3', -1.35, 3.0, 1.0), ('e2', 'crowd4', -.35, 1.9, 1.0), ('e1', 'crowd6', .55, .8, 1.0))):
        F = [a + 20 + 5 * i, a + 46 + 5 * i]; s = Actor(n, h, 'enemy', size=sz); s.hat('spike', .50, .255); s.set(x=[(a, x)], y=[(a, y)], yaw=[(a, 45)], face=[(a, 'determined')]); M = use.rifle(s, cam.pos, a, b, shots=F, up=20 - 2 * i); s.bake(a, b, cam.pos)
        g = empty('GUN'); r = rifle(); r.parent = g; r.rotation_euler = (0, math.pi / 2, 0); r.rotation_mode = 'XYZ'; r.matrix_local = Matrix.Rotation(math.pi / 2, 4, 'Y') @ Matrix.Rotation(math.pi / 2, 4, 'Z') @ Matrix.Scale(.86, 4); use.place(g, s, (1, -1), M, a, b)
        for q in F: d = (M(q).to_3x3() @ Vector((1, 0, 0))).normalized(); flash(M(q) @ Vector((.88, 0, 0)), d, q, a, b, .9)
    cam.bake(); use.audit(a, b)


@seg('p90b', 9100, 9190)
def p90b(a, b):
    """the writer: words grow under the nib, from the top line down"""
    from scenes import p14
    p14.study(); cam = Cam().shot(a, b, [(a, (.20, -.62, 1.76), (.08, 1.15, .86), 33), (b, (.10, -.20, 1.62), (.08, 1.05, .82), 33)]); Pg = Matrix.Translation((.10, .70, .6775)) @ Matrix.Rotation(math.radians(-90), 4, 'X'); w = use.Ink(['Chapter One', 'The balloon', 'went up. Then', 'it went down.'], lambda f: Pg, (-.17, 0, .33), .058, a + 6, .72, font=rig.HERE_FONT); w.up = 1.6
    s = Actor('wri', **p14.WR); s.set(x=[(a, 0)], y=[(a, 1.42)], z=[(a, .06)], yaw=[(a, 0)], face=[(a, 'look_down'), (a + 40, 'determined')], lean=[(f, 7 + 2 * math.sin(f * .5)) for f in range(a, b)], hip=[(a, -.10)], head=[(f, (.02, -.05, 9)) for f in range(a, b, 4)]); s.arm = {-1: [(a, ('r', Vector((-.12, .86, .70))))]}; w.arm(s, 1, .12)
    s.bake(a, b, cam.pos); box((.42, .38, .004), mats.flat('w_pp', (.86, .82, .70), .9), (.10, .87, .673), bev=0, name='sheet'); g = empty('PEN'); q = p14.goose(); q.parent = g; q.matrix_local = Matrix.Rotation(math.pi / 2, 4, 'Y') @ Matrix.Rotation(math.pi / 2, 4, 'Z'); w.pen(g, s, 1, b); cam.bake(); use.audit(a, b)


@seg('p90c', 9200, 9290)
def p90c(a, b):
    """first person: our hands bring the telescope to the eye, focus it, find the sun"""
    from scenes import p11
    import rk; africa(a, b, moon=[(a, -.42), (b, -.30)]); P0 = Vector((0, 1.3, 1.5)); D = (SUNP - P0).normalized(); t = a + 41; X = Vector((1, 0, 0)); Z = Vector((0, 0, 1)); FL = Vector((D.x, D.y, D.z * .45)).normalized()
    W = [(t, (-.16, .10)), (t + 12, (.05, -.05)), (t + 20, (-.015, .012)), (t + 26, (0, 0))]; w = lambda f: X * track([(k, v[0]) for k, v in W], f) + Z * track([(k, v[1]) for k, v in W], f)
    cam = Cam().shot(a, t, [(f, tuple(P0), tuple(P0 + (FL.lerp(D, sm((f - a - 28) / 12.)) + Vector((.004 * math.sin(f / 6.), 0, .004 * math.sin(f / 8.)))) * 10), 33) for f in range(a, t, 3)] + [(t, tuple(P0), tuple(P0 + D * 10), 33)]); cam.shot(t, b, [(f, tuple(P0), tuple(P0 + (D + w(f) + Vector((.006 * math.sin(f / 5.), 0, .005 * math.sin(f / 7.)))) * 10), 78) for f in range(t, b, 2)] + [(b, tuple(P0), tuple(P0 + D * 10), 78)])
    co = cam.bake(); br = rk.BRASS(); le = paint('spy_leather', (.26, .075, .035), 'wood', src='obj'); ik = mats.flat('ink3', (.030, .022, .030), .55); f1 = act.eye_telescope(co, a, b, a, br, le, ik, mats.flat('spy_glass', (.02, .03, .06), .05)); act.eyepiece(co, a, b, f1); act.refocus(co, a, b, f1)


@seg('p90d', 9300, 9340)
def p90d(a, b):
    """holding: a picture by its two sides, a stopwatch in the near hand, a pillow in both arms, a picture by its low edge"""
    yard(); cam = Cam().shot(a, b, [(a, (0, -4.3, 1.15), (0, .2, .92), 32), (b, (0, -4.0, 1.15), (0, .2, .92), 32)])
    s = Actor('m1', 'crowd1', 'oldsuit'); s.set(x=[(a, -.90)], y=[(a, .15)], face=[(a, 'happy')], lean=[(f, 4 * math.sin((f - a) * .2)) for f in range(a, b)]); s.arm = {1: [(a, ('at', .145, .06)), (a + 20, ('at', .15, .16), 10)], -1: [(a, ('at', -.145, .06)), (a + 20, ('at', -.14, .16), 10)]}; s.bake(a, b, cam.pos); p = pic('portrait', .27, .36); act.flat(p, s, (-1, 1), a, b, .27, .36)
    s = Actor('m2', 'crowd3', 'extra3'); s.set(x=[(a, -.36)], y=[(a, .45)], yaw=[(a, 45)], face=[(a, 'side_eye')]); s.arm = {-1: [(a, ('at', .20, .13))], 1: [(a, ('hang',))]}; s.bake(a, b, cam.pos); o, h, c = use.watch(.07, brass=__import__('rk').BRASS()); use.hangs(o, s, -1, a, b, level=True, at=(0, 0, -.012), fist=False); keyxyz(h, 'rotation_euler', {f: (0, math.radians(6 * ((f - a) // 6)), 0) for f in range(a, b)})
    s = Actor('m3', 'crowd2', 'rose'); s.set(x=[(a, .88)], y=[(a, .10)], face=[(a, 'content')]); s.arm = {1: [(a, ('at', -.02, .10))], -1: [(a, ('at', .03, .16))]}; s.bake(a, b, cam.pos); P = pillow(); M = lambda f, s=s: s.M[f] @ Matrix.Translation((0, -.10, .12)) @ Matrix.Scale(.72, 4); use.place(P, s, (1, -1), M, a, b, False); use.hug(s, 1, a, b, lambda f: M(f) @ Vector((.27, 0, -.04)), .165); use.hug(s, -1, a, b, lambda f: M(f) @ Vector((-.27, 0, .02)), .15)
    s = Actor('m4', 'crowd5', 'navy'); s.set(x=[(a, .36)], y=[(a, .45)], yaw=[(a, -45)], face=[(a, 'open_smile')]); s.arm = {1: [(a, ('at', -.21, .02)), (a + 16, ('at', -.20, .09), 10)], -1: [(a, ('hang',))]}; s.bake(a, b, cam.pos); p = pic('portrait', .24, .32); act.flat(p, s, (1,), a, b, .24, .32); cam.bake(); use.audit(a, b)


def pillow(w=.54, h=.36, d=.17):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=10, use_grid_fill=True)
    for v in bm.verts: k = max(0, (1 - (2 * v.co.x) ** 4) * (1 - (2 * v.co.z) ** 4)); u, t = 2 * v.co.x, 2 * v.co.z; v.co = Vector((v.co.x * w * (1 - .13 * (1 - t * t)), v.co.y * (.012 + d * k ** .5), v.co.z * h * (1 - .16 * (1 - u * u))))      # soft sides drawn in, four ears
    Q = [Vector((u * w / 2 * (1 - .13 * (1 - t * t)), 0, t * h / 2 * (1 - .16 * (1 - u * u)))) for u, t in [(-1 + k / 5., -1) for k in range(10)] + [(1, -1 + k / 5.) for k in range(10)] + [(1 - k / 5., 1) for k in range(10)] + [(-1, 1 - k / 5.) for k in range(10)]]; pipe = tube([tuple(q) for q in Q], .0075, mats.flat('pil_seam', (.30, .34, .55), .9), None, 'pillow_seam', True)
    o = obj('pillow', bm, paint('pil', (.86, .88, .95), 'cloth', src='obj')); [setattr(q, 'use_smooth', True) for q in o.data.polygons]; pipe.parent = o; return o
