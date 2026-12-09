"""Summarise chroma16_data.json per colour family; make the sheet c16_chroma_v1.jpg."""
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
D = json.load(open('/home/user/mm/costumes16/audit/chroma16_data.json'))
EXCL_OURS = {'priest', 'tsar', 'emperor', 'singerM', 'sailor'}   # patterned / near-black, also left out by C16_SHADE (F1)
OFAM = dict(teacher='blue', choirman='yellow/orange', organbuilder='green/teal', singerW='red', gent='navy', archivist='purple', kidS='green/teal',
            womanS='purple', guestM='grey/white', guestW='green/teal', fishwife='green/teal', postman='navy', grandma='blue', girl='yellow/orange',
            teen='green/teal', boyF='green/teal', girlF='purple')
R = D['rick']; O = {k: dict(v, fam=OFAM[k]) for k, v in D['raw'].items() if k not in EXCL_OURS}
fams = ['navy', 'blue', 'red', 'green/teal', 'brown', 'yellow/orange', 'purple', 'grey/white']
rows = []
def med(xs): return float(np.median(xs)) if xs else float('nan')
print('family        | Rick n  L    C   | ours n  L    C   | C ratio ours/Rick')
for f in fams:
    r = [v for v in R.values() if v['fam'] == f]; o = [v for v in O.values() if v['fam'] == f]
    rl, rc, ol, oc = med([v['L'] for v in r]), med([v['C'] for v in r]), med([v['L'] for v in o]), med([v['C'] for v in o])
    rows.append((f, len(r), rl, rc, len(o), ol, oc)); print(f'{f:13s} | {len(r):2d} {rl:5.1f} {rc:5.1f} | {len(o):2d} {ol:5.1f} {oc:5.1f} | {oc / rc if rc == rc and oc == oc else float("nan"):.2f}')
col = [v for v in R.values() if v['fam'] != 'grey/white']; oco = [v for v in O.values() if v['fam'] != 'grey/white']
print('ALL coloured  | %2d %5.1f %5.1f | %2d %5.1f %5.1f' % (len(col), med([v['L'] for v in col]), med([v['C'] for v in col]), len(oco), med([v['L'] for v in oco]), med([v['C'] for v in oco])))
print('ALL incl grey | %2d %5.1f %5.1f | %2d %5.1f %5.1f' % (len(R), med([v['L'] for v in R.values()]), med([v['C'] for v in R.values()]), len(O), med([v['L'] for v in O.values()]), med([v['C'] for v in O.values()])))
print('Rick C IQR coloured', np.percentile([v['C'] for v in col], [25, 75]), 'ours', np.percentile([v['C'] for v in oco], [25, 75]))
json.dump(rows, open('/home/user/mm/costumes16/audit/chroma16_summary.json', 'w'))
if len(sys.argv) > 1:   # sheet: per family, Rick swatches | ours swatches, numbers
    import chroma16 as C
    try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13); FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
    except Exception: F = FB = ImageFont.load_default()
    T = 90; W = 1700; S = Image.new('RGB', (W, 60 + len(fams) * (T + 60)), 'white'); d = ImageDraw.Draw(S)
    d.text((10, 10), 'c16_chroma_v1: garment LIT-MIDDLE patches (Lab L*, C*). Left = Rick (hand rects on C16 torso crops), right = ours raw cast.body (SHADE16+SIL16CAP+FABRIC16, coat_c16).', fill='black', font=FB)
    d.text((10, 32), 'Patch tile = the masked pixels; label = L / C. Ours after Blender light + grade (rvk6v): C x0.84-0.96 of raw (see C16_CHROMA.md).', fill='black', font=F)
    y = 60
    for (f, nr, rl, rc, no, ol, oc) in rows:
        d.text((10, y), f'{f}: Rick n{nr} L{rl:.0f} C{rc:.0f}  |  ours n{no} L{ol:.0f} C{oc:.0f}', fill='black', font=FB); x = 10
        for k, v in R.items():
            if v['fam'] != f: continue
            r, _ = C.RICK[k]; im = Image.open(f"{C.RK}/{k.split('#')[0]}.png").convert('RGB'); w, h = im.size
            t = im.crop((int(r[0] * w), int(r[1] * h), int(r[2] * w), int(r[3] * h))).resize((T, T)); S.paste(t, (x, y + 20))
            d.text((x, y + 22 + T), f"{v['L']:.0f}/{v['C']:.0f}", fill='black', font=F); x += T + 6
        x = max(x + 30, 860); d.line([(x - 15, y + 20), (x - 15, y + 20 + T)], fill='red', width=3)
        for k, v in O.items():
            if v['fam'] != f or x > W - T: continue
            sw = Image.new('RGB', (T, T)); a = np.asarray(Image.open(f'/home/user/c16/chroma/raw_{k}.png').convert('RGB'))
            m = a.max(2) > 0; ys, xs = np.nonzero(a.sum(2) > 0)
            ys_, xs_ = np.nonzero(m)
            t = Image.open(f'/home/user/c16/chroma/raw_{k}.png').crop((int(np.percentile(xs_, 30)), int(np.percentile(ys_, 30)), int(np.percentile(xs_, 30)) + 40, int(np.percentile(ys_, 30)) + 60)).resize((T, T))
            S.paste(t, (x, y + 20)); d.text((x, y + 22 + T), f"{k[:9]} {v['L']:.0f}/{v['C']:.0f}", fill='black', font=F); x += T + 6
        y += T + 60
    S.save(sys.argv[1], quality=88); print('sheet', S.size)
