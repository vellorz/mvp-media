"""crops.py - standing pre-post close-up review (owner Dec 21: "catch these before I see them").
usage: python3 review/crops.py OUT_DIR IMG...   -> OUT_DIR/<img>_full.jpg + 6 overlapping zoomed tiles (2 cols x 3 rows)
Feed OUT_DIR to (1) your own look at every tile and (2) the PC apicheck job with review/set_review_rules.json
(type "api", frames_from = the pushed folder, rules = ["set_review_rules.json"]). Post a still only after both pass."""
import os, sys
from PIL import Image
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for p in sys.argv[2:]:
    im = Image.open(p).convert('RGB'); W, H = im.size; b = os.path.splitext(os.path.basename(p))[0]
    im.save(os.path.join(out, f'{b}_full.jpg'), quality=88)
    tw, th = int(W * 0.6), int(H * 0.42)
    for r in range(3):
        for c in range(2):
            x0 = int(c * (W - tw)); y0 = int(r * (H - th) / 2)
            t = im.crop((x0, y0, x0 + tw, y0 + th))
            t.resize((int(tw * 1.5), int(th * 1.5)), Image.LANCZOS).save(os.path.join(out, f'{b}_t{r}{c}.jpg'), quality=88)
