"""Compile the Astra plan into deterministic frame cues."""
import argparse
import json
import re
from pathlib import Path


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def parse_cast(text):
    counts = {}
    for part in re.sub(r"\([^)]*\)", "", text.lower()).split(","):
        count = re.search(r"\bx\s*(\d+)", part)
        label = re.split(r"\bx\s*\d+|\bat\b|\bcopies\b", part)[0].strip()
        slug = re.sub(r"\W+", "_", label)
        kind = {"shop_man": "shopman", "extras": "extra"}.get(slug, slug)
        if kind:
            counts[kind] = max(counts.get(kind, 0), int(count[1]) if count else 1)
    return [dict(inst=f"{kind}_{i+1}", kind=kind,
                 role="lead" if kind == next(iter(counts)) and not i else "support")
            for kind, n in counts.items() for i in range(n)]


GROUPS = {
    "hold_present": "stands holds holding",
    "reach_grab": "takes grabs reaches",
    "put_down": "puts drops gives hands",
    "tuck_away": "tucks pockets",
    "look_around": "looks glances peers",
    "turn": "turn turns",
    "walk": "walk walks runs enter goes",
    "knock": "knocks",
    "door_open": "opens close locks",
    "lean_out": "leans",
    "point_go": "points",
    "show_prop": "shows lifts",
    "push_pull_carry": "pulls carries pushes pulling slides wheel swing slam",
    "react": "pats taps blinks tastes cheers gasps laughs laughing crossed throws rolls "
             "cracks whisks presses press sniffs bites freezes chews stops smiles grins bows bakes",
    "talk": "says speaks",
}
CLASSES = {v: cls for cls, verbs in GROUPS.items() for v in verbs.split()}
CLASSES["holds up"] = "show_prop"
VERB = re.compile(r"\b(holds up|" + "|".join(CLASSES) + r")\b")
ACTOR = re.compile(r"\b(shop man|monk|soldiers?|boy|bakers?|customer|people|extras?|crowd)\b")
PROP = re.compile(r"\b(paper|spoon|door|tray|key|tart|cloth|ovens?|gate|dough)\b")


def beats_for(s, warnings):
    action = re.sub(r"\([^)]*\)|(?<!\w)'[^']*'", "", s["action"].lower())
    matches = [m for m in VERB.finditer(action)
               if not (m[0] == "hands" and not action[m.end():].startswith(" him"))]
    cast = s["cast"]
    current = cast[0]["kind"]
    beats = []
    prev = 0
    for i, m in enumerate(matches):
        prefix = action[prev:m.start()]
        tail = action[m.end():matches[i+1].start() if i+1 < len(matches) else None]
        for actor in ACTOR.findall(prefix):
            if actor == "monk" and "at monk" in prefix:
                continue
            kind = actor.replace(" ", "").rstrip("s")
            if kind == "people":
                kind = "extra" if any(c["kind"] == "extra" for c in cast) else "crowd"
            if any(c["kind"] == kind for c in cast):
                current = kind
        verb = m[0]
        door_subject = verb == "opens" and re.search(r"\bdoor\s*$", prefix)
        if door_subject:
            inside = ACTOR.search(tail)
            named = inside[0].replace(" ", "").rstrip("s") if inside else None
            kinds = [c["kind"] for c in cast]
            if "shopman" in kinds:
                current = "shopman"
            elif named in kinds:
                current = named
        group = current + "s" in prefix or "people" in prefix or "two soldiers" in prefix
        if verb == "holds" and re.search(r"\bup\b", tail):
            verb = "holds up"
        frame = s["f0"] + 6 + round(i*(s["f1"]-s["f0"]-12)/max(1, len(matches)-1))
        for c in cast:
            if c["kind"] != current:
                continue
            beat = dict(f=frame, verb=verb, inst=c["inst"], action_class=CLASSES[verb])
            prop = PROP.search(re.split("[,;:]", tail)[0])
            if door_subject:
                beat["prop"] = "door"
            elif prop:
                beat["prop"] = prop[0]
            beats.append(beat)
            if not group:
                break
        prev = m.end()
    for clause in re.split(r"[,;:]|\band\b", action):
        candidate = re.sub(r"^(?:then\s+)?(?:(?:shop man|monk|boy|baker|customer|he)\s+)?",
                           "", clause.strip())
        first = re.match(r"[a-z]+", candidate)
        if first and first[0] in ("brows soldiers eyes boats gulls tarts crumbs lanterns pigeons helpers".split()):
            continue
        if first and first[0].endswith(("s", "ed", "ing")) and first[0] not in CLASSES:
            warnings.append(f"{s['id']} possible unknown verb {first[0]}")
    if not beats:
        warnings.append(f"{s['id']} unrecognized action {action}")
    return beats


