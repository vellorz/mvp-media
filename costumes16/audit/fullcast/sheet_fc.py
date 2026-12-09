"""sheet: per kind Rick frame | F | qL | qR; split into files of N rows. python3 sheet_fc.py <dir> <out_prefix> [rows_per_file]"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 8
C = json.load(open('/root/cc/src/cast.json'))
RK = '/home/user/c16/fc/rk/'
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
H = 420; rows = []
for n, c in C.items():
    if not os.path.exists(f'{D}/{n}_F.png'): continue
    rid = c.get('rick') or n
    tiles = []
    rk = RK + rid + '.jpg'
    if os.path.exists(rk): r = Image.open(rk).convert('RGB'); tiles.append(r.resize((int(r.width * H / r.height), H)))
    else: tiles.append(Image.new('RGB', (236, H), (255, 255, 255)))
    for v in ('F', 'qL', 'qR'):
        i = Image.open(f'{D}/{n}_{v}.png').convert('RGB'); tiles.append(i.resize((int(i.width * H / i.height), H)))
    rows.append((f'{n}  (Rick {rid}, {c.get("rick_src", "")})  |  F  qL  qR', tiles))
for k in range(0, len(rows), N):
    part = rows[k:k + N]; W = max(sum(t.width for t in ts) + 10 * len(ts) for _, ts in part)
    S = Image.new('RGB', (W, len(part) * (H + 30)), 'white'); d = ImageDraw.Draw(S); y = 0
    for lab, ts in part:
        d.text((6, y + 4), lab, fill='black', font=f); x = 0
        for t in ts: S.paste(t, (x, y + 28)); x += t.width + 10
        y += H + 30
    o = f'{OUT}_{k // N + 1}.jpg'; S.save(o, quality=85); print(o, S.size)
