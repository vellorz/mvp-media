"""endcheck.py - ADVICE ONLY: how the film's end compares with Rick's story endings (Q, Dec 23)

    python3 -I endcheck.py FILM.mp4        (with captions burnt in, any size 9:16)

In 7 of 7 Rick films the last caption comes on 13 to 23 frames before the file ends: the joke lands ON the last word, then it is over.
Ours ran 37 to 48 frames on. NOTE over 26.
Rick's camera also still travels in the last 2 seconds: busiest 10 frames move or zoom 8 to 70 % of the width in 7 of 7; balloon and Beethoven 1. NOTE under 4.0.
Our poster payoff is a promotional scene Rick does not have, so his numbers are no limit for it. Last line ENDING OK / ENDING NOT RUN why."""
import sys, os, json
import cv2, numpy as np
LIM = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'limits_faces.json')))['tail_max']


def mask(i):
    """caption letters: pure white with black right next to them, in the lower part of the picture"""
    i = cv2.resize(i, (540, 960), interpolation=3)[580:890, 60:480]; w = (i.min(2) > 235).astype(np.uint8); k = (i.max(2) < 70).astype(np.uint8); near = cv2.dilate(k, np.ones((9, 9), np.uint8)); n, l, s, _ = cv2.connectedComponentsWithStats(w); m = np.zeros_like(w)
    for j in range(1, n):
        x, y, ww, h, a = s[j]; c = l == j
        if 5 < h < 40 and ww < 60 and near[c].mean() > .75: m[c] = 1
    return m


def travel(c, n):
    """busiest 10 frames of the last 60: how far the middle of the picture moves, % of the width"""
    G = []
    for a in range(n - 61, n, 10): c.set(cv2.CAP_PROP_POS_FRAMES, min(a, n - 1)); ok, i = c.read(); G.append(cv2.cvtColor(cv2.resize(i, (360, 640)), cv2.COLOR_BGR2GRAY) if ok else None)
    best = 0.0
    for A, B in zip(G, G[1:]):
        if A is None or B is None: continue
        A = A.copy(); A[400:590] = 0; q = cv2.goodFeaturesToTrack(A, 300, .01, 8)          # captions stand still, leave them out
        if q is None: continue
        w, s, _ = cv2.calcOpticalFlowPyrLK(A, B, q, None); s = s.ravel() == 1
        if s.sum() < 12: continue
        M, _ = cv2.estimateAffinePartial2D(q[s], w[s], ransacReprojThreshold=1.5)
        if M is not None: d = M @ np.array([180, 320, 1.0]) - (180, 320); z = abs(np.hypot(M[0, 0], M[1, 0]) - 1) * 50; best = max(best, np.hypot(*d) / 3.6, z)
    return best


def main(p):
    c = cv2.VideoCapture(p); n = int(c.get(cv2.CAP_PROP_FRAME_COUNT))
    if n < 60: print('ENDING NOT RUN film cannot be read'); return 2
    a = max(0, n - 150); c.set(cv2.CAP_PROP_POS_FRAMES, a); M = []
    while True:
        ok, i = c.read()
        if not ok: break
        M.append(mask(i))
    n = a + len(M); on = None; ref = None
    for j, m in enumerate(M):
        if m.sum() < 60: continue
        if ref is None or (m & ref).sum() / max(1, (m | ref).sum()) < .5:
            hold = [q for q in M[j:j + 4]]                       # must stand still for 4 frames, moving white things don't
            if len(hold) == 4 and all((m & q).sum() / max(1, (m | q).sum()) > .6 for q in hold): on = a + j; ref = m
    if on is None: print('ENDING NOT RUN no caption found in the last 5 seconds'); return 2
    t = n - on; v = travel(c, n); bad = 0; print(f'last caption comes on at f{on}, film ends at f{n}: {t} frames (Rick 13-23); camera {v:.1f} % in its busiest 10 frames (Rick 8-70)')
    if v < 4.0: bad += 1; print(f'ENDING NOTE the camera stands still for the last 2 seconds, {v:.1f} % (Rick at least 8): let it arrive during the last line (frames {n - 60}-{n})')
    if t > LIM: print(f'ENDING NOTE film runs {t} frames after the last caption comes on, stories by Rick at most {LIM}: fine for a poster payoff, too long for a plain story ending (frames {on}-{n})'); bad += 1
    print('ENDING OK'); return 0      # advice only: our poster payoff has no counterpart in Rick's films (owner, Dec 23)


if __name__ == '__main__': sys.exit(main(sys.argv[1]) if len(sys.argv) > 1 else (print('ENDING NOT RUN no film given'), 2)[1])