def motion(s):
    start, stop = s["f0"], s["f1"]
    if s["id"] == "S06":
        hold = start + round(.30*(stop-start))
        end = start + round(.45*(stop-start))
        keys = [[start, 0], [hold, 0], [end, 90], [stop, 90]]
        for beat in s["beats"]:
            if beat["verb"] == "turns":
                beat["f"] = hold
        return ({"monk_1": dict(kind="A", keys=keys)},
                [dict(inst="monk_1", f0=end, f1=stop, dir="+X")])
    turns, walks = {}, []
    action = s["action"].lower()
    for c in s["cast"]:
        inst = c["inst"]
        own = [b for b in s["beats"] if b["inst"] == inst]
        steps = [b for b in own if b["action_class"] == "walk"]
        left = bool(re.search(r"\b(left|right)\b", action) and
                    re.search(r"\b(left|right)\b", action)[0] == "left")
        end = s["f0"]
        if any(b["verb"] in ("turn", "turns") for b in own) and "key" not in action:
            end += int(.3*(s["f1"]-s["f0"]))
            angles = (45, 0) if "->front" in action else (0, -90 if left else 90)
            turns[inst] = dict(kind=c["kind"], keys=[[s["f0"], angles[0]], [end, angles[1]]])
        for i, b in enumerate(steps):
            stop = steps[i+1]["f"] if i+1 < len(steps) else s["f1"]
            walks.append(dict(inst=inst, f0=end if not i and inst in turns else b["f"],
                              f1=stop, dir="-X" if left else "+X"))
            if "runs back" in action:
                left = not left
    return turns, walks


def camera(s):
    tokens = re.findall(r"\b(?:crash[ -]zoom|snap[ -]punch[ -]in|truck|pan|whip|push|pull|dive|tilt|hold)",
                        s["camera"].lower())
    classes = [{"truck": "truck-follow", "pan": "pan-follow", "whip": "pan-follow"}.get(
        t, t.replace(" ", "-")) for t in tokens] or ["hold"]
    frames = [s["f0"] + round(i*(s["f1"]-s["f0"])/len(classes))
              for i in range(len(classes)+1)]
    return [dict(f0=a, f1=b, cls=k) for a,b,k in zip(frames, frames[1:], classes)]


def props(s):
    contacts = {}
    for b in s["beats"]:
        verb, inst, f = b["verb"], b["inst"], b["f"]
        if verb == "knocks":
            count = re.search(r"knocks\s+(\d+)", s["action"])
            n = int(count[1]) if count else 1
            start = min(f, s["f1"]-8*n+4)
            contacts[inst, "door"] = [[start+i*8, start+i*8+4] for i in range(n)]
        elif verb in ("tucks", "pockets", "puts", "drops", "gives"):
            for (holder, name), spans in contacts.items():
                if holder == inst and name != "door" and spans[-1][1] == s["f1"]:
                    spans[-1][1] = f
        elif "prop" in b and verb in ("pulls", "holds up", "holds", "takes", "carries",
                                     "lifts", "shows", "taps", "turns", "holding"):
            contacts.setdefault((inst, b["prop"]), []).append([f, s["f1"]])
    return [dict(name=name, holder_inst=inst, contact=spans)
            for (inst, name), spans in contacts.items()]


def normalize(word):
    return re.sub(r"\W+", "", word.lower())


