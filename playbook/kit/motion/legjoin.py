"""legjoin.py (track M, owner Dec 20 22:23Z on the legs before/after: "the legs are looking through the bottom of the tile ... not
acceptable" and "a little piece of the body sticking out from the bottom of their torso ... doesn't look connected to the leg").
Two per-frame checks with fixes, for every visible standing character (leg CARD shown; walkrig noodle legs are grounded by walkrig):
  FEET   the drawn soles (lowest opaque row of the leg card) must sit ON the surface below them (scene ray cast straight down from
         above each foot, own character/shadow/fx ignored): sunk > TOLF HW or floating > TOLF HW fails. Fix: key _whole z per frame so
         the soles rest on the highest surface under the feet (a step, a kerb, a rug), eased over EASE f where the ground changes.
  WALKFEET  walk legs (walkrig _wleg+-1F foot bars), EACH foot on its own surface: a planted foot (ankle still < .005 HW/f) must rest
         on the surface under it (sunk or floating > TOLF HW fails), a swinging foot must never be inside a surface (stairs, steps,
         kerbs: owner Dec 21 01:35Z). Fix: re-run walkrig (STAIRS=1, default) which lands each foot on the ground under it.
  STUB   the torso card's bottom must be the smooth bean outline: tabs hanging below it (leg-top stubs painted into the card art)
         read as a loose piece of body. Found per card image by a grey closing of the hem profile; a tab deeper than TOLS HW fails.
         Fix: redraw a smooth bean bottom (curve fitted to the hem outside the tabs, ink at its measured width) in the card image (packed copy; the library PNG is untouched).
  HIPS   each leg top must reach up into the torso (no gap between the bean and the leg).
  blender -b X.blend -P legjoin.py -- OUT.json [--shots S05,S06] [--fix OUT.blend]     env TOLF .02 TOLS .008 EASE 3
"""
import bpy, sys, os, re, json
import numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix')
E = os.environ.get; TOLF, TOLS, EASE = float(E('TOLF', .02)), float(E('TOLS', .008)), int(E('EASE', 3))
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
def img(o):
    for m in [sl.material for sl in o.material_slots]:
        if m and m.node_tree:
            for nd in m.node_tree.nodes:
                if nd.type == 'TEX_IMAGE' and nd.image: return nd.image
AL = {}
def alpha(o):
    im = img(o)
    if not im: return None
    if im.name not in AL:
        w, h = im.size; AL[im.name] = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 3] > .3
    return AL[im.name]
def card_xz(o, col, row, A):
    h, w = A.shape; bb = o.bound_box
    x0, x1 = min(v[0] for v in bb), max(v[0] for v in bb); z0, z1 = min(v[2] for v in bb), max(v[2] for v in bb)
    return Vector((x0 + (x1 - x0) * (col + .5) / w, 0, z0 + (z1 - z0) * (row + .5) / h))
