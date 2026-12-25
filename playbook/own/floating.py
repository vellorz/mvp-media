"""floating.py - does every separate thing of a setting or scene hold on to something that stands? (first version: stand.py, Bergen build, Dec 25: trees without a trunk, a crate 34 mm above its lids,
lamps under the ceiling, coats and signs off the wall, all missed by the other checks and two reviewers)

usage: bpyenv/bin/python floating.py X.blend [--scene] [--air NAME,NAME "WHY"]       5 to 40 s
  A thing = an object with everything parented to it. Things that touch are tied together, from the land up. What isn't tied to the land hangs in the air, alone or as a group that only holds on to itself.
  Land = ground, water, hills: anything more than 20 m wide; in a room the widest thing (its floor). Touching = no gap wider than 8 mm, farther away no gap wider than 2 pixels of the finished picture (1920 high).
  --scene   only what the camera sees in this scene, at seven moments of it. Without it (an empty setting) everything counts, whatever the camera looks at
  --air     things that float on purpose and don't move (a fish in water, a kite), beginnings of names; each is printed as a line somebody else signs
Left out: sky, clouds, smoke, sparks, light, birds; people (their feet have their own checks) and what moves by itself. A sheet of boards or stones up to 40 mm before its own wall counts as part of it.
It can't tell whether what a thing touches would really carry it: look. Lines "  FLOATS name ...", then FLOATING OK | FLOATING FAIL n | FLOATING NOT RUN why. Exit code 0 only for OK."""
import math, os, re, sys
import bpy, numpy as np
from bpy_extras.object_utils import world_to_camera_view as wcv
from mathutils import Vector
from mathutils.bvhtree import BVHTree
AIR = {'sky', 'cloud', 'clouds', 'smoke', 'puff', 'steam', 'mist', 'haze', 'fog', 'flame', 'fire', 'spark', 'sparks', 'ember', 'embers', 'dust', 'speck', 'specks', 'bubble', 'bubbles', 'lightray', 'beam', 'glow', 'glint', 'halo', 'sun', 'moon', 'star', 'stars', 'sunstop', 'bird', 'gull', 'gulls', 'rain', 'snowflake', 'snowflakes', 'flake', 'flakes', 'shw', 'shadow', 'note', 'notes'}
PERSON = re.compile(r'(_btop|_hand|_hat|_SH|_arm|_leg|_foot|_actleg|_d_)'); NEAR, PIXELS, LAND, SKIN = .008, 2, 20., .04
words = lambda n: set(re.findall(r'[a-z]+', re.sub(r'([a-z])([A-Z])', r'\1 \2', n).lower())); stem = lambda n: re.sub(r'\.\d+$', '', n)


def top(o):
    while o.parent: o = o.parent
    return o


def moves(o):
    while o:
        a = o.animation_data
        if a and (a.drivers or a.action and any('hide' not in c.data_path and len({round(k.co.y, 4) for k in c.keyframe_points}) > 1 for c in a.action.fcurves)) or o.constraints: return True
        o = o.parent
    return False