# Match lead SFX by action, since some cues name the scene rather than the actor.
CUE_VERBS = {
    "gate": "slam", "key": "turns locks", "spoon": "holds_up",
    "belly": "pats", "spoon on head": "taps", "knock": "knocks",
    "open": "opens", "egg crack": "cracks", "whisk": "whisks",
    "dough": "press presses", "tray": "slides", "tart": "takes",
    "bite": "bites", "run": "runs", "cloth": "drops", "iron door": "puts",
    "door": "close enter", "plate": "hands",
}


def align_beats(s, alignment, contacts):
    beats = s["beats"]
    for b in beats:
        verb = b["verb"].split()[0]
        forms = {verb, verb.removesuffix("s") + "ed"}
        frames = [f for w, f in alignment if w in forms and s["f0"] <= f < s["f1"]]
        if frames:
            b["f"] = min(frames, key=lambda f: abs(f-b["f"]))
    for cue in contacts:
        if cue["shot"] != s["id"] or not s["f0"] <= cue["f"] < s["f1"]:
            continue
        verbs = CUE_VERBS.get(cue["what"], "").split()
        if cue["what"] == "recipe":
            verbs = ["pulls" if cue["kind"] == "paper" else "tucks"]
        elif cue["kind"] == "step" and cue["what"] != "run":
            verbs = ["walk", "walks"]
        candidates = [b for b in beats if b["verb"].replace(" ", "_") in verbs]
        if cue["kind"] == "step":
            candidates = [b for b in candidates if b["inst"].startswith(cue["char"]+"_")]
            # A late footfall cannot start an entrance after the handoff.
            if any(b["verb"] == "hands" and b["f"] < cue["f"] for b in beats):
                continue
        if candidates:
            first = candidates[0]
            for b in candidates:
                if b is first or (b["verb"] == first["verb"] and b["inst"] != first["inst"]):
                    if b["verb"] == "knocks":
                        b["f"] = min(b["f"], cue["f"] - 16)
                    else:
                        b["f"] = cue["f"]
    # Keep intervening, unvoiced actions between their surrounding cues.
    for i, b in enumerate(beats):
        if b["verb"] in ("blinks", "stands") and i+1 < len(beats):
            b["f"] = min(b["f"], beats[i+1]["f"]-1)
        if i and b["verb"] in ("leans", "pulls"):
            b["f"] = max(b["f"], beats[i-1]["f"]+1)


def compile_plan(plan, words=None, fps=30, camplan=None, lock_plan=True, contacts=()):
    warnings = []
    refs = {r["shot"]: r for r in (camplan or {}).get("shots", [])}
    if isinstance(words, dict):
        words = words["words"]
    alignment = [(normalize(w["word"]), round(w["start"]*fps)) for w in words or []]
    shots = []
    for row in plan:
        s = {k: row.get(k) for k in ("id","loc","framing","rick_ref","rick_class",
                                  "earning_word","f0","f1","closeup","action","camera")}
        if s["id"] == "S06" and not s["rick_ref"]:
            s.update(rick_class="walk_follow", rick_ref=None)
            warnings.append(dict(shot=s["id"], rick_ref_missing=True))
        s["cast"] = parse_cast(row["cast"])
        s["insert"] = (s["closeup"] or "").startswith("PROP CU")
        s["timing_source"] = ("plan+words" if lock_plan else "words") if alignment else "plan"
        if alignment and not lock_plan:
            target = round(row["t0"]*fps)
            phrase = list(map(normalize, row["earning_word"].split()))
            starts = [f for i,(w,f) in enumerate(alignment)
                      if [x for x,_ in alignment[i:i+len(phrase)]] == phrase]
            if not starts:
                starts = [f for w,f in alignment if w == phrase[0]]
            start = min(starts, key=lambda f: abs(f-target), default=target)
            if shots:
                start = max(start, shots[-1]["f0"]+24)
                shots[-1]["f1"] = start
            s["f0"] = start
            s["f1"] = max(start+24, round(words[-1]["end"]*fps))
        shots.append(s)
    for s in shots:
        s["beats"] = beats_for(s, warnings)
        align_beats(s, alignment, contacts)
        s["turnplan"], s["walks"] = motion(s)
        s["camera"] = camera(s)
        s["props"] = props(s)
        del s["action"]
        if s["id"] in refs:
            ref = refs[s["id"]]
            s["camplan_ref"] = ref.get("moves", {k:ref[k] for k in ("follow","crash","nochain") if k in ref})
    return dict(fps=fps, source={}, shots=shots, warnings=warnings)


