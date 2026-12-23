"""viewcheck.py - does the PLAN show places the way Rick does? Run before any set is built. (Q, Dec 23)

usage: python -I viewcheck.py PLAN.json       reads the PLAN only (the same file as linkcheck.py)
Every scene needs   "view": {"far": "wheat fields and a church on the hill", "angle": 35, "cover": "legs hidden by the basket", "big": "balloon basket"}
  far    what the lens sees far away (more than 40 m), or null       big    the one thing that fills a fifth of the picture, or null
  angle  degrees between the lens and "straight at the main wall"; 0 = straight on; null when there is no wall
  cover  what hides part of the person, or null when the whole body stands free in the open
Last line: VIEW OK | VIEW FAIL n | VIEW NOT RUN why. Exit code 0 only for OK. Limits: limits_sets.json."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))


def main(p):
    L = json.load(open(os.path.join(H, "limits_sets.json"))); bad = []
    try: S = json.load(open(p))["scenes"]
    except Exception as e: print("VIEW NOT RUN plan can't be read: %r" % e); return 2
    if len(S) < 4: print("VIEW NOT RUN fewer than four scenes"); return 2
    fr = lambda x: " (frames %d-%d)" % (x[0]["f0"], x[-1]["f1"]); G = []
    for s in S:
        v = s.get("view")
        if not isinstance(v, dict) or any(k not in v for k in ("far", "angle", "cover", "big")): bad.append("VIEW FAIL scene %s has no complete view" % s["id"] + fr([s]))
        else: G.append(s)
    if G:
        n = len(G); T = {"far": [s for s in G if s["view"]["far"]], "square": [s for s in G if s["view"]["angle"] is not None and abs(s["view"]["angle"]) < 15], "open": [s for s in G if not s["view"]["cover"]], "big": [s for s in G if s["view"]["big"]]}
        print("%d scenes: far distance %d, wall straight on %d, person free in the open %d, one big thing %d" % (n, *[len(T[k]) for k in ("far", "square", "open", "big")]))
        ids = lambda x: ", ".join(str(s["id"]) for s in x) or "none"; far = [s for s in G if s not in T["far"]]; big = [s for s in G if s not in T["big"]]
        if len(T["far"]) < int(L["far_share_min"] * n): bad.append("VIEW FAIL far distance in %d of %d scenes, Rick 7 to 8 of 10; without: %s" % (len(T["far"]), n, ids(far)) + fr(far))
        if len(T["square"]) > max(1, L["square_share_max"] * n): bad.append("VIEW FAIL the lens looks straight at a wall in scenes %s, Rick 1 of 20" % ids(T["square"]) + fr(T["square"]))
        if len(T["open"]) > max(1, L["open_share_max"] * n): bad.append("VIEW FAIL whole person free in the open in scenes %s, Rick 1 of 4" % ids(T["open"]) + fr(T["open"]))
        if len(T["big"]) < int(L["big_share_min"] * n): bad.append("VIEW FAIL no big thing in scenes %s, Rick has one in 8 of 10" % ids(big) + fr(big))
    print("\n".join(bad + ["VIEW FAIL %d" % len(bad) if bad else "VIEW OK"])); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("VIEW NOT RUN no input"); sys.exit(2)
    sys.exit(main(sys.argv[1]))
