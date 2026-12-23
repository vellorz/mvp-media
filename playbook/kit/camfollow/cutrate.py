"""cutrate.py - plain cuts and quick blends per minute, finished video and shot plan (track K, Dec 22; Q142 "too many plain cuts").

usage: python -I cutrate.py VIDEO [VIDEO ...] [--json OUT]      count them in finished videos
       python -I cutrate.py --plan camera_plan.json             count them in a plan, before anything is built

A plain cut = the picture (54 x 96, caption strip left out) changes by >= 30 grey levels in one frame and that jump is >= 4 x the
change of the frames around it; a fast camera move is spread over many frames and does not count. On our Dec 22 draft it finds the
same 17 cuts Q marked by eye. Rick, 7 videos (rick7/joins7.json, every hit looked at): plain cuts 0, 0, 0, 0, 2, 4 and 13 in a
video = 0-13.1 a minute, median 0. He joins places with a quick blend of 3-5 frames (55 looked at, 3-13 a minute, median 9) while both
cameras keep moving, or the camera travels there. Q's older 3-13 cuts a minute counted those blends and snap zooms as cuts.
Verdict: FAIL over 13.1 plain cuts a minute (Rick's most), WARN over 4.0 (all but one of his videos stay under it). In a plan every beat with "cut" and
every shot with join_in "cut" is a plain cut unless plan["fades"] or plan["travels"] names a frame within 15 of it.
Exit 0 pass or warn, 1 fail, 2 not run (no frames, no shots)."""
import json, sys
JUMP, RATIO, WARN, FAIL = 30.0, 4.0, 4.0, 13.2


def cuts(path):
    import cv2, numpy as np
    cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS) or 30; G = []
    while True:
        ok, fr = cap.read()
        if not ok: break
        G.append(cv2.blur(cv2.resize(fr, (54, 96), interpolation=cv2.INTER_AREA)[:62], (3, 3)).astype(np.int16))
    if len(G) < 10: return None, 0
    D = np.array([np.abs(b - a).mean() for a, b in zip(G, G[1:])])          # D[i] = change into frame i + 1
    out = []
    for i in range(3, len(D) - 3):
        around = max(np.median(D[i - 3:i]), np.median(D[i + 1:i + 4]), 1.0)
        if D[i] >= JUMP and D[i] >= RATIO * around: out.append(i + 1)
    return out, len(G) / fps


def plan_cuts(plan):
    shots = sorted(plan["shots"], key=lambda s: s["f0"])
    if not shots: return None, 0
    soft = set(plan.get("fades", [])) | {t["f"] for t in plan.get("travels", [])}
    c = {s["f0"] for s in shots[1:] if s.get("join_in") == "cut"} | {b["f0"] for b in plan.get("beats", []) if b.get("cut")}
    c.discard(shots[0]["f0"])
    return sorted(f for f in c if not any(abs(f - g) <= 15 for g in soft)), (shots[-1]["f1"] - shots[0]["f0"]) / 30


def verdict(c, sec):
    if c is None or sec <= 0: return "NOT RUN", 0.0
    r = len(c) / sec * 60
    return ("FAIL" if r > FAIL else "WARN" if r > WARN else "PASS"), round(r, 1)


if __name__ == "__main__":
    a = sys.argv[1:]; R = {}
    js = a[a.index("--json") + 1] if "--json" in a else None
    items = [x for i, x in enumerate(a) if not x.startswith("--") and not (i and a[i - 1] == "--json")]
    for p in items:
        c, sec = plan_cuts(json.load(open(p))) if "--plan" in a else cuts(p)
        v, r = verdict(c, sec); R[p.split("/")[-1]] = {"cuts": c, "per_min": r, "seconds": round(sec, 1), "verdict": v}
        print(v, p.split("/")[-1], "%s plain cuts, %.1f a minute (Rick 0-13.1, median 0)" % (len(c or []), r), c)
    if js: json.dump(R, open(js, "w"), indent=1)
    vs = [x["verdict"] for x in R.values()]
    sys.exit(1 if "FAIL" in vs else 2 if "NOT RUN" in vs or not vs else 0)
