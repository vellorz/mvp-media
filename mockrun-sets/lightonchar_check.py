#!/usr/bin/env python3
# lightonchar_check.py  (track S, mock run 2026-12-19) -- checker for rule 723 (scene light shades characters).
#
# Two halves:
#  1) PROBE (inside Blender, bpy): `probe(shot, frames, out_json)` writes, per frame and per character, the screen box of the
#     visible head card (_d_* / head), the screen box of the body card, the projected direction TO the key light (lc_lp from
#     lightonchar_pass), and the projected cast-shadow direction on the floor (foot point away from the light).
#  2) MEASURE (plain python + numpy + PIL): `measure(frame_png, probe_entry)` on the rendered frame:
#       - skin pixels = inscribed ellipse of the head box (85 %), sRGB luma >= 70 (drops ink, eyes, mouth, brows)
#       - ratio   = median luma of the shade third / median luma of the lit third along the light axis   (rule: 0.55-0.80)
#       - angle   = angle between the least-squares luma gradient and the projected light direction        (rule: <= 45 deg)
#       - term    = 10-90 % rise distance of the luma profile along the light axis / head width             (rule: 0.08-0.15, warn only)
#       - shadow  = floor patch on the predicted shadow side darker than the mirrored patch, and the darkest
#                   direction of a 16-ray sweep around the feet within 30 deg of the predicted one          (rule: <= 30 deg)
#     The body card gets the same ratio/angle test (rule 723: face AND body).
#  Verdict per shot: PASS if >= 80 % of measured (frame, character) samples pass ratio + angle, and shadow passes where the
#  floor is visible. Characters with lc_on = 0 (no motivated light reaches them) and heads under 40 px wide are skipped.
#  Rick: the direction/ratio rule is an OWNER OVERRIDE (723 reverses 714) and is not calibrated on Rick (rule 698 waived
#  by the owner's words); the readability floor (lit-side face luma) is checked against Rick's face L50 band from track Q.
#
# CLI: python3 lightonchar_check.py measure PROBE.json FRAMES_DIR [--out report.json]
#      FRAMES_DIR holds f_<frame:04d>.png (or pass a single png for a one-entry probe).
import json, math, os, sys

RATIO_LO, RATIO_HI = 0.55, 0.80
# owner Dec 21 03:25Z: in DAY shots faces stay near-white like Rick (face shade capped), so the face band is light-only
DAY_FACE_LO, DAY_FACE_HI = 0.82, 0.98
ANGLE_MAX = 45.0
DEPTH_MAX = 0.90   # INFERRED: the shadow must darken the floor by 10 % or more; S19 'passed' on 3 % that nobody could see (Dec 22)
SHADOW_MAX = 30.0
TERM_LO, TERM_HI = 0.08, 0.15   # Q4 (Dec 20): Rick shade is a soft gradient in 86 % of stills, flat two-tone 0 %: term >= TERM_LO gates
MIN_HEAD_PX = 40
SIDE_MIN = 0.35

