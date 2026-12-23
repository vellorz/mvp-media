"""outfitcheck.py - are the outfits sewn like Rick's, or just one pattern all over? (Q, Dec 23)

usage: python -I outfitcheck.py CARD.png CARD.png ... | FOLDER     reads the FRONT body cards of the cast (*_btop_y+000.png), one per outfit
  parts    separate drawn pieces (collar, pocket, buckle, button ...) that are not part of a repeated pattern
  pattern  many equal little marks spread over the body
Fails an outfit with fewer than 7 parts, and a cast in which more than 1 outfit in 4 is patterned (at least 1 is always allowed).
Last line: OUTFITS OK | OUTFITS FAIL n | OUTFITS NOT RUN why. Exit code 0 only for OK. Limits: limits_clothes.json."""
import glob, json, os, sys
import numpy as np, cv2


def measure(a):
    al = a[..., 3] > 127; ys, xs = np.where(al); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; k = 600 / a.shape[0]; a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); al = a[..., 3] > 127; lab = cv2.cvtColor(cv2.bilateralFilter(a[..., :3].copy(), 7, 28, 5).astype(np.float32) / 255, cv2.COLOR_BGR2Lab); body = al.sum()
    ink = (lab[..., 0] < 24) & (np.abs(lab[..., 1:]).max(2) < 16); P = (lab * np.array([.45, 1, 1], np.float32))[al & ~ink].astype(np.float32); cv2.setRNGSeed(1); _, l, c = cv2.kmeans(P, 8, None, (3, 20, 1), 1, cv2.KMEANS_PP_CENTERS); G = []; mp = {}
    for i in np.argsort(-np.bincount(l.ravel(), minlength=8)):
        for n, g in enumerate(G):
            if np.linalg.norm(c[i] - g) < 11: mp[i] = n; break
        else: mp[i] = len(G); G.append(c[i])
    Q = np.full(al.shape, -1); Q[al & ~ink] = np.array([mp[i] for i in range(8)])[l.ravel()]; A = []; main = Q == 0
    for g in range(len(G)): n, _, st, ce = cv2.connectedComponentsWithStats(((Q == g) & (cv2.erode(al.astype(np.uint8), np.ones((25, 25))) > 0)).astype(np.uint8), 4); A += [(st[i, 4], g, *ce[i]) for i in range(1, n) if st[i, 4] > .00035 * body]
    small = [x for x in A if x[0] < .012 * body]; pat = 0
    for g in range(len(G)):
        s = np.array([x[0] for x in small if x[1] == g], float)
        if len(s) >= 18: m = np.median(s); pat = max(pat, int(((s > m * .5) & (s < m * 2)).sum()))
    return len(A) - (pat if pat >= 18 else 0), pat if pat >= 18 else 0


def main(a):
    F = sorted(sum((glob.glob(os.path.join(p, "**", "*_btop_y+000.png"), recursive=True) if os.path.isdir(p) else [p] for p in a), [])); L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "limits_clothes.json"))); bad = []; pt = []
    if not F: print("OUTFITS NOT RUN no front cards found"); return 2
    for p in F:
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED); n = os.path.basename(p).split("_btop")[0]
        if im is None or im.shape[2] != 4: print("OUTFITS NOT RUN no picture with transparency: " + p); return 2
        k, r = measure(im); print("%-16s %2d parts%s" % (n, k, ", pattern of %d equal marks" % r if r else ""))
        if r: pt.append(n)
        if k < L["parts_min"]: bad.append("OUTFITS FAIL %s has only %d parts; add collar, pockets, belt, seams (frames 0-0)" % (n, k))
    if len(pt) > max(1, L["patterned_share_max"] * len(F)): bad.append("OUTFITS FAIL %d of %d outfits are patterned all over (%s), Rick 3 of 17 (frames 0-0)" % (len(pt), len(F), ", ".join(pt)))
    print("\n".join(bad + ["OUTFITS FAIL %d" % len(bad) if bad else "OUTFITS OK"])); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("OUTFITS NOT RUN no input"); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
