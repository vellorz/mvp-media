"""camgate.py - video-level camera gate for fix 7 (track K, mock run 2026-12-19).

  python -I camgate.py band   RICK_JSON...        -> writes rickband.json (p10/median/p90/min/max per metric) next to this file
  python -I camgate.py check  VIDEO.mp4|RESULT.json [--band rickband.json]
  python -I camgate.py selftest RICK_JSON...      -> how many Rick videos pass the gate (rule 698)

Metrics (from rickfollow.py): moving_pct (camera moving % of frames), shot_motion_med (camera motion per shot, px/f@1080),
crash_zooms/min (crash-zoom events), follow_share (share of subject-travel events the camera follows).
Owner's fix-7 bar: ours must land INSIDE Rick's p10..p90 on every one of these -> FAIL outside p10..p90.
Rule-698 envelope (min..max with 10 % margin, rickcam-style) is printed beside it.
rickcam.py (rule 706) still runs on the final as before; this gate is the stricter, owner-named part of it.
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


def gate(r, B, quiet=False):
    bad = []
    for k in KEYS:
        x = r.get(k); e = B[k]
        if x is None: bad.append(k); res = "FAIL (no data)"; x = float("nan")
        else:
            soft = e["p10"] <= x <= e["p90"]; hard = e["min"] * 0.9 <= x <= e["max"] * 1.1
            res = "ok" if soft else ("FAIL (outside p10..p90; inside Rick min..max)" if hard else "FAIL (outside Rick min..max)")
            if not soft: bad.append(k)
        if not quiet:
            print(f"  {k:18s} {x:8.2f}   Rick p10..p90 {e['p10']:g}..{e['p90']:g} (median {e['median']:g}, min..max {e['min']:g}..{e['max']:g})   {res}")
    return bad


if not a: print(__doc__); sys.exit(2)
if a[0] == "band":
    B = band([load(p) for p in a[1:]]); B["_source"] = "rickfollow.py on Rick videos; p10..p90 = owner fix-7 gate"
    json.dump(B, open(os.path.join(HERE, "rickband.json"), "w"), indent=1); print(json.dumps(B, indent=1)); sys.exit(0)
bp = a[a.index("--band") + 1] if "--band" in a else os.path.join(HERE, "rickband.json")
B = json.load(open(bp))
if a[0] == "selftest":
    rows = [load(p) for p in a[1:]]; n_ok = 0; n_env = 0; per = {k: 0 for k in KEYS}
    for r in rows:
        bad = gate(r, B, quiet=True); n_ok += not bad
        env = all(r.get(k) is not None and B[k]["min"] * 0.9 <= r[k] <= B[k]["max"] * 1.1 for k in KEYS); n_env += env
        for k in KEYS: per[k] += k not in bad
        print(f"  {os.path.basename(r['video']):28s} p10..p90 " + ("PASS" if not bad else "FAIL: " + ", ".join(bad)) + f" | envelope {'PASS' if env else 'FAIL'}")
    print(f"Rick self-test (band n={B['_n']}): envelope (rule 698) {n_env}/{len(rows)}; all four p10..p90 {n_ok}/{len(rows)}; "
          + "per metric p10..p90: " + ", ".join(f"{k} {v}/{len(rows)}" for k, v in per.items())); sys.exit(0)
r = load(a[1]); bad = gate(r, B)
print(f"{os.path.basename(r['video'])}: " + ("PASS" if not bad else "FAIL: " + ", ".join(bad)))
sys.exit(1 if bad else 0)