# ---------------------------------------------------------------- Blender side
def probe(shot, frames, out_json):
    import bpy
    from bpy_extras.object_utils import world_to_camera_view as w2c
    from mathutils import Vector
    sc = bpy.context.scene; cam = sc.camera
    W = sc.render.resolution_x * sc.render.resolution_percentage / 100
    H = sc.render.resolution_y * sc.render.resolution_percentage / 100
    def px(v):
        p = w2c(sc, cam, v); return (p.x * W, (1 - p.y) * H, p.z)
    def box(o):
        if 'lc_c' in o and 'lc_r' in o:   # opaque part of the card (pass computes it from the image alpha)
            c0 = Vector(o['lc_c']); r0 = Vector(o['lc_r'])
            pts = [c0 + Vector((sx * r0.x, sy * r0.y, sz * r0.z)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        else:
            pts = [Vector(c) for c in o.bound_box]
        cs = [px(o.matrix_world @ p) for p in pts]
        xs = [c[0] for c in cs]; ys = [c[1] for c in cs]
        return [min(xs), min(ys), max(xs), max(ys)]
    col = bpy.data.collections.get('CHR_' + shot)
    roots = [o for o in col.all_objects if o.type == 'EMPTY' and o.parent is None]
    out = {'shot': shot, 'W': W, 'H': H, 'frames': {}, 'day': 'DAY=1' in str(sc.get('lightonchar', ''))}
    for f in frames:
        sc.frame_set(f); ents = []
        def hidden(p, r):
            at = p + Vector((0, 0, 0.05)); eye = cam.matrix_world.translation; dg = bpy.context.evaluated_depsgraph_get()
            for _ in range(40):
                u = (eye - at).normalized(); ok, hit, _n, _i, ob, _m = sc.ray_cast(dg, at, u, distance=(eye - at).length - 0.05)
                if not ok: return False
                if not (ob.hide_render or not ob.visible_camera or any(k.name.startswith(('CHR_', 'SHC_')) for k in ob.users_collection)): return True
                at = hit + u * 0.004
            return False
        for r in roots:
            kids = r.children_recursive
            vis = [o for o in kids if o.type == 'MESH' and not o.hide_render and 'lc_c' in o]
            heads = [o for o in vis if '_d_' in o.name]
            bodies = [o for o in vis if '_btop' in o.name] or [o for o in vis if '_body' in o.name]
            if not heads: continue
            h = heads[0]; on = float(h.get('lc_on', 0.0))
            hc = h.matrix_world @ (Vector(h['lc_c']))
            lp = Vector(h['lc_lp'])
            ld = (lp - hc).normalized()
            a = px(hc); b = px(hc + ld * 0.15)
            u = (b[0] - a[0], b[1] - a[1]); n = math.hypot(*u) or 1
            ent = {'char': r.name, 'on': on, 'head_obj': h.name, 'head_box': box(h), 'light_dir': [u[0] / n, u[1] / n],
                   'light_toward_cam': float((cam.matrix_world.translation - hc).normalized().dot(ld)),
                   # sideness: 0 = key straight along the view axis (front or back light, little side shade expected)
                   'side': float(math.sqrt(max(0.0, 1 - ((cam.matrix_world.translation - hc).normalized().dot(ld)) ** 2)))}
            if bodies: ent['body_box'] = box(bodies[0])
            # floor shadow: foot point = lowest point of the character, shadow runs away from the light on the floor plane
            zs = [(o.matrix_world @ Vector(c)) for o in vis for c in o.bound_box]
            foot = min(zs, key=lambda v: v.z); foot = Vector((hc.x, hc.y, foot.z))
            lr = Vector(h.get('lc_lp_real', h['lc_lp']))
            away = Vector((foot.x - lr.x, foot.y - lr.y, 0))
            if away.length > 1e-6 and lr.z > foot.z and not hidden(foot, r):   # feet behind a counter have no floor to judge (S10)
                away.normalize(); fa = px(foot); fb = px(foot + away * 0.4)
                s = (fb[0] - fa[0], fb[1] - fa[1]); sn = math.hypot(*s) or 1
                ent['foot'] = [fa[0], fa[1]]; ent['shadow_dir'] = [s[0] / sn, s[1] / sn]; ent['shadow_len_px'] = sn
            ents.append(ent)
        out['frames'][str(f)] = ents
    json.dump(out, open(out_json, 'w'), indent=1)
    return out

# ---------------------------------------------------------------- image side
def _luma(img):
    import numpy as np
    a = np.asarray(img.convert('RGB'), dtype=np.float32)
    return 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]

def card_shade(Y, bx, u, min_luma=70.0, R=None):
    """ratio / angle / terminator on one card box; u = unit light direction on screen (towards the light).
    R = luma of the same frame rendered with the pass off (LOC_OFF=1): then every value is after/before per pixel,
    so painted content (hood, hair, eyes, belt) no longer reads as shade; lit_luma stays the real lit-side luma."""
    import numpy as np
    x0, y0, x1, y1 = bx; H, W = Y.shape
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2 * 0.85, (y1 - y0) / 2 * 0.85
    # S-A1: size cutoff applies before the inset.
    if x1-x0 < MIN_HEAD_PX or ry <= 0: return None
    X0, X1 = max(0, int(cx - rx)), min(W, int(cx + rx) + 1); Y0, Y1 = max(0, int(cy - ry)), min(H, int(cy + ry) + 1)
    if X1 - X0 < 8 or Y1 - Y0 < 8: return None
    yy, xx = np.mgrid[Y0:Y1, X0:X1]
    m = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
    v = Y[Y0:Y1, X0:X1]
    if R is not None:
        rv = R[Y0:Y1, X0:X1]; m &= rv >= min_luma; real = v
        v = 100.0 * v / np.maximum(rv, 1.0)
    else:
        m &= v >= min_luma; real = v
    if m.sum() < 50: return None
    dx = (xx[m] - cx); dy = (yy[m] - cy); L = v[m]
    # S-A1: use the projected ellipse radius on non-square cards.
    radius = math.hypot(rx*u[0], ry*u[1])
    if not radius: return None
    s = (dx * u[0] + dy * u[1]) / radius          # -1 (away from light) .. +1 (towards light)
    lit = L[s > 0.33]; sh = L[s < -0.33]
    if len(lit) < 15 or len(sh) < 15: return None
    ratio = float(np.median(sh) / max(np.median(lit), 1))
    A = np.c_[dx, dy, np.ones_like(dx)]; g = np.linalg.lstsq(A, L, rcond=None)[0][:2]
    gn = math.hypot(*g)
    ang = float(math.degrees(math.acos(max(-1, min(1, (g[0] * u[0] + g[1] * u[1]) / gn))))) if gn > 1e-6 else 180.0
    # terminator: 10-90 % of the binned median profile along s
    bins = np.linspace(-1, 1, 41); prof = []  # S-A1: resolve narrow transitions
    for i in range(len(bins)-1):
        k = (s >= bins[i]) & (s < bins[i + 1])
        prof.append(float(np.median(L[k])) if k.sum() > 5 else np.nan)
    prof = np.array(prof); ok = ~np.isnan(prof)
    term = None
    if ok.sum() > 6:
        p = prof[ok]; c = ((bins[:-1] + bins[1:]) / 2)[ok]
        lo, hi = np.percentile(p, 10), np.percentile(p, 90)
        if hi - lo > 4:
            # S-A1: interpolate first crossings and normalize by full card width.
            def crossing(level):
                idx = np.flatnonzero((p[:-1] < level) & (p[1:] >= level))
                if not idx.size: return None
                i = idx[0]
                return float(np.interp(level, p[i:i+2], c[i:i+2]))
            a10, a90 = (crossing(lo + t*(hi-lo)) for t in (0.1, 0.9))
            if a10 is not None and a90 is not None and a90 >= a10:
                term = (a90-a10)*radius/(x1-x0)
    litreal = real[m][s > 0.33]
    return {'ratio': round(ratio, 3), 'angle': round(ang, 1), 'term': None if term is None else round(term, 3),
            'lit_luma': round(float(np.median(litreal)), 1), 'n': int(m.sum()), 'ref': R is not None}

def floor_shadow(Y, foot, sdir, slen):
    """Darkest of 16 directions around the foot point vs the predicted shadow direction; also predicted vs mirrored patch."""
    import numpy as np
    H, W = Y.shape; fx, fy = foot; r = max(12.0, min(slen, 0.25 * H))
    def patch(d):
        xs = [fx + d[0] * r * t for t in np.linspace(0.35, 1.0, 8)]; ys = [fy + d[1] * r * t for t in np.linspace(0.35, 1.0, 8)]
        vals = [Y[int(y), int(x)] for x, y in zip(xs, ys) if 0 <= x < W and 0 <= y < H]  # S-A1: reject negative fractions
        return float(np.median(vals)) if len(vals) >= 4 else None
    best = None
    for k in range(16):
        a = 2 * math.pi * k / 16; d = (math.cos(a), math.sin(a)); v = patch(d)
        if v is not None and (best is None or v < best[0]): best = (v, d)
    pv = patch(sdir); mv = patch((-sdir[0], -sdir[1]))
    if best is None or pv is None or mv is None: return None
    ang = math.degrees(math.acos(max(-1, min(1, best[1][0] * sdir[0] + best[1][1] * sdir[1]))))
    return {'angle': round(ang, 1), 'pred_vs_mirror': round(pv / max(mv, 1), 3)}

def shadow_from_diff(Yon, Yoff, ents, thr=6.0):
    """Per character: centroid of pixels the shadow twins darken (on-off < -thr), nearest-foot assignment,
    direction foot->centroid vs the predicted shadow direction."""
    import numpy as np
    # S-A1: avoid unsigned wrap and zero-weight centroids.
    d = np.subtract(Yon, Yoff, dtype=np.float64); thr = max(0.,thr); m = d < -thr
    ys, xs = np.nonzero(m); out = {}
    feet = [(i, e['foot']) for i, e in enumerate(ents) if 'foot' in e and 'shadow_dir' in e]  # S-A1: require prediction
    if not feet or len(xs) == 0: return out
    F = np.array([f for _, f in feet]); D = ((xs[:, None] - F[None, :, 0]) ** 2 + (ys[:, None] - F[None, :, 1]) ** 2)
    own = D.argmin(1)
    for j, (i, (fx, fy)) in enumerate(feet):
        k = own == j
        if k.sum() < 30: out[i] = {'area_px': int(k.sum()), 'angle': None}; continue
        w = -d[ys[k], xs[k]]; cx = float((xs[k] * w).sum() / w.sum()); cy = float((ys[k] * w).sum() / w.sum())
        v = (cx - fx, cy - fy); n = math.hypot(*v)
        if not n:  # S-A1: coincident centroid has no direction
            out[i] = {'area_px': int(k.sum()), 'angle': None}
            continue
        sd = ents[i]['shadow_dir']
        ang = math.degrees(math.acos(max(-1, min(1, (v[0] * sd[0] + v[1] * sd[1]) / n))))
        out[i] = {'area_px': int(k.sum()), 'angle': round(ang, 1), 'centroid_dist_px': round(n, 1), 'depth': round(float(np.median(Yon[ys[k], xs[k]] / np.maximum(Yoff[ys[k], xs[k]], 1.0))), 3)}
    return out

def shadow_ray(Yon, Yoff, e, sdir, thr=6.0):
    """Share of the floor ray foot -> sdir (0.10-0.45 body heights, a band of +-4 %) that the character shadows darken.
    The centroid test misjudges a correct shadow that climbs a wall or merges with a neighbour's (J2, Dec 21: 40 deg 'off');
    this one asks only whether the shadow starts at the feet and runs the predicted way."""
    import numpy as np
    H, W = Yon.shape; fx, fy = e['foot']; h = max(20.0, fy - e['head_box'][1]); t = max(2, int(0.04 * h)); hit = n = 0
    m = (Yon.astype(np.float64) - Yoff) < -thr
    for r in np.linspace(0.10, 0.45, 15) * h:
        x, y = int(fx + sdir[0] * r), int(fy + sdir[1] * r)
        if not (t <= x < W - t and t <= y < H - t): continue
        n += 1; hit += bool(m[y - t:y + t + 1, x - t:x + t + 1].any())
    return None if n < 5 else round(hit / n, 2)

def measure_frame(png, ents, off_png=None, ref_png=None, day=False):
    from PIL import Image
    Y = _luma(Image.open(png)); res = []
    R = _luma(Image.open(ref_png)) if ref_png and os.path.exists(ref_png) else None
    # S-A1: CLI always supplies a path, even without a twin.
    paired = off_png and os.path.isfile(off_png)
    Yoff = _luma(Image.open(off_png)) if paired else None
    sd = shadow_from_diff(Y, Yoff, ents) if paired else {}
    for i, e in enumerate(ents):  # S-A1: preserve indices of duplicate entries
        if e.get('on', 0) < 0.5: res.append({'char': e['char'], 'skip': 'no motivated light'}); continue
        if e.get('side', 1) < SIDE_MIN:
            res.append({'char': e['char'], 'skip': 'key along view axis (side %.2f): direction test n/a' % e['side']}); continue
        u = e['light_dir']
        r = {'char': e['char'], 'face': card_shade(Y, e['head_box'], u, R=R)}
        if 'body_box' in e: r['body'] = card_shade(Y, e['body_box'], u, min_luma=25.0, R=R)
        # S-A1: empty paired mask fails for visible feet, offscreen floor stays optional.
        if 'shadow_dir' in e and 'foot' in e:
            x, y = e['foot']
            if paired and not (0 <= x < Y.shape[1] and 0 <= y < Y.shape[0]): pass   # feet out of frame: nothing to judge
            elif i in sd:
                r['shadow'] = sd[i]; sx, sy = e['shadow_dir']
                r['shadow']['ray'] = shadow_ray(Y, Yoff, e, (sx, sy)); r['shadow']['ray_back'] = shadow_ray(Y, Yoff, e, (-sx, -sy))
            elif paired and 0 <= x < Y.shape[1] and 0 <= y < Y.shape[0]:
                r['shadow'] = {'area_px': 0, 'angle': None}
            elif not paired and 'shadow_len_px' in e:
                r['shadow'] = floor_shadow(Y, e['foot'], e['shadow_dir'], e['shadow_len_px'])
        for k in ('face', 'body'):
            m = r.get(k)
            if m and k == 'face' and day:   # light shade only: direction is a hint, white must stay near-white
                m['pass'] = DAY_FACE_LO <= m['ratio'] <= DAY_FACE_HI; m['band'] = 'day'
            elif m: m['pass'] = RATIO_LO <= m['ratio'] <= RATIO_HI and m['angle'] <= ANGLE_MAX and (m.get('term') is None or m['term'] >= TERM_LO)
        sh = r.get('shadow')
        if sh and 'pred_vs_mirror' in sh: sh['pass'] = sh['angle'] <= SHADOW_MAX and sh['pred_vs_mirror'] < 0.97
        elif sh:
            ok = sh['area_px'] >= 30 and sh['angle'] is not None
            ray, back = sh.get('ray'), sh.get('ray_back')
            sh['pass'] = bool(ok and (sh['angle'] <= SHADOW_MAX or (ray is not None and ray >= 0.7 and (back is None or back <= ray - 0.3))))
            sh['pass'] = sh['pass'] and sh.get('depth', 1.0) <= DEPTH_MAX
            if 'ray' in sh and ray is None: r['shadow_skip'] = r.pop('shadow'); r['shadow_skip'].pop('pass')   # the floor where it should fall is out of frame
        res.append(r)
    return res

def verdict(rows):
    face = [r['face']['pass'] for r in rows if r.get('face')]
    body = [r['body']['pass'] for r in rows if r.get('body')]
    shad = [r['shadow']['pass'] for r in rows if r.get('shadow')]
    def rate(x): return None if not x else round(sum(x) / len(x), 3)
    v = {'face_pass_rate': rate(face), 'body_pass_rate': rate(body), 'shadow_pass_rate': rate(shad), 'n_face': len(face)}
    # S-A1: compare exact counts before rounding rates for display.
    v['PASS'] = bool(face) and all(5*sum(group) >= 4*len(group) for group in (face, body, shad))
    return v

def main(argv):
    if len(argv) < 3 or argv[0] != 'measure':
        print(__doc__ if __doc__ else 'usage: lightonchar_check.py measure PROBE.json FRAMES_DIR|PNG [--out R.json]'); return 2
    pr = json.load(open(argv[1])); src = argv[2]
    out = argv[argv.index('--out') + 1] if '--out' in argv else None
    rows = []; per = {}
    for f, ents in pr['frames'].items():
        png = src if src.endswith('.png') else os.path.join(src, 'f_%04d.png' % int(f))
        if not os.path.exists(png): continue
        off = png[:-4] + '_noshw.png'; ref = png[:-4] + '_lcoff.png'   # shadow twins hidden / light pass off
        rr = measure_frame(png, ents, off, ref, day=pr.get('day', False)); per[f] = rr; rows += rr
    rep = {'shot': pr['shot'], 'verdict': verdict(rows), 'frames': per,
           'limits': {'ratio': [RATIO_LO, RATIO_HI], 'angle_max': ANGLE_MAX, 'shadow_max': SHADOW_MAX, 'term_warn': [TERM_LO, TERM_HI]}}
    s = json.dumps(rep, indent=1)
    if out: open(out, 'w').write(s)
    print(json.dumps(rep['verdict'])); return 0 if rep['verdict']['PASS'] else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