class Thing:
    def __init__(s, r): s.r, s.n, s.parts, s.kind = r, r.name, [], 'thing'
    def add(s, name, V, F): s.parts.append((name, V, V[::max(1, len(V) // 1500)], BVHTree.FromPolygons(V.tolist(), F), V.min(0), V.max(0)))
    def box(s): s.lo = np.min([p[4] for p in s.parts], 0); s.hi = np.max([p[5] for p in s.parts], 0); s.size = s.hi - s.lo


def gap(a, b, far):
    "smallest distance between two things, or far when it isn't smaller"
    for _, _, P, T, lo, hi in a.parts:
        for _, _, Q, U, lo2, hi2 in b.parts:
            if (lo - far > hi2).any() or (hi + far < lo2).any(): continue
            if T.overlap(U): return 0.
            for X, Y, l, h in ((P, U, lo2, hi2), (Q, T, lo, hi)):
                for v in X[((X > l - far) & (X < h + far)).all(1)]:
                    d = Y.find_nearest(Vector(v), far)[3]
                    if d is not None and d < far: far = d
    return far


def main(a):
    scene = '--scene' in a; a = [x for x in a if x != '--scene']; air = []; why = ''
    if '--air' in a: i = a.index('--air'); air, why = a[i + 1].split(','), ' '.join(a[i + 2:]); a = a[:i]
    if len(a) != 1 or not os.path.isfile(a[0]) or (air and len(why) < 4): print('FLOATING NOT RUN needs one scene file, and a reason after --air NAMES'); return 2
    bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene; cams = [sc.camera] if scene else [o for o in bpy.data.objects if o.type == 'CAMERA' and o.users_scene]
    if not cams or not cams[0]: print('FLOATING NOT RUN no camera in the scene file'); return 2
    shots = []; F = sorted({round(sc.frame_start + (sc.frame_end - sc.frame_start) * k / 6) for k in range(7)})
    for f in F: sc.frame_set(f); shots += [(c.matrix_world.translation.copy(), c.data.angle_y) for c in cams]
    sc.frame_set(F[0]); dg = bpy.context.evaluated_depsgraph_get(); G = {}; left = {}
    for o in sc.objects:
        if o.type not in ('MESH', 'CURVE', 'FONT', 'SURFACE') or o.hide_render: continue
        r = top(o); e = o.evaluated_get(dg); me = e.to_mesh()
        if not me or not len(me.polygons): e.to_mesh_clear(); continue
        V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); M = np.array(o.matrix_world); V = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; P = [tuple(p.vertices) for p in me.polygons]; e.to_mesh_clear()
        t = G.setdefault(r.name, Thing(r)); t.add(o.name, V, P)
        if PERSON.search(o.name): t.kind = 'person'
        elif t.kind == 'thing' and moves(o): t.kind = 'moves'
    T = list(G.values()); [t.box() for t in T]
    for t in T:
        nm = t.n if len(t.parts) > 1 else t.parts[0][0]; t.nm = nm
        if words(stem(t.n)) & AIR or len(t.parts) == 1 and words(stem(nm)) & AIR: t.kind = 'air'
        elif any(t.n.startswith(x) or nm.startswith(x) for x in air): t.kind = 'signed'
        elif max(t.size[:2]) > LAND: t.kind = 'land'
        c = (t.lo + t.hi) / 2; t.tol = max(NEAR, min(PIXELS * 2 * math.tan(w / 2) / 1920 * max(0., float(np.linalg.norm(np.maximum(0, np.maximum(t.lo - np.array(p), np.array(p) - t.hi))))) for p, w in shots))
    S = [t for t in T if t.kind not in ('air', 'signed')]; up = {id(t): t for t in S}
    def root(t):
        while up[id(t)] is not t: t = up[id(t)]
        return t
    land = [t for t in S if t.kind == 'land']
    for t in land[1:]: up[id(root(t))] = root(land[0])
    LO, HI = np.array([t.lo for t in S]), np.array([t.hi for t in S])
    for i, t in enumerate(S):
        near = (LO - t.tol <= t.hi).all(1) & (HI + t.tol >= t.lo).all(1); skin = min(t.size) < .25 and sorted(t.size)[1] > 1.2
        for j in np.where((LO - SKIN <= t.hi).all(1) & (HI + SKIN >= t.lo).all(1) if skin else near)[0]:
            u = S[j]
            if u is t or root(u) is root(t): continue
            lim = max(t.tol, SKIN if skin else 0)
            if gap(t, u, lim * 1.0001) <= lim: up[id(root(t))] = root(u)
    if not S: print('FLOATING NOT RUN nothing to look at in the file'); return 2
    if not land: land = [max(S, key=lambda t: t.size[0] * t.size[1])]; print('no land in the file, so everything has to hold on to the widest thing: ' + land[0].nm)       # a room, a close-up
    base = root(land[0]); C = {}
    through = lambda o: PERSON.search(o.name) or words(stem(o.name)) & AIR or o.hide_render or not o.visible_camera
    def seen(t):
        "is a bit of it in the picture with nothing before it? People and smoke don't count as cover, because they are pictures with holes"
        q = [p[1][i] for p in t.parts for i in np.linspace(0, len(p[1]) - 1, min(len(p[1]), max(6, 60 // len(t.parts)))).astype(int)][:240]
        for f in F:
            sc.frame_set(f); d = bpy.context.evaluated_depsgraph_get(); eye = sc.camera.matrix_world.translation
            for x in q:
                x = Vector(x); w = wcv(sc, sc.camera, x)
                if not (w.z > 0 and 0 < w.x < 1 and 0 < w.y < 1): continue
                o, dr = eye.copy(), (x - eye).normalized(); far = (x - eye).length
                for _ in range(12):
                    hit, l, _n, _i, ob, _m = sc.ray_cast(d, o, dr, distance=max(1e-4, far - (o - eye).length))
                    if not hit or (l - eye).length > far - .02: return True
                    if not through(ob): break
                    o = l + dr * .002
        return False
    for t in S:
        if root(t) is not base: C.setdefault(id(root(t)), []).append(t)
    out = {}
    for g in C.values():
        if any(t.kind in ('person', 'moves') for t in g): continue                             # carried by somebody, or part of what flies: other checks
        if scene and not any(seen(t) for t in g): continue
        t = max(g, key=lambda x: float(np.prod(x.size + .01))); ids = {id(x) for x in g}; d, who = 3., None
        for u in S:
            if id(u) not in ids:
                k = min(gap(x, u, d) for x in g[:12])
                if k < d: d, who = k, u
        out.setdefault(stem(t.nm), []).append((d, t, who, len(g)))
    kinds = {k: sum(stem(t.nm) == k for t in S) for k in out}
    for k, L in sorted(out.items(), key=lambda x: -max(y[0] for y in x[1])):
        d, t, who, n = max(L, key=lambda y: y[0]); c = (t.lo + t.hi) / 2; print('  FLOATS %s%s: %s%s, at (%.2f, %.2f, %.2f)' % (t.nm, '' if len(L) == 1 else ' and %d more of %d' % (len(L) - 1, kinds[k]), 'nothing within 3 m' if who is None else 'gap of %d mm to %s' % (round(d * 1000), who.nm), '' if n == 1 else ', with %d things that hold on to it' % (n - 1), *c))
    for x in air: print('  FLOATS %s left out on request: %s' % (x, why)) if any(t.kind == 'signed' and (t.n.startswith(x) or t.nm.startswith(x)) for t in T) else None
    n = len(out) + len(air); q = lambda k: sum(t.kind == k for t in T); print('%d things tied, %d land, %d people, %d that move, %d of air and light' % (len(S), q('land'), q('person'), q('moves'), q('air'))); print('FLOATING FAIL %d' % n if n else 'FLOATING OK'); return bool(n)


if __name__ == '__main__':
    r = main(sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__) or 2; sys.stdout.flush(); os._exit(int(r))
