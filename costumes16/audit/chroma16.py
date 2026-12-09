"""C16 garment chroma, second measurer (Dec 7 2026). Lit-middle patches only.
Rick: hand rects (crop-relative x0,y0,x1,y1) on the C16 shade torso crops (shade/rkcrop, from boxes.json), set by eye on the lit
plateau (left/middle, never the right shadow third, no buttons/belts/pockets/lapels). Patterned torsos (#22 41 s b dots, #25 40 s
studs) skipped. Inside each rect: drop ink (L<20) and keep pixels within 18 ab of the rect's median ab (removes stray details).
Ours RAW: cast.body cards (SHADE16+SIL16CAP+FABRIC16 + coat_c16.json coats), garment base = measure.probe's dominant cluster, then
per row u .20-.55 and rows v .25-.70 of the torso (the same lit plateau). Ours RENDERED: hand rects on rvk6v sheet.jpg (tegld4,
Reykjavik thread's latest stills, after Blender light + grade). Lab = CIE L*a*b* (D65) from sRGB floats (cv2 float path)."""
import sys, os, json, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
TAG = '_after' if os.environ.get('CHROMA16') == '1' else ''
RK = '/home/user/mm/costumes16/shade/rkcrop'
RICK = {  # crop file: (rect, garment label)
 'v02_t32_a': ((0.35, 0.25, 0.60, 0.55), 'navy guard'), 'v03_t23.3_a': ((0.20, 0.10, 0.50, 0.45), 'navy uniform'),
 'v04_t8.3_a': ((0.12, 0.15, 0.38, 0.55), 'blue tunic'), 'v04_t8.3_b': ((0.10, 0.10, 0.60, 0.30), 'white apron'),
 'v05_t17.5_a': ((0.60, 0.50, 0.75, 0.75), 'green shirt (beside denim)'), 'v07_t10_a': ((0.17, 0.50, 0.25, 0.68), 'brown coat'),
 'v07_t10_a#2': ((0.38, 0.30, 0.60, 0.70), 'teal shirt'), 'v07_t32_a': ((0.10, 0.45, 0.45, 0.75), 'red tunic'),
 'v07_t32_b': ((0.10, 0.20, 0.35, 0.60), 'brown coat'), 'v09_t61_a': ((0.10, 0.10, 0.45, 0.50), 'orange top'),
 'v12_t22_a': ((0.15, 0.10, 0.60, 0.45), 'lavender top'), 'v12_t2_a': ((0.30, 0.25, 0.60, 0.60), 'light blue'),
 'v13_t17.8_a': ((0.35, 0.55, 0.60, 0.80), 'blue police'), 'v13_t20_a': ((0.15, 0.40, 0.60, 0.75), 'blue work shirt'),
 'v15_t13.3_a': ((0.05, 0.35, 0.30, 0.80), 'maroon suit'), 'v17_t2_b': ((0.10, 0.10, 0.40, 0.40), 'tan coat'),
 'v17_t30_a': ((0.20, 0.45, 0.45, 0.65), 'orange top'), 'v21_t13_a': ((0.35, 0.30, 0.60, 0.70), 'yellow raincoat'),
 'v21_t13_b': ((0.20, 0.10, 0.60, 0.50), 'white coat'), 'v21_t8_a': ((0.15, 0.35, 0.60, 0.70), 'green top'),
 'v21_t8_b': ((0.30, 0.35, 0.65, 0.70), 'yellow raincoat'), 'v22_t0_a': ((0.20, 0.20, 0.50, 0.45), 'quilted maroon'),
 'v22_t41_a': ((0.10, 0.15, 0.45, 0.40), 'off-white robe'), 'v22_t41_c': ((0.20, 0.15, 0.60, 0.40), 'green gambeson'),
 'v22_t7_a': ((0.40, 0.62, 0.62, 0.75), 'blue tunic'), 'v22_t7_b': ((0.30, 0.62, 0.60, 0.85), 'green gambeson'),
 'v23_t16_a': ((0.10, 0.15, 0.35, 0.40), 'teal top'), 'v23_t35_a': ((0.10, 0.20, 0.40, 0.60), 'plum stripe vest'),
 'v23_t37_a': ((0.12, 0.30, 0.35, 0.70), 'white chef'), 'v24_t0_a': ((0.15, 0.20, 0.50, 0.60), 'teal jacket'),
 'v24_t30_a': ((0.50, 0.50, 0.60, 0.80), 'beige uniform'), 'v25_t14_a': ((0.15, 0.25, 0.55, 0.50), 'mint stripes'),
}
FAM = {'v05_t17.5_a': 'green/teal', 'v07_t10_a': 'brown', 'v07_t10_a#2': 'green/teal', 'v09_t61_a': 'yellow/orange', 'v17_t30_a': 'yellow/orange',
       'v04_t8.3_a': 'navy', 'v13_t17.8_a': 'navy', 'v13_t20_a': 'navy', 'v22_t7_a': 'blue', 'v24_t30_a': 'brown', 'v23_t35_a': 'purple',
       'v17_t2_b': 'brown'}   # by eye from the garment, where the hue rule misfiles
REND = {'customs (blue tunic)': (335, 455, 362, 500), 'postman (blue)': (605, 583, 632, 621), 'grandma (light blue)': (991, 497, 1010, 535),
        'conductor (blue tunic)': (1160, 480, 1185, 515), 'bookseller (teal jacket)': (1712, 481, 1741, 524)}   # px on the 2160x960 sheet

