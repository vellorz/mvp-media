"""setfilm.py - two faults the old set check (setmatch) lets through: walls filmed straight on, and one-coloured ground. (Q, Dec 23)

usage: python -I setfilm.py FILM       reads the JOINED FILM or a preview of it, at least 270 pixels wide; one frame a second
  square   share of the long lines in the set that lie dead level (a wall seen straight on). Median over the film.
  floor    colour variation in the lowest fifth of the picture (Lab units). Median over the film.
Last line: SETFILM OK | SETFILM FAIL n | SETFILM NOT RUN why. Exit code 0 only for OK. Limits: limits_sets.json.
It passes Rick's 4 newest videos; his older toon-style video 10 fails on square. It judges the whole film, not a single scene."""
import json, os, sys
import numpy as np, cv2
H_ = os.path.dirname(os.path.abspath(__file__)); W, H = 540, 960


def chars(L):
    """people and captions: areas closed in by heavy black ink (from setmatch.py)"""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)); ink = ((L < 22) & (cv2.morphologyEx(L, cv2.MORPH_BLACKHAT, k) > 18)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(ink, 8); hv = np.zeros_like(ink)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a >= 120 and not (min(w, h) <= 6 and max(w, h) >= 30): hv[lab == i] = 1
    m = cv2.morphologyEx(hv, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))); n, lab, st, _ = cv2.connectedComponentsWithStats((1 - m).astype(np.uint8), 4)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < .06 * W * H and x > 0 and y > 0 and x + w < W and y + h < H: m[lab == i] = 1
    return cv2.dilate(m, k).astype(bool)


def frame(im, lsd):
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA if im.shape[1] > W else cv2.INTER_LINEAR); lab = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2Lab); m = ~chars(lab[..., 0]); q = m.copy(); q[:int(.8 * H)] = False; fl = sq = None
    if q.sum() > 9000: fl = float(np.sqrt(sum(cv2.GaussianBlur(lab[..., c], (0, 0), 2)[q].var() for c in range(3))))
    ln = lsd.detect(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY))[0]
    if ln is not None:
        ln = ln.reshape(-1, 4); d = ln[:, 2:] - ln[:, :2]; le = np.hypot(d[:, 0], d[:, 1]); c = ((ln[:, :2] + ln[:, 2:]) / 2).astype(int); an = np.abs((np.degrees(np.arctan2(d[:, 1], d[:, 0])) + 90) % 180 - 90); h = (le > 30) & m[np.clip(c[:, 1], 0, H - 1), np.clip(c[:, 0], 0, W - 1)] & (an < 60)
        if le[h].sum() > 200: sq = float(le[h & (an < 2.5)].sum() / le[h].sum())
    return sq, fl


def main(p):
    L = json.load(open(os.path.join(H_, "limits_sets.json"))); c = cv2.VideoCapture(p); n = int(c.get(7)); fps = c.get(5) or 30
    if n < fps * 20: print("SETFILM NOT RUN no film, or shorter than 20 seconds: " + p); return 2
    lsd = cv2.createLineSegmentDetector(); R = []; f = 0
    while True:
        ok = c.grab()
        if not ok: break
        if f % round(fps) == 0: R.append((f,) + frame(c.retrieve()[1], lsd))
        f += 1
    S = [r for r in R if r[1] is not None]; F = [r for r in R if r[2] is not None]; bad = []; s = float(np.median([r[1] for r in S])) if S else 0; g = float(np.median([r[2] for r in F])) if F else 99
    print("level lines %.2f (Rick .12 to .33, limit %.2f); ground variation %.1f (Rick 13.6 to 17.5, limit %.1f)" % (s, L["film_square_max"], g, L["film_floor_std_min"]))
    worst = lambda X, i, rev: ", ".join("f%d" % r[0] for r in sorted(X, key=lambda r: r[i], reverse=rev)[:8])
    if s > L["film_square_max"]: bad.append("SETFILM FAIL walls are filmed straight on, worst at %s (frames 0-%d)" % (worst(S, 1, True), f))
    if g < L["film_floor_std_min"]: bad.append("SETFILM FAIL the ground is one colour, worst at %s (frames 0-%d)" % (worst(F, 2, False), f))
    print("\n".join(bad + ["SETFILM FAIL %d" % len(bad) if bad else "SETFILM OK"])); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("SETFILM NOT RUN no input"); sys.exit(2)
    sys.exit(main(sys.argv[1]))
