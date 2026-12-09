# rvk7 pilot patch (Dec 9, resume thread): owner pilot notes fixed as post-passes on rvk6p.blend
#   blender -b rvk6p.blend -P rvk7patch.py -- OUT.blend
import bpy, sys, math
from mathutils import Vector, Matrix
OUT = sys.argv[sys.argv.index('--') + 1]
sc = bpy.context.scene; O = bpy.data.objects
LOG = []
def log(*a): s = ' '.join(str(x) for x in a); LOG.append(s); print('RVK7', s, flush=True)
def fcs(o, path):
    ad = o.animation_data
    return [f for f in ad.action.fcurves if f.data_path == path] if ad and ad.action else []
def twins(n): return [O[x] for x in (n, n + '_SHW') if x in O]

# ---------- 1. S06 bookseller vs crate/basket (owner 0:05/0:10)
for o in twins('S06_bookseller'): o.location.y -= 0.40
O['W_basket'].location.x += 0.9
log('S06 bookseller y-0.40, W_basket x+0.9')

# ---------- 2. S10 printer clear of the press side (owner 0:14)
for o in twins('S10_printer'): o.location.x += 0.40
log('S10 printer x+0.40')

# ---------- 3. S09 lever: the printer's hand holds the handle and PULLS it down; the lever never moves by itself (owner 0:12)
lev = O['G_leverpivot']
for f in fcs(lev, 'rotation_euler'):
    while True:
        ks = [k for k in f.keyframe_points if k.co[0] > 589]
        if not ks: break
        f.keyframe_points.remove(ks[0])
    for k in f.keyframe_points: k.co[1] = -k.co[1]; k.handle_left[1] = -k.handle_left[1]; k.handle_right[1] = -k.handle_right[1]
lever = O['G_lever']
loc_pts = [Vector(c) for c in lever.bound_box]
tip_local = max(loc_pts, key=lambda v: (lever.matrix_world @ v).x)   # handle end = the far +x end at rest
for o in twins('S09_printer'): o.location.x += 0.10; o.location.y += 0.35
def rekey_hand(ch, side, frames, target_fn):
    """hand target h3<side> follows world target_fn(f); bezier handles b3/b3b follow on the shoulder->hand line"""
    for tw in ('', '_SHW'):
        h = O.get(f'{ch}_h3{side}{tw}'); b1 = O.get(f'{ch}_b3{side}{tw}'); b2 = O.get(f'{ch}_b3b{side}{tw}'); ap = O.get(f'{ch}_ap{side}{tw}')
        if not h: continue
        for f in frames:
            sc.frame_set(f)
            tw_ = target_fn(f)
            if tw_ is None: continue
            if tw == '_SHW':   # shadow twin copies the main rig in its own space
                tw_ = O[f'{ch}_SHW'].matrix_world @ (O[ch].matrix_world.inverted() @ tw_)
            pinv = h.parent.matrix_world.inverted(); hl = pinv @ tw_
            sh = pinv @ ap.matrix_world.translation if ap else hl
            h.location = hl; h.keyframe_insert('location', frame=f)
            for b, t in ((b1, 0.35), (b2, 0.7)):
                if b: b.location = sh.lerp(hl, t) + Vector((0, 0, -0.04)); b.keyframe_insert('location', frame=f)
sc.frame_set(560)
pr = 'S09_printer'
side = min((-1, 1), key=lambda s: ((O[f'{pr}_ap{s}'].matrix_world.translation) - (lever.matrix_world @ tip_local)).length)
def tip(f):
    return lever.matrix_world @ tip_local + Vector((0, -0.03, 0))
# hand rises to the handle 540-548, holds/pulls 548-588
def lever_target(f):
    if f < 540: return None
    t = tip(f)
    if f < 548:
        sc.frame_set(538); h0 = O[f'{pr}_h3{side}'].matrix_world.translation.copy(); sc.frame_set(f)
        u = (f - 540) / 8.0; u = u * u * (3 - 2 * u); return h0.lerp(t, u)
    return t
rekey_hand(pr, side, range(540, 590), lever_target)
log('S09 lever pulls DOWN, keys after 589 removed; printer moved (+0.10, +0.35); hand side', side, 'on the handle 548-588')

# ---------- 4. S11 postman walked backwards: mirror the walking character so he faces his travel direction (owner 0:17-0:18)
for o in twins('S11_postman_whole'):
    for f in fcs(o, 'scale'):
        if f.array_index == 0:
            for k in f.keyframe_points: k.co[1] = -abs(k.co[1]); k.handle_left[1] = -abs(k.handle_left[1]); k.handle_right[1] = -abs(k.handle_right[1])
    if not fcs(o, 'scale'): o.scale.x = -abs(o.scale.x)
log('S11 postman mirrored (faces +x travel)')

# ---------- 5. S12 family sits ON the sofa (front edge y 1.72, seat ~0.45); seated bodies keep their own outfit (owner 0:20)
for n in ('S12_grandma', 'S12_dad', 'S12_mum'):
    for o in twins(n): o.location.y = 1.70
log('S12 family roots y 1.40 -> 1.70 (sofa front edge)')
# table clamp: no hand (pen) below the coffee-table top inside its footprint (owner 0:22)
tab = O['N_coffeetable_table_topCoffeeTable_01']
bb = [tab.matrix_world @ Vector(c) for c in tab.bound_box]
tx0, tx1 = min(v.x for v in bb) - 0.05, max(v.x for v in bb) + 0.05; ty0, ty1 = min(v.y for v in bb) - 0.05, max(v.y for v in bb) + 0.05; tz = max(v.z for v in bb)
nclamp = 0
for n in ('S12_dad', 'S12_grandma', 'S12_mum'):
    for s in (-1, 1):
        h = O.get(f'{n}_h3{s}')
        if not h: continue
        def tgt(f, h=h):
            global nclamp
            p = h.matrix_world.translation.copy()
            if tx0 < p.x < tx1 and ty0 < p.y < ty1 and p.z < tz + 0.10: nclamp += 1; p.z = tz + 0.10; return p
            return p
        rekey_hand(n, s, range(771, 900, 2), tgt)
log('S12 hands clamped above the table top', round(tz, 3), 'keys', nclamp)
sc.frame_set(0)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('RVK7PATCH_OK', OUT, len(LOG))