def lab(rgb):
    l = cv2.cvtColor(rgb.astype(np.float32) / 255.0, cv2.COLOR_RGB2LAB); return l[..., 0], l[..., 1], l[..., 2]

def patch_stats(rgb, mask=None):
    L, a, b = lab(rgb); m = (L > 8) if mask is None else (mask & (L > 8))
    a0, b0 = np.median(a[m]), np.median(b[m]); m &= np.hypot(a - a0, b - b0) < 18
    C = np.hypot(a, b)
    return dict(L=float(np.median(L[m])), C=float(np.median(C[m])), a=float(np.median(a[m])), b=float(np.median(b[m])), n=int(m.sum()))

def family(s):
    h = (np.degrees(np.arctan2(s['b'], s['a'])) + 360) % 360
    if s['C'] < 14: return 'grey/white'
    if 220 <= h < 300: return 'navy' if s['L'] < 42 else 'blue'
    if 300 <= h < 340: return 'purple'
    if h >= 340 or h < 45: return 'red' if s['L'] < 60 or s['C'] > 45 else 'brown'
    if 45 <= h < 100: return 'brown' if (s['L'] < 62 or s['C'] < 35) else 'yellow/orange'
    return 'green/teal'

def rick():
    out = {}
    for k, (r, lbl) in RICK.items():
        im = np.asarray(Image.open(f"{RK}/{k.split('#')[0]}.png").convert('RGB')); H, W = im.shape[:2]
        p = im[int(r[1] * H):int(r[3] * H), int(r[0] * W):int(r[2] * W)]
        s = patch_stats(p); s.update(label=lbl, fam=FAM.get(k, family(s))); out[k] = s
    return out

def ours_raw():
    os.environ.update(SHADE16='1', SIL16CAP='1', FABRIC16='1')
    for p in ['sil', 'shade', 'fabric']: sys.path.insert(0, '/home/user/mm/costumes16/' + p)
    sys.path.insert(0, '/root/cc/src'); cwd = os.getcwd(); os.chdir('/root/cc/src')
    import cast, sil16, shade16, fabric16, measure as Mz
    sil16.apply(cast); shade16.apply(cast); fabric16.apply(cast)
    if os.environ.get('CHROMA16') == '1':
        import garmchroma16; garmchroma16.apply(cast)
    coats = json.load(open('/home/user/mm/costumes16/outfits/coat_c16.json'))
    for n, e in coats.items():
        if n in cast.C: cast.C[n]['coat'] = list(e['coat'])
    out = {}
    for n in list(cast.C):
        try:
            im = cast.body(n); im = im[0] if isinstance(im, tuple) else im
        except Exception as ex: print('skip', n, ex); continue
        a = np.asarray(im.crop((0, 80, 800, 575)))
        rgb, al = a[..., :3], a[..., 3]
        L, A, B = lab(rgb); C = np.hypot(A, B)
        valid = al > 200; ink = (L < 20)
        ok = valid & ~ink
        if ok.sum() < 500: continue
        Hh, xe, ye = np.histogram2d(A[ok], B[ok], bins=36, range=[[-90, 90], [-90, 90]]); i, j = np.unravel_index(Hh.argmax(), Hh.shape)
        base = ok & (np.hypot(A - (xe[i] + xe[i + 1]) / 2, B - (ye[j] + ye[j + 1]) / 2) < 22)
        ys = np.nonzero(base.sum(1) > 8)[0]
        if len(ys) < 20: continue
        y0, y1 = ys.min(), ys.max(); m = np.zeros_like(base)
        for y in range(int(y0 + .25 * (y1 - y0)), int(y0 + .70 * (y1 - y0))):
            xs = np.nonzero(base[y])[0]
            if len(xs) < 8: continue
            xl, xr = xs.min(), xs.max(); m[y, int(xl + .20 * (xr - xl)):int(xl + .55 * (xr - xl))] = True
        m &= base
        if m.sum() < 200: continue
        s = patch_stats(rgb, m); s.update(label=n, fam=family(s)); out[n] = s
        Image.fromarray(np.where(m[..., None], rgb, (rgb * 0.3).astype(np.uint8))).save(f'/home/user/c16/chroma/raw{TAG}_{n}.png'); im.save(f'/home/user/c16/chroma/card{TAG}_{n}.png')
    os.chdir(cwd); return out

def ours_rend():
    im = np.asarray(Image.open('/home/user/c16/chroma/rvk6v_sheet.jpg').convert('RGB')); out = {}
    for k, r in REND.items():
        x0, y0, x1, y1 = r; s = patch_stats(im[y0:y1, x0:x1]); s.update(label=k, fam=family(s)); out[k] = s
    return out

if __name__ == '__main__':
    R = dict(rick=rick(), raw=ours_raw(), rend=ours_rend())
    json.dump(R, open(os.path.join(HERE, f'chroma16_data{TAG}.json'), 'w'), indent=1)
    for grp, d in R.items():
        print('==', grp, len(d))
        for k, s in d.items(): print(f"  {k:22s} {s['label'][:22]:22s} {s['fam']:13s} L {s['L']:5.1f} C {s['C']:5.1f} n {s['n']}")