def legs_info(bl):
    """local points: feet (lowest opaque pixel of each half) and leg tops (top opaque pixel of each leg stroke)"""
    A = alpha(bl); h, w = A.shape; out = {}
    for side, cols in (('L', range(0, w // 2)), ('R', range(w // 2, w))):
        sub = A[:, cols.start:cols.stop]; rr = np.where(sub.any(1))[0]
        if not len(rr): continue
        lo, hi = rr.min(), rr.max()
        cl = np.where(sub[lo])[0].mean() + cols.start; ch_ = np.where(sub[hi])[0].mean() + cols.start
        out[side] = dict(foot=card_xz(bl, cl, lo, A), top=card_xz(bl, ch_, hi, A))
    return out
def hem_profile(bt):
    """per column lowest opaque row of the torso card -> (local x, local z) list"""
    A = alpha(bt); h, w = A.shape; has = A.any(0); low = np.argmax(A, axis=0)
    return [card_xz(bt, c, low[c], A) for c in range(w) if has[c]]
def stub_profile(A, win=None):
    """hem = lowest opaque row per column (rows count up from the bottom). A smooth bean bottom survives a grey closing
    (max then min filter) of width win; a narrow tab hanging below it does not. prot = closed - hem (px)."""
    h, w = A.shape; has = A.any(0); low = np.where(has, np.argmax(A, axis=0), h).astype(np.int32)
    # window ~2x the widest leg tab; a wider window would cut the bean curve itself
    win = win or max(9, w // 20) | 1; k = win // 2
    pad = np.pad(low, k, mode='edge'); mx = np.array([pad[i:i + win].max() for i in range(w)])
    pad = np.pad(mx, k, mode='edge'); cl = np.array([pad[i:i + win].min() for i in range(w)])
    cl = np.where(has, np.minimum(cl, h), h); prot = np.where(has, cl - low, 0); cols = prot > 2
    spans = []; i = 0
    while i < w:
        if cols[i]:
            j = i
            while j + 1 < w and cols[j + 1]: j += 1
            spans.append((i, j)); i = j + 1
        else: i += 1
    return dict(low=low, closed=cl, prot=prot, cols=cols, spans=spans, n=len(spans))
def smooth_hem(P, st, A, pad=18, band=80):
    """P: h x w x 4 float pixels, rows from the bottom. Replace the hem over the tab region by a smooth curve fitted to the bean
    bottom outside it, redrawing the ink outline at its measured thickness; returns the columns changed."""
    h, w = A.shape; low = st['low']; has = A.any(0)
    x0 = max(0, st['spans'][0][0] - pad); x1 = min(w - 1, st['spans'][-1][1] + pad)
    ref = [x for x in range(w) if has[x] and not (x0 <= x <= x1)]
    base = min(low[x] for x in ref); fit = [x for x in ref if low[x] <= base + band]
    xc = (x0 + x1) / 2; X = np.array(fit) - xc; Y = low[fit].astype(float)
    cf = np.polyfit(X, Y, 4); yb = lambda x: int(round(np.polyval(cf, x - xc)))
    # ink = the colour at the very bottom of the fitted hem columns; a pixel is ink when close to it
    ink0 = np.median(np.array([P[low[x] + 2, x, :3] for x in fit]), 0); dark = (np.abs(P[:, :, :3] - ink0).sum(2) < .12) & A
    # ink thickness and colour from the fitted columns; fill colour per column from above its ink band
    th = int(np.median([np.argmin(dark[low[x]:low[x] + 40, x]) for x in fit])); ink = np.median(P[dark][:, :3], 0)
    for x in range(x0, x1 + 1):
        y = max(0, yb(x)); col = P[:, x]
        top = low[x] + np.argmin(dark[low[x]:low[x] + 60, x]) if A[low[x]:, x].any() else y     # top of the old ink band
        fy = min(h - 1, max(top, y + th) + 2); fill = col[fy, :3].copy()
        col[:y, 3] = 0
        col[y:y + th, :3] = ink; col[y:y + th, 3] = 1
        for r in range(y + th, top):
            col[r, :3] = fill; col[r, 3] = 1
    return x0, x1, th
STUBS = {}
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_btop')]
dg = None; res = {'faults': [], 'rows': {}}; zfix = {}
def ground_below(p, own):
    global dg
    dg = bpy.context.evaluated_depsgraph_get(); o = p + Vector((0, 0, .3)); best = None
    for _ in range(8):
        ok, loc, nrm, idx, ob, mw = sc.ray_cast(dg, o, Vector((0, 0, -1)))
        if not ok: break
        n = ob.name
        if nrm.z > .7 and not (n.startswith(own) or re.search(r'shadow|_SHW|^fx_|^CS_|dust|leaves|mote|glow|haze|light', n, re.I)):
            best = loc.z; break          # first upward-facing surface below knee height (door tops, lintels etc. are skipped)
        o = loc - Vector((0, 0, .001))
    return best
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cs = [c for c in chars if c.name.split('_')[0] == S]
    for c in cs:
        face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
        HW = face.dimensions.x * 810 / 1024 if face else .43; W = O[c.name + '_whole']; bt = O[c.name + '_btop']
        legc = [o for o in c.children_recursive if re.search(r'_body_blegs', o.name) and '_SHW' not in o.name and o.type == 'MESH']
        r = res['rows'].setdefault(c.name, dict(frames=0, feet_bad=0, feet_worst=0.0, hip_gap=None))
        # STUB: torso card art with tabs hanging below the bean's smooth bottom (owner 22:23Z "piece of the body sticking out")
        for o in [x for x in c.children_recursive if re.search(r'_btop(_q\w+|_y[+-]?\d+)?$', x.name) and x.type == 'MESH']:
            im = img(o)
            if not im or im.name in STUBS: continue
            A = alpha(o); STUBS[im.name] = st = stub_profile(A); st['A'] = A
            pr = st['prot'].max() if st['cols'].any() else 0
            hwpx = A.shape[1] * (HW / o.dimensions.x) if o.dimensions.x else A.shape[1] / 2
            if st['cols'].any() and pr / hwpx > TOLS:
                res['faults'].append(dict(kind='STUB', ch=c.name, val=round(pr / hwpx, 3), what='torso card %s has %d tab(s) hanging %.3f HW below the bean bottom (cols %s)' % (im.name, st['n'], pr / hwpx, st['spans'])))
        # HIPS gap: each leg top must reach up into the torso (no daylight between the bean and the leg)
        bl = O.get(c.name + '_body_blegs')
        if bl and alpha(bl) is not None and alpha(bt) is not None:
            sc.frame_set(f0); LI = legs_info(bl); HP = hem_profile(bt)
            if LI and HP:
                inv = bt.matrix_world.inverted(); gaps = []
                for sd, d in LI.items():
                    tw = bl.matrix_world @ d['top']; tl = inv @ tw
                    col = min(HP, key=lambda p: abs(p.x - tl.x)); gaps.append((sd, round((tw.z - (bt.matrix_world @ col).z) / HW, 3)))
                r['hip_gap'] = gaps
                if min(g for _, g in gaps) < 0:
                    res['faults'].append(dict(kind='HIPS', ch=c.name, val=min(g for _, g in gaps), what='leg top below the bean bottom (gap) %s' % gaps))
        # FEET per frame
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            if c.hide_render or not any(not o.hide_render for o in legc): continue
            vis = next((o for o in legc if not o.hide_render), None)
            if not vis or alpha(vis) is None: continue
            LI = legs_info(vis); r['frames'] += 1; errs = []
            for d in LI.values():
                fw = vis.matrix_world @ d['foot']; g = ground_below(fw, c.name)
                if g is not None: errs.append(fw.z - g)
            if not errs: continue
            sink = min(errs)            # most sunk foot (negative = below the surface)
            if abs(sink) / HW > TOLF:
                r['feet_bad'] += 1
                if abs(sink) > abs(r['feet_worst']): r['feet_worst'] = round(sink / HW, 3); r['feet_at'] = f
                zfix.setdefault(c.name, {})[f] = -sink
# WALKFEET: every walk-leg foot bar, each foot on its own surface
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    for fo in [o for o in O if re.match(S + r'_[^_]+_wleg[+-]1F(\.\d+)?$', o.name)]:
        cn = fo.name.rsplit('_wleg', 1)[0]; c = O.get(cn)
        face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None) if c else None
        HW = face.dimensions.x * 810 / 1024 if face else .43; rad = fo.data.bevel_depth * fo.matrix_world.to_scale().x
        r = res['rows'].setdefault(fo.name, dict(frames=0, planted_bad=0, swing_in=0, worst=0.0)); prev = None
        for f in range(f0, f1 + 1):
            sc.frame_set(f)
            if fo.hide_render: prev = None; continue
            pts = [fo.matrix_world @ Vector(p.co[:3]) for p in fo.data.splines[0].points]
            low = min(p.z for p in pts) - rad; mid = (pts[0] + pts[-1]) / 2
            g = ground_below(mid, cn)
            if g is None: prev = pts[0]; continue
            r['frames'] += 1; e = (low - g) / HW
            planted = prev is not None and (pts[0] - prev).length / HW < .005
            if planted and abs(e) > TOLF or (not planted and e < -TOLF):
                k = 'planted_bad' if planted else 'swing_in'; r[k] += 1
                if abs(e) > abs(r['worst']): r['worst'] = round(e, 3); r['at'] = f
            prev = pts[0]
        if r['planted_bad'] or r['swing_in']:
            res['faults'].append(dict(kind='WALKFEET', ch=fo.name, f=r.get('at'), val=r['worst'], what='foot %s by %.3f HW (planted off-surface %d f, swing inside a surface %d f) at f%s' % ('sunk' if r['worst'] < 0 else 'floating', abs(r['worst']), r['planted_bad'], r['swing_in'], r.get('at'))))
for k, r in res['rows'].items():
    if r.get('feet_bad'): res['faults'].append(dict(kind='FEET', ch=k, f=r.get('feet_at'), val=r['feet_worst'], what='soles %s by %.3f HW (%d frames)' % ('sunk' if r['feet_worst'] < 0 else 'floating', abs(r['feet_worst']), r['feet_bad'])))
kinds = {}
for x in res['faults']: kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
print('LEGJOIN %s %d characters | faults %s' % ('OK' if not kinds else 'FAIL', len(res['rows']), kinds))
for x in res['faults']: print('  ', x['kind'], x['ch'], x['what'])
json.dump(res, open(OUTJ, 'w'), indent=1, default=str)
if FIX and (zfix or any(st['cols'].any() for st in STUBS.values())):
    for nm, st in STUBS.items():
        if not st['cols'].any(): continue
        im = bpy.data.images[nm]; w, h = im.size; P = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)
        x0, x1, th = smooth_hem(P, st, st['A'])          # redraw a smooth bean bottom (ink th px) over the tab columns
        im.pixels[:] = P.ravel(); im.update(); im.pack(); AL.pop(nm, None)
        print('LEGJOIN_FIX stub tabs removed on %s: smooth bean bottom redrawn cols %d-%d (ink %d px)' % (nm, x0, x1, th))
    for cn, D in zfix.items():
        W = O[cn + '_whole']; sw = W.parent.matrix_world.to_scale().z if W.parent else 1.0
        if not W.animation_data: W.animation_data_create()
        A = W.animation_data.action or bpy.data.actions.new(W.name + 'Action'); W.animation_data.action = A
        fc = A.fcurves.find('location', index=2) or A.fcurves.new('location', index=2)
        fr = sorted(D); base = {f: fc.evaluate(f) if len(fc.keyframe_points) else W.location.z for f in range(fr[0] - EASE, fr[-1] + EASE + 1)}
        full = {}
        for f in fr:
            for k in range(-EASE, EASE + 1):
                g = f + k; w = 1.0 if g in D else 1 - abs(k) / (EASE + 1)
                if w > full.get(g, (0, 0))[0]: full[g] = (w, D.get(g, D[f]))
        for g, (w, dz) in sorted(full.items()):
            kp = fc.keyframe_points.insert(g, base.get(g, fc.evaluate(g)) + w * dz / sw, options={'REPLACE', 'FAST'}); kp.interpolation = 'LINEAR'
        fc.update(); print('LEGJOIN_FIX', cn, 'feet put on the ground in %d frames (max %.3f m)' % (len(D), max(abs(v) for v in D.values())))
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('LEGJOIN_FIX_OK', FIX)
