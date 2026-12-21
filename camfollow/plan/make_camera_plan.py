"""make_camera_plan.py - track K camera plan for the mock-run Lisbon video, built on the lead's shotplan.json.
python -I make_camera_plan.py SHOTPLAN.json SCRIPT.txt OUT camera_plan.json
Frames are shot-relative fractions, so the plan re-times itself when the lead re-times shotplan.json from the VO.
Re-run after every shotplan change, then: camplan_check.py (every movement line followed) -> build -> camfollow.apply_plan
-> camfollow_check.py (per frame) -> render -> camgate.py (video vs Rick p10..p90).

Rick basis (numbers: rickfollow.py on 7 cloud Rick videos, camfollow/rick7/; 35-video band from track Q pending):
  camera moving 71-90 % of frames (median 75) -> every shot gets the eased move chain unless its own keyed move owns it;
  crash-zoom events 15-34 /min (median 24) -> ~27 in a 67 s video: 11 planned below + chain snaps (45 % of chain pushes);
  follow share 0.67-0.91 of subject travel -> every narrated movement is followed; incidental extras are not;
  joins from the lead's journeys: one camera per journey, whips where join_in = whip (Rick 1.8..12.8 /min, median 7.4, 35 videos);
  lateral follows are pans/tilts, not trucks (CAM2: Rick's lateral moves are mostly rotations) -> S08 'truck' becomes a pan.
"""
import json, re, sys

shotplan, script, out = sys.argv[1], sys.argv[2], sys.argv[3]
SP = {s["id"]: s for s in json.load(open(shotplan))}
LINES = [l.strip() for l in open(script, encoding="utf-8") if l.strip()]

# shot -> (script line keyword, follows [(role, a, b, class, extra)], crashes [(frac, scale, frames)], nochain [(a, b)], note)
K = {
 "S01": ("One morning", [("gate_leaf", 0.03, 0.40, "carry", {"push": 0.25}), ("key", 0.62, 0.95, "fall", {"track": 0.6, "push": 0.15})], [(0.42, 1.8, 8)], [],
         "push following the gate swing, crash on the slam (G162 startle: always a move); then tilt down with the key into the lock (guide 842)"),
 "S02": ("closed every", [("soldiers", 0.55, 0.97, "walk", {})], [(0.30, 1.4, 6)], [], "slow pull reveal on the monk (chain), snap push on his blink; then pan follows the soldiers marching off (5.3 s shot: three beats)"),
 "S03": ("no home", [], [(0.10, 1.35, 6), (0.43, 1.35, 6), (0.76, 1.35, 6)], [], "3 snap punch-ins on No/No/No (land on each word)"),
 "S04": ("one thing", [], [(0.50, 1.6, 9)], [], "push-in to the head, snap on the tap"),
 "S05": ("secret recipe", [("recipe", 0.15, 0.70, "reach", {})], [], [], "dive into the robe pocket = G162 reach push +30 %"),
 "S06": ("walked to the sugar", [("monk", 0.30, 1.00, "walk", {"push": 0.45})], [], [(0.0, 0.30)],
         "HARDEST SHOT / 10 s motion test: hold through the whole-body turn (0-30 %), then PAN-follow the profile walk (aim, not truck: Rick's lateral moves are rotations) with a 45 % push: Rick main character median 0.34 of frame height, a tiny beat under 0.15 resolves to 0.35+ (guide 2i-12)"),
 "S07": ("walked to the sugar", [("shop_door", 0.16, 0.52, "point", {"push": 0.12})], [(0.08, 1.4, 6), (0.70, 1.6, 12)], [], "snap push on the first knock; then pan + small push to the opening door (door opens f540-547 at take 2, B)"),
 "S08": ("laughed so hard", [("shopman", 0.23, 0.77, "reach", {"push": 0.15})], [], [(0.23, 0.77)], "lead Dec 21: medium head-to-knees, head in the upper third, small push-in on the belly shake f603-651 (no 2x crash: it landed on the apron)"),
 "S09": ("Sweets", [], [(0.04, 1.6, 12)], [], "Q16 (lead): quoted line -> the speaker's face big on the first quoted syllable (push onto the shop man's face); replaces the finger pan"),
 "S10": ("baked anyway", [("tray", 0.60, 0.95, "slide", {"track": 0.6})], [], [], "push-in on the sleeve roll (chain); then top-down tilt following the tray of tins"),
 "S11": ("baked anyway", [("tray", 0.35, 0.85, "slide", {"push": -0.25})], [(0.10, 1.7, 9)], [], "dive into the oven mouth (crash), then pull with the tray coming out"),
 "S12": ("walked right past", [("passer1", 0.10, 0.90, "walk", {})], [], [], "pan follows the passers-by (line says 'walked': must follow)"),
 "S13": ("walked right past", [], [(0.55, 1.6, 6)], [], "snap punch-in on 'Burnt'"),
 "S14": ("little boy", [("boy", 0.05, 0.55, "walk", {"push": 0.15})], [(0.75, 1.5, 7)], [], "push following the boy's approach; push to the face on the bite"),
 "S15": ("little boy", [], [(0.60, 2.0, 8)], [], "hold, then crash zoom on the huge eyes"),
 "S16": ("little boy", [("boy", 0.05, 0.45, "run", {}), ("boy", 0.55, 0.95, "run", {})], [], [], "whip-follow the run off left, then back with the family (line: 'ran home and came back')"),
 "S17": ("third day", [("queue_tracker", 0.05, 0.95, "walk", {"push": -0.35, "track": 0.8})], [], [],
         "crane pull-back following the queue down the street; queue_tracker = an empty the builder keys along the queue"),
 "S18": ("third day", [], [(0.45, 1.5, 6)], [], "slow push (chain); snap on the face drop"),
 "S19": ("big hot ovens", [("oven1", 0.10, 0.80, "carry", {})], [(0.35, 1.4, 6), (0.65, 1.4, 6)], [], "follow the wheeled ovens; two snaps on 'Big ones' / 'Hot ones'"),
 "S20": ("big hot ovens", [("key", 0.10, 0.40, "fall", {"track": 0.6}), ("baker1", 0.55, 0.90, "walk", {})], [], [], "tilt with the key into the lock; then pan following the bakers in"),
 "S21": ("never just selling", [], [], [], "slow push (chain); turn beat"),
 "S22": ("never just selling", [("tram", 0.20, 0.80, "vehicle", {"track": 0.5})], [], [], "dissolve in, push down the modern queue, pan with the passing tram"),
 "S23": ("still a secret", [], [(0.40, 1.7, 8)], [], "dive toward the private door (crash)"),
 "S24": ("still a secret", [("tray", 0.55, 0.85, "slide", {"track": 0.6})], [(0.90, 1.5, 6)], [], "tilt along the tins; tray out; snap punch-in on the callback"),
 "S25": ("never laughed", [("monk", 0.05, 0.40, "walk", {})], [], [(0.40, 1.00)],
         "follow the monk walking in; then the builder's own keyed pull to the framed poster owns 40-100 % (whole poster + border in frame for the last >= 30 f)"),
}


