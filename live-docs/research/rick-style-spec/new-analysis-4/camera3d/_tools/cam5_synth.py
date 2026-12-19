#!/usr/bin/env python3
"""cam5_synth.py OUTDIR SEED F ZFAR ZCHAR ZNEAR - synthetic known-answer clip for the 3D camera solve (Track 1, v5).
3 fronto-parallel card planes (far / char / near) at known depths, true pinhole camera with focal F (px at 1080 W),
13 scripted moves separated by cuts (every move starts from a fresh base pose), textures from video frames (private),
moving card + caption (not camera), 3-subframe motion blur, Gaussian blur 0.8 + unsharp, x264 5 Mbit/s, 1080x1920.
Writes clip.mp4, truth.json (per move fields per PREREG_camera3d.md), labels.npz (1/8-res plane label map per frame)."""
import sys, os, json, glob, subprocess, numpy as np, cv2
out, seed = sys.argv[1], int(sys.argv[2]); F, ZF, ZC, ZN = map(float, sys.argv[3:7]); os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(seed)
TEXDIRS = ['/root/work/%s/frames-540' % v for v in ('03_7xS87iActkU', '22_i4hYq1oSXTg', '10_GM9UKnZ6JFw', '24_aD73kaL_PtY', '14_VS1Z_Q-Klt8')]
texs = sum([sorted(glob.glob(d + '/f*.jpg'))[::7] for d in TEXDIRS], [])
W, H = 1080, 1920
K = np.array([[F, 0, W/2], [0, F, H/2], [0, 0, 1.]])
def pick(n): return [cv2.imread(texs[int(i)]) for i in rng.choice(len(texs), n, replace=False)]
def sheet(Z, m, tw, th):   # world extent m x frame footprint at depth Z, texture tw x th px, centred on the axis
    s = m*W*Z/F/tw; return dict(Z=Z, s=s, x0=-tw*s/2, y0=-th*s/2)
# far: 4x4 mosaic, flipped alternately
ims = pick(16); rows = []
for r in range(4):
    row = []
    for c in range(4):
        im = cv2.resize(ims[r*4+c], (540, 960))
        if c % 2: im = im[:, ::-1]
        if r % 2: im = im[::-1]
        row.append(im)
    rows.append(np.hstack(row))
