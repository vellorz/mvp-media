"""swingcheck.py - refuses blurred sideways camera swings (whip pans).

  python -I swingcheck.py VIDEO [VIDEO...]      exit 0 PASS, 1 FAIL, 2 video can't be read

RicksClips3000 has none: his sideways moves stay sharp on every frame. A swing smears the picture sideways, so detail across
the picture vanishes for a few frames while the picture changes fast. SHARE = sideways detail left, against the frames around it.
Dec 23 2026: 7 Rick videos have no frame under .33; the six swings of the Lisbon film are at .08 to .17 (same at 720, 1080, 1440).
Fix: a sharp travel in or out (flight.py), or a 4 to 6 frame blend. Never motion blur on the camera.
"""
import sys
import cv2
import numpy as np

SHARE = .25


def swings(path):
    """[(first frame, last frame, sideways detail left)] or None when the video can't be read."""
    c = cv2.VideoCapture(path); H, V, D, p = [], [], [], None
    while True:
        ok, i = c.read()
        if not ok: break
        g = cv2.resize(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY), (360, 640), interpolation=cv2.INTER_AREA).astype(np.int16)[:400]   # captions sit lower
        H.append(np.abs(np.diff(g, axis=1)).mean()); V.append(np.abs(np.diff(g, axis=0)).mean())
        D.append(0 if p is None else np.abs(g - p).mean()); p = g
    if len(H) < 30: return None
    H, V, D = (np.array(x) + 1e-6 for x in (H, V, D)); R = H / V
    near = lambda a, k: np.median(np.r_[a[max(0, k - 20):max(0, k - 6)], a[k + 7:k + 21]])   # the frames around, not the swing itself
    left = np.array([H[k] / near(H, k) for k in range(len(H))]); ratio = np.array([R[k] / near(R, k) for k in range(len(H))])
    out = []
    for k in np.where((left < SHARE) & (ratio < .7) & (D > 2 * np.median(D)))[0]:
        if out and k - out[-1][1] <= 3: out[-1][1] = int(k); out[-1][2] = min(out[-1][2], float(left[k]))
        else: out.append([int(k), int(k), float(left[k])])
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    code = 0
    for f in sys.argv[1:]:
        s = swings(f)
        if s is None: print("SWING NOT RUN can't read " + f); code = 2; continue
        for a, b, x in s: print("SWING FAIL f%d-%d (%.1f s): blurred sideways swing, %.0f %% of the detail left" % (a, b, a / 30, x * 100))
        print("%s: %s" % (f.split("/")[-1], "FAIL %d" % len(s) if s else "PASS")); code = max(code, bool(s))
    sys.exit(code)
