"""endcheck.py - does the film stop on its last word? (Q, Dec 23)

    python3 -I endcheck.py FILM.mp4        (with captions burnt in, any size 9:16)

In 7 of 7 Rick films the last caption comes on 13 to 23 frames before the file ends: the joke lands ON the last word, then it is over.
Ours ran 37 to 44 frames on. Limit 26. Last line ENDING OK / ENDING FAIL n / ENDING NOT RUN why."""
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
    t = n - on; print(f'last caption comes on at f{on}, film ends at f{n}: {t} frames (Rick 13-23)')
    if t > LIM: print(f'ENDING FAIL film runs {t} frames after the last caption comes on, limit {LIM}: cut the tail or let the joke land on the last word (frames {on}-{n})'); print('ENDING FAIL 1'); return 1
    print('ENDING OK'); return 0


if __name__ == '__main__': sys.exit(main(sys.argv[1]) if len(sys.argv) > 1 else (print('ENDING NOT RUN no film given'), 2)[1])