def line_for(kw):
    for l in LINES:
        if kw.lower() in l.lower(): return l
    return ""


shots = []; ids = sorted(SP)
for sid in ids:
    s = SP[sid]; f0, f1 = s["f0"], s["f1"]; n = f1 - f0
    kw, fol, cr, noch, note = K.get(sid, ("", [], [], [], "chain only"))
    fr = lambda u: int(round(f0 + u * n))
    shots.append({"shot": sid, "cam": f"cam_{sid}", "f0": f0, "f1": f1, "line": line_for(kw), "lead_camera": s.get("camera", ""),
                  "follow": [dict({"subject": r, "f0": fr(a), "f1": fr(b), "class": c}, **x) for r, a, b, c, x in fol],
                  "crash": [{"f": fr(u), "scale": sc, "frames": k} for u, sc, k in cr],
                  "nochain": [[fr(a), fr(b)] for a, b in noch], "note": note})
# joins come from the lead's shotplan (journey + join_in): one camera per journey (named cam_<its first shot>, e.g. J1 = cam_S01), "move" = same camera, no
# cut; "whip" = whip join (across journeys: two cameras; inside a journey: the journey camera whips); cut/dissolve = as is
for n_, k in enumerate(range(len(ids))):
    s = SP[ids[k]]; shots[k]["journey"] = s.get("journey"); shots[k]["join_in"] = s.get("join_in")
    if s.get("journey"): shots[k]["cam"] = "cam_" + next(i for i in ids if SP[i].get("journey") == s["journey"])   # cam_<journey's first shot> (rvk7 passes look for cam_<shot>)
nw = 0
for k in range(1, len(ids)):
    if SP[ids[k]].get("join_in") == "whip":
        shots[k]["whip_in"] = {"dir": 1 if nw % 2 == 0 else -1, "frames": 5, "deg": 35}; nw += 1
