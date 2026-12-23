"""standing.py: nothing floats. settle() lowers every standing thing (tree, column, palm, tub, post, barrel, crate, bench) until its whole foot is in the ground; floats() lists what still hangs in the air.
run.py calls both on every build; a standing thing (STAND) that still hangs in the air stops `save`, other things are listed. Cause it was written for: the canal trees stood 1 m and a column 16 cm above the ground, because their height was typed in instead of taken from their lowest point."""
import bpy, time, numpy as np
from bpy_extras.object_utils import world_to_camera_view as wcv
from mathutils import Vector, Matrix
STAND = ('ft', 'poplar', 'column', 'palm', 'tub', 'trunk', 'tree', 'hedgetree', 'pear', 'post', 'lamp_post', 'barrel', 'bench', 'rock', 'stook', 'hay')
SKIP = ('cloud', 'sun', 'moon', 'star', 'hill', 'halo', 'sky', 'sea', 'wat', 'land', 'ground', 'grid', 'grass', 'tw', 'meadow', 'note', 'bird', 'gull', 'sail', 'hull', 'boat', 'mast', 'laundry', 'shirt', 'bulb', 'sunstop', 'seal', 'shell', 'ceil', 'beam', 'smoke', 'puff', 'heart', 'spark')
CARD = ('_d_', '_btop', '_hand', '_hat', '_SH', '_arm', '_leg', '_foot')


ON = .35      # a part of a building (roof, chimney, balcony) this close above the next part is standing on it


def _stem(o): return o.name.split('.')[0]


def _pts(o):
    n = len(o.data.vertices); V = np.empty(n * 3); o.data.vertices.foreach_get('co', V); return V.reshape(-1, 3) @ np.array(o.matrix_world.to_3x3()).T + np.array(o.matrix_world.translation)


def _moves(o):
    while o:
        if o.animation_data and o.animation_data.action and any('hide' not in c.data_path for c in o.animation_data.action.fcurves): return True
        o = o.parent
    return False


def _gap(s, d, o, V, own=()):
    """how far the foot is above whatever lies under it: (largest gap over the foot, smallest gap). None = nothing below"""
    z0 = V[:, 2].min(); L = V[V[:, 2] < z0 + .03]; idx = {int(i) for i in (L[:, 0].argmin(), L[:, 0].argmax(), L[:, 1].argmin(), L[:, 1].argmax())}; G = []
    for p in [L[i] for i in idx] + [L.mean(0)]:
        q = Vector((p[0], p[1], z0 + .05))
        for _ in range(12):
            h, l, _, _, x, _ = s.ray_cast(d, q, Vector((0, 0, -1)), distance=40)
            if not h: G.append(None); break
            if x.original == o or x.original in own or x.hide_render or not x.visible_camera: q = l - Vector((0, 0, .002)); continue
            G.append(z0 - l.z); break
    g = [x for x in G if x is not None]; return (max(g), min(g)) if g else None


def settle(sink=.02, limit=6.0):
    s = bpy.context.scene; bpy.context.view_layer.update(); d = bpy.context.evaluated_depsgraph_get(); done = []
    for o in list(s.objects):
        if o.type != 'MESH' or o.hide_render or not (_stem(o).lower() in STAND or _stem(o).lower().startswith('rkh_')) or _moves(o): continue
        V = _pts(o)
        if np.ptp(V[:, 2]) < .25: continue
        g = _gap(s, d, o, V)
        if g is None and V[:, 2].min() > .02: g = (V[:, 2].min(), 0)      # past the end of the ground, behind the houses: down to street level
        if g and .012 < g[0] < limit + 6 * (abs(V[:, 1]).min() > 40): o.matrix_world = Matrix.Translation((0, 0, -g[0] - sink)) @ o.matrix_world; done.append((o.name, round(g[0], 2)))
    bpy.context.view_layer.update()
    if done: print('SETTLED', len(done), done[:8], flush=True)
    return done


def _seen(s, o, frames):
    """is any part of its box inside the picture on one of these frames"""
    B = [o.matrix_world @ Vector(c) for c in o.bound_box]; keep = s.frame_current; hit = False
    for M, sh in frames:
        Q = [M @ p for p in B]; Q = [q for q in Q if q.z < -.05]
        if not Q: continue
        X = [q.x / -q.z / sh[0] for q in Q]; Y = [q.y / -q.z / sh[1] for q in Q]
        if min(X) < 1 and max(X) > -1 and min(Y) < 1 and max(Y) > -1: hit = True; break
    return hit


def _views(s):
    c = s.camera; keep = s.frame_current; out = []
    for i in range(5):
        s.frame_set(round(s.frame_start + (s.frame_end - s.frame_start) * i / 4)); w = c.data.sensor_width / 2 / c.data.lens if c.data.sensor_fit != 'VERTICAL' else c.data.sensor_height / 2 / c.data.lens; a = s.render.resolution_x / s.render.resolution_y
        hx, hy = (w, w / a) if c.data.sensor_fit == 'HORIZONTAL' or (c.data.sensor_fit == 'AUTO' and a >= 1) else (w * a, w); out.append((c.matrix_world.inverted(), (hx * 1.03, hy * 1.03)))
    s.frame_set(keep); return out


def floats(tol=.05, tall=.30, budget=20.0):
    """tall, still things with nothing under their foot and nothing touching them (a lamp on a wall, a sign on a chain and a roof on a house touch something)"""
    s = bpy.context.scene; bpy.context.view_layer.update(); fr = _views(s) if s.camera else []; d = bpy.context.evaluated_depsgraph_get(); bad = []; t0 = time.time(); late = 0
    for o in sorted(s.objects, key=lambda o: _stem(o).lower() not in STAND):
        if time.time() - t0 > budget: late += 1; continue
        n = _stem(o).lower()
        if o.type != 'MESH' or o.hide_render or not o.visible_camera or len(o.data.vertices) < 12 or n.startswith(SKIP) or any(c in o.name for c in CARD) or _moves(o): continue
        V = _pts(o); lo, hi = V.min(0), V.max(0)
        if hi[2] - lo[2] < tall or max(hi - lo) > 40 or (fr and not _seen(s, o, fr)): continue
        part = _stem(o).lower() not in STAND
        if part and s.camera and min((s.camera.matrix_world.translation - Vector(v)).length for v in (lo, hi)) > 20: continue      # roofs and spires of the far town: nobody can see such a gap there, houses themselves were lowered by settle()
        g = _gap(s, d, o, V)
        if g is None and lo[2] < .03: continue
        if g and g[1] < (ON if part else tol): continue
        c = (lo + hi) / 2; near = False
        for i in np.linspace(0, len(V) - 1, 40).astype(int):      # does it touch anything? closest other surface around its own points
            p = Vector(V[i])
            for u in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                u = Vector(u); q = p - u * .02
                for _ in range(4):
                    h, l, _, _, x, _ = s.ray_cast(d, q, u, distance=.10)
                    if not h: break
                    if x.original == o: q = l + u * .001; continue
                    near = True; break
                if near: break
            if near: break
        if not near: bad.append((o.name, 'nothing below' if g is None else round(g[1], 2), [round(float(x), 1) for x in c]))
    if late: print(f'FLOATING: stopped after {budget:.0f} s, {late} smaller things not looked at', flush=True)
    print('FLOATING', bad[:12] if bad else 'none', flush=True); return bad


def stop(bad):
    """a hovering tree, column, lamp post ... is never saved"""
    B = [b for b in bad if b[0].split('.')[0].lower() in STAND]
    if B: raise SystemExit(f'NOT SAVED: hangs in the air {B}')
