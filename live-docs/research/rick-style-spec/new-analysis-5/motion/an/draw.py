#!/usr/bin/env python3
"""Loop 4 (definitions v6) blind item draw for named actions and asset physics.

Seed 2026112103. Reads only the inventory (new-analysis-5/inventory/occurrences_actions.csv,
occurrences_assets.csv, inventory.json). Writes the PRIVATE manifest /root/work/labels6/MANIFEST.json
(item -> video, true class, logged range, window) and the public id list ITEM_IDS_v6.json (ids by category only).

ACTION items
  - every v6 vocabulary word with status "evident" (inventory.json actions_vocabulary): up to 12 occurrences
    each (all if fewer), simple random sample;
  - thin words run, stumble, carry, catch, wave: all occurrences;
  - evident "other" actions reach/grab, jump, lean, strike/hit, climb, lower: up to 6 each
    (sneak is absent: skipped).
ASSET items
  - per behaviour up to 8 (falls, rotates, scale pops, drifts / bobs, flows, slides (rigid translate),
    sways / swings, loops, drives, bursts (particles)); bounces: ALL records whose behaviour class is
    "bounces" or whose logged bounce count >= 1 (inventory asset_bounce_field, 10 records);
  - then per asset type up to 6 (smoke, water / liquid, cloth / hair, animals, crowds, vehicles) from the
    occurrences not already drawn;
  - "prefer distinct videos": candidates are shuffled, then taken round-robin over videos.
  One occurrence = one item (an occurrence drawn for two reasons is listed once with both reasons).
Window = logged [start_f, end_f] padded 3 frames each side (1-based frame numbers), capped at 48 frames
(centred on the logged range when longer), clipped to the video; caps/clips are noted per item.
Item ids: a001.. / s001.. assigned after a seeded shuffle, so the id order carries no action, type or video.
"""
import csv, json, os, random, subprocess
from collections import OrderedDict

SEED = 2026112103
INV = "/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-5/inventory/"
OUT = "/root/work/labels6"
PAD, CAP = 3, 48
N_EVIDENT, N_OTHER, N_BEH, N_TYPE = 12, 6, 8, 6
THIN = ["run", "stumble", "carry", "catch", "wave"]
OTHER = ["other: reach/grab", "other: jump", "other: lean", "other: strike/hit", "other: climb", "other: lower"]
BEHAV = ["falls", "bounces", "rotates", "scale pops", "drifts / bobs", "flows", "slides (rigid translate)",
         "sways / swings", "loops", "drives", "bursts (particles)"]
TYPES = ["smoke", "water / liquid", "cloth / hair", "animals", "crowds", "vehicles"]


def nframes(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames",
                        "-of", "csv=p=0", f"/root/work/src/{video}.mp4"], capture_output=True, text=True)
    return int(r.stdout.strip())


def window(s, e, n):
    note = []
    ws, we = s - PAD, e + PAD
    if we - ws + 1 > CAP:
        mid = (s + e) // 2
        ws = mid - CAP // 2 + 1
        we = ws + CAP - 1
        note.append(f"capped: logged {e - s + 1} f, padded {e - s + 1 + 2 * PAD} f > {CAP}; centred {CAP} f window")
    if ws < 1:
        note.append(f"clipped at video start ({1 - ws} f lost)"); ws = 1
    if we > n:
        note.append(f"clipped at video end ({we - n} f lost)"); we = n
    return ws, we, note


def round_robin(rng, cands, k):
    rng.shuffle(cands)
    byv = OrderedDict()
    for c in cands:
        byv.setdefault(c["video"], []).append(c)
    vids = list(byv)
    rng.shuffle(vids)
    out = []
    while len(out) < k and any(byv[v] for v in vids):
        for v in vids:
            if byv[v] and len(out) < k:
                out.append(byv[v].pop(0))
    return out


