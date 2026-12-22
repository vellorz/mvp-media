# closestep.py (J4): no snap between walking legs (curves) and standing legs (one card). At a walk's end the walking legs stay on for K frames and
# glide into the pose read from the standing card, at a start they glide out of it; then the usual swap. Also gives every walk of a character one leg colour.
# bpyrun.py -- X.blend closestep.py OUT.blend CHAR:SUFFIX:end:E:K CHAR:SUFFIX:start:S:K ...    SUFFIX '' or .001; E = last walk frame, S = first walk frame
import bpy, sys, numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
sc = bpy.context.scene; O = bpy.data.objects
def curve(o, p): 
    ad = o.animation_data; return next((c for c in ad.action.fcurves if c.data_path == p), None) if ad and ad.action else None
def setvis(o, f, hide):
    c = curve(o, 'hide_render')
    if c is None: o.hide_render = hide; o.keyframe_insert('hide_render', frame=f); c = curve(o, 'hide_render')
    nxt = round(c.evaluate(f + 1)); prv = round(c.evaluate(f - 1))
    for g, v in ((f - 1, prv), (f + 1, nxt), (f, int(hide))): k = c.keyframe_points.insert(g, v, options={'REPLACE'}); k.interpolation = 'CONSTANT'
    c.update()
def stand(card):
    """[(hip, ankle, toe)] in world space for the two legs drawn on the card at the current frame, left to right on the picture"""
    im = next(n.image for n in card.active_material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image); w, h = im.size
    A = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(A); A = A.reshape(h, w, 4)[:, :, 3] > .5   # row 0 = bottom
    me = card.data; uv = me.uv_layers.active.data; P = [(uv[l].uv.copy(), me.vertices[me.loops[l].vertex_index].co.copy()) for l in me.polygons[0].loop_indices]
    u0 = min(p[0].x for p in P); u1 = max(p[0].x for p in P); v0 = min(p[0].y for p in P); v1 = max(p[0].y for p in P)
    near = lambda u, v: min(P, key=lambda p: (p[0].x - u) ** 2 + (p[0].y - v) ** 2)[1]
    c00, c10, c01 = near(u0, v0), near(u1, v0), near(u0, v1)
    world = lambda x, y: card.matrix_world @ (c00 + (c10 - c00) * ((x / w - u0) / (u1 - u0)) + (c01 - c00) * ((y / h - v0) / (v1 - v0)))
    rows = np.where(A.any(1))[0]; y0, y1 = rows[0], rows[-1]
    def runs(y):
        r = np.where(A[y])[0]; return [(s[0], s[-1]) for s in np.split(r, np.where(np.diff(r) > 2)[0] + 1)] if len(r) else []
    L = []
    ya = int(y0 + .14 * (y1 - y0)); yh = next((y for y in range(y1 - 2, ya, -1) if len(runs(y)) == 2), None)
    ra = runs(ya); assert len(ra) == 2 and yh, ('legs not readable', card.name, ra, yh)
    rh = runs(yh)
    for i in (0, 1):
        ax = sum(ra[i]) / 2; width = ra[i][1] - ra[i][0]; fy = int(y0 + width * .5)
        near_run = min(runs(fy), key=lambda r: abs((r[0] + r[1]) / 2 - ax)); l, r = near_run; tx = l if ax - l > r - ax else r
        L.append((world(sum(rh[i]) / 2, yh), world(ax, fy), world(tx, fy)))
    return L
def pts(o): return [o.matrix_world @ Vector(p.co[:3]) for p in o.data.splines[0].points]
def key(o, f, W):
    inv = o.matrix_world.inverted()
    for p, x in zip(o.data.splines[0].points, W): v = inv @ x; p.co = (v.x, v.y, v.z, p.co[3]); p.keyframe_insert('co', frame=f)
