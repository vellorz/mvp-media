#!/usr/bin/env python3
"""asset_seedsheets.py VID OUTDIR - seed sheets for hand-placed asset boxes: per asset 3 frames of the window (15/50/85 %)
with a 10x10 grid (lines every 10 %, labels 0..10) + the camera-compensated change map of the window (camA), 2 assets per image."""
import sys, json, os, numpy as np, cv2
sys.path.insert(0, '/root/work/tools4'); from asset_track import load_cam
vid, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
items = json.load(open(N2+vid+'/blind_items_for_B.json'))['assets']; nf = len(os.listdir(f'/root/work/{vid}/f'))
cam = load_cam(f'/root/work/{vid}/camA.csv', nf); PW, PH = 200, 356
def fr(f): return cv2.imread(f'/root/work/{vid}/f/f{f:04d}.jpg')
def grid(im, label):
    im = cv2.resize(im, (PW, PH), interpolation=cv2.INTER_AREA)
    for k in range(1, 10):
        x = int(PW*k/10); y = int(PH*k/10); c = (0, 255, 255) if k % 2 == 0 else (0, 160, 255)
        cv2.line(im, (x, 0), (x, PH), c, 1); cv2.line(im, (0, y), (PW, y), c, 1)
        cv2.putText(im, str(k), (x-4, 9), 0, 0.3, (255, 255, 255), 1); cv2.putText(im, str(k), (1, y+3), 0, 0.3, (255, 255, 255), 1)
    cv2.rectangle(im, (0, PH-14), (PW, PH), (0, 0, 0), -1); cv2.putText(im, label, (3, PH-3), 0, 0.38, (255, 255, 255), 1)
    return im
def changemap(a, b):
    acc = np.zeros((480, 270), np.float32); prev = None
    for f in range(a, b+1):
        g = cv2.imread(f'/root/work/{vid}/f/f{f:04d}.jpg', 0)
        if g is None: continue
        g = cv2.resize(g, (270, 480), interpolation=cv2.INTER_AREA).astype(np.float32)
        if prev is not None:
            M = cam[f].copy(); M[:, 2] /= 2; w = cv2.warpAffine(prev, M, (270, 480), borderMode=cv2.BORDER_REPLICATE)
            d = np.abs(g - w); d[d < 12] = 0; d[int(.655*480):int(.745*480), :] = 0; acc += d
        prev = g
    acc = (255*np.clip(acc/(np.percentile(acc, 99.5)+1e-6), 0, 1)).astype(np.uint8)
    return cv2.applyColorMap(acc, cv2.COLORMAP_INFERNO)
import csv
J = [(int(r['start_frame']), int(r['len_f'])) for r in csv.DictReader(open(N2+vid+'/joins.verified.csv'))]
def shot_span(s0):
    starts = sorted([1] + [j[0] for j in J]); s = max([x for x in starts if x <= s0] or [1])
    nxt = [j for j in sorted(J) if j[0] > s]
    e = (nxt[0][0] + max(nxt[0][1], 1) - 1) if nxt else nf
    return s, e
rows = []; meta = []
for it in items:
    a, b = it['window']; b = min(b, nf); s0, s1 = shot_span(it['shot_start']); a, b = max(a, s0), min(b, s1)
    if b - a < 2: a, b = it['window'][0], min(it['window'][1], nf)
    fs = [int(round(a + p*(b-a))) for p in (0.15, 0.5, 0.85)]
    pans = [grid(fr(f), f'f{f}') for f in fs] + [grid(changemap(a, b), 'change map')]
    row = np.hstack(pans); hdr = np.zeros((18, row.shape[1], 3), np.uint8)
    cv2.putText(hdr, f"#{it['id']} {it['object'][:70]}  win {a}-{b}", (3, 13), 0, 0.42, (255, 255, 255), 1)
    rows.append(np.vstack([hdr, row])); meta.append(dict(id=it['id'], frames=fs, window=[a, b], object=it['object']))
for k in range(0, len(rows), 2):
    im = np.vstack(rows[k:k+2]) if k+1 < len(rows) else rows[k]
    cv2.imwrite(f'{out}/seed_{k//2:03d}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 85])
json.dump(meta, open(f'{out}/meta.json', 'w'), indent=0); print(vid, len(rows))
