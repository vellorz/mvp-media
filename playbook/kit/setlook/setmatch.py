#!/usr/bin/env python3
"""setmatch.py - two-sided set-look check against Rick (newest tier).

Measures the SET pixels of a frame (characters + captions masked out) for
  detail level (fine / mid / coarse band energy, grain index, edge densities),
  surface calm/rich shares, local colour variation,
  colour (chroma, colourfulness, hue mix, saturated share),
  tone (luma p10/p50/p90),
  set ink (thin near-black lines outside characters).
and compares each metric with Rick's band: AIM = median, GATE = min..max,
WARN = outside p10..p90 (owner rule, Dec 19). Too little AND too much fail.

usage:
  setmatch.py measure OUT.json IMG...            per-frame metrics
  setmatch.py band BAND.json RICK_METRICS.json   build band from Rick metrics
  setmatch.py check BAND.json IMG... [--json OUT]        per-frame two-sided check
  setmatch.py vband VBAND.json RICK_METRICS.json...    per-VIDEO median band (one json per video)
  setmatch.py setcheck BAND.json IMG...                a set's stills (>= 3 views) as ONE group:
                                                       group median vs Rick per-video medians
Frames are resized to 540x960 (area) before measuring so any render size works.
"""
import os, sys, json, glob, os
import numpy as np
import cv2

W, H, TILE = 540, 960, 32

METRICS = [
    # name, help
    ("fine", "fine-band energy (1-2 px grain), median tile std of L - G1"),
    ("mid", "mid-band energy (2-6 px: seams, bricks, planks), median tile std"),
    ("coarse", "coarse-band energy (6-18 px: shapes, panels)"),
    ("grain", "fine / mid ratio: >Rick = gritty photo-scan grain, <Rick = plastic"),
    ("weak_edge", "share of set px with weak gradient (soft detail)"),
    ("strong_edge", "share of set px with strong gradient (hard edges)"),
    ("calm", "share of set tiles that are almost flat"),
    ("rich", "share of set tiles that are busy"),
    ("tile_col_std", "median local colour std per 32 px tile (Lab)"),
    ("chroma_p50", "median chroma C* of set px"),
    ("chroma_p90", "90th pct chroma C*"),
    ("colourful", "Hasler-Suesstrunk colourfulness"),
    ("sat_share", "share of set px with C* > 40 (strong colour)"),
    ("hue_spread", "number of 30-deg hue bins holding >= 5 % of chroma"),
    ("warm_share", "share of chroma that is warm (red-orange-yellow)"),
    ("L10", "luma p10 (0-1)"),
    ("L50", "luma p50"),
    ("L90", "luma p90"),
    ("set_ink", "thin near-black line px share outside characters (set outlines)"),
    ("wc_split", "warm/cool split: b* of highlights (L>75) minus b* of shadows (L 8-35)"),
]
NAMES = [m[0] for m in METRICS]


def load(path):
    im = cv2.imread(path, cv2.IMREAD_COLOR)
    if im is None:
        raise SystemExit("cannot read " + path)
    h, w = im.shape[:2]
    # centre-crop to 9:16 if needed
    if abs(w / h - 9 / 16) > 0.01:
        if w / h > 9 / 16:
            nw = int(round(h * 9 / 16)); x0 = (w - nw) // 2; im = im[:, x0:x0 + nw]
        else:
            nh = int(round(w * 16 / 9)); y0 = (h - nh) // 2; im = im[y0:y0 + nh]
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)


def ink_lines(L):
    """thin near-black strokes: dark (L<22) and darker than a 9px closing by > 18."""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
    bh = cv2.morphologyEx(L, cv2.MORPH_BLACKHAT, k)
    return ((L < 22) & (bh > 18)).astype(np.uint8)


