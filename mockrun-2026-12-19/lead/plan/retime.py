#!/usr/bin/env python3
"""retime.py words.json -> rewrites shotplan.json t0/t1/f0/f1 + audio/contacts.json frames from the VO word timings (script lisbon_v7)."""
import json, re, sys
ANCH = [("S01","one morning"),("S02","monk was left"),("S03","no home"),("S04","but he still"),("S05","a secret recipe"),
("S06","so he walked"),("S07","knocked"),("S08","the shop man laughed"),("S09","sweets"),("S10","the monk baked"),("S11","black spots"),
("S12","on the first day"),("S13","the shop man took"),("S14","on the second day"),("S15","took one bite"),("S16","ran home"),
("S17","on the third day"),("S18","and the shop man stopped"),("S19","he built"),("S20","and hid the recipe"),("S21","you see"),
("S22","he was selling"),("S23","almost"),("S24","still made by hand"),("S25","and the shop man never")]
norm = lambda s: re.sub(r"[^a-z]", "", s.lower())
W = json.load(open(sys.argv[1])); words = [norm(w["word"]) for w in W]
pos = 0; starts = {}
for sid, ph in ANCH:
    toks = [norm(x) for x in ph.split()]
    for i in range(pos, len(words) - len(toks) + 1):
        if words[i:i+len(toks)] == toks:
            starts[sid] = 0.0 if sid == "S01" else max(0.0, W[i]["start"] - 0.10); pos = i + 1; break
    else: sys.exit(f"anchor not found: {sid} {ph}")
end = W[-1]["end"] + 0.9
SP = "/mnt/project-files/mock-run-2026-12-19/lead/plan/shotplan.json"; sh = json.load(open(SP))
old = {s["id"]: (s["t0"], s["t1"]) for s in sh}
ids = [a for a, _ in ANCH]
for k, s in enumerate(sh):
    s["t0"] = round(starts[s["id"]], 3); s["t1"] = round(starts[ids[k+1]] if k + 1 < len(ids) else end, 3)
    s["f0"] = round(s["t0"] * 30); s["f1"] = round(s["t1"] * 30)
json.dump(sh, open(SP, "w"), indent=1)
CP = "/mnt/project-files/mock-run-2026-12-19/audio/contacts.json"; C = json.load(open(CP))
new = {s["id"]: (s["t0"], s["t1"]) for s in sh}
for c in C:
    o0, o1 = old[c["shot"]]; n0, n1 = new[c["shot"]]
    r = (c["f"] / 30 - o0) / max(1e-6, o1 - o0); c["f"] = round((n0 + r * (n1 - n0)) * 30)
json.dump(C, open(CP, "w"), indent=1)
print("video end", round(end, 2), "s; shots", len(sh), "; median len", sorted(s["t1"] - s["t0"] for s in sh)[12])
