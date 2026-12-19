#!/usr/bin/env python3
"""cam4_synth.py OUTDIR SEED TEXDIR1 TEXDIR2 - synthetic 3-plane parallax clip with a true 3D pinhole camera.
Planes at Z=4 (FG posts), 10 (character cards), 30 (BG). Scripted camera moves (crash push, pull-out, pan, tilt,
truck/drift, crane, orbit, roll, impact jolt) with eases and holds. 3-subframe motion blur, Gaussian blur + unsharp,
x264 5 Mbit/s. Writes clip.mp4 and truth.json (per frame pair: per plane similarity, per band similarity,
screen speed, from exact plane homographies and the per-pixel top-plane label)."""
import sys, os, json, glob, subprocess, numpy as np, cv2
out, seed = sys.argv[1], int(sys.argv[2]); os.makedirs(out, exist_ok=True); rng = np.random.default_rng(seed)
texs = sorted(glob.glob(sys.argv[3] + '/f*.jpg')) + sorted(glob.glob(sys.argv[4] + '/f*.jpg'))
W, H, F = 1080, 1920, 1400.0
K = np.array([[F, 0, W/2], [0, F, H/2], [0, 0, 1.]])
def pick(n): return [cv2.imread(texs[int(i)]) for i in rng.choice(len(texs), n, replace=False)]
# --- BG plane Z=30: 4x4 mosaic of 540x960 frames (flipped alternately to avoid seams)
ims = pick(16); rows = []
for r in range(4):
    row = []
    for c in range(4):
        im = cv2.resize(ims[r*4+c], (540, 960));
        if c % 2: im = im[:, ::-1]
        if r % 2: im = im[::-1]
        row.append(im)
    rows.append(np.hstack(row))
