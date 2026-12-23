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


def main(a):
    F = sorted(sum((glob.glob(os.path.join(p, "*.[jp][pn]g")) if os.path.isdir(p) else [p] for p in a), [])); L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "limits_props.json"))); bad = []; M = []
    for p in F:
        im = cv2.imread(p)
        if im is None: print("PROPS NOT RUN can't read " + p); return 2
        n, r = measure(im); M.append((n, r)); print("%-28s %d colours, light-dark %.0f" % (os.path.basename(p), n, r))
        if n < L["one_min_colours"] or r < L["one_min_light_dark"]: bad.append("PROPS FAIL %s: %d colours, light-dark %.0f; add a second material, dark fittings, a bright edge (frames 0-0)" % (os.path.basename(p), n, r))
    if len(M) < 4: print("PROPS NOT RUN fewer than 4 props"); return 2
    n, r = np.median(M, axis=0); print("middle of %d props: %.1f colours (Rick 4), light-dark %.0f (Rick 68)" % (len(M), n, r))
    if n < L["all_median_colours"]: bad.append("PROPS FAIL middle prop has %.1f colours, Rick 4 (frames 0-0)" % n)
    if r < L["all_median_light_dark"]: bad.append("PROPS FAIL middle prop has light-dark %.0f, Rick 68, lowest quarter 53 (frames 0-0)" % r)
    print("\n".join(bad + ["PROPS FAIL %d" % len(bad) if bad else "PROPS OK"])); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("PROPS NOT RUN no input"); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
