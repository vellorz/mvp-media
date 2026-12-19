#!/usr/bin/env python3
"""asset_synth.py OUTROOT BG_STILL.jpg [SEED]
Known-answer clips for asset physics (definitions v4 s6 / v3 s8). Each scenario = one flat ink-outlined sprite
moving with a scripted law over a real still, optional moving camera (pan + push + small roll), optional multi-sample
motion blur, then gaussian blur + unsharp (sharpening) + x264 4500k (as the v3 known-answer clips) and a 540x960 jpg
decode in the same layout as /root/work/<id>/f/. Truth (per v4 definitions, computed from the rendered geometry):
start_f, end_f, easing, travel_px (1080 W), rot_deg_per_f, bounces, overshoot, loop_f, g_Hps2, on_twos, blur, class,
plus the true box at the key frame (for seeding, jittered by up to 10 % like a hand-placed box)."""
import sys, os, json, math, subprocess, numpy as np, cv2
OUT, BG = sys.argv[1], sys.argv[2]; SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 7
rng = np.random.default_rng(SEED); W, H = 1080, 1920; FPS = 30
bg0 = cv2.imread(BG); bg0 = cv2.resize(bg0, (W, H))
big = cv2.resize(bg0, (int(W*1.4), int(H*1.4)), interpolation=cv2.INTER_CUBIC)

