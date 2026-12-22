"""camplan_check.py - shot-plan gate for fix 7: every line that describes a movement has a camera follow (track K).

usage: python -I camplan_check.py camplan.json
camplan.json = {"shots": [{"shot", "cam", "f0", "f1", "line", "follow": [...], "crash": [...]}]}  (camfollow.apply_plan input)
A line describes a movement when it has a travel verb (lexicon below, any tense). The line FAILS unless a shot that
carries it has a follow window (the moving subject, class) - a line spanning several shots needs the follow in the
shot that shows the movement - or, for reach/point lines, a crash zoom.
Lines without a travel verb need nothing here (the shot keeps its own eased drift/push, G74/G148).
The class the verb implies is printed as a suggestion for the follow window (CLASS table in camfollow.py).
Exit 0 PASS, 1 FAIL.
"""
import json, re, sys

VERBS = {   # stem -> camfollow class
    "walk": "walk", "march": "walk", "stroll": "walk", "step": "walk", "wander": "walk", "go": "walk", "goes": "walk", "went": "walk",
    "come": "walk", "came": "walk", "enter": "walk", "leave": "walk", "left the": "walk", "climb": "walk", "cross": "walk",
    "run": "run", "ran": "run", "rush": "run", "dash": "run", "race": "run", "hurr": "run", "chase": "run", "sprint": "run", "flee": "run", "fled": "run",
    "carr": "carry", "drag": "carry", "haul": "carry", "lug": "carry", "push": "carry", "pull": "carry", "wheel": "carry",
    "sneak": "creep", "creep": "creep", "crept": "creep", "tiptoe": "creep",
    "drive": "vehicle", "drove": "vehicle", "ride": "vehicle", "rode": "vehicle", "sail": "vehicle", "fly": "vehicle", "flew": "vehicle",
    "throw": "thrown", "threw": "thrown", "toss": "thrown", "fling": "thrown", "flung": "thrown", "launch": "thrown", "jump": "thrown",
    "leap": "thrown", "bounce": "thrown", "shoot": "thrown", "swing": "thrown", "swung": "thrown", "blow": "thrown", "blew": "thrown",
    "fall": "fall", "fell": "fall", "drop": "fall", "tumble": "fall", "slip": "fall", "sink": "fall", "sank": "fall",
    "slide": "slide", "slid": "slide", "roll": "slide", "skid": "slide", "float": "slide",
    "reach": "reach", "grab": "reach", "bend": "reach", "pick": "reach",
    "point": "point",
}
CRASH = re.compile(r"\b(phone|call(s|ed)?|text(s|ed)?|bang|boom|crash|snap|gasp|suddenly)\b", re.I)


def movement(line):
    hits = []
    for w in re.findall(r"[a-z']+", line.lower()):
        for stem, cls in VERBS.items():
            if " " in stem: continue
            if w == stem or (len(stem) >= 4 and w.startswith(stem) and len(w) - len(stem) <= 3):
                hits.append((w, cls)); break
    return hits


plan = json.load(open(sys.argv[1])); bad = 0
# a narration line often spans several shots: it passes when the shot(s) that show the movement follow it
group = {}
for s in plan["shots"]:
    group.setdefault(s.get("line", ""), []).append(s)
line_followed = {l: any(f["f0"] <= s["f1"] and f["f1"] >= s["f0"] for s in g for f in s.get("follow", [])) for l, g in group.items()}
for s in plan["shots"]:
    hits = movement(s.get("line", "")); fol = [f for f in s.get("follow", []) if f["f0"] <= s["f1"] and f["f1"] >= s["f0"]]
    need = bool(hits); crash_ok = bool(s.get("crash")) and bool(CRASH.search(s.get("line", "")))
    ok = (not need) or bool(fol) or line_followed[s.get("line", "")] or (crash_ok and all(c in ("reach", "point") for _, c in hits))
    bad += not ok
    sug = sorted({c for _, c in hits})
    print(f"  {s['shot']:6s} {'MOVE ' + ','.join(w for w, _ in hits) if hits else 'still':28s} follow {len(fol)} crash {len(s.get('crash', []))}"
          f"  {'PASS' if ok else 'FAIL: line describes a movement but the camera does not follow it (suggest class ' + '/'.join(sug) + ')'}")
# ZOOM TARGETS (owner Dec 21: "zoom in on particular props being interacted with, particular actions"; v3e's S08 held on
# the shop man's belly). Every zoom-in (crash, and every follow with push >= 0.1 that is not a travel follow) must name
# what it lands on: face / hand / prop (subject = that object's role), or place (establishing, no subject).
# Rick (rickzoom.py, #22 + #35, 56 zoom-ins): face/character 46 %, prop/hand 38 %, place 16 %, torso-only 0 ->
# place share must stay <= 0.25 (INFERRED margin until P-Z1's 35 videos).
TRAVEL = {"walk", "run", "vehicle", "creep", "slide", "fall", "thrown"}
zt = []
for s in plan["shots"]:
    zs = [("crash f%d" % c["f"], c) for c in s.get("crash", [])]
    zs += [("push %s f%d" % (w["subject"], w["f0"]), w) for w in s.get("follow", []) if (w.get("push") or 0) >= 0.1 and w.get("class") not in TRAVEL]
    for name, z in zs:
        t = z.get("target"); ok = t in ("face", "hand", "prop") and bool(z.get("subject")) or t == "place"
        zt.append(t); bad += not ok
        if not ok: print(f"  {s['shot']:6s} {name}: FAIL zoom has no target (face/hand/prop + subject, or place)")
if zt:
    from collections import Counter
    c = Counter(zt); pl = c.get("place", 0) / len(zt)
    print(f"  zoom targets: {dict(c)}  place share {pl:.2f} (Rick 0.16, max 0.25)  {'PASS' if pl <= 0.25 else 'FAIL'}")
    bad += pl > 0.25
# PLAIN CUTS (Q142, Dec 22): Rick's median is none; places are joined by a 4-frame blend (xfade.py) or a camera move (travel.py)
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutrate
cs, sec = cutrate.plan_cuts(plan); v, r = cutrate.verdict(cs, sec)
print(f"  plain cuts: {len(cs or [])} = {r} a minute (Rick 0-13.1, median 0)  {v}  {cs}")
bad += v != "PASS"          # a plan has no excuse for the WARN band: every cut can still become a blend or a move
print("camplan_check:", "PASS" if not bad else f"FAIL ({bad} shots)")
sys.exit(1 if bad else 0)