bg = np.vstack(rows); bga = np.full(bg.shape[:2], 255, np.uint8)
# --- MID plane Z=10: 5 elliptical cards from frame crops on a transparent sheet
mid = np.zeros((1800, 2000, 3), np.uint8); mida = np.zeros((1800, 2000), np.uint8)
for k, im in enumerate(pick(5)):
    im = cv2.resize(im, (540, 960)); cw, ch = 300, 420; x0 = 60 + k*380; y0 = int(rng.integers(150, 1200))
    crop = im[270:270+ch, 120:120+cw]; m = np.zeros((ch, cw), np.uint8); cv2.ellipse(m, (cw//2, ch//2), (cw//2-4, ch//2-4), 0, 0, 360, 255, -1)
    mid[y0:y0+ch, x0:x0+cw][m > 0] = crop[m > 0]; mida[y0:y0+ch, x0:x0+cw] = m
    cv2.ellipse(mid[y0:y0+ch, x0:x0+cw], (cw//2, ch//2), (cw//2-4, ch//2-4), 0, 0, 360, (20, 20, 30), 6)
# --- FG plane Z=4: two textured posts + a bush at the bottom
fg = np.zeros((2500, 2000, 3), np.uint8); fga = np.zeros((2500, 2000), np.uint8); pim = pick(2)
for x0 in (230, 1600):
    t = cv2.resize(pim[0], (170, 2500)); fg[:, x0:x0+170] = t; fga[:, x0:x0+170] = 255; cv2.rectangle(fg, (x0, 0), (x0+169, 2499), (15, 15, 25), 6)
t = cv2.resize(pim[1], (2000, 500)); bm = np.zeros((500, 2000), np.uint8)
for k in range(9): cv2.circle(bm, (int(k*250+60), int(rng.integers(250, 420))), int(rng.integers(110, 200)), 255, -1)
fg[2000:][bm > 0] = t[bm > 0]; fga[2000:][bm > 0] = 255
# plane: (texture, alpha, Z, world units per tex px, world x0, y0)
PL = [dict(name='BG', tex=bg, a=bga, Z=30.0, s=0.0108), dict(name='MID', tex=mid, a=mida, Z=10.0, s=0.0065), dict(name='FG', tex=fg, a=fga, Z=4.0, s=0.0021)]
for p in PL: p['x0'] = -p['tex'].shape[1]*p['s']/2; p['y0'] = -p['tex'].shape[0]*p['s']/2
PL[2]['y0'] = -1.6   # FG sits low: posts from y=-1.6 down
GROUND = seed >= 3   # clips from seed 3 on add a receding ground plane (y = +2.2, Z 2.5..40) drawn after BG, before MID
if GROUND:
    gi = pick(4); gt = np.vstack([np.hstack([cv2.resize(gi[0], (540, 960)), cv2.resize(gi[1], (540, 960))[:, ::-1]]), np.hstack([cv2.resize(gi[2], (540, 960))[::-1], cv2.resize(gi[3], (540, 960))])])
    gp = dict(name='GROUND', tex=gt, a=np.full(gt.shape[:2], 255, np.uint8), ground=True, Yg=2.2, s=40.0/gt.shape[0]); gp['x0'] = -gt.shape[1]*gp['s']/2; gp['z0'] = 2.5
    PL.insert(1, gp)
def Rm(yaw, pitch, roll):
    a, b, c = np.radians([yaw, pitch, roll])
    Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    return Rz @ Rx @ Ry
def Hom(p, pose):
    C, R = np.array(pose[:3]), Rm(*pose[3:])
    if p.get('ground'):   # texture u -> world X, texture v -> world Z (far rows first: v=0 at Z = z0 + 40)
        M = np.stack([R[:, 0]*p['s'], -R[:, 2]*p['s'], R @ (np.array([p['x0'], p['Yg'], p['z0'] + p['tex'].shape[0]*p['s']]) - C)], 1); return K @ M
    M = np.stack([R[:, 0]*p['s'], R[:, 1]*p['s'], R @ (np.array([p['x0'], p['y0'], p['Z']]) - C)], 1)
    return K @ M
def ease(kind, u):
    if kind == 'linear': return u
    if kind == 'ease-in': return u**2.2
    if kind == 'ease-out': return 1-(1-u)**2.2
    return 0.5-0.5*np.cos(np.pi*u)
# --- move script: pose = (cx, cy, cz, yaw, pitch, roll)
U = lambda a, b: float(rng.uniform(a, b)); sg = lambda: float(rng.choice([-1, 1]))
lib = {
 'crash push': lambda: (int(rng.integers(6, 10)), 'ease-in', [0, 0, U(1.0, 1.6), 0, 0, 0]),
 'reveal pull-out': lambda: (int(rng.integers(30, 50)), 'ease-out', [0, 0, -U(2.0, 4.0), 0, 0, 0]),
 'pan': lambda: (int(rng.integers(20, 36)), 'ease-in-out', [0, 0, 0, sg()*U(5, 10), 0, 0]),
 'tilt': lambda: (int(rng.integers(18, 30)), 'ease-in-out', [0, 0, 0, 0, sg()*U(4, 8), 0]),
 'drift': lambda: (int(rng.integers(40, 60)), 'linear', [sg()*U(0.6, 1.2), 0, 0, 0, 0, 0]),
 'crane': lambda: (int(rng.integers(25, 40)), 'ease-out', [0, -U(1.0, 2.0), 0, 0, 0, 0]),
 'orbit': lambda: (int(rng.integers(35, 50)), 'ease-in-out', None),
 'roll': lambda: (int(rng.integers(14, 22)), 'ease-in-out', [0, 0, 0, 0, 0, sg()*U(3, 6)]),
}
names = list(lib.keys()); rng.shuffle(names); names.insert(int(rng.integers(2, 6)), 'impact jolt')
pose = np.zeros(6); poses = []; truth_moves = []; f = 1
def hold(n):
    global f
    for _ in range(n): poses.append(pose.copy()); f += 1
hold(int(rng.integers(8, 14)))
for nm in names:
    if nm == 'impact jolt':
        L = 6; a = f; amp = U(0.12, 0.2); rl = U(1.0, 2.0)
        for k in range(L):
            d = np.exp(-k/2.0)*np.cos(k*np.pi*0.9); p = pose.copy(); p[1] += amp*d; p[5] += rl*d*(k < L-1); poses.append(p); f += 1
        truth_moves.append(dict(type=nm, start_f=a, end_f=f-1, ease='snap')); hold(int(rng.integers(8, 14))); continue
    L, es, d = lib[nm]()
    if nm == 'orbit':
        dx = sg()*U(1.2, 2.0); d = [dx, 0, 0, -np.degrees(np.arctan2(dx, 10.0)), 0, 0]   # circle the MID plane
    d = np.array(d); a = f; p0 = pose.copy()
    for k in range(1, L+1): pose = p0 + d*ease(es, k/L); poses.append(pose.copy()); f += 1
    truth_moves.append(dict(type=nm, start_f=a, end_f=f-1, ease=es, delta=[round(x, 4) for x in d])); hold(int(rng.integers(8, 16)))
N = len(poses)
# --- render
card = np.zeros((260, 200, 3), np.uint8); card[:] = (40, 200, 250); cv2.circle(card, (100, 90), 70, (255, 255, 255), -1); cv2.circle(card, (100, 90), 70, (20, 20, 40), 8)
def render(pose, label=False):
    acc = np.zeros((H, W, 3), np.float32); lab = np.zeros((H, W), np.uint8)
    for li, p in enumerate(PL):
        Hm = Hom(p, pose); im = cv2.warpPerspective(p['tex'], Hm, (W, H), flags=cv2.INTER_LINEAR)
        al = cv2.warpPerspective(p['a'], Hm, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)/255
        acc = acc*(1-al[..., None]) + im.astype(np.float32)*al[..., None]
        if label: lab[al > 0.5] = li+1
    return acc, lab
TRUTH_ONLY = len(sys.argv) > 5 and sys.argv[5] == '--truth-only'   # same seed -> same planes and poses; skips the video
def labmap(pose):
    lab = np.zeros((H//8, W//8), np.uint8); S = np.diag([1/8, 1/8, 1.])
    for li, p in enumerate(PL):
        al = cv2.warpPerspective(p['a'], S @ Hom(p, pose), (W//8, H//8), flags=cv2.INTER_LINEAR); lab[al > 127] = li+1
    return lab
if TRUTH_ONLY: labels = [labmap(p) for p in poses]
else: vw = cv2.VideoWriter(out+'/raw.avi', cv2.VideoWriter_fourcc(*'MJPG'), 30, (W, H)); labels = []
for n in (range(0) if TRUTH_ONLY else range(N)):
    p0 = poses[n]; pp = poses[n-1] if n else p0; pn = poses[n+1] if n+1 < N else p0
    subs = [p0 + (pp-p0)*0.25, p0, p0 + (pn-p0)*0.25]   # shutter ~ half a frame
    fr = sum(render(s)[0] for s in subs)/3; _, lab = render(p0, True); labels.append(lab[::8, ::8].copy())
    fr = cv2.GaussianBlur(fr, (0, 0), 0.8); fr = cv2.addWeighted(fr, 1.6, cv2.GaussianBlur(fr, (0, 0), 2.0), -0.6, 0)
    fr = np.clip(fr, 0, 255).astype(np.uint8)
    x = int(120 + (n*7) % 700); y = int(500 + 100*np.sin(n/7.0)); fr[y:y+260, x:x+200] = card   # moving FG card (not camera)
    cv2.putText(fr, 'word %d' % (n//9), (380, 1370), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (255, 255, 255), 8)
    vw.write(fr)
if not TRUTH_ONLY: vw.release(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out+'/raw.avi', '-c:v', 'libx264', '-b:v', '5000k', '-pix_fmt', 'yuv420p', out+'/clip.mp4']); os.remove(out+'/raw.avi')
# --- truth per frame pair (recorded at frame n+1, 1-based), same conventions as the trackers
ys, xs = np.mgrid[0:H:8, 0:W:8]; pts = np.stack([xs.ravel(), ys.ravel(), np.ones(xs.size)], 0).astype(np.float64)
capm = ~((ys.ravel() > .655*H) & (ys.ravel() < .745*H))
def simfit(a, b, cen=(W/2, H/2)):
    M, _ = cv2.estimateAffinePartial2D(a.astype(np.float32), b.astype(np.float32), method=cv2.LMEDS)
    s = float(np.hypot(M[0, 0], M[1, 0])); r = float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))); c = np.array(cen, float); c2 = M[:, :2] @ c + M[:, 2]
    return [round(float((c2[0]-c[0])/W*100), 5), round(float((c2[1]-c[1])/W*100), 5), round(float(np.log(s)), 6), round(r, 5)]
bands = {'top': (0, .30), 'mid': (.30, .655), 'bot': (.745, 1.0)}
pairs = [None]
# apparent pose of each rendered (3-subframe blurred) frame = mean of its subframe poses (amendment 4: truth bug fix for jolts)
app = [poses[n] + ((poses[n-1] if n else poses[n]) + (poses[n+1] if n+1 < N else poses[n]) - 2*poses[n])/12.0 for n in range(N)]
for n in range(1, N):
    lab = labels[n-1].ravel(); flow = np.zeros((2, pts.shape[1])); rec = {'planes': {}, 'bands': {}}
    for li, p in enumerate(PL):
        G = Hom(p, app[n]) @ np.linalg.inv(Hom(p, app[n-1])); q = G @ pts; q = q[:2]/q[2]
        sel = (lab == li+1) & capm
        flow[:, lab == li+1] = (q - pts[:2])[:, lab == li+1]
        if sel.sum() >= 30:
            fit = simfit(pts[:2, sel].T, q[:, sel].T); rec['planes'][p['name']] = fit + [round(float(np.mean(np.hypot(*(q[:, sel]-pts[:2, sel])))/W*100), 5), int(sel.sum())]
    mag = np.hypot(*flow)/W*100; vis = (lab > 0) & capm
    rec['screen_speed'] = round(float(np.median(mag[vis])), 5)
    for bn, (y0, y1) in bands.items():
        sel = vis & (pts[1] >= y0*H) & (pts[1] < y1*H); a = pts[:2, sel].T; b = a + flow[:, sel].T
        rec['bands'][bn] = simfit(a, b) + [round(float(np.mean(mag[sel])), 5)]
        cnt = [(int(((lab == li+1) & sel).sum()), li) for li in range(len(PL))]; c0, li = max(cnt)
        s2 = (lab == li+1) & sel; a2 = pts[:2, s2].T; b2 = a2 + flow[:, s2].T
        rec.setdefault('bandlayer', {})[bn] = simfit(a2, b2, (W/2, (y0+y1)/2*H)) + [round(float(np.mean(mag[s2])), 5), round(c0/max(sel.sum(), 1), 3), PL[li]['name']]
    pairs.append(rec)
json.dump(dict(n=N, moves=truth_moves, pairs=pairs, poses=[[round(float(x), 5) for x in p] for p in poses]), open(out+'/truth.json', 'w'))
print(out, N, [(m['type'], m['start_f'], m['end_f']) for m in truth_moves])