far = np.ascontiguousarray(np.vstack(rows)); fara = np.full(far.shape[:2], 255, np.uint8)
# char plane: 6 elliptical cards with ink outline on a transparent sheet (sheet = 1.7 x footprint)
TW, TH = 1836, 3264; mid = np.zeros((TH, TW, 3), np.uint8); mida = np.zeros((TH, TW), np.uint8)
for k, im in enumerate(pick(6)):
    im = cv2.resize(im, (540, 960)); cw, ch = 300, 440; x0 = int(110 + (k % 3)*560 + rng.integers(-40, 40)); y0 = int(500 + (k//3)*1250 + rng.integers(-150, 250))
    crop = im[260:260+ch, 120:120+cw]; m = np.zeros((ch, cw), np.uint8); cv2.ellipse(m, (cw//2, ch//2), (cw//2-4, ch//2-4), 0, 0, 360, 255, -1)
    mid[y0:y0+ch, x0:x0+cw][m > 0] = crop[m > 0]; mida[y0:y0+ch, x0:x0+cw] = m
    cv2.ellipse(mid[y0:y0+ch, x0:x0+cw], (cw//2, ch//2), (cw//2-4, ch//2-4), 0, 0, 360, (20, 20, 30), 7)
# near plane: two posts + bush along the bottom (sheet = 1.5 x footprint)
NW, NH = 1620, 2880; near = np.zeros((NH, NW, 3), np.uint8); neara = np.zeros((NH, NW), np.uint8); pim = pick(2)
for x0 in (int(NW*0.22), int(NW*0.74)):
    t = cv2.resize(pim[0], (120, NH)); near[:, x0:x0+120] = t; neara[:, x0:x0+120] = 255; cv2.rectangle(near, (x0, 0), (x0+119, NH-1), (15, 15, 25), 6)
by = int(NH*0.80); t = cv2.resize(pim[1], (NW, NH-by)); bm = np.zeros((NH-by, NW), np.uint8)
for k in range(10): cv2.circle(bm, (int(k*175+40), int(rng.integers(170, 330))), int(rng.integers(110, 190)), 255, -1)
bm[300:] = 255; near[by:][bm > 0] = t[bm > 0]; neara[by:][bm > 0] = 255
PL = [dict(name='far', tex=far, a=fara, **sheet(ZF, 2.2, far.shape[1], far.shape[0])),
      dict(name='char', tex=mid, a=mida, **sheet(ZC, 1.7, TW, TH)),
      dict(name='near', tex=near, a=neara, **sheet(ZN, 1.5, NW, NH))]
def Rm(yaw, pitch, roll):
    a, b, c = np.radians([yaw, pitch, roll])
    Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    return Rz @ Rx @ Ry
def Hom(p, pose):
    C, R = np.array(pose[:3]), Rm(*pose[3:])
    M = np.stack([R[:, 0]*p['s'], R[:, 1]*p['s'], R @ (np.array([p['x0'], p['y0'], p['Z']]) - C)], 1)
    return K @ M
def ease(kind, u):
    if kind == 'linear': return u
    if kind == 'ease-in': return u**2.2
    if kind == 'ease-out': return 1-(1-u)**2.2
    return 0.5-0.5*np.cos(np.pi*u)
U = lambda a, b: float(rng.uniform(a, b)); sg = lambda: float(rng.choice([-1, 1]))
cap = ZN - 0.9   # never pass the near plane
lib = {
 'push-in':        lambda: (int(rng.integers(40, 90)), str(rng.choice(['linear', 'ease-in-out'])), [0, 0, min(U(0.15, 0.4)*ZC, cap), 0, 0, 0]),
 'crash push':     lambda: (int(rng.integers(6, 12)), 'ease-in', [0, 0, min(U(0.1, 0.25)*ZC, cap), 0, 0, 0]),
 'pull-out':       lambda: (int(rng.integers(40, 80)), 'ease-out', [0, 0, -U(0.3, 0.8)*ZC, 0, 0, 0]),
 'pan':            lambda: (int(rng.integers(20, 40)), 'ease-in-out', [0, 0, 0, sg()*U(4, 10), 0, 0]),
 'truck':          lambda: (int(rng.integers(25, 50)), 'ease-in-out', [sg()*U(0.06, 0.15)*ZC, 0, 0, 0, 0, 0]),
 'tilt':           lambda: (int(rng.integers(18, 34)), 'ease-in-out', [0, 0, 0, 0, sg()*U(4, 8), 0]),
 'crane':          lambda: (int(rng.integers(25, 45)), 'ease-out', [0, sg()*U(0.06, 0.14)*ZC, 0, 0, 0, 0]),
 'roll':           lambda: (int(rng.integers(14, 30)), 'ease-in-out', [0, 0, 0, 0, 0, sg()*U(2, 8)]),
 'orbit':          lambda: (int(rng.integers(35, 60)), 'ease-in-out', None),
 'push+pan':       lambda: (int(rng.integers(35, 70)), 'ease-in-out', [0, 0, min(U(0.15, 0.3)*ZC, cap), sg()*U(3, 7), 0, 0]),
 'drift':          lambda: (int(rng.integers(30, 60)), 'linear', [sg()*U(0.02, 0.05)*ZC, U(-0.02, 0.02)*ZC, U(0, 0.05)*ZC, 0, 0, 0]),
 'push+roll':      lambda: (int(rng.integers(30, 60)), 'ease-in-out', [0, 0, min(U(0.15, 0.3)*ZC, cap), 0, 0, sg()*U(2, 6)]),
}
names = ['push-in', 'push-in', 'crash push', 'pull-out', 'pull-out', 'pan', 'truck', 'tilt', 'crane', 'roll', 'orbit', 'push+pan', 'drift' if seed % 2 else 'push+roll']
rng.shuffle(names)
poses = []; seg = []; moves = []
for si, nm in enumerate(names):
    base = np.array([U(-0.3, 0.3), U(-0.3, 0.3), 0, U(-2, 2), U(-2, 2), U(-1, 1)])
    for _ in range(int(rng.integers(8, 13))): poses.append(base.copy()); seg.append(si)
    L, es, d = lib[nm]()
    if nm == 'orbit':
        dx = sg()*U(0.12, 0.25)*ZC; d = [dx, 0, 0, -np.degrees(np.arctan2(dx, ZC)), 0, 0]   # circle the char plane
    d = np.array(d, float); a = len(poses) + 1
    for k in range(1, L+1): poses.append(base + d*ease(es, k/L)); seg.append(si)
    moves.append(dict(type=nm, start_f=a, end_f=len(poses), ease=es, delta=[round(float(x), 5) for x in d]))
    for _ in range(int(rng.integers(6, 11))): poses.append(poses[-1].copy()); seg.append(si)
N = len(poses)
card = np.zeros((260, 200, 3), np.uint8); card[:] = (40, 200, 250); cv2.circle(card, (100, 90), 70, (255, 255, 255), -1); cv2.circle(card, (100, 90), 70, (20, 20, 40), 8)
def render(pose):
    acc = np.zeros((H, W, 3), np.float32)
    for p in PL:
        Hm = Hom(p, pose); im = cv2.warpPerspective(p['tex'], Hm, (W, H), flags=cv2.INTER_LINEAR)
        al = cv2.warpPerspective(p['a'], Hm, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)/255
        acc = acc*(1-al[..., None]) + im.astype(np.float32)*al[..., None]
    return acc
def labmap(pose):
    lab = np.zeros((H//8, W//8), np.uint8); S = np.diag([1/8, 1/8, 1.])
    for li, p in enumerate(PL):
        al = cv2.warpPerspective(p['a'], S @ Hom(p, pose), (W//8, H//8), flags=cv2.INTER_LINEAR); lab[al > 127] = li+1
    return lab
def nb(n, dn):   # neighbour pose inside the same segment (no blur across cuts)
    m = n + dn
    return poses[m] if 0 <= m < N and seg[m] == seg[n] else poses[n]
app = [poses[n] + (nb(n, -1) + nb(n, 1) - 2*poses[n])/12.0 for n in range(N)]   # apparent pose of the blurred frame
TRUTH_ONLY = '--truth-only' in sys.argv
if not TRUTH_ONLY:
    vw = cv2.VideoWriter(out+'/raw.avi', cv2.VideoWriter_fourcc(*'MJPG'), 30, (W, H))
    for n in range(N):
        p0 = poses[n]; subs = [p0 + (nb(n, -1)-p0)*0.25, p0, p0 + (nb(n, 1)-p0)*0.25]
        fr = sum(render(s) for s in subs)/3
        fr = cv2.GaussianBlur(fr, (0, 0), 0.8); fr = cv2.addWeighted(fr, 1.6, cv2.GaussianBlur(fr, (0, 0), 2.0), -0.6, 0)
        fr = np.clip(fr, 0, 255).astype(np.uint8)
        x = int(120 + (n*7) % 700); y = int(500 + 100*np.sin(n/7.0)); fr[y:y+260, x:x+200] = card
        cv2.putText(fr, 'word %d' % (n//9), (380, 1370), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (255, 255, 255), 8)
        vw.write(fr)
    vw.release(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out+'/raw.avi', '-c:v', 'libx264', '-b:v', '5000k', '-pix_fmt', 'yuv420p', out+'/clip.mp4']); os.remove(out+'/raw.avi')
labels = np.stack([labmap(app[n]) for n in range(N)])
np.savez_compressed(out+'/labels.npz', labels=labels)
# ---- truth per move
gy, gx = np.mgrid[int(H*.25):int(H*.75):8, int(W*.25):int(W*.75):8]; G = np.stack([gx.ravel(), gy.ravel(), np.ones(gx.size)]).astype(np.float64)
def simc(Hm):   # similarity at the frame centre summarising a homography over the central grid
    q = Hm @ G; q = q[:2]/q[2]
    M, _ = cv2.estimateAffinePartial2D(G[:2].T.astype(np.float32), q.T.astype(np.float32), method=cv2.LMEDS)
    s = float(np.hypot(M[0, 0], M[1, 0])); r = float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))); c = np.array([W/2, H/2]); c2 = M[:, :2] @ c + M[:, 2]
    return dict(dx=float((c2[0]-c[0])/W*100), dy=float((c2[1]-c[1])/H*100), scale=s, rot=r)
def path(p, a0, b0):
    t = 0.0
    for n in range(a0+1, b0+1):
        g = simc(Hom(p, app[n]) @ np.linalg.inv(Hom(p, app[n-1])))
        t += np.sqrt(g['dx']**2 + (g['dy']*H/W)**2 + (50*np.log(g['scale']))**2)
    return t
for m in moves:
    a0, b0 = m['start_f'] - 2, m['end_f'] - 1   # 0-based indices of frame a-1 and frame b
    lay = {}
    for p in PL:
        g = simc(Hom(p, app[b0]) @ np.linalg.inv(Hom(p, app[a0]))); g['path'] = path(p, a0, b0); lay[p['name']] = {k: round(v, 6) for k, v in g.items()}
    lab = labels[a0]; cover = {p['name']: round(float((lab == i+1).mean()), 4) for i, p in enumerate(PL)}
    d = app[b0] - app[a0]
    m.update(dict(window=[a0+1, b0+1], layers=lay, scale_ratio=lay['char']['scale'], pan=lay['far']['dx'], tilt=lay['far']['dy'],
                  roll=round(float(d[5]), 5), yaw=round(float(d[3]), 5), pitch=round(float(d[4]), 5),
                  parallax_screen=round(lay['near']['path']/max(lay['far']['path'], 1e-9), 5), far_path=lay['far']['path'],
                  depth_ratio=round(ZF/ZN, 5), cover=cover))
    m['rank_scored'] = bool(m['parallax_screen'] >= 1.25 and m['far_path'] >= 0.3)
json.dump(dict(n=N, W=W, H=H, F=F, Z=dict(far=ZF, char=ZC, near=ZN), moves=moves, poses=[[round(float(x), 6) for x in p] for p in poses], seg=seg), open(out+'/truth.json', 'w'))
print(out, N, [(m['type'], m['start_f'], m['end_f'], round(m['scale_ratio'], 3), round(m['pan'], 2), round(m['parallax_screen'], 2)) for m in moves])
