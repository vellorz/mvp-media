"""shouldergap.py (track M, owner Dec 19 23:29Z, "really important": arms must look connected to the bodies in every pose,
view and turn step). Per frame and per visible arm, finds where the arm starts (the shoulder end of the noodle arm _n3+-1,
which is hooked to _ap+-1, or the _ap origin for FK arm cards) and asks: seen from the shot camera, does that point sit on
the painted torso? The camera ray through the shoulder point is cut with the visible torso card plane(s) (_btop*, _body),
mapped to the card's pixels, and the gap is the distance to the nearest opaque torso pixel (alpha > .5), in HW.
  GAP      shoulder point is not at least the Rick inset inside the painted torso (max of INSET HW and FRACS x the torso width
           on that row, by view: front .12 / 3/4 .21 / side .46, M-A3b) - shortfall > TOL HW in that frame    FAIL (any frame)
           (owner Dec 20 23:12Z: roots sitting ON the outline of a turned torso still read as not connected)
  NOTORSO  an arm is visible while no torso card is visible                                          FAIL
  JUMP     shoulder point moves on the torso card by > JMP HW in 1 f while the torso card stays    warn (arm root pop)
Fix mode moves _ap (location, parent space) so the shoulder lands INSET HW inside the nearest torso edge, keyed per frame
and eased over EASE frames on either side, so arms read as attached in every turn step. Run after turn passes, before
bodyfix/snapsoften (those move _whole/_lean/_h3, which the arms follow).
  blender -b X.blend -P shouldergap.py -- OUT.json [--shots S04,S11] [--fix OUT.blend]     env TOL .03 INSET .08 (Rick M-A3 median inset .08 HW, 45 frames 9 videos) JMP .25
"""
import bpy, sys, os, re, json, math
import numpy as np
from mathutils import Vector, kdtree
from bpy_extras.object_utils import world_to_camera_view
a = sys.argv[sys.argv.index('--') + 1:]
OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix')
E = os.environ.get; TOL, INSET, JMP, EASE = float(E('TOL', .03)), float(E('INSET', .08)), float(E('JMP', .25)), int(E('EASE', 2))
FRACS = [float(x) for x in E('FRACS', '0,0,.46').split(',')]   # front and 3/4: only INSET HW inside the outline (T010: roots at .47-.49 of the width); side .46
O = bpy.data.objects; sc = bpy.context.scene
shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else sc.get('shots')
shots = {s['id'] if isinstance(s, dict) else s[0]: s for s in shots} if isinstance(shots, list) else dict(shots)
def srange(s):
    v = shots[s]
    if isinstance(v, dict): return int(v.get('start', v.get('f0', 0))), int(v.get('end', v.get('f1', 0)))
    return int(v[0]), int(v[1])
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_ap1')]
def shot_of(n): return n.split('_')[0]
TORSO = re.compile(r'_(btop|body)(_q\w+|_y[+-]?\d+)?$')  # track C turn twins _btop_y+NNN
MASK = {}
def mask(img):
    if img.name in MASK: return MASK[img.name]
    w, h = img.size; px = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 3] > .5
    edge = px & ~(np.roll(px, 1, 0) & np.roll(px, -1, 0) & np.roll(px, 1, 1) & np.roll(px, -1, 1))
    ys, xs = np.nonzero(edge); kd = kdtree.KDTree(max(1, len(xs)))
    for i, (x, y) in enumerate(zip(xs, ys)): kd.insert((float(x), float(y), 0.0), i)
    kd.balance(); MASK[img.name] = (px, kd, w, h); return MASK[img.name]
def card_img(o):
    for m in [sl.material for sl in o.material_slots]:
        if m and m.node_tree:
            for nd in m.node_tree.nodes:
                if nd.type == 'TEX_IMAGE' and nd.image: return nd.image
def hw_of(ch):
    for o in ch.children_recursive:
        if '_d_' in o.name and o.type == 'MESH': return o.dimensions.x * 810 / 1024
    return .3