def sprite(kind, size, col, phase=0):
    """RGBA sprite, flat fill + dark ink outline (style of the references)."""
    s = size; im = np.zeros((s*2, s*2, 4), np.uint8); c = (s, s)
    ink = (30, 25, 35, 255); fill = tuple(int(x) for x in col) + (255,)
    if kind == 'disc':
        cv2.circle(im, c, int(s*0.8), fill, -1, cv2.LINE_AA); cv2.circle(im, c, int(s*0.8), ink, max(2, s//14), cv2.LINE_AA)
        cv2.circle(im, (int(s*0.7), int(s*0.7)), int(s*0.18), (250, 250, 250, 255), -1, cv2.LINE_AA)   # highlight so rotation is visible
        cv2.line(im, c, (int(s*1.7), s), ink, max(2, s//14), cv2.LINE_AA)
    elif kind == 'card':
        p = np.array([[s*.3, s*.55], [s*1.7, s*.55], [s*1.7, s*1.45], [s*.3, s*1.45]], np.int32)
        cv2.fillPoly(im, [p], fill, cv2.LINE_AA); cv2.polylines(im, [p], True, ink, max(2, s//14), cv2.LINE_AA)
        cv2.rectangle(im, (int(s*.45), int(s*.7)), (int(s*.9), int(s*1.0)), (240, 240, 240, 255), -1)
    elif kind == 'star':
        pts = [];
        for k in range(10):
            r = s*0.85 if k % 2 == 0 else s*0.38; a = k*math.pi/5 - math.pi/2
            pts.append([s + r*math.cos(a), s + r*math.sin(a)])
        p = np.array(pts, np.int32); cv2.fillPoly(im, [p], fill, cv2.LINE_AA); cv2.polylines(im, [p], True, ink, max(2, s//14), cv2.LINE_AA)
    elif kind == 'cycle':   # loop cycle: drawing changes with phase (flag with 4 drawings)
        k = phase % 4; off = [0, .15, 0, -.15][k]
        p = np.array([[s*.4, s*.4], [s*1.6, s*(.6+off)], [s*1.6, s*(1.2+off)], [s*.4, s*1.4]], np.int32)
        cv2.fillPoly(im, [p], fill, cv2.LINE_AA); cv2.polylines(im, [p], True, ink, max(2, s//14), cv2.LINE_AA)
        cv2.line(im, (int(s*.4), int(s*.2)), (int(s*.4), int(s*1.9)), ink, max(3, s//10), cv2.LINE_AA)
    return im

def ease(name, u):
    u = np.clip(u, 0, 1)
    return {'linear': u, 'ease-in': u**2.2, 'ease-out': 1-(1-u)**2.2, 'ease-in-out': 0.5-0.5*np.cos(np.pi*u),
            'backout': 1 + 2.70158*(u-1)**3 + 1.70158*(u-1)**2}[name]

def scenario(name, n=72, t0=14):
    """returns per-frame list of (x, y, scale, rot_deg, alpha, phase) for frames 1..n (float, frame index i=0..n-1) + truth core."""
    P = []; tr = dict(name=name)
    x0, y0 = rng.uniform(300, 780), rng.uniform(500, 900)
    def tw(dur, kind, dx, dy, dsc=0.0, drot=0.0, twos=False):
        for i in range(n):
            t = i - t0
            if twos: t = (t//2)*2
            u = ease(kind, t/dur) if t > 0 else 0.0
            P.append((x0+dx*u, y0+dy*u, 1+dsc*u, drot*u, 1.0, 0))
    if name == 'lin': tw(30, 'linear', 420*rng.choice([-1, 1]), 120); tr.update(easing='linear', cls='rigid translate')
    elif name == 'ein': tw(26, 'ease-in', 380, -90); tr.update(easing='ease-in', cls='rigid translate')
    elif name == 'eout': tw(26, 'ease-out', -380, 140); tr.update(easing='ease-out', cls='rigid translate')
    elif name == 'eio': tw(24, 'ease-in-out', 360, 200); tr.update(easing='ease-in-out', cls='rigid translate')
    elif name == 'snap': tw(3, 'linear', 300, 0); tr.update(easing='snap', cls='rigid translate')
    elif name == 'over': tw(18, 'backout', 360, 0); tr.update(easing='ease-out', cls='rigid translate', overshoot=True)
    elif name == 'lin2s': tw(30, 'linear', -420, 60, twos=True); tr.update(easing='linear', cls='rigid translate', on_twos=True)
    elif name == 'eio2s': tw(24, 'ease-in-out', 380, -120, twos=True); tr.update(easing='ease-in-out', cls='rigid translate', on_twos=True)
    elif name == 'scalepop': tw(5, 'backout', 0, 0, dsc=0.9); tr.update(easing='snap', cls='scale pop', overshoot=True)
    elif name.startswith('rot'):
        rate = float(name[3:]); dur = int(round(270/rate))
        for i in range(n):
            t = i - t0; P.append((x0, y0, 1, rate*min(max(t, 0), dur), 1, 0))
        tr.update(easing='linear', cls='rigid rotate', rot=rate)
    elif name == 'roll':
        for i in range(n):
            t = min(max(i-t0, 0), 36); P.append((x0 - 360 + 20*t, y0, 1, 12.0*t, 1, 0))
        tr.update(easing='linear', cls='roll', rot=12.0)
    elif name.startswith('fall'):
        g = float(name[4:]) * H   # px/s^2
        yg = y0 + 700; land = None
        for i in range(n):
            t = max(i - t0, 0)/FPS; y = y0 + 0.5*g*t*t
            if y >= yg: y = yg; land = land or i
            P.append((x0, y, 1, 0, 1, 0))
        tr.update(easing='ease-in', cls='fall', g=float(name[4:]))
    elif name.startswith('bounce'):
        nb = int(name[6:]); g = 6.0*H; yg = y0 + 600; v = 0.0; y = y0; e = 0.55; out = []; bounces = 0; started = False
        for i in range(n):
            if i > t0:
                for _ in range(10):
                    v += g/FPS/10; y += v/FPS/10
                    if y >= yg:
                        y = yg
                        if bounces < nb: v = -abs(v)*e; bounces += 1
                        else: v = 0
            P.append((x0, y, 1, 0, 1, 0))
        tr.update(easing='ease-in', cls='bounce', bounces=nb)
    elif name == 'swing':
        for i in range(n):
            t = i - t0; a = 25*math.sin(2*math.pi*t/24) if t > 0 else 0; P.append((x0, y0, 1, a, 1, 0))
        tr.update(easing='ease-in-out', cls='swing', loop=24)
    elif name.startswith('bob'):
        per = int(name[3:].rstrip('s')); twos = name.endswith('s')
        for i in range(n):
            t = i - t0
            if twos: t = (t//2)*2
            P.append((x0, y0 + (30*math.sin(2*math.pi*t/per) if t > 0 else 0), 1, 0, 1, 0))
        tr.update(easing='ease-in-out', cls='float/bob', loop=per, on_twos=twos)
    elif name == 'cycle':
        for i in range(n):
            t = i - t0; P.append((x0, y0, 1, 0, 1, (t//2) % 4 if t > 0 else 0))
        tr.update(easing='n/a', cls='loop cycle', loop=8)
    elif name == 'fastblur':
        for i in range(n):
            t = i - t0; u = min(max(t/12, 0), 1); P.append((x0 - 450 + 900*u, y0, 1, 0, 1, 0))
        tr.update(easing='linear', cls='rigid translate', blur=True)
    elif name == 'fastsharp':
        for i in range(n):
            t = i - t0; u = min(max(t/12, 0), 1); P.append((x0 - 450 + 900*u, y0, 1, 0, 1, 0))
        tr.update(easing='linear', cls='rigid translate', blur=False)
    elif name == 'flash':
        for i in range(n):
            t = i - t0; a = 0 if t <= 0 else (1.0 if t <= 3 else max(0, 1-(t-3)/8)); P.append((x0, y0, 1+0.04*min(max(t, 0), 11), 0, a, 0))
        tr.update(easing='n/a', cls='other (flash)')
    return P, tr

SC = ['lin', 'ein', 'eout', 'eio', 'snap', 'over', 'lin2s', 'eio2s', 'scalepop', 'rot6', 'rot15', 'roll', 'fall4', 'fall9',
      'bounce1', 'bounce2', 'swing', 'bob20', 'bob12s', 'cycle', 'fastblur', 'fastsharp', 'flash']
KIND = dict(rot6='disc', rot15='card', roll='disc', swing='card', cycle='cycle', flash='star', scalepop='star')

def cam_at(i, mode):
    """camera: maps big-canvas coords -> frame coords. returns 2x3 (scale about frame centre + pan + roll)."""
    if mode == 'static': s, tx, ty, r = 1.0, 0, 0, 0
    else:
        u = i/71; s = 1.0 + 0.12*u; tx = -120*u + 25*math.sin(i/9); ty = -60*u; r = 1.5*math.sin(i/20)
    M = cv2.getRotationMatrix2D((W/2, H/2), r, s); M[0, 2] += tx; M[1, 2] += ty
    return M

def corners_disp(p, q, size):
    """max displacement (px) of sprite box corners between pose p and q (pose=(x,y,s,rot))"""
    cs = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]], float)*size*0.8
    def tf(o):
        a = math.radians(o[3]); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])*o[2]
        return cs @ R.T + np.array(o[:2])
    return float(np.max(np.linalg.norm(tf(p)-tf(q), axis=1)))

os.makedirs(OUT, exist_ok=True); allt = []
ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None
for cam in ('static', 'moving'):
    for name in SC:
        if ONLY and name not in ONLY: continue
        cid = f'{name}_{cam}'; d = f'{OUT}/{cid}'
        if os.environ.get('DRY') != '1': os.makedirs(d+'/f', exist_ok=True)
        P, tr = scenario(name); n = len(P); size = int(rng.uniform(55, 95)); col = rng.integers(40, 230, 3)
        kind = KIND.get(name, rng.choice(['disc', 'card', 'star']))
        blur = name in ('fastblur',) or tr.get('blur', False)
        # bg canvas offset so the frame looks into the middle of 'big'
        ox, oy = (big.shape[1]-W)/2, (big.shape[0]-H)/2
        DRY = os.environ.get('DRY') == '1'
        ff = None if DRY else subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                               '-vf', 'gblur=sigma=0.7,unsharp=5:5:0.8', '-c:v', 'libx264', '-b:v', '4500k', '-pix_fmt', 'yuv420p', d+'/clip.mp4'], stdin=subprocess.PIPE)
        boxes = []
        for i in range(n):
            M = cam_at(i, cam)
            if DRY:
                x, y, sc = P[i][0], P[i][1], P[i][2]; c = M @ np.array([x, y, 1]); hs = size*0.85*sc*M[0, 0]
                boxes.append([float(c[0]-hs), float(c[1]-hs), float(c[0]+hs), float(c[1]+hs)]); continue
            Mb = M.copy(); Mb[:, 2] -= M[:, :2] @ np.array([ox, oy])
            fr = cv2.warpAffine(big, Mb, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            subs = [P[i]] if not blur else [tuple(np.array(P[max(i-1, 0)])*(1-k/8) + np.array(P[i])*(k/8)) for k in range(1, 9)]
            acc = np.zeros((H, W, 3), np.float32); wacc = np.zeros((H, W, 1), np.float32)
            for (x, y, sc, rot, al, ph) in subs:
                sp = sprite(kind, size, col, int(ph)); A = cv2.getRotationMatrix2D((size, size), -rot, sc)
                # world (sprite) coords in frame-at-rest coords -> through camera (about frame centre)
                A[0, 2] += x - size; A[1, 2] += y - size
                T = np.vstack([M, [0, 0, 1]]) @ np.vstack([A, [0, 0, 1]])
                w = cv2.warpAffine(sp, T[:2], (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)/255
                acc += w[:, :, :3]*w[:, :, 3:]*al; wacc += w[:, :, 3:]*al
            wacc /= len(subs); acc /= len(subs)
            fr = (fr.astype(np.float32)*(1-wacc) + acc*255).clip(0, 255).astype(np.uint8)
            ff.stdin.write(fr.tobytes())
            x, y, sc = P[i][0], P[i][1], P[i][2]; c = M @ np.array([x, y, 1]); hs = size*0.85*sc*M[0, 0]
            boxes.append([float(c[0]-hs), float(c[1]-hs), float(c[0]+hs), float(c[1]+hs)])
        if not DRY:
            ff.stdin.close(); ff.wait()
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d+'/clip.mp4', '-vf', 'scale=540:960:flags=area', '-q:v', '3', d+'/f/f%04d.jpg'])
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d+'/clip.mp4', '-q:v', '3', d+'/f1080_%04d.jpg']) if blur or name == 'fastsharp' else None
        # truth by v4 definitions (1-based frames)
        pose = [p[:4] for p in P]; vis = [p[4] for p in P]
        if name == 'cycle':
            st = next(i for i in range(n) if P[i][5] != 0) + 1; en = n
        elif name in ('flash',):
            on = [i for i in range(n) if vis[i] > 0.02]; st, en = on[0]+1, on[-1]+2
        else:
            st = next(i for i in range(n) if corners_disp(pose[i], pose[0], size) > 1.0) + 1
            fin = pose[-1]; en = None
            for i in range(n):
                if all(corners_disp(pose[j], fin, size) <= 1.0 for j in range(i, n)): en = i + 1; break
            if name in ('swing', 'bob20', 'bob12s', 'cycle'): en = n
        travel = float(math.hypot(P[-1][0]-P[0][0], P[-1][1]-P[0][1]))
        kf = int(np.clip(st + (en-st)//2 if en else st+5, 1, n))
        bx = np.array(boxes[kf-1]); w = bx[2]-bx[0]; jit = rng.uniform(-0.1, 0.1, 4)*w; bx = (bx + jit)/2   # 540 coords
        t = dict(id=cid, cam=cam, n=n, kind=kind, start_f=st, end_f=en, travel_px=round(travel, 1), easing=tr.get('easing'),
                 cls=tr.get('cls'), rot_deg_per_f=tr.get('rot'), bounces=tr.get('bounces', 0), overshoot=tr.get('overshoot', False),
                 loop_f=tr.get('loop'), g_Hps2=tr.get('g'), on_twos=tr.get('on_twos', False), blur=bool(blur), kf=kf, box540=[round(float(v), 1) for v in bx],
                 window=[1, n], size_px=size, poses=[[round(float(v), 3) for v in p] for p in P] if os.environ.get('DRY') == '1' else None)
        allt.append(t); print(cid, st, en, t['easing'], flush=True)
json.dump(allt, open(OUT+('/truth_dry.json' if os.environ.get('DRY') == '1' else '/truth.json'), 'w'), indent=1)
