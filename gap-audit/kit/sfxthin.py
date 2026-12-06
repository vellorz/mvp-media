"""PS1 (proposed, G35/T013): Rick plays about 5 clear SFX per 10 s (4.0-5.3), every one on a picture event, ~85 % also on a key
word; only ~15 % sit on bare cuts. Ours (rvk3/4) ~13.5 small events per 10 s with a whoosh on every join.
run: python3 sfxthin.py EVENTS.json WORDS.json [fps 30] [vo_offset_s 0.1] [per10 5.0] > KEEP.json
EVENTS.json: [{"f": frame, "label": "...", "join": bool, "move": bool}]   (join = a cut whoosh; move = camera/prop moves through the cut)
WORDS.json: [[word, start_s, end_s], ...] (ElevenLabs words file)
Groups events within 6 f (one sound to the ear), scores each group (+2 key word within +-4 f, +1 nameable foley, -2 bare join whoosh,
+1 join with move), then keeps the best groups so no 10 s window holds more than per10 (+0.3) and no hole over 3.5 s where candidates exist.
Prints KEEP json (frames kept) and a report line SFXTHIN before/after per 10 s, word share, join share."""
import json, sys
STOP = set("a an the and but or of to in on at for with by from as is was were be been it its this that these those he she they we you i his her their our your my me him them us not no so if then than too very just also into over up down out off".split())
def key_times(words, off):
    return [s + off for w, s, e in words if w.strip(".,!?;:\"'").lower() not in STOP and len(w.strip(".,!?;:\"'")) > 2]
def thin(ev, words, fps=30, off=0.1, per10=5.0):
    ev = sorted(ev, key=lambda e: e["f"]); G = []
    for e in ev:
        if G and e["f"] - G[-1]["f1"] <= 6: G[-1]["ev"].append(e); G[-1]["f1"] = e["f"]
        else: G.append(dict(f=e["f"], f1=e["f"], ev=[e]))
    kt = [t * fps for t in key_times(words, off)]
    for g in G:
        word = any(abs(g["f"] - k) <= 4 for k in kt); joins = all(e.get("join") for e in g["ev"]); move = any(e.get("move") for e in g["ev"])
        g["word"] = word; g["joinonly"] = joins
        g["score"] = 2 * word + (0 if joins else 1) - (2 if joins and not move else 0) + (1 if move else 0) + 0.01 * len(g["ev"])
    dur = max(e["f"] for e in ev) / fps + 1.0; W = 10 * fps; cap = per10 + 0.3
    keep = []
    for g in sorted(G, key=lambda g: -g["score"]):
        if all(sum(1 for k in keep if a <= k["f"] < a + W) < cap - 1e-9 + 0 for a in range(max(0, g["f"] - W + 1), g["f"] + 1, 15)) or not keep:
            keep.append(g)
    keep.sort(key=lambda g: g["f"])
    # fill holes: Rick's spacing averages ~2 s; a gap over 3.5 s that has candidates gets its best one (bare joins last)
    while True:
        b = [0] + [g["f"] for g in keep] + [int(dur * fps)]; added = False
        for x0, x1 in zip(b, b[1:]):
            if x1 - x0 > 3.5 * fps:
                c = [g for g in G if x0 + 1.0 * fps <= g["f"] <= x1 - 1.0 * fps and g not in keep]
                if c: keep.append(max(c, key=lambda g: g["score"])); added = True; break
        if not added: break
        keep.sort(key=lambda g: g["f"])
    rep = dict(before_groups=len(G), before_per10=round(len(G) / dur * 10, 2), after=len(keep), after_per10=round(len(keep) / dur * 10, 2),
               word_share=round(sum(g["word"] for g in keep) / max(1, len(keep)), 2), join_share=round(sum(g["joinonly"] for g in keep) / max(1, len(keep)), 2))
    return keep, rep
if __name__ == "__main__":
    a = sys.argv[1:]; ev = json.load(open(a[0])); words = json.load(open(a[1]))
    fps = float(a[2]) if len(a) > 2 else 30; off = float(a[3]) if len(a) > 3 else 0.1; p = float(a[4]) if len(a) > 4 else 5.0
    keep, rep = thin(ev, words, fps, off, p)
    print("SFXTHIN", json.dumps(rep), file=sys.stderr)
    print(json.dumps([dict(f=g["f"], labels=[e.get("label", "") for e in g["ev"]], word=g["word"]) for g in keep], indent=0))
