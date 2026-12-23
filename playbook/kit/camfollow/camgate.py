"""camgate.py - video-level camera gate for fix 7 (track K, mock run 2026-12-19).

  python -I camgate.py band   RICK_JSON...        -> writes rickband.json (p10/median/p90/min/max per metric) next to this file
  python -I camgate.py check  VIDEO.mp4|RESULT.json [--band rickband.json]
  python -I camgate.py selftest RICK_JSON...      -> how many Rick videos pass the gate (rule 698)

Metrics (from rickfollow.py): moving_pct (camera moving % of frames), shot_motion_med (camera motion per shot, px/f@1080),
crash_zooms/min (crash-zoom events), follow_share (share of subject-travel events the camera follows).
Gate (owner Dec 19 22:47Z: "whatever makes us have the style that he does", rules amended to fit): FAIL outside Rick's
min..max envelope (10 % margin, rule 698: Rick passes all of his own videos); WARN outside p10..p90 (reviewed by eye).
Shots are PLANNED to land near Rick's median on all four (camera_plan.json + camfollow chain calibration).
rickcam.py (rule 706) still runs on the final as before; this gate is the stricter, owner-named part of it.
Feed it a file 1080 px wide or wider (wider ones are measured at 1080): smaller copies count too many fast zooms, up to 4.5 a
minute (Rick 34: 36.0 at 1080, 40.5 at 720), enlarging them doesn't help. Under 1080 the zoom limit is 4.5 higher and says so.
A VIDEO is also refused for blurred sideways swings (swingcheck.py: none in 7 Rick videos).
Exit 0 PASS, 1 FAIL.
"""
import json, os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ["moving_pct", "shot_motion_med", "crash_zooms/min", "follow_share"]
a = sys.argv[1:]


def load(p):
    if p.endswith(".json"): return json.load(open(p))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "rickfollow.py"), p], capture_output=True, text=True)
    return json.loads(r.stdout.strip().splitlines()[0])


def band(rows):
    B = {"_n": len(rows), "_videos": [os.path.basename(r["video"]) for r in rows]}
    for k in KEYS:
        x = np.array([r[k] for r in rows if r.get(k) is not None], float)
        B[k] = {q: round(float(v), 3) for q, v in zip(("min", "p10", "median", "p90", "max"), np.percentile(x, [0, 10, 50, 90, 100]))}
    return B


WARN = []; SMALL = 4.5   # fast zooms a minute that a copy under 1080 px wide can count too many


def gate(r, B, quiet=False):
    bad = []
    for k in KEYS:
        x = r.get(k); e = B[k]
        if x is None: bad.append(k); res = "FAIL (no data)"; x = float("nan")
        else:
            soft = e["p10"] <= x <= e["p90"]; hard = e["min"] * 0.9 <= x <= e["max"] * 1.1 + (SMALL if k == "crash_zooms/min" and r.get("width", 1080) < 1080 else 0)
            res = "ok" if soft else (("warn (outside p10..p90, inside Rick min..max)" if e["min"] <= x <= e["max"] else "WARN (outside Rick min..max, inside the 10 % margin)") if hard else "FAIL (outside Rick min..max)")
            if not hard: bad.append(k)
            elif not soft: WARN.append(k)
        if not quiet:
            print(f"  {k:18s} {x:8.2f}   Rick p10..p90 {e['p10']:g}..{e['p90']:g} (median {e['median']:g}, min..max {e['min']:g}..{e['max']:g})   {res}")
    return bad


if not a: print(__doc__); sys.exit(2)
if a[0] == "band":
    B = band([load(p) for p in a[1:]]); B["_source"] = "rickfollow.py on Rick videos; FAIL outside min..max (10 % margin), WARN outside p10..p90"
    json.dump(B, open(os.path.join(HERE, "rickband.json"), "w"), indent=1); print(json.dumps(B, indent=1)); sys.exit(0)
bp = a[a.index("--band") + 1] if "--band" in a else os.path.join(HERE, "rickband.json")
B = json.load(open(bp))
if '--band' in a:
    i = a.index('--band')
    del a[i:i+2]
if a[0] == "selftest":
    if len(a) < 2: sys.exit(2)
    rows = [load(p) for p in a[1:]]; n_ok = 0; n_env = 0; per = {k: 0 for k in KEYS}
    for r in rows:
        bad = gate(r, B, quiet=True); n_ok += all(r.get(k) is not None and B[k]["p10"] <= r[k] <= B[k]["p90"] for k in KEYS)
        env = all(r.get(k) is not None and B[k]["min"] * 0.9 <= r[k] <= B[k]["max"] * 1.1 for k in KEYS); n_env += env
        for k in KEYS: per[k] += r.get(k) is not None and B[k]["p10"] <= r[k] <= B[k]["p90"]
        soft_ok = all(r.get(k) is not None and B[k]["p10"] <= r[k] <= B[k]["p90"] for k in KEYS)
        print(f"  {os.path.basename(r['video']):28s} gate " + ("PASS" if not bad else "FAIL: " + ", ".join(bad)) + f" | all inside p10..p90: {soft_ok}")
    print(f"Rick self-test (band n={B['_n']}): GATE (envelope, rule 698) {n_env}/{len(rows)}; all four inside p10..p90 (warn level) {n_ok}/{len(rows)}; "
          + "per metric p10..p90: " + ", ".join(f"{k} {v}/{len(rows)}" for k, v in per.items())); sys.exit(int(n_env != len(rows)))
r = load(a[1]); bad = gate(r, B)
if r.get("width", 1080) < 1080: print(f"  note: file is {r['width']} px wide, fast zooms can read up to {SMALL} a minute too high; the 1080 file decides")
if not a[1].endswith(".json"):
    s = subprocess.run([sys.executable, "-I", os.path.join(HERE, "swingcheck.py"), a[1]], capture_output=True, text=True); n = s.stdout.count("SWING FAIL")
    if s.returncode not in (0, 1): bad.append("blurred_swings"); print("  blurred_swings: no answer from swingcheck.py   FAIL (no data)" + s.stdout + s.stderr)
    else:
        print(f"  {'blurred_swings':18s} {n:8d}   Rick 0 in 7 videos   " + ("FAIL (Rick has none)" if n else "ok") + "".join("\n    " + l.replace("SWING FAIL ", "") for l in s.stdout.splitlines() if "SWING FAIL" in l))
        if n: bad.append("blurred_swings")
print(f"{os.path.basename(r['video'])}: " + ("PASS" if not bad else "FAIL: " + ", ".join(bad)) + (f" (warn: {', '.join(WARN)})" if WARN else ""))
sys.exit(1 if bad else 0)