mins = (max(SP[i]["f1"] for i in ids) - min(SP[i]["f0"] for i in ids)) / 30 / 60
# Rick framing (pop thread report research/rick-pop/REPORT.md; INFERRED until P-A1's 35-video census, so the check WARNs only)
FRAMING = {"status": "INFERRED - warn only until P-A1 numbers pass Rick (rule 698)",
           "hero_prefixes": ["monk"],             # characters whose on-screen height is measured (object name prefix)
           "hero_h": {"p10": 0.25, "median": 0.38, "p90": 0.65, "target": 0.35},   # character height / frame height
           "tiny_beat": {"below": 0.15, "max_share": 0.2},   # ~1 shot in 5 may be a tiny-scale beat that resolves
           "cam_height_m": [0.3, 0.6], "eye_height_ok_share": 0.3,  # Rick: knee-to-waist camera in most outdoor shots
           "lens_mm": [18, 24], "tilt_up_deg": [0, 16],
           # 3/4 view = TRUE 3/4 camera with the rig's LOCKED_TRACK pointed at it (pop v3 after_3q / mt_build J2). Pans are then
           # safe (the camera position the cards track does not move). rig_yaw_tol_deg 8 only for a rig baked to a fixed yaw.
           "yaw_off_facade_deg": [25, 50], "yaw_off_facade_by": "camera, rig LOCKED_TRACK -> camera", "rig_yaw_tol_deg": None,
           "foreground_near_lens": True, "sky_top20_median": 0.24}
# Per-shot Rick framing (rickframe.place spec; INFERRED until P-A1 v2's census, pop report). kind ext/int/insert;
# side flips only between journeys (180-deg rule).
FRAME_SPEC = {
    'S01': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 40, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "soldier", "hero_h": 0.32, "at": 0.2, "note": "wide low on the gate swing; the key turn is an insert"},
    'S02': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "monk", "hero_h": 0.3, "at": 0.6, "note": "pull-back reveal ends medium-wide"},
    'S03': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": False, "sky": True, "feet_y": -0.25, "hero": "monk", "hero_h": 0.55, "at": 0.2, "note": "punch-ins: waist crop"},
    'S04': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": -0.2, "hero": "monk", "hero_h": 0.5, "at": 0.2},
    'S05': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": -0.1, "hero": "monk", "hero_h": 0.45, "at": 0.3},
    'S06': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "monk", "hero_h": 0.22, "hero_x": 0.4, "at": 0.1, "note": "1-in-5 tiny beat: walk push resolves to ~0.36 at the door (B mt_build J2)"},
    'S07': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "monk", "hero_h": 0.38, "at": 0.5},
    'S08': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": -0.35, "hero": "shopman", "hero_h": 1.2, "hero_x": 0.5, "at": 0.1, "note": "lead: medium head-to-knees, head in the upper third"},
    'S09': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "shopman", "hero_h": 0.38, "at": 0.3},
    'S10': {"kind": "int", "cam_h": 0.7, "lens": 22, "yaw": 30, "tilt_extra": 0, "fg": True, "sky": False, "feet_y": 0.08, "hero": "monk", "hero_h": 0.4, "at": 0.3, "note": "interior low: counter edge as foreground"},
    'S11': {"kind": "insert", "cam_h": None, "lens": 28, "fg": False, "sky": False, "note": "oven dive insert"},
    'S12': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "monk", "hero_h": 0.24, "side": -1, "at": 0.3, "note": "passers-by wide"},
    'S13': {"kind": "insert", "cam_h": None, "lens": 28, "fg": False, "sky": False, "hero": "shopman", "hero_h": 0.55, "note": "insert punch-in"},
    'S14': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "boy", "hero_h": 0.38, "side": -1, "at": 0.5},
    'S15': {"kind": "insert", "cam_h": None, "lens": 28, "fg": False, "sky": False, "hero": "boy", "hero_h": 0.55},
    'S16': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "boy", "hero_h": 0.32, "side": -1, "at": 0.3},
    'S17': {"kind": "ext", "cam_h": 0.6, "lens": 20, "yaw": 35, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "shopman", "hero_h": 0.38, "side": -1, "at": 0.0, "note": "start low on the shop man, crane pull-back ends HIGH (Rick aerial reveal): the one tiny beat"},
    'S18': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "shopman", "hero_h": 0.42, "side": -1, "at": 0.3},
    'S19': {"kind": "int", "cam_h": 0.7, "lens": 22, "yaw": 30, "tilt_extra": 0, "fg": True, "sky": False, "feet_y": 0.08, "hero": "shopman", "hero_h": 0.35, "at": 0.3},
    'S20': {"kind": "int", "cam_h": 0.7, "lens": 22, "yaw": 30, "tilt_extra": 0, "fg": True, "sky": False, "feet_y": 0.08, "hero": "shopman", "hero_h": 0.38, "at": 0.6},
    'S21': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "monk", "hero_h": 0.45, "at": 0.3},
    'S22': {"kind": "ext", "cam_h": 0.5, "lens": 20, "yaw": 45, "tilt_extra": 0, "fg": True, "sky": True, "feet_y": 0.1, "hero": "crowd", "hero_h": 0.3, "at": 0.5},
    'S23': {"kind": "int", "cam_h": 0.7, "lens": 22, "yaw": 30, "tilt_extra": 0, "fg": True, "sky": False, "feet_y": 0.08, "hero": "baker", "hero_h": 0.38, "at": 0.3},
    'S24': {"kind": "insert", "cam_h": None, "lens": 28, "fg": False, "sky": False, "note": "tins insert"},
    'S25': {"kind": "int", "cam_h": 0.7, "lens": 22, "yaw": 30, "tilt_extra": 0, "fg": False, "sky": False, "feet_y": 0.08, "hero": "monk", "hero_h": 0.3, "at": 0.9, "note": "poster fully visible incl. border: no foreground, poster wins over hero size"},
}
# Zoom targets (owner Dec 21: zooms land on the prop being used, the action, or the face - never the belly).
# Rick, rickzoom.py on #22 + #35 (56 zoom-ins, labelled by eye from the end frames): character/face 46 %, prop/hand 38 %,
# place 16 %, torso-only 0. Every crash and every push-follow on a person or object names its target.
ZT = {'S01': [('prop', 'gate_leaf')], 'S02': [('face', 'monk')], 'S03': [('face', 'monk'), ('face', 'monk'), ('face', 'monk')], 'S04': [('face', 'monk')], 'S07': [('hand', 'monk_hand'), ('face', 'monk')], 'S09': [('face', 'shopman')], 'S11': [('prop', 'oven')], 'S13': [('face', 'shopman')], 'S14': [('face', 'boy')], 'S15': [('face', 'boy')], 'S18': [('face', 'shopman')], 'S19': [('prop', 'oven1'), ('prop', 'oven1')], 'S23': [('prop', 'private_door')], 'S24': [('prop', 'tray')]}
FT = {('S01', 'gate_leaf'): 'prop', ('S05', 'recipe'): 'prop', ('S07', 'shop_door'): 'prop', ('S08', 'shopman'): 'face', ('S14', 'boy'): 'face'}
for s_ in shots:
    for c_, (ty, role) in zip(s_['crash'], ZT.get(s_['shot'], [])): c_['target'] = ty; c_['subject'] = role; c_['close'] = True
    for w_ in s_['follow']:
        if (s_['shot'], w_['subject']) in FT: w_['target'] = FT[(s_['shot'], w_['subject'])]
