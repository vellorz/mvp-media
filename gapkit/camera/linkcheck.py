"""linkcheck.py - is every join in the PLAN linked the way Rick links them? Run before anything is built. (Q, Dec 23)

usage: python -I linkcheck.py PLAN.json       reads the PLAN only
PLAN.json = {"seconds": 68, "scenes": [{"id": "1", "f0": 0, "f1": 113, "place": "launch yard"}, ...],
             "joins":  [{"f": 113, "link": "travel", "frames": 26, "via": "over the wall", "follows": "the cannonball"}, ...]}
One join per scene change, at the first frame of the new scene. link is one of
  travel           the camera flies there inside one built set
  same:THING       the same person or thing stands at the same spot of the picture on both sides
  through:THING    the camera goes into or out of a window, door, hole, picture, eye
  none             nothing links them (a plain 4-frame blend)
Two scenes in a row in the same place must be joined by a travel (owner, Dec 23).
Last line: LINKS OK | LINKS FAIL n | LINKS NOT RUN why. Exit code 0 only for OK. Limits: limits_travel.json."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))


def main(p):
    L = json.load(open(os.path.join(H, "limits_travel.json"))); bad = []; say = lambda s, f: bad.append("LINKS FAIL %s (frames %d-%d)" % (s, f - 3, f + 3))
    try: P = json.load(open(p)); S, J = P["scenes"], {j["f"]: j for j in P["joins"]}
    except Exception as e: print("LINKS NOT RUN plan can't be read: %r" % e); return 2
    if len(S) < 2: print("LINKS NOT RUN fewer than two scenes"); return 2
    lo, hi = L["plan_travel_frames"]; none = tr = 0
    for a, b in zip(S, S[1:]):
        j = J.get(b["f0"]); who = "%s to %s" % (a["id"], b["id"])
        if not j: say("no link written for " + who, b["f0"]); continue
        k, _, thing = j["link"].partition(":")
        if k not in ("travel", "same", "through", "none"): say("unknown link '%s' for %s" % (j["link"], who), b["f0"])
        if k in ("same", "through") and not thing.strip(): say("%s: name the thing" % who, b["f0"])
        if a["place"].strip().lower() == b["place"].strip().lower() and k != "travel": say("%s stay in %s, so the camera has to travel" % (who, a["place"]), b["f0"])
        if k == "travel":
            tr += 1
            if not lo <= j.get("frames", 0) <= hi: say("%s: travel needs a length of %d to %d frames (Rick's middle is 27)" % (who, lo, hi), b["f0"])
        none += k == "none"
    n = len(S) - 1; print("%d joins: %d travels, %d without any link (%.0f %%, Rick 33 %%, highest 46 %%)" % (n, tr, none, 100 * none / n))
    if none / n > L["unlinked_share_max"]: bad.append("LINKS FAIL %.0f %% of the joins have no link (frames 0-%d)" % (100 * none / n, S[-1]["f1"]))
    sec = P.get("seconds") or S[-1]["f1"] / 30; inner = sum(len(s.get("travels", [])) for s in S)
    if sec >= 40 and (tr + inner) / sec * 60 < L["travels_per_min_min"]: bad.append("LINKS FAIL only %d travels planned, %.1f a minute, Rick 11, lowest 6.3; list travels inside a scene as \"travels\": [[f0, f1], ...] (frames 0-%d)" % (tr + inner, (tr + inner) / sec * 60, S[-1]["f1"]))
    print("\n".join(bad + ["LINKS FAIL %d" % len(bad) if bad else "LINKS OK"])); return bool(bad)


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); print("LINKS NOT RUN no input"); sys.exit(2)
    sys.exit(main(sys.argv[1]))