def char_mask(L):
    """characters and captions: regions enclosed by heavy black ink."""
    ink = ink_lines(L)
    # heavy ink only (characters/captions): keep components with enough mass
    n, lab, st, _ = cv2.connectedComponentsWithStats(ink, 8)
    heavy = np.zeros_like(ink)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        # long thin straight strokes (wall-base / sill / joint contact lines) are SET ink, not characters
        thin = min(w, h) <= 6 and max(w, h) >= 30
        if a >= 120 and not thin:
            heavy[lab == i] = 1
    m = cv2.morphologyEx(heavy, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    # fill only small enclosed holes (faces, torsos), never big set areas
    inv = (1 - m).astype(np.uint8)
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(inv, 4)
    for i in range(1, n2):
        x, y, w, h, a = st2[i]
        if a < 0.06 * W * H and x > 0 and y > 0 and x + w < W and y + h < H:
            m[lab2 == i] = 1
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    return m.astype(bool), ink.astype(bool)


def tile_stat(img, mask, fn):
    out = []
    for y in range(0, H - TILE + 1, TILE):
        for x in range(0, W - TILE + 1, TILE):
            mk = mask[y:y + TILE, x:x + TILE]
            if mk.mean() < 0.7:  # tile must be >= 70 % set pixels
                continue
            out.append(fn(img[y:y + TILE, x:x + TILE], mk))
    return np.array(out)


def measure(path):
    bgr = load(path)
    lab = cv2.cvtColor(bgr.astype(np.float32) / 255.0, cv2.COLOR_BGR2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    L8 = np.clip(L * 2.55, 0, 255).astype(np.uint8)
    cm, ink = char_mask(L)
    if os.environ.get("SM_NOCHAR"):  # set-only stills (no characters/captions): keep every pixel as set
        cm = np.zeros_like(cm)
    setm = ~cm
    share_set = float(setm.mean())
    r = {"file": os.path.basename(path), "set_share": round(share_set, 3)}
    if share_set < 0.25:
        r["skip"] = "characters cover > 75 %"
        return r
    g1 = cv2.GaussianBlur(L, (0, 0), 1.0)
    g3 = cv2.GaussianBlur(L, (0, 0), 3.0)
    g9 = cv2.GaussianBlur(L, (0, 0), 9.0)
    bands = {"fine": L - g1, "mid": g1 - g3, "coarse": g3 - g9}
    for k, b in bands.items():
        t = tile_stat(b, setm, lambda a, m: a[m].std())
        r[k] = float(np.median(t)) if len(t) else float("nan")
    r["grain"] = r["fine"] / max(r["mid"], 1e-3)
    gs = cv2.GaussianBlur(L, (0, 0), 0.7)
    gx = cv2.Sobel(gs, cv2.CV_32F, 1, 0, ksize=3) / 8.0
    gy = cv2.Sobel(gs, cv2.CV_32F, 0, 1, ksize=3) / 8.0
    gm = np.sqrt(gx * gx + gy * gy)[setm]
    r["weak_edge"] = float(((gm > 1.0) & (gm <= 4.0)).mean())
    r["strong_edge"] = float((gm > 8.0).mean())
    tstd = tile_stat(L, setm, lambda a, m: a[m].std())
    r["calm"] = float((tstd < 2.0).mean()) if len(tstd) else float("nan")
    r["rich"] = float((tstd > 9.0).mean()) if len(tstd) else float("nan")
    tc = tile_stat(lab, setm, lambda a, m: float(np.sqrt(sum(a[..., c][m].var() for c in range(3)))))
    r["tile_col_std"] = float(np.median(tc)) if len(tc) else float("nan")
    a, b = A[setm], B[setm]
    C = np.sqrt(a * a + b * b)
    r["chroma_p50"] = float(np.percentile(C, 50))
    r["chroma_p90"] = float(np.percentile(C, 90))
    rgb = bgr[..., ::-1].astype(np.float32)[setm]
    rg = rgb[:, 0] - rgb[:, 1]; yb = 0.5 * (rgb[:, 0] + rgb[:, 1]) - rgb[:, 2]
    r["colourful"] = float(np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2))
    r["sat_share"] = float((C > 40).mean())
    hue = (np.degrees(np.arctan2(b, a)) + 360) % 360
    hist, _ = np.histogram(hue, bins=12, range=(0, 360), weights=C)
    hist = hist / max(hist.sum(), 1e-6)
    r["hue_spread"] = int((hist >= 0.05).sum())
    r["hue_hist"] = [round(float(x), 4) for x in hist]
    warm = ((hue < 100) | (hue > 330))
    r["warm_share"] = float((C * warm).sum() / max(C.sum(), 1e-6))
    Ls = L[setm] / 100.0
    r["L10"], r["L50"], r["L90"] = [float(np.percentile(Ls, p)) for p in (10, 50, 90)]
    # set ink: thin near-black lines outside the character mask, excluding big dark areas
    r["set_ink"] = float((ink & setm).mean() / max(share_set, 1e-6))
    Lr = L[setm]; sh = (Lr > 8) & (Lr < 35); hi = Lr > 75
    r["wc_split"] = float(b[hi].mean() - b[sh].mean()) if sh.sum() > 300 and hi.sum() > 300 else 0.0
    for k in NAMES:
        if isinstance(r.get(k), float):
            r[k] = round(r[k], 4)
    return r


def band(metrics):
    rows = [m for m in metrics if "skip" not in m]
    out = {"n_frames": len(rows), "metrics": {}}
    for k in NAMES:
        v = np.array([m[k] for m in rows if m.get(k) is not None and not np.isnan(m[k])], float)
        out["metrics"][k] = {q: round(float(np.percentile(v, p)), 4) for q, p in
                             (("min", 0), ("p10", 10), ("p25", 25), ("median", 50), ("p75", 75), ("p90", 90), ("max", 100))}
    return out


def verdict(v, b):
    if v < b["min"] or v > b["max"]:
        return "FAIL", ("too low" if v < b["min"] else "too high")
    if v < b["p10"] or v > b["p90"]:
        return "WARN", ("low" if v < b["p10"] else "high")
    return "PASS", ""


def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    cmd = sys.argv[1]
    if cmd == "measure":
        out = sys.argv[2]; files = []
        for p in sys.argv[3:]:
            files += sorted(glob.glob(p)) or [p]
        res = [measure(f) for f in files]
        json.dump(res, open(out, "w"), indent=1)
        print(len(res), "frames ->", out)
    elif cmd == "band":
        out, src = sys.argv[2], sys.argv[3:]
        ms = []
        for s in src:
            ms += json.load(open(s))
        json.dump(band(ms), open(out, "w"), indent=1)
        print("band ->", out)
    elif cmd == "vband":
        out, src = sys.argv[2], sys.argv[3:]
        meds = {k: [] for k in NAMES}
        for sf in src:
            rows = [m for m in json.load(open(sf)) if "skip" not in m]
            for k in NAMES:
                meds[k].append(float(np.median([m[k] for m in rows])))
        vb = {"n_videos": len(src), "videos": [os.path.basename(x) for x in src], "metrics": {}}
        for k, v in meds.items():
            v = np.array(v); span = v.max() - v.min()
            vb["metrics"][k] = {"median": round(float(np.median(v)), 4), "min": round(float(v.min()), 4),
                                "max": round(float(v.max()), 4), "gate_lo": round(float(v.min() - 0.25 * span), 4),
                                "gate_hi": round(float(v.max() + 0.25 * span), 4), "per_video": [round(float(x), 4) for x in v]}
        json.dump(vb, open(out, "w"), indent=1); print("vband ->", out)
    elif cmd == "setcheck":
        # group median of a set's stills; GATE = Rick frame p10..p90, WARN outside p25..p75.
        # Leave-one-video-out on Rick #22 #24 #34 #35: 79 of 80 metric checks pass (rule 698).
        bd = json.load(open(sys.argv[2])); files = []; jout = None; args = sys.argv[3:]
        if "--json" in args:
            i = args.index("--json"); jout = args[i + 1]; args = args[:i] + args[i + 2:]
        for p in args:
            files += sorted(glob.glob(p)) or [p]
        ms = [m for m in (measure(f) for f in files) if "skip" not in m]
        fails = 0; res = {}
        print(f"set of {len(ms)} stills vs Rick frame band ({bd['n_frames']} frames): gate p10..p90, warn p25..p75")
        for k, h in METRICS:
            g = float(np.median([m[k] for m in ms])); b = bd["metrics"][k]
            if g < b["p10"] or g > b["p90"]:
                st = "FAIL"; fails += 1
            elif g < b["p25"] or g > b["p75"]:
                st = "WARN"
            else:
                st = "PASS"
            d = "too low" if g < b["p25"] else ("too high" if g > b["p75"] else "")
            res[k] = {"value": round(g, 4), "status": st}
            print(f"  {st:4} {k:13} {g:8.3f}  Rick aim {b['median']:.3f}  ok {b['p25']:.3f}..{b['p75']:.3f}  gate {b['p10']:.3f}..{b['p90']:.3f}  {d}")
        if jout:
            json.dump({"files": files, "fails": fails, "metrics": res}, open(jout, "w"), indent=1)
        return 1 if fails else 0
    elif cmd == "check":
        bandf = sys.argv[2]; args = sys.argv[3:]
        cls = None; jout = None; files = []
        i = 0
        while i < len(args):
            if args[i] == "--class": cls = args[i + 1]; i += 2; continue
            if args[i] == "--json": jout = args[i + 1]; i += 2; continue
            files += sorted(glob.glob(args[i])) or [args[i]]; i += 1
        bd = json.load(open(bandf))
        if cls:
            bd = bd["classes"][cls]
        allres = []; worst = 0
        for f in files:
            m = measure(f)
            if "skip" in m:
                print(f, "SKIP", m["skip"]); continue
            rows = []; fails = warns = 0
            for k, _h in METRICS:
                b = bd["metrics"][k]; st, why = verdict(m[k], b)
                fails += st == "FAIL"; warns += st == "WARN"
                rows.append((k, m[k], b["median"], b["min"], b["max"], st, why))
            print(f"\n{f}: {fails} FAIL, {warns} WARN (set px {m['set_share']:.0%})")
            for k, v, med, lo, hi, st, why in rows:
                if st != "PASS":
                    print(f"  {st:4} {k:13} {v:8.3f}  Rick aim {med:.3f}  gate {lo:.3f}..{hi:.3f}  {why}")
            m["verdict"] = {r[0]: r[5] for r in rows}
            allres.append(m); worst = max(worst, fails)
        if jout:
            json.dump(allres, open(jout, "w"), indent=1)
        return 1 if worst else 0
    else:
        print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main() or 0)
