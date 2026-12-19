#!/usr/bin/env python3
"""mot_sheets.py ITEMS.json OUTDIR [per_sheet] - review sheets for character boxes: per item the frame at logged start and at
logged end (clamped to the shot), 10 % grid (labels 0..10), proposal box in red (drawn on both frames, same screen coords)."""
import sys, json, os, numpy as np, cv2
items = json.load(open(sys.argv[1])); out = sys.argv[2]; per = int(sys.argv[3]) if len(sys.argv) > 3 else 10
os.makedirs(out, exist_ok=True); W, H = 540, 960; tw, th = 180, 320
mm = {}
def fr(vid, nfr, f):
    if vid not in mm: mm[vid] = np.memmap(f'/root/work/scratch_motion/frames/{vid}.gray', np.uint8, 'r', shape=(nfr, H, W))
    return cv2.resize(np.asarray(mm[vid][f - 1]), (tw, th), interpolation=cv2.INTER_AREA)
def thumb(it, f, box):
    g = cv2.cvtColor(fr(it['vid'], it['nfr'], f), cv2.COLOR_GRAY2BGR)
    for k in range(1, 10):
        c = (0, 200, 255) if k == 5 else (0, 140, 0)
        cv2.line(g, (k * tw // 10, 0), (k * tw // 10, th), c, 1); cv2.line(g, (0, k * th // 10), (tw, k * th // 10), c, 1)
    if box:
        s = tw / 1080; cv2.rectangle(g, (int(box[0] * s), int(box[1] * s)), (int(box[2] * s), int(box[3] * s)), (0, 0, 255), 2)
    cv2.putText(g, str(f), (2, th - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 0), 1)
    return g
cols = 5
for si in range(0, len(items), per):
    chunk = items[si:si + per]; rows = (len(chunk) + cols - 1) // cols
    sheet = np.full((rows * (th + 46), cols * (2 * tw + 12), 3), 255, np.uint8)
    for k, it in enumerate(chunk):
        r, c = divmod(k, cols); x, y = c * (2 * tw + 12), r * (th + 46)
        s, e = it['logged']; s = max(s, it['shot'][0]); e = min(max(e, s), it['shot'][1])
        bx = it.get('box') or it.get('box_prop')
        sheet[y + 44:y + 44 + th, x:x + tw] = thumb(it, s, bx); sheet[y + 44:y + 44 + th, x + tw + 2:x + 2 * tw + 2] = thumb(it, e, bx)
        cv2.putText(sheet, f"{it['key']} {it['character'][:18]}", (x, y + 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 1)
        cv2.putText(sheet, f"{it['cls'][:26]} {it['logged'][0]}-{it['logged'][1]} {it['motion_type']}", (x, y + 29), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (120, 0, 0), 1)
        cv2.putText(sheet, it['char_label'][:40], (x, y + 42), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 90, 0), 1)
    cv2.imwrite(f'{out}/sheet_{si // per:03d}.jpg', sheet, [cv2.IMWRITE_JPEG_QUALITY, 80])
print('sheets', (len(items) + per - 1) // per)