def track_turns(shots):
    a, b, c = (shots[k] for k in ("S05", "S06", "S07"))
    opened = next(x["f"] for x in c["beats"] if x["verb"] == "opens")
    # A is a simple yaw turn or static hold. Preserve the outgoing cut key.
    keys = [[a["f0"], 0], *b["turnplan"]["monk_1"]["keys"],
            [c["f0"]+1, 45], [c["f1"], 45]]
    return {"monk_1": dict(kind="A", keys=keys),
            "shopman_1": dict(kind="A", keys=[[opened, -30], [c["f1"], -30]])}


def hand_contacts(shots):
    a, c = shots["S05"], shots["S07"]
    times = {b["verb"]: b["f"] for b in a["beats"] + c["beats"]}
    rows = []

    def add(shot, target, start, end, kind, inst="monk_1"):
        rows.append(dict(shot=shot["id"], inst=inst, hand="R", target=target,
                         f0=start, f1=end, kind=kind))

    for f in (times["pats"], times["pats"]+8):
        add(a, "robe", f, f+4, "pat")
    add(a, "PROP_recipe", times["pulls"], times["tucks"], "grip")
    add(a, "PROP_recipe", times["tucks"], times["tucks"]+4, "tuck")
    door = next(p for p in c["props"] if p["name"] == "door")
    for start, end in door["contact"]:
        add(c, "shop_doorL", start, end, "knock")
    add(c, "shop_doorL", times["opens"], c["f1"], "door_open", "shopman_1")
    return rows


def camera_subjects(camplan, warnings):
    names = {"recipe": "PROP_recipe", "paper": "PROP_recipe", "monk": "monk_1",
             "shop man": "shopman_1", "shop_man": "shopman_1", "door": "shop_doorL",
             "shop_door": "shop_doorL", "gate": "GATE_leafR"}
    result = {key: {} for key in ("S05", "S06", "S07")}
    for row in camplan.get("shots", []):
        key = row["shot"]
        if key in result:
            for move in row.get("follow", []) + row.get("crash", []):
                role = move.get("subject")
                if role in names:
                    result[key][role] = names[role]
                elif role:
                    warnings.append(dict(shot=key, unmapped_role=role))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--words", type=Path)
    parser.add_argument("--camplan", type=Path)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--lock-plan", action=argparse.BooleanOptionalAction, default=True)
    args = parser.parse_args()
    cam = args.camplan or args.plan.with_name("camera_plan.json")
    if not args.camplan and not cam.exists():
        cam = None
    cues = args.plan.with_name("contacts_take2.json")
    camera_plan = read(cam) if cam else {}
    result = compile_plan(read(args.plan), read(args.words) if args.words else None,
                          args.fps, camera_plan, args.lock_plan,
                          read(cues) if cues.exists() else [])
    result["source"] = {k:str(v) for k,v in
                        [("plan",args.plan),("words",args.words),("camplan",cam),("contacts", cues if cues.exists() else None)] if v}
    shots = {s["id"]: s for s in result["shots"]}
    if shots.keys() >= {"S05", "S06", "S07"}:
        outputs = {"turnplan_S05-S07.json": track_turns(shots),
                   "contacts_S05-S07.json": hand_contacts(shots),
                   "camsubjects.json": camera_subjects(camera_plan, result["warnings"])}
        for name, data in outputs.items():
            args.out.with_name(name).write_text(json.dumps(data, indent=2)+"\n", encoding="utf-8")
    args.out.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()



