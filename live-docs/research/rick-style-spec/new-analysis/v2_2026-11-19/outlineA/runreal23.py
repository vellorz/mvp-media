"""Run the FROZEN outline tool on the 71 real items.
Adds only item handling around it (no measuring rule changes):
 - 1-based frame -> 0-based index, frames decoded sequentially into realframes/
 - caption band y 1190..1536
 - centre check: seeds within 80 px; the head fill is the region at the given centre unless that
   region lies inside another fill region (eye white, mouth) or no fill grows there; then the
   nearest seed whose region qualifies is used and recorded.
"""
import json, sys, numpy as np, cv2
from scipy import ndimage
import outline_frozen23 as O

CAP = (1190.0, 1536.0)
R = 420


def region_at(bgr, sx, sy):
    H, W = bgr.shape[:2]
    x0, y0 = max(0, sx - R), max(0, sy - R)
    x1, y1 = min(W, sx + R), min(H, sy + R)
    m, Yref, ab = O.segment(bgr[y0:y1, x0:x1], sx - x0, sy - y0)
    if m is None or m.sum() < 20:
        return None
    full = np.zeros((H, W), bool)
    full[y0:y1, x0:x1] = m > 0
    if not full[sy, sx]:
        return None
    # border touching of the crop (a region touching 3+ crop sides is background, not a head)
    sides = 0
    sides += bool(m[0, :].any())
    sides += bool(m[-1, :].any())
    sides += bool(m[:, 0].any())
    sides += bool(m[:, -1].any())
    ys, xs = np.nonzero(full)
    hull = np.zeros((H, W), np.uint8)
    cv2.fillPoly(hull, [cv2.convexHull(np.stack([xs, ys], 1).astype(np.int32))], 1)
    hull = hull.astype(bool)
    solidity = float(full.sum()) / max(1, int(hull.sum()))
    return dict(mask=full, hull=hull, solidity=solidity, area=int(full.sum()), sides=int(sides), Yref=Yref,
                w=int(xs.max() - xs.min() + 1), cx=float(xs.mean()), cy=float(ys.mean()))


def pick_seed(bgr, cx, cy):
    Y = O.luma(cv2.GaussianBlur(bgr, (0, 0), 1.0))
    seeds = [(cx, cy)]
    for r in range(16, 81, 16):
        n = max(8, int(2 * np.pi * r / 16))
        for k in range(n):
            a = 2 * np.pi * k / n
            seeds.append((int(round(cx + r * np.cos(a))), int(round(cy + r * np.sin(a)))))
    H, W = Y.shape
    regs = []
    for (sx, sy) in seeds:
        if not (0 <= sx < W and 0 <= sy < H):
            continue
        if any(rg['mask'][sy, sx] for rg in regs):
            continue
        if Y[sy, sx] < 80:
            continue
        rg = region_at(bgr, sx, sy)
        if rg is None:
            continue
        rg['seed'] = (sx, sy)
        rg['dist'] = float(np.hypot(sx - cx, sy - cy))
        regs.append(rg)
    # a head fill is a compact blob: touches at most 1 side of its +/-420 px crop, solidity >= 0.6
    valid = [rg for rg in regs if rg['sides'] <= 1 and rg['solidity'] >= 0.6]
    # drop small regions (< 0.4 x width) lying inside another region's convex hull (eye whites, teeth)
    keep = []
    for rg in valid:
        inside = any(o is not rg and rg['w'] < 0.4 * o['w'] and o['hull'][rg['mask']].mean() > 0.9 for o in valid)
        if not inside:
            keep.append(rg)
    if not keep:
        return None, regs
    keep.sort(key=lambda r: r['dist'])
    return keep[0], regs


def main():
    items = json.load(open('/root/work/v2/outline_items.json'))
    out = []
    for n, it in enumerate(items):
        v, fr = it['video'], it['frame']
        bgr = cv2.imread('realframes/%s_f%05d.png' % (v, fr))
        tag = '%s_s%02d' % (v[:2], it['shot'])
        rec = dict(video=v, shot=it['shot'], frame=fr, cx_given=it['cx'], cy_given=it['cy'])
        best, regs = pick_seed(bgr, it['cx'], it['cy'])
        if best is None:
            rec.update(status='no fill', width_px=None, fill_w_px=None, ratio_pct=None, kept_scans=0,
                       mode_scans=0, fill_centre=None, seed_moved=None)
        else:
            sx, sy = best['seed']
            moved = (sx, sy) != (it['cx'], it['cy'])
            r = O.run(bgr, sx, sy, CAP, 'dbg_real23/%s.jpg' % tag)
            st = r['status']
            w = r.get('width_px')
            fw = r.get('fill_w_px')
            rec.update(status=st, width_px=w, fill_w_px=fw,
                       ratio_pct=(round(100.0 * w / fw, 2) if (w is not None and fw) else None),
                       kept_scans=r.get('kept_scans'), mode_scans=r.get('mode_scans'),
                       fill_centre=[round(best['cx'], 1), round(best['cy'], 1)],
                       seed=[sx, sy], seed_moved=moved, seed_dist=round(best['dist'], 1),
                       crop_sides_touched=best['sides'], drops=r.get('drops'),
                       hist=r.get('kept_widths_hist'))
        out.append(rec)
        print(n, tag, rec['status'], rec.get('width_px'), rec.get('fill_w_px'), rec.get('kept_scans'),
              rec.get('mode_scans'), 'moved' if rec.get('seed_moved') else '', flush=True)
        json.dump(out, open('results23_full.json', 'w'), indent=1, default=float)
    slim = [{k: r.get(k) for k in ['video', 'shot', 'frame', 'status', 'width_px', 'fill_w_px', 'ratio_pct',
                                    'kept_scans', 'mode_scans', 'fill_centre', 'seed', 'seed_moved']} for r in out]
    json.dump(slim, open('results23.json', 'w'), indent=1, default=float)


if __name__ == '__main__':
    main()