def main():
    rng = random.Random(SEED)
    A = list(csv.DictReader(open(INV + "occurrences_actions.csv")))
    S = list(csv.DictReader(open(INV + "occurrences_assets.csv")))
    inv = json.load(open(INV + "inventory.json"))
    evident = sorted(v["name"] for v in inv["actions_vocabulary"] if v["status"] == "evident")

    act = []  # (occurrence, reason)
    for w in evident:
        c = sorted([a for a in A if a["vocab"] == w], key=lambda r: r["id"])
        for o in (rng.sample(c, N_EVIDENT) if len(c) > N_EVIDENT else c):
            act.append((o, f"evident:{w}"))
    for w in THIN:
        for o in sorted([a for a in A if a["vocab"] == w], key=lambda r: r["id"]):
            act.append((o, f"thin:{w}"))
    for w in OTHER:
        c = sorted([a for a in A if a["label"] == w], key=lambda r: r["id"])
        for o in (rng.sample(c, N_OTHER) if len(c) > N_OTHER else c):
            act.append((o, f"other:{w[7:]}"))

    ast = OrderedDict()  # occurrence id -> (occ, [reasons])
    for b in BEHAV:
        if b == "bounces":
            pick = sorted([s for s in S if s["behaviour"] == "bounces" or (s["bounces"] not in ("", "0"))],
                          key=lambda r: r["id"])
        else:
            pick = round_robin(rng, sorted([s for s in S if s["behaviour"] == b], key=lambda r: r["id"]), N_BEH)
        for o in pick:
            ast.setdefault(o["id"], (o, []))[1].append(f"behaviour:{b}")
    for t in TYPES:
        c = sorted([s for s in S if s["asset_type"] == t and s["id"] not in ast], key=lambda r: r["id"])
        for o in round_robin(rng, c, N_TYPE):
            ast.setdefault(o["id"], (o, []))[1].append(f"type:{t}")

    nf = {}
    items = []
    for kind, lst in (("action", [(o, [r]) for o, r in act]), ("asset", list(ast.values()))):
        order = list(range(len(lst)))
        rng.shuffle(order)
        for k, i in enumerate(order, 1):
            o, reasons = lst[i]
            v = o["video"]
            if v not in nf:
                nf[v] = nframes(v)
            s, e = int(o["start_f"]), int(o["end_f"])
            ws, we, note = window(s, e, nf[v])
            it = {"item": ("a" if kind == "action" else "s") + f"{k:03d}", "kind": kind, "video": v,
                  "occurrence_id": o["id"], "drawn_for": reasons, "logged_start_f": s, "logged_end_f": e,
                  "window_start_f": ws, "window_end_f": we, "window_frames": we - ws + 1,
                  "pad_before": s - ws, "pad_after": we - e, "window_notes": note}
            if kind == "action":
                it.update({"vocab": o["vocab"], "label": o["label"], "character": o["character"],
                           "log_class": o["log_class"], "motion_type": o["motion_type"], "manner": o["manner"],
                           "source": o["source"]})
            else:
                it.update({"object": o["object"], "asset_type": o["asset_type"], "behaviour": o["behaviour"],
                           "log_class": o["log_class"], "easing": o["easing"], "bounces": o["bounces"],
                           "rot_deg_per_f": o["rot_deg_per_f"]})
            items.append(it)
    items.sort(key=lambda r: r["item"])
    os.makedirs(OUT, exist_ok=True)
    man = {"PRIVATE": "never copy to /mnt/project-files", "seed": SEED, "frame_numbering": "1-based (as the logs)",
           "pad": PAD, "cap": CAP, "video_frames": nf, "items": items}
    json.dump(man, open(f"{OUT}/MANIFEST.json", "w"), indent=1)
    ids = {"seed": SEED, "note": "ids by category only; mapping is private",
           "action_items": [i["item"] for i in items if i["kind"] == "action"],
           "asset_items": [i["item"] for i in items if i["kind"] == "asset"]}
    json.dump(ids, open(f"{OUT}/ITEM_IDS_v6.json", "w"), indent=1)
    print(len(ids["action_items"]), "action items,", len(ids["asset_items"]), "asset items")


if __name__ == "__main__":
    main()
