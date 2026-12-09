"""C16 HUE16 (Dec 7 2026): per-role Rick garment lit-middle colour vs ours, from each rick id's own source frame (rick_outfits src
time), hand rects set by eye on 270x480 grids (fractions of the frame), ink L<20 dropped, pixels within 18 ab of the rect median kept.
Roles whose Rick source is INFERRED/defocused (blondbun, greyglasses, lavkid, pigtails) or non-coloured/patterned (tophat white,
bandana stripes, suitguy black) are not changed. Writes outfits/coat_c16_hue.json for |dh| > 12 deg or |dC| > 8: new coat = Rick's
measured lit-middle Lab (L, hue and C*)."""
import json, os, sys, subprocess, numpy as np, cv2
from PIL import Image
V = '/mnt/project-files/modern-vista-social/research/rick-style-spec/videos'
FR = '/home/user/c16/hue'
# rick id: (video, t, rect x0,y0,x1,y1)
SRC = {
 'office':       ('12', 5.2,  (0.48, 0.55, 0.56, 0.62)),
 'oldrail':      ('03', 16.6, (0.44, 0.55, 0.50, 0.62)),
 'railman':      ('03', 55.5, (0.32, 0.43, 0.40, 0.52)),
 'police':       ('13', 21.2, (0.45, 0.64, 0.60, 0.70)),
 'glassesguy':   ('13', 52.8, (0.43, 0.53, 0.52, 0.60)),
 'boater':       ('05', 10.2, (0.42, 0.64, 0.56, 0.72)),
 'bunmum':       ('13', 52.8, (0.82, 0.595, 0.90, 0.625)),
 'brownbob':     ('18', 2.1,  (0.30, 0.84, 0.50, 0.92)),
 'cateye':       ('06', 63.0, (0.50, 0.40, 0.56, 0.50)),
 'blackglasses': ('12', 47.8, (0.03, 0.63, 0.13, 0.70)),
 'capboy':       ('24', 1.0,  (0.33, 0.56, 0.42, 0.62)),
 'headband':     ('05', 52.2, (0.02, 0.86, 0.15, 0.93)),
 'customs70':    ('04', 8.3,  (0.32, 0.50, 0.38, 0.56)),
}
def lab(rgb):
    l = cv2.cvtColor(rgb.astype(np.float32) / 255.0, cv2.COLOR_RGB2LAB); return l[..., 0], l[..., 1], l[..., 2]
def patch(rgb):
    L, A, B = lab(rgb); ok = L >= 20
    ma, mb = np.median(A[ok]), np.median(B[ok]); ok &= np.hypot(A - ma, B - mb) < 18
    return float(np.median(L[ok])), float(np.median(A[ok])), float(np.median(B[ok])), int(ok.sum())
def lab2rgb(L, a, b):
    x = cv2.cvtColor(np.array([[[L, a, b]]], np.float32), cv2.COLOR_LAB2RGB)[0, 0]
    return [int(np.clip(v * 255 + 0.5, 0, 255)) for v in x]
def hC(a, b): return (np.degrees(np.arctan2(b, a)) + 360) % 360, float(np.hypot(a, b))
if __name__ == '__main__':
    sys.path.insert(0, '/root/cc/src'); cwd = os.getcwd(); os.chdir('/root/cc/src'); import cast; os.chdir(cwd)
    coats = json.load(open('/home/user/mm/costumes16/outfits/coat_c16.json'))
    roles = {}
    for n, c in cast.C.items():
        rid = c.get('rick'); 
        if rid in SRC: roles[n] = (rid, list(coats[n]['coat']) if n in coats else list(c['coat']))
    out, rep = {}, []
    for n, (rid, ours) in roles.items():
        v, t, r = SRC[rid]; f = f'{FR}/{rid}_full.png'
        if not os.path.exists(f):
            src = [x for x in os.listdir(V) if x.startswith(v + '_')][0]
            subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(t), '-i', f'{V}/{src}', '-frames:v', '1', f], check=True)
        im = np.asarray(Image.open(f).convert('RGB')); H, W = im.shape[:2]
        p = im[int(r[1] * H):int(r[3] * H), int(r[0] * W):int(r[2] * W)]
        Lr, ar, br, npx = patch(p); hr, Cr = hC(ar, br)
        Lo, ao, bo = [float(x) for x in cv2.cvtColor(np.array([[ours]], np.float32) / 255.0, cv2.COLOR_RGB2LAB)[0, 0]]; ho, Co = hC(ao, bo)
        dh = (hr - ho + 180) % 360 - 180; dC = Cr - Co
        new = lab2rgb(Lr, ar, br) if (abs(dh) > 12 or abs(dC) > 8) else None
        rep.append(dict(role=n, rick=rid, src=f'#{v} t{t}', rick_Lab=[round(Lr, 1), round(ar, 1), round(br, 1)], rick_h=round(hr, 1), rick_C=round(Cr, 1),
                        ours=ours, ours_L=round(Lo, 1), ours_h=round(ho, 1), ours_C=round(Co, 1), dh=round(dh, 1), dC=round(dC, 1), npx=npx, new=new,
                        rick_patch=lab2rgb(Lr, ar, br)))
        if new: out[n] = dict(rick=rid, coat_c16=ours, coat=new, why=f'dh {dh:+.0f} deg, dC {dC:+.0f} (Rick #{v} t{t} lit middle)')
    json.dump(out, open('/home/user/mm/costumes16/outfits/coat_c16_hue.json', 'w'), indent=1)
    json.dump(rep, open('/home/user/mm/costumes16/hue/hue16_report.json', 'w'), indent=1)
    for r in rep: print(f"{r['role']:12s} {r['rick']:12s} Rick L{r['rick_Lab'][0]:5.1f} h{r['rick_h']:6.1f} C{r['rick_C']:5.1f} | ours L{r['ours_L']:5.1f} h{r['ours_h']:6.1f} C{r['ours_C']:5.1f} | dh {r['dh']:+6.1f} dC {r['dC']:+6.1f} n{r['npx']:5d} -> {r['new']}")
