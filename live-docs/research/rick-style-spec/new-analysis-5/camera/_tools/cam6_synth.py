#!/usr/bin/env python3
"""cam6_synth.py OUTDIR SEED F NMOVES [TYPES...] - harder known-answer clip for the v6 camera solve (loop 4).
3 fronto-parallel card planes (far mosaic / character plane with static props + 2 walking characters ~12 % of frame / near posts+bush),
pinhole camera with focal F (px at 1080 W), long compound moves (100-300 f) with one ease class, hand-held wobble, whip-pan inserts,
cuts in the tracked layers (far texture + props swap, camera continues), screen-locked logo, moving sticker, caption.
Rendered at 540x960 with shutter sub-frames, upscaled x2, blur 0.8 + unsharp, x264 5 Mbit/s 1080x1920.
Writes clip.mp4, truth.json, labels.npz (label maps at 135x240 for frames a-1 and shot starts)."""
import sys, os, json, glob, subprocess, numpy as np, cv2
cv2.setNumThreads(1)
out, seed, F, NM = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); os.makedirs(out, exist_ok=True)
TYPES_ARG = sys.argv[5:]
rng = np.random.default_rng(seed)
VIDS = ('03_7xS87iActkU', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '12_0m6G8pDtzNs', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY')
texs = sum([sorted(glob.glob('/root/work/%s/frames-540/f*.jpg' % v))[::9] for v in VIDS], [])
RW, RH = 540, 960; Fr = F/2.0
K = np.array([[Fr, 0, RW/2], [0, Fr, RH/2], [0, 0, 1.]])
U = lambda a, b: float(rng.uniform(a, b)); sg = lambda: float(rng.choice([-1, 1]))
def img(): return cv2.imread(texs[int(rng.integers(len(texs)))])
ZF, ZC, ZN = U(25, 40), U(8, 12), U(3, 5)

def far_tex():   # 5 x 3 tiles of 540 x 960, alternately flipped; 1 texel = 1 screen px at depth ZF (base pose)
    rows = []
    for r in range(3):
        row = []
        for c in range(5):
            t = cv2.resize(img(), (RW, RH))
            if c % 2: t = t[:, ::-1]
            if r % 2: t = t[::-1]
            row.append(t)
        rows.append(np.hstack(row))
    t = np.ascontiguousarray(np.vstack(rows)); a = np.full(t.shape[:2], 255, np.uint8)
    return np.dstack([t, a])

def blob(w, h, src, kind):
    t = cv2.resize(src, (w, h)); m = np.zeros((h, w), np.uint8)
    if kind == 'prop':
        cv2.ellipse(m, (w//2, h//2), (w//2-3, h//2-3), 0, 0, 360, 255, -1)
    else:   # walker: body ellipse + head circle
        cv2.ellipse(m, (w//2, int(h*0.62)), (w//2-3, int(h*0.36)), 0, 0, 360, 255, -1); cv2.circle(m, (w//2, int(h*0.17)), int(w*0.33), 255, -1)
    c = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; t = t.copy(); t[m == 0] = 0; cv2.drawContours(t, c, -1, (20, 20, 30), 4)
    return np.dstack([t, m])

def char_tex():   # 3 x footprint wide, 1.7 x high; 9 props (105 x 185) in the middle band
    TW, TH = 3*RW, int(1.7*RH); t = np.zeros((TH, TW, 4), np.uint8)
    for k in range(9):
        b = blob(105, 185, img(), 'prop'); x0 = int(k*TW/9 + rng.integers(10, TW/9 - 115)); y0 = int(TH/2 + rng.integers(-230, 110))
        reg = t[y0:y0+185, x0:x0+105]; al = b[..., 3:] > 0; reg[:] = np.where(al, b, reg)
    return t

def near_tex():   # 3 x footprint wide, 1.5 x high: 5 posts + bush along the bottom
    NW, NH = 3*RW, int(1.5*RH); t = np.zeros((NH, NW, 4), np.uint8); src = img()
    for k in range(5):
        x0 = int((k+0.5)*NW/5 + rng.integers(-60, 60)); p = cv2.resize(src, (50, NH)); t[:, x0:x0+50, :3] = p; t[:, x0:x0+50, 3] = 255
        cv2.rectangle(t, (x0, 0), (x0+49, NH-1), (15, 15, 25, 255), 3)
    by = int(NH*0.80); b = cv2.resize(img(), (NW, NH-by)); bm = np.zeros((NH-by, NW), np.uint8)
    for k in range(18): cv2.circle(bm, (int(k*NW/17), int(rng.integers(70, 150))), int(rng.integers(50, 90)), 255, -1)
    bm[140:] = 255; reg = t[by:]; reg[bm > 0, :3] = b[bm > 0]; reg[bm > 0, 3] = 255
    return t

def plane(tex, Z):
    s = Z/Fr; th, tw = tex.shape[:2]; return dict(tex=tex, Z=Z, s=s, x0=-tw*s/2, y0=-th*s/2)

def Rm(yaw, pitch, roll):
    a, b, c = np.radians([yaw, pitch, roll])
    Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
    return Rz @ Rx @ Ry
def Hom(p, pose, du=0.0, dv=0.0):   # texel (u, v) of plane p (offset du, dv texels) -> render image
    C, R = np.array(pose[:3]), Rm(*pose[3:])
    M = np.stack([R[:, 0]*p['s'], R[:, 1]*p['s'], R @ (np.array([p['x0'] + du*p['s'], p['y0'] + dv*p['s'], p['Z']]) - C)], 1)
    return K @ M
def ease(kind, u):
    u = np.clip(u, 0, 1)
    if kind == 'linear': return u
    if kind == 'ease-in': return u**2.2
    if kind == 'ease-out': return 1-(1-u)**2.2
    return 0.5-0.5*np.cos(np.pi*u)
cap = ZN - 0.9
def delta(nm):
    z = lambda lo, hi: min(U(lo, hi)*ZC, cap)
    if nm == 'push-in': return [U(-.03, .03)*ZC, U(-.03, .03)*ZC, z(0.15, 0.45), U(-2, 2), U(-1.5, 1.5), U(-0.4, 0.4)]
    if nm == 'pull-out': return [U(-.03, .03)*ZC, U(-.03, .03)*ZC, -U(0.4, 1.0)*ZC, U(-2, 2), U(-1.5, 1.5), U(-0.4, 0.4)]
    if nm == 'pan': return [0, 0, 0, sg()*U(8, 22), U(-2, 2), U(-0.4, 0.4)]
    if nm == 'truck':
        dx = sg()*U(0.10, 0.30)*ZC
        return [dx, 0, 0, (-np.degrees(np.arctan2(dx, ZC)) if rng.random() < 0.5 else U(-1, 1)), 0, U(-0.3, 0.3)]   # half are orbits
    if nm == 'tilt': return ([0, 0, 0, U(-1, 1), sg()*U(5, 12), 0] if rng.random() < 0.5 else [0, sg()*U(0.08, 0.2)*ZC, 0, 0, U(-1, 1), 0])
    if nm == 'roll': return [0, 0, z(0.0, 0.25), U(-2, 2), 0, sg()*U(3, 10)]
    if nm == 'push+pan': return [0, 0, z(0.15, 0.35), sg()*U(5, 15), U(-1, 1), U(-0.3, 0.3)]
    if nm == 'drift': return [sg()*U(0.02, 0.05)*ZC, U(-0.02, 0.02)*ZC, U(0, 0.06)*ZC, U(-0.5, 0.5), U(-0.5, 0.5), 0]
    if nm == 'push+truck': return [sg()*U(0.08, 0.2)*ZC, 0, z(0.15, 0.35), U(-2, 2), 0, U(-0.3, 0.3)]
    raise ValueError(nm)
POOL = ['push-in']*10 + ['pull-out']*8 + ['pan']*8 + ['truck']*8 + ['tilt']*6 + ['roll']*6 + ['push+pan']*8 + ['drift']*4 + ['push+truck']*6
if TYPES_ARG: names = TYPES_ARG
else:
    gi = (seed - 61) % 8; perm = np.random.default_rng(6100).permutation(len(POOL)); names = [POOL[i] for i in perm[gi*8:(gi+1)*8]] if seed >= 61 else list(rng.choice(POOL, NM))
names = names[:NM]
# ---- schedule: per move base pose, hold, move L frames, hold; continuous pose(t) for sub-frame blur
moves = []; frames = []   # frames: list of (move index, t local, texset index)
logo = np.zeros((70, 70, 3), np.uint8); logo[:] = (30, 30, 200); cv2.putText(logo, 'R', (14, 56), cv2.FONT_HERSHEY_SIMPLEX, 2.0, (255, 255, 255), 5)
sticker = np.zeros((110, 90, 3), np.uint8); sticker[:] = (40, 200, 250); cv2.circle(sticker, (45, 45), 34, (255, 255, 255), -1); cv2.circle(sticker, (45, 45), 34, (20, 20, 40), 4)
for mi, nm in enumerate(names):
    L = int(rng.integers(100, 301)); es = str(rng.choice(['linear', 'ease-in', 'ease-out', 'ease-in-out']))
    base = np.array([U(-0.2, 0.2), U(-0.2, 0.2), 0, U(-2, 2), U(-2, 2), U(-1, 1)]); d = np.array(delta(nm), float)
    whip = None
    if rng.random() < 1/3:
        lw = int(rng.integers(6, 13)); st = int(rng.integers(int(0.2*L), int(0.8*L) - lw)); amp = sg()*U(15, 35)
        if abs(base[3] + d[3] + amp) > 40: amp = -amp
        whip = dict(start=st, len=lw, yaw=amp)
    cut = int(rng.integers(int(0.25*L), int(0.75*L))) if rng.random() < 1/3 else None
    wob = dict(amp=[U(0.03, 0.12), U(0.03, 0.12)], per=[U(18, 50), U(18, 50)], ph=[U(0, 6.28), U(0, 6.28)])
    h0, h1 = int(rng.integers(6, 11)), int(rng.integers(6, 11))
    walk = [dict(u0=U(0.1, 0.9), v0=U(-0.12, 0.08), vx=sg()*U(0.2, 0.8)/100*RW, bob=U(1, 4)) for _ in range(2)]
    moves.append(dict(type=nm, ease=es, L=L, base=base.tolist(), delta=d.tolist(), whip=whip, cut=cut, wob=wob, hold=[h0, h1], walk=walk))
    texsets = [dict(far=plane(far_tex(), ZF), char=plane(char_tex(), ZC))]
    if cut is not None: texsets.append(dict(far=plane(far_tex(), ZF), char=plane(char_tex(), ZC)))
    moves[-1]['_tex'] = texsets; moves[-1]['_near'] = plane(near_tex(), ZN)
    moves[-1]['_walkers'] = [blob(100, 190, img(), 'walker') for _ in range(2)]
    for t in range(-h0, L + h1 + 1): frames.append((mi, t))
def pose(m, t):
    L = m['L']; tt = np.clip(t, 0, L); p = np.array(m['base']) + np.array(m['delta'])*ease(m['ease'], tt/L)
    w = m['whip']
    if w: p[3] += w['yaw']*ease('ease-in-out', (tt - w['start'])/w['len'])
    wb = m['wob']; p[3] += wb['amp'][0]*np.sin(2*np.pi*tt/wb['per'][0] + wb['ph'][0]); p[4] += wb['amp'][1]*np.sin(2*np.pi*tt/wb['per'][1] + wb['ph'][1])
    return p
def in_whip(m, t):
    w = m['whip']; return bool(w) and w['start'] - 1 <= t <= w['start'] + w['len'] + 1
def texset(m, t): return m['_tex'][1] if (m['cut'] is not None and t >= m['cut']) else m['_tex'][0]
def walker_pos(m, k, t):   # texel offset on the char sheet for walker k at local time t (global motion, not camera)
    w = m['walk'][k]; P = m['_tex'][0]['char']; TW, TH = P['tex'].shape[1], P['tex'].shape[0]
    # sheet is centred on the axis; visible footprint ~ RW x RH texels around the centre
    u = TW/2 + (w['u0'] - 0.5)*RW + w['vx']*(t + m['hold'][0]); v = TH/2 + w['v0']*RH - 95 + w['bob']*np.sin(t/4.0)
    return u - 50, v
def render(m, t, subs):
    acc = np.zeros((RH, RW, 3), np.float32); ts = texset(m, round(t))
    for s in subs:
        p = pose(m, s); fr = np.zeros((RH, RW, 3), np.float32)
        layers = [(ts['far'], 0, 0, ts['far']['tex']), (ts['char'], 0, 0, ts['char']['tex'])]
        for k in range(2):
            du, dv = walker_pos(m, k, s); layers.append((ts['char'], du, dv, m['_walkers'][k]))
        layers.append((m['_near'], 0, 0, m['_near']['tex']))
        for P, du, dv, tex in layers:
            w = cv2.warpPerspective(tex, Hom(P, p, du, dv), (RW, RH), flags=cv2.INTER_LINEAR).astype(np.float32)
            al = w[..., 3:]*(1/255.0); fr *= (1-al); fr += w[..., :3]*al
        acc += fr
    return acc/len(subs)
LS = 4   # label maps at 135 x 240 (render/4): 1 far, 2 char plane (props + walkers), 3 near, 5 logo, 6 sticker, 7 caption
def labmap(m, t, n):
    lab = np.zeros((RH//LS, RW//LS), np.uint8); S = np.diag([1/LS, 1/LS, 1.]); p = app_pose(m, t); ts = texset(m, t)
    items = [(1, ts['far'], 0, 0, ts['far']['tex']), (2, ts['char'], 0, 0, ts['char']['tex'])]
    for k in range(2):
        du, dv = walker_pos(m, k, t); items.append((2, ts['char'], du, dv, m['_walkers'][k]))
    items.append((3, m['_near'], 0, 0, m['_near']['tex']))
    for li, P, du, dv, tex in items:
        al = cv2.warpPerspective(np.ascontiguousarray(tex[..., 3]), S @ Hom(P, p, du, dv), (RW//LS, RH//LS), flags=cv2.INTER_NEAREST); lab[al > 127] = li
    sx, sy = sticker_xy(n); lab[sy//LS:(sy+110)//LS, sx//LS:(sx+90)//LS] = 6; lab[20//LS:90//LS, 20//LS:90//LS] = 5
    lab[int(0.655*RH)//LS:int(0.745*RH)//LS, 60//LS:480//LS] = 7
    return lab
_CORN = np.array([[0, 0, 1], [RW, 0, 1], [0, RH, 1], [RW, RH, 1], [RW/2, RH/2, 1]], float).T
def _disp(m, t0, t1):   # max screen displacement (render px) of frame corners on the near and far planes between two times
    d = 0.0
    for P in (m['_near'], m['_tex'][0]['far']):
        H = Hom(P, pose(m, t1)) @ np.linalg.inv(Hom(P, pose(m, t0))); q = H @ _CORN; q = q[:2]/q[2]; d = max(d, float(np.abs(q - _CORN[:2]).max()))
    return d
def subs_of(m, t):
    if in_whip(m, t):   # continuous-looking blur: about one sub-frame per 1.5 render px of motion (9 to 48; amendment A1)
        n = int(np.clip(np.ceil(_disp(m, t - 0.5, t + 0.5)/1.5), 9, 48)); return [t + o for o in np.linspace(-0.5, 0.5, n)]
    if _disp(m, t - 0.25, t + 0.25) < 0.5: return [float(t)]   # blur under 0.5 px: one sub-frame (amendment A1)
    return [t + o for o in (-0.25, 0.0, 0.25)]
def app_pose(m, t): return np.mean([pose(m, s) for s in subs_of(m, t)], axis=0)
def sticker_xy(n): return int(40 + (n*5) % 400), int(250 + 60*np.sin(n/9.0))
N = len(frames)
if '--truth-only' not in sys.argv:
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-threads', '1',
                           '-b:v', '5000k', '-maxrate', '6000k', '-bufsize', '10000k', '-pix_fmt', 'yuv420p', out + '/clip.mp4'], stdin=subprocess.PIPE)
    for n, (mi, t) in enumerate(frames):
        m = moves[mi]; fr = render(m, t, subs_of(m, t))
        fr = cv2.resize(fr, (1080, 1920), interpolation=cv2.INTER_CUBIC)
        fr = cv2.GaussianBlur(fr, (0, 0), 0.8); fr = cv2.addWeighted(fr, 1.6, cv2.GaussianBlur(fr, (0, 0), 2.0), -0.6, 0)
        fr = np.clip(fr, 0, 255).astype(np.uint8)
        fr[40:180, 40:180] = cv2.resize(logo, (140, 140)); sx, sy = sticker_xy(n); fr[2*sy:2*sy+220, 2*sx:2*sx+180] = cv2.resize(sticker, (180, 220))
        cv2.putText(fr, 'word %d' % (n//9), (380, 1370), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (255, 255, 255), 8)
        ff.stdin.write(fr.tobytes())
        if n % 200 == 0: print('frame', n, N, flush=True)
    ff.stdin.close(); ff.wait()
# ---- truth (render-res units converted to % of frame; similarity summary over the central 50 % x 50 %)
gy, gx = np.mgrid[int(RH*.25):int(RH*.75):4, int(RW*.25):int(RW*.75):4]; G = np.stack([gx.ravel(), gy.ravel(), np.ones(gx.size)]).astype(np.float64)
def simc(Hm):
    q = Hm @ G; q = q[:2]/q[2]
    M, _ = cv2.estimateAffinePartial2D(G[:2].T.astype(np.float32), q.T.astype(np.float32), method=cv2.LMEDS)
    s = float(np.hypot(M[0, 0], M[1, 0])); r = float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))); c = np.array([RW/2, RH/2]); c2 = M[:, :2] @ c + M[:, 2]
    return dict(dx=float((c2[0]-c[0])/RW*100), dy=float((c2[1]-c[1])/RH*100), scale=s, rot=r)
def spd(g): return float(np.sqrt(g['dx']**2 + (g['dy']*RH/RW)**2 + (50*np.log(g['scale']))**2))
# global frame index (1-based) of each (move, t)
gidx = {}; [gidx.__setitem__(ft, n+1) for n, ft in enumerate(frames)]
labels = {}; tmoves = []
for mi, m in enumerate(moves):
    L = m['L']; a, b = gidx[(mi, 1)], gidx[(mi, L)]   # a = first moving frame; window a-1 (t=0) .. b (t=L)
    lay = {}; prof = {}
    names3 = (('far', 'far'), ('char', 'char'), ('near', None))
    for nm, key in names3:
        P0 = m['_near'] if key is None else m['_tex'][0][key]
        g = simc(Hom(P0, app_pose(m, L)) @ np.linalg.inv(Hom(P0, app_pose(m, 0))))
        pp = [spd(simc(Hom(P0, app_pose(m, t)) @ np.linalg.inv(Hom(P0, app_pose(m, t-1))))) for t in range(1, L+1)]
        g['path'] = float(np.sum(pp)); lay[nm] = {k: round(v, 6) for k, v in g.items()}; prof[nm] = [round(x, 5) for x in pp]
    lab = labmap(m, 0, a-2); labels['f%d' % (a-1)] = lab
    cover = {nm: round(float((lab == i).mean()), 4) for nm, i in (('far', 1), ('char', 2), ('near', 3))}
    d = app_pose(m, L) - app_pose(m, 0)
    e = dict(type=m['type'], start_f=a, end_f=b, length_f=L, ease=m['ease'], delta=[round(x, 5) for x in m['delta']], whip=m['whip'], cut=(gidx[(mi, m['cut'])] if m['cut'] is not None else None),
             window=[a-1, b], layers=lay, scale_ratio=lay['char']['scale'], pan=lay['far']['dx'], tilt=lay['far']['dy'],
             roll=round(float(d[5]), 5), yaw=round(float(d[3]), 5), pitch=round(float(d[4]), 5),
             parallax_screen=round(lay['near']['path']/max(lay['far']['path'], 1e-9), 5), far_path=lay['far']['path'], cover=cover, far_profile=prof['far'],
             shot=[gidx[(mi, -m['hold'][0])], gidx[(mi, L + m['hold'][1])]])
    e['rank_scored'] = bool(e['parallax_screen'] >= 1.25 and e['far_path'] >= 0.3)
    # per-shot locked-cell truth (6 x 10 grid at render res): majority label at shot start; plane cells -> true path of the cell centre
    shots = [(-m['hold'][0], (m['cut']-1) if m['cut'] is not None else L + m['hold'][1])] + ([(m['cut'], L + m['hold'][1])] if m['cut'] is not None else [])
    e['shots'] = []
    for s0, s1 in shots:
        l0 = labmap(m, s0, gidx[(mi, s0)]-1); labels['f%d' % gidx[(mi, s0)]] = l0; cells = []
        for r in range(10):
            for c in range(6):
                blk = l0[r*24:(r+1)*24, c*22:(c+1)*22].ravel(); v = int(np.bincount(blk, minlength=8).argmax()) if blk.size else 0
                if v in (5, 7): cells.append(1); continue
                if v in (0, 6) or (v == 2 and False): cells.append(0); continue
                P0 = m['_near'] if v == 3 else texset(m, s0)['far' if v == 1 else 'char']
                cx, cy = (c+0.5)*RW/6, (r+0.5)*RH/10; tot, mx = 0.0, 0.0
                for t in range(s0+1, s1+1):
                    Hm = Hom(P0, app_pose(m, t)) @ np.linalg.inv(Hom(P0, app_pose(m, t-1))); q = Hm @ [cx, cy, 1]; q = q[:2]/q[2]
                    dd = float(np.hypot(q[0]-cx, q[1]-cy))/RW*100; tot += dd; mx = max(mx, dd); cx, cy = q
                cells.append(int(tot <= 1.0 and mx <= 0.2))
        e['shots'].append(dict(frames=[gidx[(mi, s0)], gidx[(mi, s1)]], locked=''.join(map(str, cells))))
    tmoves.append(e)
np.savez_compressed(out + '/labels.npz', **labels)
json.dump(dict(n=N, W=1080, H=1920, F=F, Z=dict(far=ZF, char=ZC, near=ZN), moves=tmoves), open(out + '/truth.json', 'w'))
print(out, N, [(m['type'], m['start_f'], m['end_f'], m['ease'], bool(m['whip']), m['cut'] is not None, round(m['scale_ratio'], 3), round(m['pan'], 1), round(m['parallax_screen'], 2), m['cover']['char']) for m in tmoves])