for s_ in shots:
    s_['frame_spec'] = FRAME_SPEC.get(s_['shot'])
    for c_ in s_['crash']:   # B Dec 21: crash zooms aim at the hero's face, sized to a Rick head-and-shoulders close-up
        if 'subject' not in c_ and (s_['frame_spec'] or {}).get('hero'): c_['subject'] = s_['frame_spec']['hero']; c_['close'] = True; c_['target'] = 'face'
# Dec 21 MEASURED override (P-A1 v2 partial: 26 Rick videos, 772 frames): level camera at 0.72 of the hero's height,
# yaw ext 20 / int 10, hero ext medium .41 / interior .48 (deliberate close-ups, tiny beat, wides kept), foreground in ~1 shot of 4
M_E = dict(kind="ext", cam_h_rel=0.72, tilt_deg=0, lens=24, yaw=20, hero_h=0.41, fg=False, sky=True)
M_I = dict(kind="int", cam_h_rel=0.72, tilt_deg=0, lens=24, yaw=10, hero_h=0.48, fg=False, sky=False)
FG_SHOTS = {"S02", "S07", "S10", "S14", "S19", "S21"}
for s_ in shots:
    fs = s_['frame_spec'] or {}; k = fs.get('kind')
    if k not in ('ext', 'int'): continue
    nf = dict(M_E if k == 'ext' else M_I, **{x: fs[x] for x in ('hero', 'side', 'at', 'note', 'hero_x') if x in fs})
    hh = fs.get('hero_h')
    if hh and (hh >= 0.5 or hh <= 0.25): nf['hero_h'] = hh
    if s_['shot'] in ('S12', 'S22'): nf.update(hero_h=0.18, yaw=30)
    nf['fg'] = s_['shot'] in FG_SHOTS
    s_['frame_spec'] = nf
plan = {"_doc": __doc__.strip().splitlines()[0], "subjects": {}, "framing": FRAMING, "shots": shots,
        "_budget": {"planned_crashes": sum(len(s["crash"]) for s in shots), "minutes": round(mins, 2),
                    "planned_crashes_per_min": round(sum(len(s["crash"]) for s in shots) / mins, 1),
                    "follow_windows": sum(len(s["follow"]) for s in shots), "whips": sum(1 for s in shots if s.get("whip_in")),
                    "rick_crash_band_per_min": "35 Rick videos: p10..p90 6.3..26.9, median 16.7; chain snaps (30 % of chain pushes) add the rest"}}
json.dump(plan, open(out, "w"), indent=1)
print(json.dumps(plan["_budget"]))
