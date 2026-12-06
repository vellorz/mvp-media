# campatch4: re-key shot cameras on a BUILT blend with the v4 framing rule (same maths as rbr/v4_frame.frame_keys), then save.
# blender -b IN.blend -P campatch4.py -- OUT.blend
import bpy, sys, math, json
OUT = sys.argv[sys.argv.index('--') + 1]
sc = bpy.context.scene
def _pt(p):
    o = bpy.data.objects[p] if isinstance(p, str) else p
    v = o.matrix_world.translation if o.type != 'EMPTY' or o.parent else o.location
    return (v.x, v.y, v.z)
def frame_keys(keys, lens=30, frac=0.45, H=1.4, zc=1.05, zt=0.72, dz=None, ymin=None):
    out = []
    for k in keys:
        f, az, sc_, subj = k[:4]; ps = [_pt(p) for p in subj]
        xs = [p[0] for p in ps]; ys = [p[1] for p in ps]; zb = min(p[2] for p in ps)
        cx = (min(xs) + max(xs)) / 2; cy = (min(ys) + max(ys)) / 2; wd = max(xs) - min(xs) + 0.7
        FH = max(H / frac, wd * 16 / 9 / 0.8); d = FH * lens / 36 * sc_; a = math.radians(az); zo = zb if dz is None else dz
        cam_ = (cx + d * math.sin(a), cy - d * math.cos(a), zo + zc); tgt_ = (cx, cy, zo + zt); ln = lens
        if ymin is not None and cam_[1] < ymin:
            k_ = (cy - ymin) / max(0.3, cy - cam_[1]); cam_ = (cx + (cam_[0] - cx) * k_, ymin, cam_[2]); ln = lens * k_
        out.append((f, cam_, tgt_, ln))
    return out
def rekey(n, keys):
    co = bpy.data.objects['cam_' + n]; tg = bpy.data.objects['tgt_' + n]
    for o in (co, tg):
        if o.animation_data and o.animation_data.action:
            for fc in list(o.animation_data.action.fcurves):
                if fc.data_path == 'location': o.animation_data.action.fcurves.remove(fc)
    cd = co.data
    if cd.animation_data and cd.animation_data.action:
        for fc in list(cd.animation_data.action.fcurves):
            if fc.data_path == 'lens': cd.animation_data.action.fcurves.remove(fc)
    for f, l, t, ln in keys:
        co.location = l; co.keyframe_insert('location', frame=f); tg.location = t; tg.keyframe_insert('location', frame=f)
        cd.lens = ln; cd.keyframe_insert('lens', frame=f)
    print('CAMPATCH', n, [(k[0], tuple(round(v, 2) for v in k[1]), round(k[3], 1)) for k in keys], flush=True)
P = {}
# S07: the fisherman alone for his whole line (the crowd pull-back left everyone at 0.15-0.25 of the frame; the quay laugh stays in the mix)
_fm = ['S07_fisherman']
P['S07'] = frame_keys([(360, -12, 1.15, _fm), (400, -4, 1.0, _fm), (440, 6, 0.92, _fm), (495, -2, 0.85, _fm), (501, -2, 0.85, _fm)], frac=0.5, zc=1.05, zt=0.75)
# S16 "It worked. Year after year,": the bookseller at his till (1009-1034), then a push onto the year calendar flipping 1946-1963
# (the old path flew the lens through the walking customer at 1041)
_b = bpy.data.objects['S16_bookseller'].location; _c = bpy.data.objects['A_cal1946'].location
P['S16'] = frame_keys([(1009, -10, 1.05, ['S16_bookseller']), (1032, -2, 0.92, ['S16_bookseller'])], frac=0.5, ymin=-2.7) + \
    [(1042, (_c.x + 0.35, -1.8, 1.95), (_c.x, _c.y, _c.z), 60.0), (1073, (_c.x + 0.25, -1.2, 2.05), (_c.x, _c.y, _c.z), 55.0)]   # v4b: lens kept 1.5 m+ from the walking customer
# S27 payoff "Not bad for homework": the old fisherman AND the whole poster in one frame (the poster-only end left him out: probe size 0)
_f = bpy.data.objects['S27_fisherman'].location; _p = bpy.data.objects['M_poster'].location; _cx = 0.62 * _p.x + 0.38 * _f.x   # lens inside the shop window (outside, the facade framed them at 0.1)
P['S27'] = [(1666, (_cx, -0.3, 1.3), (_cx, 1.75, 1.12), 22.0), (1730, (_cx, -0.05, 1.25), (_cx, 1.75, 1.12), 22.0), (1786, (_cx, 0.1, 1.22), (_cx, 1.75, 1.12), 22.0)]
for n, k in P.items(): rekey(n, k)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('CAMPATCH_OK', OUT)
