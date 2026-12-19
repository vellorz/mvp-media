#!/usr/bin/env python3
"""char_crops.py - Method B package: gridded zoom crops of every selected frame for a blind vision measurer.

Per selected frame two images in /root/work/scratch_characters/crops/:
  <vid>_<item>_<frame>_body.png : body crop (head top - 0.6 H .. head top + 4.4 H, centre +- 1.6 H), zoomed
      to ~1100 px tall, grid every 50 px of the FULL-RES frame (labels = full-res x / y), ruler bar.
  <vid>_<item>_<frame>_head.png : head crop (fill box +- 45 %), zoomed x(4..8), grid every 10 px,
      labels every 50 px (full-res coordinates).
The target character is marked by a small red triangle above its head (no measurement is drawn).
Pack index: crops/pack_index.json (crop -> video, item, frame, crop origin, zoom).  No measured value
is written into the pack."""
import sys, os, json, math
sys.path.insert(0, '/root/work/tools4')
import numpy as np, cv2
import chartools as ct

SCR = '/root/work/scratch_characters/'
OUT = SCR + 'crops/'


def grid_crop(img, x0, y0, x1, y1, target_h, step, label_every, marker=None):
    x0, y0 = max(0, int(x0)), max(0, int(y0)); x1, y1 = min(1080, int(x1)), min(1920, int(y1))
    c = img[y0:y1, x0:x1]
    z = max(1, target_h / float(c.shape[0]))
    z = min(z, 8.0)
    zi = cv2.resize(c, None, fx=z, fy=z, interpolation=cv2.INTER_NEAREST if z >= 3 else cv2.INTER_CUBIC)
    m = 60  # margin for labels
    can = np.full((zi.shape[0] + 2 * m, zi.shape[1] + 2 * m, 3), 255, np.uint8)
    can[m:m + zi.shape[0], m:m + zi.shape[1]] = zi
    ov = can.copy()
    gx = (x0 // step + 1) * step
    while gx < x1:
        X = int(m + (gx - x0) * z)
        major = gx % label_every == 0
        cv2.line(ov, (X, m), (X, m + zi.shape[0]), (255, 255, 0) if major else (200, 200, 0), 1)
        if major:
            cv2.putText(can, str(gx), (X - 18, m - 10), 0, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(can, str(gx), (X - 18, can.shape[0] - m + 25), 0, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        gx += step
    gy = (y0 // step + 1) * step
    while gy < y1:
        Y = int(m + (gy - y0) * z)
        major = gy % label_every == 0
        cv2.line(ov, (m, Y), (m + zi.shape[1], Y), (255, 0, 255) if major else (200, 0, 200), 1)
        if major:
            cv2.putText(can, str(gy), (2, Y + 5), 0, 0.45, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(can, str(gy), (can.shape[1] - m + 4, Y + 5), 0, 0.45, (0, 0, 0), 1, cv2.LINE_AA)
        gy += step
    can = cv2.addWeighted(ov, 0.45, can, 0.55, 0)
    can[:m] = np.maximum(can[:m], 0);
    # redraw labels crisp (addWeighted faded them)
    gx = (x0 // label_every + 1) * label_every
    while gx < x1:
        X = int(m + (gx - x0) * z)
        cv2.putText(can, str(gx), (X - 18, m - 10), 0, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        cv2.putText(can, str(gx), (X - 18, can.shape[0] - m + 25), 0, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        gx += label_every
    gy = (y0 // label_every + 1) * label_every
    while gy < y1:
        Y = int(m + (gy - y0) * z)
        cv2.putText(can, str(gy), (2, Y + 5), 0, 0.45, (0, 0, 0), 1, cv2.LINE_AA)
        cv2.putText(can, str(gy), (can.shape[1] - m + 4, Y + 5), 0, 0.45, (0, 0, 0), 1, cv2.LINE_AA)
        gy += label_every
    # ruler: a bar of `label_every` full-res px in the bottom-left margin
    L = int(label_every * z)
    cv2.line(can, (m, can.shape[0] - 12), (m + L, can.shape[0] - 12), (0, 0, 255), 3)
    cv2.putText(can, '%d px (full-res)  zoom x%.2f' % (label_every, z), (m + L + 8, can.shape[0] - 6), 0, 0.5, (0, 0, 255), 1, cv2.LINE_AA)
    if marker is not None:
        mx, my = marker
        X, Y = int(m + (mx - x0) * z), int(m + (my - y0) * z)
        Y = max(m + 14, Y)
        pts = np.array([[X - 10, Y - 22], [X + 10, Y - 22], [X, Y - 6]], np.int32)
        cv2.fillPoly(can, [pts], (0, 0, 255))
    return can, dict(origin=[x0, y0], end=[x1, y1], zoom=round(z, 4), margin=m, grid_step=step, label_every=label_every)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    S = json.load(open(SCR + 'selected_frames.json'))['items']
    index = []
    for r in S:
        if 'frame1' not in r:
            continue
        for key in ('frame1', 'frame2'):
            f = r.get(key)
            if not f:
                continue
            img = cv2.imread(ct.FCACHE + '/%s/f%04d.png' % (r['video'], f['frame']))
            x0, y0, x1, y1 = f['box_full']
            Hh = max(10, x1 - x0); cx = 0.5 * (x0 + x1)
            base = '%s_%02d_f%04d' % (r['video'][:2], r['id'], f['frame'])
            body, bi = grid_crop(img, cx - 1.6 * Hh, y0 - 0.6 * Hh, cx + 1.6 * Hh, y0 + 4.4 * Hh, 1100, 50 if Hh > 60 else 10,
                                 100 if Hh > 60 else 50, marker=(cx, y0))
            pad = 0.45 * Hh
            hh = y1 - y0
            zoom_target = min(8.0, max(3.0, 900.0 / (hh + 2 * pad)))
            head, hi = grid_crop(img, x0 - pad, y0 - pad, x1 + pad, y1 + pad, (hh + 2 * pad) * zoom_target, 10, 50, marker=(cx, y0 - pad * 0.5))
            cv2.imwrite(OUT + base + '_body.png', body)
            cv2.imwrite(OUT + base + '_head.png', head)
            index.append(dict(item_key='%s#%d' % (r['video'], r['id']), video=r['video'], item=r['id'], frame=f['frame'], which=key,
                              body_crop=base + '_body.png', head_crop=base + '_head.png', body=bi, head=hi,
                              target='character under the red triangle', selection_status=r['status']))
    json.dump(dict(doc=__doc__, n=len(index), crops=index), open(OUT + 'pack_index.json', 'w'), indent=1)
    print(len(index))