BACK = .03   # m: leg tops and the standing card go this far behind the torso card, seen from the camera (they were drawn over the trousers)
for ch in {q.split(':')[0] for q in a[1:]}:
    card = O[ch + '_body_blegs']; body = O[ch + '_body']; f0 = int(a[1].split(':')[3]); sc.frame_set(f0)
    cam = max([m for m in sc.timeline_markers if m.camera and m.frame <= f0], key=lambda m: m.frame).camera.matrix_world.translation
    c = card.matrix_world.translation; away = (c - cam); away.z = 0; away = away.normalized() * BACK
    M = (card.parent.matrix_world @ card.matrix_parent_inverse) if card.parent else None
    loc = (M.to_3x3().inverted() @ away) if M else away
    card.delta_location = card.delta_location + loc; bpy.context.view_layer.update()
    print('STANDBACK', ch, [round(x, 3) for x in loc], 'moved', round((card.matrix_world.translation - c).length, 3), 'constraints', [k.type for k in card.constraints])
for q in a[1:]:
    ch, suf, kind, E, K = q.split(':'); E, K = int(E), int(K); r = O[ch]; card = O[ch + '_body_blegs']
    legs = [(O[f'{ch}_wleg{s}{suf}'], O[f'{ch}_wleg{s}F{suf}']) for s in ('+1', '-1')]
    sc.frame_set(E); base = [(pts(l), pts(f)) for l, f in legs]; r0 = r.matrix_world.translation.copy()
    FR = [E + i for i in range(1, K + 1)] if kind == 'end' else [E - i for i in range(1, K + 1)]
    for l, f in legs:      # keep the walk pose exact on the frame it came from
        for o in (l, f): key(o, E, pts(o))
    order = None; plan = []
    for i, f in enumerate(FR):
        sc.frame_set(f); T = stand(card); cam = max([m for m in sc.timeline_markers if m.camera and m.frame <= f], key=lambda m: m.frame).camera.matrix_world.translation
        if order is None:
            d = lambda x, y: (base[x][1][0] - T[y][1]).length
            order = (0, 1) if d(0, 0) + d(1, 1) <= d(0, 1) + d(1, 0) else (1, 0)
        t = (i + 1) / (K + 1); t = t * t * (3 - 2 * t); dr = r.matrix_world.translation - r0
        for j in (0, 1):
            hip, ank, toe = T[order[j]]; bl, bf = base[j]
            zt = (bl[0] + dr).z; hem = ank + (hip - ank) * ((zt - ank.z) / max(hip.z - ank.z, .05))   # the card's legs run on behind the body: stop at the walk legs' height
            top = (bl[0] + dr).lerp(hem, t); top = top + (top - cam).normalized() * BACK * t; an = bl[2].lerp(ank, t); mid0 = bl[1] - (bl[0] + bl[2]) / 2
            lift = Vector((0, 0, .05 * 4 * t * (1 - t) * (1 if (bl[2] - ank).length > .12 else 0)))
            an = an + lift; tv = (bf[1] - bf[0]).lerp(toe - ank, t); tv = tv.normalized() * (bf[1] - bf[0]).length if tv.length > 1e-4 else bf[1] - bf[0]
            plan.append((f, legs[j][0], [top, (top + an) / 2 + mid0 * (1 - t), an])); plan.append((f, legs[j][1], [an, an + tv]))
    for f, o, W in plan: key(o, f, W)
    for l, f in legs:
        for o in (l, f):
            for g in FR: setvis(o, g, False)
    for g in FR:
        for o in (card, O.get(ch + '_body_blegs_SHW')):
            if o: setvis(o, g, True)
    print('CLOSESTEP', q, 'frames', sorted(FR), 'legs', order)
for ch in {q.split(':')[0] for q in a[1:]}:
    m = O[ch + '_wleg+1'].data.materials[0]; k = 0
    for o in O:
        if o.name.startswith(ch + '_wleg') and o.data.materials and o.data.materials[0] is not m: o.data.materials[0] = m; k += 1
    print('LEGCOLOUR', ch, m.name, 'given to', k, 'curves')
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('CLOSESTEP_OK')
