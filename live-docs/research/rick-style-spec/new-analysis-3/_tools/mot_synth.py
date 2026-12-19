#!/usr/bin/env python3
"""mot_synth.py SEED OUTDIR  - known-answer clip for the motion track (definitions v4 s1).
Flat cartoon: white circle head with ink outline, torso card, line limbs, hat, eyes, mouth, on a painted
background with ink lines.  Character plane and background plane move with a scripted camera (pan + zoom +
small roll) with parallax (background moves 0.6x).  Scripted part actions with known v4 start_f/end_f, class,
overshoot, settle.  Then blur + unsharp + x264 at 5.3 Mbit/s (the references are VP9 ~5.3 Mbit/s 1080x1920).
Writes OUTDIR/clip.mp4, OUTDIR/truth.json (actions with box at 1080 px, start_f, end_f, travel_f, class,
overshoot, settle_f), 1-based frames."""
import sys, json, os, subprocess, numpy as np, cv2
seed = int(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(seed)
W, H = 1080, 1920; N = 420
WW, WH = 1800, 2800                        # world canvas (character plane and bg plane share size)
INK = (40, 30, 50)
# ---------- background plane ----------
bg = np.zeros((WH, WW, 3), np.uint8)
for y in range(WH):
    c = np.array([235, 200, 150]) * (1 - y / WH) + np.array([120, 170, 110]) * (y / WH)
    bg[y] = c.astype(np.uint8)
for _ in range(60):
    x, y = rng.integers(0, WW), rng.integers(300, WH)
    w, h = rng.integers(60, 300), rng.integers(80, 500)
    col = tuple(int(v) for v in rng.integers(60, 230, 3))
    cv2.rectangle(bg, (x, y), (x + w, y + h), col, -1); cv2.rectangle(bg, (x, y), (x + w, y + h), INK, 5)
    for k in range(rng.integers(0, 5)):
        wx, wy = x + rng.integers(5, max(6, w - 30)), y + rng.integers(5, max(6, h - 30))
        cv2.rectangle(bg, (wx, wy), (wx + 22, wy + 30), (250, 240, 200), -1); cv2.rectangle(bg, (wx, wy), (wx + 22, wy + 30), INK, 3)
bg = cv2.add(bg, rng.integers(0, 12, bg.shape, dtype=np.uint8))       # paint grain
# ---------- scripted actions ----------
FPS = 30
def ease(u): return 0.5 - 0.5 * np.cos(np.pi * np.clip(u, 0, 1))
acts = []
t = 20
kinds = ['snap_arm', 'tween_arm', 'slow_head', 'blink', 'mouth', 'cycle_arm', 'jump', 'hat', 'tween_over', 'snap_leg', 'turn_redraw']
rng.shuffle(kinds)
for k in kinds:
    if k == 'snap_arm':   d = int(rng.integers(1, 4))          # frames from first change to final (1..3)
    elif k == 'tween_arm': d = int(rng.integers(6, 18))
    elif k == 'slow_head': d = int(rng.integers(24, 40))
    elif k == 'blink':     d = int(rng.integers(3, 6))
    elif k == 'mouth':     d = 1
    elif k == 'cycle_arm': d = int(rng.integers(6, 10)) * 3   # 3 periods
    elif k == 'jump':      d = int(rng.integers(10, 18))
    elif k == 'hat':       d = int(rng.integers(8, 16))
    elif k == 'tween_over': d = int(rng.integers(8, 14))
    elif k == 'snap_leg':  d = int(rng.integers(1, 3))
    elif k == 'turn_redraw': d = int(rng.integers(3, 7))
    acts.append(dict(kind=k, t0=t, d=d)); t += d + int(rng.integers(18, 30))
assert t < N - 10, t
# per-frame pose parameters
def pose(f):
    P = dict(armR=-60.0, armL=240.0, headdx=0.0, eyes=1.0, mouth=0, legR=100.0, jump=0.0, hat=0.0, turn=0)
    for a in acts:
        t0, d, k = a['t0'], a['d'], a['kind']; u = (f - t0 + 1) / d    # frame t0 = first changed frame, t0+d = first final frame -> travel d
        if k == 'snap_arm':
            if f >= t0: P['armR'] = -60 + 80 * min(1, (f - t0 + 1) / d)
            if f >= t0 + d: P['armR'] = 20
            a['_ref'] = 20
        if k == 'tween_arm' and f >= t0: P['armL'] = 240 - 70 * ease(u)
        if k == 'tween_over' and f >= t0:   # overshoot: main travel 0.7 d to 1.12, return to 1.0
            d1 = int(round(0.6 * d));
            if f - t0 + 1 <= d1: v = 1.12 * ease((f - t0 + 1) / d1)
            else: v = 1.12 - 0.12 * ease((f - t0 + 1 - d1) / (d - d1))
            P['armR'] = P['armR'] + 0  # composed below
            P['_ov'] = v; a['_d1'] = d1
        if k == 'slow_head' and f >= t0: P['headdx'] = 40 * ease(u)
        if k == 'blink' and t0 <= f < t0 + d: P['eyes'] = 0.0
        if k == 'mouth' and f >= t0: P['mouth'] = 1
        if k == 'cycle_arm' and t0 <= f < t0 + d:
            per = d // 3; P['armL'] = P['armL'] - 50 * np.sin(2 * np.pi * (f - t0 + 1) / per) ** 2
        if k == 'jump' and t0 <= f < t0 + d: P['jump'] = 140 * np.sin(np.pi * (f - t0 + 1) / d)
        if k == 'hat' and t0 <= f < t0 + d: P['hat'] = 12 * np.sin(2 * np.pi * (f - t0 + 1) / d) * (1 - (f - t0 + 1) / d)
        if k == 'snap_leg' and f >= t0: P['legR'] = 100 - 45 * min(1, (f - t0 + 1) / d)
        if k == 'turn_redraw' and f >= t0: P['turn'] = min(d, f - t0 + 1)   # redraw: successive different drawings
    # tween_over arm: offset applied to armR after snap_arm state
    if '_ov' in P: P['armR'] = P['armR'] + 0  # placeholder kept simple
    return P
KP = {}
cx, cy = 900, 1500          # character root (torso centre) in world coords
def draw_char(img, f):
    P = pose(f); ov = 0.0
    for a in acts:
        if a['kind'] == 'tween_over' and f >= a['t0']:
            d = a['d']; d1 = int(round(0.6 * d)); k = f - a['t0'] + 1
            ov = 1.12 * ease(k / d1) if k <= d1 else 1.12 - 0.12 * ease((k - d1) / (d - d1))
    x, y = cx, cy - int(round(P['jump'])); kp = KP.setdefault(f, {}); kp['jump'] = (x, cy - P['jump'])
    # legs
    for side, ang in ((-1, 95.0), (1, P['legR'])):
        hx, hy = x + side * 40, y + 120
        ex, ey = hx + int(170 * np.cos(np.radians(ang))) * (1 if side > 0 else 1), hy + int(170 * np.sin(np.radians(ang)))
        if side > 0: kp['snap_leg'] = (ex, ey)
        cv2.line(img, (hx, hy), (ex, ey), INK, 16, cv2.LINE_AA); cv2.ellipse(img, (ex + 12 * side, ey), (30, 14), 0, 0, 360, (60, 40, 30), -1, cv2.LINE_AA)
    # torso card
    cv2.rectangle(img, (x - 85, y - 130), (x + 85, y + 130), (60, 140, 40), -1); cv2.rectangle(img, (x - 85, y - 130), (x + 85, y + 130), INK, 6)
    # arms: shoulder points, angle in degrees (0 = right, 90 = down)
    for sx, ang in ((x + 85, P['armR'] + 30 * ov), (x - 85, P['armL'])):
        fx, fy = sx + 160 * np.cos(np.radians(ang)), y - 100 + 160 * np.sin(np.radians(ang))
        if sx > x: kp['snap_arm'] = kp['tween_over'] = (fx, fy)
        else: kp['tween_arm'] = kp['cycle_arm'] = (fx, fy)
        ex, ey = int(round(fx)), int(round(fy))
        cv2.line(img, (sx, y - 100), (ex, ey), INK, 14, cv2.LINE_AA); cv2.circle(img, (ex, ey), 20, (250, 245, 240), -1, cv2.LINE_AA); cv2.circle(img, (ex, ey), 20, INK, 4, cv2.LINE_AA)
    # head
    hx, hy = x + int(round(P['headdx'])), y - 250; kp['slow_head'] = (x + P['headdx'], y - 250)
    cv2.circle(img, (hx, hy), 115, (250, 247, 245), -1, cv2.LINE_AA); cv2.circle(img, (hx, hy), 115, INK, 7, cv2.LINE_AA)
    tdx = [0, -10, -22, -35, -45, -52, -58, -62][min(P['turn'], 7)]
    kp['turn_redraw'] = (tdx, 0); kp['blink'] = (0, 15 * (1 - P['eyes'])); kp['mouth'] = (0, 20 * P['mouth'])
    for ex in (-38, 38):
        if P['eyes'] > 0.5: cv2.ellipse(img, (hx + ex + tdx, hy - 10), (10, 15), 0, 0, 360, INK, -1, cv2.LINE_AA)
        else: cv2.line(img, (hx + ex + tdx - 12, hy - 10), (hx + ex + tdx + 12, hy - 10), INK, 5, cv2.LINE_AA)
    if P['mouth'] == 0: cv2.line(img, (hx - 25 + tdx, hy + 50), (hx + 25 + tdx, hy + 50), INK, 6, cv2.LINE_AA)
    else: cv2.ellipse(img, (hx + tdx, hy + 50), (26, 20), 0, 0, 360, (40, 20, 120), -1, cv2.LINE_AA); cv2.ellipse(img, (hx + tdx, hy + 50), (26, 20), 0, 0, 360, INK, 4, cv2.LINE_AA)
    # hat (secondary): rotates about head top
    M = cv2.getRotationMatrix2D((float(hx), float(hy - 100)), float(P['hat']), 1.0)
    pts = np.array([[hx - 90, hy - 95], [hx + 90, hy - 95], [hx + 55, hy - 190], [hx - 55, hy - 190]], np.float32)
    pts = (M[:, :2] @ pts.T).T + M[:, 2]; kp['hat'] = tuple(pts[2])
    cv2.fillPoly(img, [pts.astype(np.int32)], (30, 60, 180), cv2.LINE_AA); cv2.polylines(img, [pts.astype(np.int32)], True, INK, 6, cv2.LINE_AA)
    return P
# ---------- camera: centre (world), zoom, roll; with a locked stretch ----------
cam = []
c0 = np.array([cx - 0.0, cy - 300.0])
# Rick-like camera speed (references: camA speed median 0.48, p90 2.5 % W per frame): bounded oscillating pan/zoom/roll
Ax, Ay = rng.uniform(100, 200, 2); Tx, Ty = rng.uniform(60, 120, 2); px_, py_ = rng.uniform(0, 6.28, 2)
Az, Tz, pz = rng.uniform(0.15, 0.3), rng.uniform(80, 160), rng.uniform(0, 6.28)
lock0 = int(rng.integers(100, 250)); fr = 0.0
for f in range(1, N + 1):
    if not (lock0 <= f < lock0 + 40): fr += 1          # camera time stops during the locked stretch
    c = c0 + np.array([Ax * np.sin(2 * np.pi * fr / Tx + px_), Ay * np.sin(2 * np.pi * fr / Ty + py_)])
    z = float(np.exp(Az * np.sin(2 * np.pi * fr / Tz + pz))); r = 1.5 * np.sin(fr / 47)
    cam.append((c.copy(), z, r))
def cam_M(cc, zz, rr, par):
    # world -> screen; par = parallax factor for translation
    cc2 = np.array([cx, cy - 300.0]) + (cc - np.array([cx, cy - 300.0])) * par
    zz2 = 1 + (zz - 1) * par
    M = cv2.getRotationMatrix2D((float(cc2[0]), float(cc2[1])), rr, zz2)
    M[:, 2] += np.array([W / 2, H / 2]) - cc2
    return M
fn = os.path.join(out, 'raw.mp4')
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '5300k', '-maxrate', '6500k', '-bufsize', '10000k', '-pix_fmt', 'yuv420p', os.path.join(out, 'clip.mp4')], stdin=subprocess.PIPE)
partpos = {a['kind']: [] for a in acts}
for f in range(1, N + 1):
    cc, zz, rr = cam[f - 1]
    frame = cv2.warpAffine(bg, cam_M(cc, zz, rr, 0.6), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    layer = np.zeros((WH, WW, 3), np.uint8); draw_char(layer, f)
    mask = (layer.sum(2) > 0).astype(np.uint8) * 255
    Mc = cam_M(cc, zz, rr, 1.0)
    L = cv2.warpAffine(layer, Mc, (W, H), flags=cv2.INTER_LINEAR); A = cv2.warpAffine(mask, Mc, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
    frame = (frame * (1 - A) + L * A).astype(np.uint8)
    # caption band like the references
    if 60 < f < 300: cv2.putText(frame, 'SOME CAPTION WORDS', (120, int(0.70 * H)), cv2.FONT_HERSHEY_SIMPLEX, 2.4, (255, 255, 255), 9, cv2.LINE_AA)
    # degrade: blur then sharpen
    b = cv2.GaussianBlur(frame, (0, 0), 1.0); frame = cv2.addWeighted(frame, 1.6, cv2.GaussianBlur(b, (0, 0), 2.0), -0.6, 0)
    p.stdin.write(frame.tobytes())
p.stdin.close(); p.wait()
# ---------- truth ----------
def char_box(a):
    # union of character extent over the action in screen px (1080) at the start frame
    t0 = a['t0']; cc, zz, rr = cam[t0 - 1]; Mc = cam_M(cc, zz, rr, 1.0)
    pts = np.array([[cx - 260, cy - 560 - 160], [cx + 260, cy - 560 - 160], [cx - 260, cy + 330], [cx + 260, cy + 330]], np.float32)
    q = (Mc[:, :2] @ pts.T).T + Mc[:, 2]
    return [int(q[:, 0].min()), int(q[:, 1].min()), int(q[:, 0].max()), int(q[:, 1].max())]
cls = dict(snap_arm='snap', tween_arm='tween', slow_head='slow', blink='snap', mouth='snap', cycle_arm='cycle', jump='tween', hat='tween',
           tween_over='tween', snap_leg='snap', turn_redraw='snap')
T = []
for a in acts:
    k, t0, d = a['kind'], a['t0'], a['d']
    w0, w1 = t0 - 6, t0 + d + 8
    zz = cam[t0 - 1][1]
    P0 = np.array(KP[w0][k], float); P1 = np.array(KP[w1][k], float)
    dist0 = [np.hypot(*(np.array(KP[f][k]) - P0)) * zz for f in range(w0, w1 + 1)]
    dist1 = [np.hypot(*(np.array(KP[f][k]) - P1)) * zz for f in range(w0, w1 + 1)]
    s = w0 + next(i for i, v in enumerate(dist0) if v > 1)
    e = w0 + max(i for i, v in enumerate(dist1) if v > 1) + 1
    tr = e - s
    sett = 0
    if k == 'tween_over':
        u = np.array(KP[w1][k]) - P0; proj = [float(np.dot(np.array(KP[f][k]) - P0, u) / np.dot(u, u)) for f in range(w0, w1 + 1)]
        pk = w0 + int(np.argmax(proj)); sett = e - pk; a['_peakproj'] = max(proj)
    c4 = 'snap' if tr <= 4 else ('tween' if tr <= 21 else 'slow')
    if k == 'cycle_arm': c4 = 'cycle'
    ov = k == 'tween_over'
    T.append(dict(kind=k, start_f=s, end_f=e, travel_f=tr, cls_v4=c4, overshoot=ov, settle_f=sett, dist_rest=[round(v, 2) for v in dist0], win=[w0, w1],
                  period=(d // 3 if k == 'cycle_arm' else None), box=char_box(a), shot=[1, N]))
json.dump(dict(seed=seed, N=N, lock=[lock0, lock0 + 39], actions=T, note='truth start_f = first frame the part differs from rest; end_f = first frame at final pose (1-based). travel_f = end-start. Small sub-pixel ease tails of tween are below 1 px within 1 f of the scripted ends.'), open(os.path.join(out, 'truth.json'), 'w'), indent=1)
print('ok', seed, len(T))
