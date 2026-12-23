"""propcheck.py - do the props have as many clear colours and as much light and dark as Rick's? (Q, Dec 23)

usage: python -I propcheck.py CROP.jpg CROP.jpg ... | FOLDER       one crop per prop, cut close round it, from the finished picture (300 pixels or more)
  colours      clearly different colours that cover more than 3 % of the crop       light-dark   L between the darkest and the brightest 5 %
The crop has a little background in it, Rick's crops had too. Give at least 4 props, the big ones first.
Last line: PROPS OK | PROPS FAIL n | PROPS NOT RUN why. Exit code 0 only for OK. Limits: limits_props.json.
It can't tell whether a prop is recognisable: ask somebody who doesn't know the script to name each crop."""
import glob, json, os, sys
import numpy as np, cv2


def measure(im, k=7):
    s = 300 / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else im; lab = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2Lab); P = (lab.reshape(-1, 3) * np.array([.6, 1, 1], np.float32)).astype(np.float32)
    cv2.setRNGSeed(1); _, l, c = cv2.kmeans(P, k, None, (3, 20, 1), 1, cv2.KMEANS_PP_CENTERS); w = np.bincount(l.ravel(), minlength=k) / len(P); G = []
    for i in np.argsort(-w):
        for g in G:
            if np.linalg.norm(c[i] - g[0]) < 18: g[1] += w[i]; break
        else: G.append([c[i], w[i]])
    return sum(g[1] > .03 for g in G), float(np.percentile(lab[..., 0], 95) - np.percentile(lab[..., 0], 5))


def person(im):
    """a white head with a thick black outline = somebody is in the crop, so the numbers would be theirs, not the prop's"""
    s = 500 / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); lab = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2Lab); L = lab[..., 0]; w = ((L > 80) & (np.abs(lab[..., 1:]).max(2) < 16)).astype(np.uint8); w = cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(w, 4); k = np.ones((3, 3), np.uint8)
    for i in range(1, n):
        x, y, a, b, ar = st[i]
        if ar < .012 * L.size or not .6 < a / b < 1.7: continue
        m = (lb == i).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); t = max(3, int(min(a, b) * .06)); ring = (cv2.dilate(m, k, iterations=t) > 0) & (cv2.dilate(m, k) == 0); inside = m[y:y + b, x:x + a].astype(bool)
        if ring.sum() and (cv2.erode(L, np.ones((3, 3))) < 24)[ring].mean() > .55 and .62 < m.sum() / (a * b) < .92 and .002 < ((L[y:y + b, x:x + a] < 24) & inside).sum() / m.sum() < .35: return True
    return False


def main(a):
    F = sorted(sum((glob.glob(os.path.join(p, "*.[jp][pn]g")) if os.path.isdir(p) else [p] for p in a), [])); L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "limits_props.json"))); bad = []; M = []
    for p in F:
        im = cv2.imread(p)
        if im is None: print("PROPS NOT RUN can't read " + p); return 2
        if person(im): bad.append("PROPS FAIL %s: a person is in the crop, cut it close round the prop (frames 0-0)" % os.path.basename(p)); print("%-28s person in the crop" % os.path.basename(p)); continue
        n, r = measure(im); M.append((n, r)); print("%-28s %d colours, light-dark %.0f" % (os.path.basename(p), n, r))
        if n < L["one_min_colours"] or r < L["one_min_light_dark"]: bad.append("PROPS FAIL %s: %d colours, light-dark %.0f; add a second material, dark fittings, a bright edge (frames 0-0)" % (os.path.basename(p), n, r))
    if len(M) < 4: print("\n".join(bad)); print("PROPS NOT RUN fewer than 4 usable crops"); return 2
    n, r = np.median(M, axis=0); print("middle of %d props: %.1f colours (Rick 4), light-dark %.0f (Rick 68)" % (len(M), n, r))
    if n < L["all_median_colours"]: bad.append("PROPS FAIL middle prop has %.1f colours, Rick 4 (frames 0-0)" % n)
    if r < L["all_median_light_dark"]: bad.append("PROPS FAIL middle prop has light-dark %.0f, Rick 68, lowest quarter 53 (frames 0-0)" % r)
    print("\n".join(bad + ["PROPS FAIL %d" % len(bad) if bad else "PROPS OK"])); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("PROPS NOT RUN no input"); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