def shoulder(ch, sd):
    """Visible arm(s) on side sd and the world point where each starts."""
    out = []
    n = O.get(ch.name + '_n3' + sd)
    if n and not n.hide_render and n.modifiers:
        hk = next((m for m in n.modifiers if m.type == 'HOOK' and 0 in list(m.vertex_indices)), None)
        if hk and hk.object:
            co = n.data.splines[0].points[0].co.xyz
            out.append(('noodle', hk.object.matrix_world @ hk.matrix_inverse @ co))
    ap = O.get(ch.name + '_ap' + sd)
    if ap and any(not c.hide_render for c in ap.children if c.type in ('MESH', 'CURVE')):
        out.append(('fk', ap.matrix_world.translation.copy()))
    return out
def on_card(cam, card, p, HW, sd='1'):
    """gap in HW from p (seen from cam) to the painted part of the card; also the card-local point and nearest-edge point."""
    co = cam.matrix_world.translation; mi = card.matrix_world.inverted()
    lo, ld = mi @ co, (mi @ p) - (mi @ co)
    if abs(ld.y) < 1e-9: return None
    t = -lo.y / ld.y; q = lo + ld * t                       # card-local point on plane y=0
    vs = [v.co for v in card.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
    img = card_img(card)
    if not img: return None
    px, kd, w, h = mask(img)
    u, v = (q.x - x0) / (x1 - x0), (q.z - z0) / (z1 - z0); X, Y = u * w, v * h
    sx = (x1 - x0) / w * card.matrix_world.to_scale().x      # local units per pixel (world)
    inside = 0 <= int(X) < w and 0 <= int(Y) < h and px[int(Y), int(X)]
    (ex, ey, _), _, dpx = kd.find((X, Y, 0.0))
    # how deep inside the painted torso the root sits, along its row; Rick's roots sit well inside (M-A3b: .12 / .21 / .46 of the
    # body width from the edge in front / 3/4 / side views; M-A3 median .08 HW), so a root ON the outline reads as stuck on
    row = int(min(h - 1, max(0, Y if inside else ey)))
    cols = np.nonzero(px[row])[0]
    xr = X if inside else ex
    runs = np.split(cols, np.nonzero(np.diff(cols) > 1)[0] + 1) if len(cols) else []
    run = min(runs, key=lambda r_: 0 if r_[0] <= xr <= r_[-1] else min(abs(r_[0] - xr), abs(r_[-1] - xr))) if runs else None
    m_ = re.search(r'_y([+-]?\d+)', card.name); yaw = abs(int(m_.group(1))) if m_ else (40 if '_q' in card.name else 0)
    frac = FRACS[0] if yaw < 22 else FRACS[1] if yaw <= 55 else FRACS[2]
    y_ = int(m_.group(1)) if m_ else 0; ins = INSET
    if 22 <= abs(y_) <= 105 and sd == ('1' if y_ > 0 else '-1') or abs(y_) > 105: frac, ins = .0, .0   # T010: the FAR arm starts at the shoulder edge, behind the body
    if run is not None and len(run):
        L, R = float(run[0]), float(run[-1]); wid = R - L
        need = min(max(ins * HW / abs(sx), frac * wid), wid / 2)
        depth = min(X - L, R - X) if inside else -dpx
        side = L if abs(xr - L) <= abs(xr - R) else R
        tx = side + need if side == L else side - need; ty = row
    else:
        need, depth, tx, ty = ins * HW / abs(sx), -dpx, ex, ey
    gap = max(0.0, need - depth) * abs(sx) / HW         # 0 = root at least the Rick inset inside the outline
    tl = Vector((x0 + tx / w * (x1 - x0), 0, z0 + ty / h * (z1 - z0)))
    return gap, q, tl, t
res = {'tol': TOL, 'faults': [], 'per': {}}
fixes = {}
for s in sorted(shots):
    if SHOTS and s not in SHOTS: continue
    f0, f1 = srange(s); cam = O.get('cam_' + s) or sc.camera
    cs = [c for c in chars if shot_of(c.name) == s]
    if not cs or not cam: continue
    HWs = {c.name: hw_of(c) for c in cs}; last = {}
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for c in cs:
            if c.hide_render or not O[c.name + '_whole']: continue
            torso = [o for o in c.children_recursive if o.type == 'MESH' and TORSO.search(o.name) and not o.hide_render and '_SHW' not in o.name]
            for sd in ('-1', '1'):
                for kind, p in shoulder(c, sd):
                    key = '%s%s' % (c.name, sd); r = res['per'].setdefault(key, dict(frames=0, gapframes=0, maxgap=0, worst=None, jumps=0))
                    r['frames'] += 1
                    if not torso:
                        res['faults'].append(dict(kind='NOTORSO', ch=c.name, side=sd, f=f)); continue
                    best = None
                    for card in torso:
                        g = on_card(cam, card, p, HWs[c.name], sd)
                        if g and (best is None or g[0] < best[0][0]): best = (g, card)
                    if not best: continue
                    (gap, q, tl, t), card = best
                    if key in last and last[key][0] == card.name and (q - last[key][1]).length / HWs[c.name] > JMP: r['jumps'] += 1
                    last[key] = (card.name, q)
                    if gap > TOL:
                        r['gapframes'] += 1
                        if gap > r['maxgap']: r['maxgap'], r['worst'] = round(gap, 3), f
                        if FIX:
                            # world target: the card-local target, pushed back along the camera ray to the shoulder's depth
                            camp = cam.matrix_world.translation; tw = card.matrix_world @ tl
                            dep = (p - camp).length / max(1e-6, (card.matrix_world @ q - camp).length)
                            fixes.setdefault((c.name, sd), {})[f] = camp + (tw - camp) * dep - p
for k, r in res['per'].items():
    if r['gapframes']: res['faults'].append(dict(kind='GAP', ch=k[:-2] if k.endswith('-1') else k[:-1], side=k[-2:] if k.endswith('-1') else k[-1:], f=r['worst'], val=r['maxgap'], n=r['gapframes'], what='arm root off the torso by %.3f HW (%d frames)' % (r['maxgap'], r['gapframes'])))
kinds = {}
for x in res['faults']: kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
n = len(res['per']); bad = sum(1 for r in res['per'].values() if r['gapframes'])
print('SHOULDERGAP %s %d/%d arm tracks attached in every frame | faults %s' % ('OK' if not kinds else 'FAIL', n - bad, n, kinds))
for x in sorted((x for x in res['faults'] if x['kind'] == 'GAP'), key=lambda x: -x['val'])[:12]: print('  GAP', x['ch'], x['side'], 'f%d' % x['f'], x['what'])
if FIX and fixes:
    nk = 0; plan = {}                                         # one scene update per frame for all arms
    for (cn, sd), D in fixes.items():
        full = {}
        for f in sorted(D):                                    # ease in/out around each corrected run
            for k in range(-EASE, EASE + 1):
                g = f + k; w = 1.0 if g in D else 1 - abs(k) / (EASE + 1)
                if w > full.get(g, (0, None))[0]: full[g] = (w, D.get(g, D[f]))
        for g, (w, d) in full.items(): plan.setdefault(g, []).append((O[cn + '_ap' + sd], d * w))
    keys = []
    for g in sorted(plan):
        sc.frame_set(g)
        for ap, d in plan[g]:
            pm = ap.parent.matrix_world @ ap.matrix_parent_inverse
            keys.append((ap, g, pm.inverted() @ (ap.matrix_world.translation + d)))
    for ap, g, loc in keys:
        if not ap.animation_data: ap.animation_data_create()
        A = ap.animation_data.action or bpy.data.actions.new(ap.name + 'Action'); ap.animation_data.action = A
        for i in range(3):
            fc = A.fcurves.find('location', index=i) or A.fcurves.new('location', index=i)
            kp = fc.keyframe_points.insert(g, loc[i], options={'REPLACE', 'FAST'}); kp.interpolation = 'LINEAR'
        nk += 1
    for ap in {k[0] for k in keys}:
        for fc in ap.animation_data.action.fcurves: fc.update()
    print('SHOULDERFIX keyed %d arm-frames on %d arms' % (nk, len(fixes)))
    sc['shouldergap'] = json.dumps({k: len(v) for k, v in [('%s%s' % kk, vv) for kk, vv in fixes.items()]})
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('SHOULDERFIX_OK', FIX)
json.dump(res, open(OUTJ, 'w'), indent=1)
