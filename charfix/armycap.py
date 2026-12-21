"""armycap.py - soldiers wear an army cap on every view (draft faults L4/Q59: two bald blank heads from behind read as men with no
face). Drawn over the finished cards, LAST step for a soldier kit; the lower edge stays clear of the highest raised brow.
usage: python3 armycap.py FACEDIR kind        (once per kit: writes <kind>_cap.json; bald cards = git 2b2d012a)
"""
import os, sys, glob, json
import numpy as np, cv2
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turncards as T

INK, NAVY, NAVY_D, RED, GOLD, BLACK = (50, 28, 42), (44, 74, 168), (34, 57, 134), (200, 36, 40), (232, 184, 62), (44, 36, 48)
S, LINE = 3, 9
HAIR = (96, 64, 46)
EDGE = 284 - 559                    # cap lower edge at the middle, relative to the head centre


def layer(view, cy, shape=(1024, 1024)):
    H, W = shape; c = np.zeros((H * S, W * S, 4), np.uint8); E = cy + EDGE
    yaw = {'F': 0, 'Q': 0.55, 'P': 1.0, 'B': None}[view]
    def poly(p, col, line=LINE):
        p = (np.array(p) * S).round().astype(np.int32)
        cv2.fillPoly(c, [p], (*col, 255), cv2.LINE_AA)
        if line: cv2.polylines(c, [p], True, (*INK, 255), line * S, cv2.LINE_AA)
    def arc(y, hw, sag, a=-1, b=1, n=60): return [(512 + hw * t, y + sag * (1 - t * t)) for t in np.linspace(a, b, n)]
    bot, top = 314, 286
    px = 512 + (0 if yaw is None else top * yaw * 0.80)
    cv2.circle(c, (int(px * S), int((E - 236) * S)), 34 * S, (*INK, 255), -1, cv2.LINE_AA); cv2.circle(c, (int(px * S), int((E - 236) * S)), 25 * S, (*RED, 255), -1, cv2.LINE_AA)
    poly(arc(E - 206, top, -26) + arc(E, bot, 20)[::-1], NAVY)
    poly(arc(E - 206, top, -26) + arc(E - 182, top - 1, 14)[::-1], NAVY_D)
    poly(arc(E - 46, bot - 7, 20) + arc(E, bot, 20)[::-1], RED)
    if yaw is not None:
        if view == 'P': poly([(512 + 120, E + 12)] + [(512 + x, y) for x, y in ((bot - 40, E + 6), (bot, E - 8), (bot + 74, E + 26), (bot + 66, E + 40), (bot - 20, E + 34))], BLACK)
        else:
            sh = 0 if view == 'F' else 0.30
            t = np.linspace(-0.72 + sh, min(0.72 + sh, 0.99), 50); u = (t - t[0]) / (t[-1] - t[0])
            up = [(512 + bot * a, E + 20 * (1 - a * a) - 4) for a in t]; lo = [(512 + bot * a, E + 20 * (1 - a * a) + 26 * np.sin(np.pi * k) ** 0.6) for a, k in zip(t, u)]
            poly(up + lo[::-1], BLACK)
        x = 512 + bot * np.sin(np.radians(90 * yaw)) * 0.92; w = 44 * max(0.30, np.cos(np.radians(90 * yaw)))
        for r, col in ((1.22, INK), (1.0, GOLD)):
            cv2.ellipse(c, (int(x * S), int((E - 104) * S)), (int(w * r * S), int(46 * (1 + (r - 1) * 0.95) * S)), 0, 0, 360, (*col, 255), -1, cv2.LINE_AA)
    a = c[..., 3:].astype(np.float32) / 255; rgb = cv2.resize(c[..., :3].astype(np.float32) * a, (W, H), interpolation=cv2.INTER_AREA)
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)[..., None]
    X = np.arange(W)[None, :, None]; rgb = rgb * (1.03 - 0.16 * np.clip((X - 520) / 300, 0, 1))
    return rgb, a


def hair(a0, view, cy):
    """short hair under the cap: a full back of the head from behind, a patch behind the cheek from the side, sideburns in front"""
    H, W = a0.shape[:2]; X, Y = np.meshgrid(np.arange(W) - 512.0, np.arange(H) - cy)
    inner = cv2.erode((a0[..., 3] > 200).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))) > 0
    wave = 7 * np.abs(np.sin(X / 26.0))
    if view == 'B': r = Y < 62 + 26 * (1 - (X / 390) ** 2) + wave
    elif view == 'P': r = (X < -118 - 0.55 * np.clip(Y + 150, 0, None)) & (Y < 66 + wave)
    elif view == 'Q': r = (X < -268 - 0.16 * (Y + 100)) & (Y < 26 + wave)
    else: r = (np.abs(X) > 306 + 0.10 * (Y + 100)) & (Y < 6 + wave)
    r &= inner & (Y > EDGE - 30)
    edge = (cv2.dilate(r.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0) & inner & ~r
    c = np.zeros((H, W, 3), np.float32); c[r] = HAIR; c[edge] = INK
    strand = r & (np.abs((X + 4 * np.sin(Y / 40)) % 44 - 22) < 1.6); c[strand] = np.array(HAIR) * 0.72
    return c, (r | edge).astype(np.float32)[..., None]


def put(job):
    p, rgb, a = job
    c = T.load(p).astype(np.float32); A = c[..., 3:] / 255
    o = rgb + c[..., :3] * A * (1 - a); oa = a + A * (1 - a)
    T.save(np.dstack([o / np.maximum(oa, 1e-4), oa * 255]).clip(0, 255).round().astype(np.uint8), p)


def main():
    d, k = sys.argv[1:3]; cv2.setNumThreads(1); mark = os.path.join(d, f'{k}_cap.json')
    if os.path.exists(mark): sys.exit('already capped')
    back = T.load(os.path.join(d, f'{k}_h_back.png')); cy = T.disc_cy(back); L = {}
    for v in 'FQPB':                                                          # hair first, the cap over it
        rgb, a = layer(v, cy, back.shape[:2]); hc, ha = hair(back, v, cy); L[v] = (rgb + hc * ha * (1 - a), a + ha * (1 - a)); jobs = []
    for p in glob.glob(os.path.join(d, f'{k}_h_skeptical+browup*.png')):      # already one brow up: raised again it hits the peak
        cv2.imwrite(p, cv2.imread(p.replace('+browup', ''), cv2.IMREAD_UNCHANGED))
    for p in glob.glob(os.path.join(d, f'{k}_h_*.png')):
        b = os.path.basename(p)[:-4]; v = b.split('@')[1] if '@' in b else ('B' if b.endswith('_back') else 'F')
        g = 'Q' if v[0] in 'RL' else v[0]; rgb, a = L[g]
        if v[-1] == 'L' or v[0] == 'L': rgb, a = rgb[:, ::-1], a[:, ::-1]
        jobs.append((p, rgb, a))
    with Pool(4) as pool: pool.map(put, jobs, chunksize=16)
    json.dump(dict(cap='armycap', cards=len(jobs)), open(mark, 'w')); print('CAP', k, len(jobs))


if __name__ == '__main__': main()
