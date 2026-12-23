"""scenepace.py - how long each scene (one place, continuous time) lasts, against Rick (7 videos, 105 scenes read by eye,
rick7/scenes7.json). Owner, Dec 22: "Match his pacing exactly. Scenes should not be too short or too long."
usage: python -I scenepace.py PLAN.json     (uses "scenes": [start frames], "frames")
       python -I scenepace.py --rick        (rule 698: every Rick video must pass)
Per video: scenes a minute, middle, longest, longest one starting in the first quarter. FAIL outside Rick's min..max, WARN outside p10..p90."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(HERE, "rick7", "scenes7.json")))


def stats(starts, n, fps=30.0):
    s = sorted(starts); d = np.diff(s + [n]) / fps
    return {"scenes/min": len(s) / (n / fps / 60), "middle_s": float(np.median(d)), "longest_s": float(d.max()),
            "opening_longest_s": max(float(x) for x, a in zip(d, s) if a < n / 4)}


RICK = {k: stats(v, R["frames"][k]) for k, v in R["scene_starts"].items()}


def check(name, st):
    worst = 0
    for k, x in st.items():
        v = np.array([r[k] for r in RICK.values()]); lo, hi = np.percentile(v, [10, 90])
        lv = 2 if x < v.min() - 1e-6 or x > v.max() + 1e-6 else 1 if x < lo or x > hi else 0; worst = max(worst, lv)
        print(f"  {k:18s} {x:6.1f}   Rick {v.min():.1f}..{v.max():.1f}, middle {np.median(v):.1f}   {('ok', 'WARN', 'FAIL')[lv]}")
    print(f"{name}: {('PASS', 'PASS (warn)', 'FAIL')[worst]}"); return worst == 2


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    if sys.argv[1] == "--rick": sys.exit(int(any([check("Rick " + k, s) for k, s in RICK.items()])))
    p = json.load(open(sys.argv[1])); sys.exit(int(check(os.path.basename(sys.argv[1]), stats(p["scenes"], p["frames"]))))
