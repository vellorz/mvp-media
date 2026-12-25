"""outfitcheck.py - are the outfits sewn like Rick's, or just one pattern all over? (Q, Dec 23)

usage: python -I outfitcheck.py CARD.png CARD.png ... | FOLDER [--front NAME,NAME]     reads the FRONT body cards of the cast (*_btop_y+000.png), one per outfit, and the turned cards beside them
  parts    separate drawn pieces (collar, pocket, buckle, button ...) that are not part of a repeated pattern
  pattern  many equal little marks spread over the body
  turned   the +045, -045, +075 and -075 cards must show the front turned the way the head and shoes turn: what is in the middle at +000 lies right of the middle at +045, left at -045.
           The front card is turned by calculation both ways and compared with the drawn one. An outfit that looks the same both ways (plain, evenly striped) can't be told and passes: look at it
           --front NAME: somebody who is never seen turned (a statue) and has no turned cards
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


def unroll(im):
    "the card as cloth: 60 heights x 161 degrees (-80 to 80), small marks softened, form light counted less than colour"
    al = im[..., 3] > 127; ys = np.where(al.any(1))[0]; y0, y1 = ys[0], ys[-1]; L = cv2.cvtColor(im[..., :3].astype(np.float32) / 255, cv2.COLOR_BGR2Lab) * np.array([.6, 1, 1], np.float32); L = cv2.GaussianBlur(L, (0, 0), (y1 - y0) / 110); out = np.zeros((60, 161, 3), np.float32); th = np.radians(np.arange(-80, 81))
    for k in range(60): r = int(y0 + (y1 - y0) * (.06 + .86 * k / 59)); q = np.where(al[r])[0]; x = (q[0] + q[-1]) / 2 + (q[-1] - q[0]) / 2 * np.sin(th) * .97; out[k] = L[r, np.clip(np.round(x), 0, im.shape[1] - 1).astype(int)]
    return out


def alike(F, T, yaw):
    "1 = the turned card T is the front F turned by yaw, 0 = nothing in common"
    t = np.arange(-68, 69); t = t[np.abs(t - yaw) <= 68]; A = F[:, t - yaw + 80]; B = T[:, t + 80]; A = A - A.mean(1, keepdims=True); B = B - B.mean(1, keepdims=True); c = np.s_[:, 8:-8]
    return 1 - min(((A - np.roll(B, j, 1)) ** 2)[c].sum() for j in range(-6, 7)) / ((A ** 2)[c].sum() + (B ** 2)[c].sum() + 1e-6)


def turned(p, front):
    "(missing cards, cards that show the front on the wrong side)"
    F = unroll(front); gone = []; wrong = []
    for v in (45, -45, 75, -75):
        f = p.replace("_btop_y+000", "_btop_y%+04d" % v); im = cv2.imread(f, cv2.IMREAD_UNCHANGED) if os.path.exists(f) else None
        if im is None: gone.append("%+04d" % v); continue
        T = unroll(im); good, bad = alike(F, T, v), alike(F, T, -v)
        if bad > .5 and bad - good > .2: wrong.append("%+04d" % v)          # Dec 25, 60 right outfits: the wrong way never leads by more than .22, and then at .35 or less; turned wrongly, coats and aprons give .7 to .98 against 0 to .2
    return gone, wrong


def main(a):
    still = []
    if "--front" in a: i = a.index("--front"); still = a[i + 1].split(","); a = a[:i] + a[i + 2:]
    F = sorted(sum((glob.glob(os.path.join(p, "**", "*_btop_y+000.png"), recursive=True) if os.path.isdir(p) else [p] for p in a), [])); L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "limits_clothes.json"))); bad = []; pt = []
    if not F: print("OUTFITS NOT RUN no front cards found"); return 2
    for p in F:
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED); n = os.path.basename(p).split("_btop")[0]
        if im is None or im.shape[2] != 4: print("OUTFITS NOT RUN no picture with transparency: " + p); return 2
        k, r = measure(im); print("%-16s %2d parts%s" % (n, k, ", pattern of %d equal marks" % r if r else ""))
        if r: pt.append(n)
        if n not in still and "_btop_y+000" in p:
            gone, wrong = turned(p, im)
            if gone: bad.append("OUTFITS FAIL %s has no card for %s; save all six views, or --front %s if nobody ever sees it turned (frames 0-0)" % (n, ", ".join(gone), n))
            if wrong: bad.append("OUTFITS FAIL %s shows the front of the clothes on the wrong side at %s: head and shoes look the other way; draw it again (frames 0-0)" % (n, ", ".join(wrong)))
        elif n not in still: bad.append("OUTFITS FAIL %s is no body card (NAME_btop_y+000.png), so its turned views can't be read (frames 0-0)" % n)
        if k < L["parts_min"]: bad.append("OUTFITS FAIL %s has only %d parts; add collar, pockets, belt, seams (frames 0-0)" % (n, k))
    if len(pt) > max(1, L["patterned_share_max"] * len(F)): bad.append("OUTFITS FAIL %d of %d outfits are patterned all over (%s), Rick 3 of 17 (frames 0-0)" % (len(pt), len(F), ", ".join(pt)))
    print("\n".join(bad + ["OUTFITS FAIL %d" % len(bad) if bad else "OUTFITS OK"])); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("OUTFITS NOT RUN no input"); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
