"""beats_lisbon.py - script beats for the Lisbon mock run (Q17: Rick shows what the current words name, new framing every
~1.5 s). Each beat: (t0, t1, words, named class, subject role). Classes = Q17: char / char_action / prop / crowd / place.
Times from lead/vo/take2_final.words.json (30 fps, video starts with the VO). Writes the beats into camera_plan.json.
usage: python -I beats_lisbon.py camera_plan.json"""
import json, sys
B = [
 (0.0, 1.1, "One morning,", "place", None),
 (1.1, 2.3, "soldiers slammed", "char_action", "soldier"),
 (2.3, 3.6, "the big monastery gate shut,", "prop", "gate_leaf"),
 (3.6, 5.1, "and a monk was left in the street", "char", "monk"),
 (5.1, 5.93, "with nothing but", "char", "monk"),
 (5.93, 6.7, "a wooden spoon.", "prop", "spoon"),
 (6.7, 7.17, "The country", "place", None),              # the two soldiers walk off, in view until f215
 (7.17, 8.7, "had closed every monastery,", "char_action", "soldier3"),   # another monastery (sea, hill), one soldier nails a board across its door
 (8.7, 9.9, "so he had no home,", "char", "monk"),
 (9.9, 10.6, "no bed,", "char", "monk"),
 (10.6, 11.6, "and no soup.", "char", "monk"),
 (11.6, 13.37, "But he still had one thing in his head,", "char", "monk"),
 (13.37, 14.2, "a secret", "char_action", "monk"),       # hand in his collar: we see where the paper comes from
 (14.2, 14.97, "recipe only the", "prop", "recipe"),
 (14.97, 15.57, "monks knew.", "char", "monk"),
 (15.6, 16.4, "So he walked", "char_action", "monk"),
 (16.4, 17.6, "to the sugar shop by the river,", "place", None),
 (17.6, 18.8, "knocked, and said,", "char_action", "monk"),
 (18.8, 19.5, "I can bake.", "char", "monk"),
 (19.5, 22.4, "The shop man laughed so hard his belly shook.", "char_action", "shopman"),
 (22.4, 23.05, "Sweets?", "char", "shopman"),
 (23.05, 23.95, "From a monk?", "char", "monk"),      # the words name the monk: a beat on his face while the shop man talks
 (23.95, 25.1, "Nobody will buy that.", "char", "shopman"),
 (25.1, 26.1, "The monk baked", "char_action", "monk"),
 (26.1, 26.7, "anyway,", "prop", "bowl"),
 (26.7, 28.1, "tiny cups of crispy pastry", "prop", "tray"),
 (28.1, 29.6, "with yellow cream inside and", "prop", "bowl"),
 (29.6, 30.9, "black spots on top.", "prop", "oven_tray"),
 (30.9, 31.9, "On the first day,", "place", None),
 (31.9, 33.4, "people walked right past,", "crowd", "passer1"),
 (33.4, 35.6, "and the shop man took one look and said,", "char", "shopman"),
 (35.6, 36.0, "burnt.", "char", "shopman"),
 (36.0, 36.9, "On the second day,", "place", None),
 (36.9, 38.3, "a little boy took one bite", "char_action", "boy"),
 (38.3, 39.4, "and ran home", "char_action", "boy"),
 (39.4, 40.4, "to fetch his whole family.", "crowd", "family"),
 (40.4, 41.3, "On the third day,", "place", None),
 (41.3, 43.6, "the line went out the door and down the street,", "crowd", "queue_tracker"),
 (43.6, 45.3, "and the shop man stopped laughing.", "char", "shopman"),
 (45.3, 46.2, "He built big", "char_action", "shopman"),       # hand on the handle and door edge in one picture for the whole pull
 (46.2, 46.63, "hot ovens", "prop", "S2_bigoven1"),
 (46.63, 46.93, "and hid", "char_action", "shopman"),
 (46.93, 48.4, "the recipe in a locked room", "prop", "S2_ironbox"),   # first person: his own view, hands only
 (48.4, 48.77, "where only", "char", "shopman"),
 (48.77, 50.3, "a few bakers were allowed.", "crowd", "baker1"),
 (50.3, 52.2, "You see, the monk was never just selling", "char", "monk"),
 (52.2, 52.9, "sweets,", "prop", "sweet"),
 (52.9, 54.3, "he was selling the custard tart", "prop", "tart"),
 (54.3, 56.5, "that Lisbon still lines up for today.", "crowd", "crowd"),
 (56.5, 58.2, "Almost 200 years later,", "char_action", "baker"),   # whole body and feet: he walks the door shut
 (58.2, 59.2, "the recipe is", "prop", "private_door"),
 (59.2, 60.0, "still a secret,", "char", "baker"),
 (60.0, 61.0, "still made by hand,", "char_action", "baker"),
 (61.0, 62.6, "and still burnt on top.", "prop", "tray"),
 (62.6, 65.0, "And the shop man never laughed at a monk again.", "char", "shopman"),
 (65.0, 65.9, "(poster payoff)", "prop", "poster"),
]
# Rick Q17 medians (p10..p90) per class: the plan targets the median, the gate accepts p10..p90
# Q17 v2 (7 Rick videos, 199 beats, bridge c24n6t 192c88b, beat_bands_7.json): medians per class.
FILL = {"char": {"char_h": 0.45, "face_h": 0.14}, "char_action": {"char_h": 0.40, "face_h": 0.10},
        "prop": {"prop_fill": 0.30}, "crowd": {"char_h": 0.35}, "place": {"char_h": 0.10}}
# Camera drift while a beat holds: zoom %/s at Rick's p75, p50, p25 per class (beatpush.py -> rick7/beatpush7.json,
# 7 videos, 174 holds; 63 % of holds push in, 24 % pull out, 7 % still). Beats of a class cycle through the three.
HOLD = {"char": (15.7, 8.0, 2.3), "char_action": (5.9, 1.9, -4.3), "crowd": (16.6, 8.4, 5.8), "place": (13.4, 1.1, -11.1),
        "prop": (15.2, 5.0, -1.1)}
# Neighbouring character beats change size: in Rick's labelled beats 79 % of such pairs differ by 1.2x or more, median 1.5x
# (38 pairs, Q17 csv). Quoted lines take the big size (Q16: the speaker's face goes big); a beat too close to the one
# before it takes the other size. Both stay inside Q17 p10..p90 (char 30-70 %, action 19-61 %).
BIG = {"char": {"char_h": 0.64, "face_h": 0.24}, "char_action": {"char_h": 0.58, "face_h": 0.21}}
# Quoted lines and big reactions, measured on Rick (rick7/quotes_reactions.csv: 16 quotes in 8 videos, 18 one-person reactions
# in 10 videos; read by eye off stills, about +-1.5 % of frame height). Quote: speaker's face 14-25 %, median 18.
# Reaction: actor 28-78 % (visible part), median 48; the four single laughs 33/47/59/78. The lead wants ours big: face .22, laugh
# cut at the knees (visible about .7), both inside Rick's range.
QUOTES = {"I can bake.": "monk", "Sweets?": "shopman", "Nobody will buy that.": "shopman", "burnt.": "shopman"}
# Camera on a big reaction, Rick (Q15 strips, background matching): the frame snaps to its size on the word, then holds still or pushes in
# 3-11 % (01's laugh 10 % in 13 f, officer and guard 0). Ours: 9 % over 13 f from "laughed" (f604), 11 % in all.
REACTIONS = {"The shop man laughed so hard his belly shook.": {"hold_zoom": 0.0, "zoom_keys": [[585, 0.95], [603, 0.95], [616, 1.03], [671, 1.05]], "spec": {"cam_h_rel": 0.75, "hero_x": 0.40},
                                                                "target": {"char_h": 0.85, "face_h": 0.30}}}
MAIN = "The shop man laughed so hard his belly shook."
QUOTE_T = {"char_h": 0.60, "face_h": 0.22}
# Place in the frame that keeps the other person out of the picture instead of cut in half at the edge (S06 door set).
SPEC = {"Sweets?": {"hero_x": 0.36}, "Nobody will buy that.": {"hero_x": 0.36}, "From a monk?": {"hero_x": 0.62},
        # opening (owner Dec 21: 15 s on one gate is boring; Rick: 6-11 views in 16 s, 7.3 s at most on one, viewcheck.py): the camera
        # moves round the monk so wall, street, tower and sky take turns behind him
        "and a monk was left in the street": {"yaw": 62, "side": 1}, "so he had no home,": {"yaw": 62, "side": -1},
        "no bed,": {"yaw": 62, "side": -1, "hero_x": 0.3}, "and no soup.": {"yaw": 62, "side": -1, "hero_x": 0.3},
        "But he still had one thing in his head,": {"yaw": 35, "side": 1}, "with nothing but": {"yaw": 40, "side": 1, "down": -8}}
CUTS = ("soldiers slammed", "the big monastery gate shut,", "and a monk was left in the street", "with nothing but",
        "The country", "had closed every monastery,", "so he had no home,", "But he still had one thing in his head,", "a secret")
# How one view gives way to the next (cutrate.py, xfade.py, travel.py; Rick's median is 0 plain cuts, 9 quick blends a minute):
# inside one set the camera travels there; between two sets the clips blend over 4 frames when they are joined. No plain cut is left.
TRAVELS = [{"f": 108, "n": 30}, {"f": 153, "n": 28, "about": "S01_monk"}, {"f": 201, "n": 28},
           {"f": 348, "n": 20, "about": "S01_monk"}, {"f": 401, "n": 26, "about": "S01_monk"}, {"f": 1151, "n": 18}, {"f": 1307, "n": 20}]
# Small snaps spread out, so fast zooms stay under Rick's p90 of 26.9 a minute: the three "no" punch-ins, the S04 push, two settles
CALMS = [{"f0": 140, "f1": 175, "sigma": 4}, {"f0": 266, "f1": 337, "sigma": 5}, {"f0": 352, "f1": 392, "sigma": 11}]
FADES = [215, 261, 749, 888, 931, 1002, 1078, 1121, 1211, 1357, 1408, 1452, 1509, 1585]
# One entry per scene (one place, continuous time), for scenepace.py
SCENES = [0, 215, 261, 467, 749, 888, 931, 1002, 1078, 1151, 1211, 1307, 1357, 1399, 1509, 1585, 1697, 1799, 1876]
# First-person shots, Rick (7 videos, 7 shots in style_notes_dec22): person first, blend in, hold 2-4 s, blend out to the face reacting; nothing
# of the person but the forearms, eye height, level horizon, prop in the middle third, slow push. One per video at most here.
POV = [{"shot": "S20", "f0": 1408, "f1": 1452, "who": "shopman", "show": ["S20_pov_*"], "look_at": "S2_ironbox", "push": 0.12}]
# Heads whole, less bare table and floor (faults 7, 10 and L22); shares of the frame height, 0 = bottom edge
REFRAMES = json.loads(open(__file__.replace("beats_lisbon.py", "reframes_lisbon.json")).read())
if __name__ == "__main__":
    seen = {}
    p = sys.argv[1]; j = json.load(open(p)); shots = j["shots"]; out = []
    for t0, t1, w, c, sub in B:
        f0, f1 = int(round(t0 * 30)), int(round(t1 * 30))
        sh = next((s["shot"] for s in shots if s["f0"] <= (f0 + f1) // 2 < s["f1"]), shots[-1]["shot"])
        out.append({"t0": t0, "t1": t1, "f0": f0, "f1": f1, "words": w, "named": c, "subject": sub, "shot": sh, "target": FILL[c],
                    "hold_zoom": round(max(-0.30, min(0.30, HOLD[c][seen.get(c, 0) % 3] / 100 * (t1 - t0))), 3)})
        seen[c] = seen.get(c, 0) + 1
    prev = None
    for b in out:
        if b["words"] in CUTS: b["cut"] = True
        if b["words"] in SPEC: b["spec"] = SPEC[b["words"]]
        if b["words"] in QUOTES: b.update(kind="quote", speaker=QUOTES[b["words"]], target=dict(QUOTE_T)); prev = QUOTE_T["char_h"]
        elif b["words"] in REACTIONS: b.update(kind="reaction", main=b["words"] == MAIN, **REACTIONS[b["words"]]); prev = b["target"]["char_h"]
        elif b["named"] in BIG:
            sizes = [FILL[b["named"]], BIG[b["named"]]]; want = sizes[0]
            if prev and max(prev, want["char_h"]) / min(prev, want["char_h"]) < 1.3: want = sizes[0] if want is sizes[1] else sizes[1]
            b["target"] = dict(want); prev = want["char_h"]
        else: prev = None
    next(b for b in out if b["words"] == "From a monk?")["target"] = {"char_h": 0.55, "face_h": 0.18}
    for b in out:      # the thought bubbles need the room above him, so he stays small there and grows on the next line
        if b["shot"] == "S03": b["target"] = dict(FILL["char"])
        if b["shot"] == "S04": b["target"] = dict(BIG["char"])
    next(b for b in out if b["words"] == "people walked right past,")["hold_zoom"] = 0.05   # hold still: each passer looks, turns away, leaves
    next(b for b in out if b["f0"] == POV[0]["f0"])["hold_zoom"] = POV[0]["push"]
    next(b for b in out if "spoon" in b["words"])["target"] = {"prop_fill": 0.14}   # held up beside his face, both in frame
    j["beats"] = out
    for sh in shots:      # S15 -> S16 stays on the same boy: a whip there swung away, jumped back 61 degrees and swung again (shots/j4join.py)
        if sh["shot"] == "S16": sh["whip_in"] = None
    j["subjects"].update(passer1="extra1", poster="S2_POSTER", tart="tart_custard", spoon="spoon_act", recipe="recipe_act", soldier3="S01_soldierL", gate_leaf="GATE_leafR", bowl="S10_bowl", oven_tray="S2_oven_tray", sweet="tart_S21")
    j["subjects_by_shot"] = {"S22": {"tart": "S2_counter_tray"}}
    j["beats_doc"] = ("Q17 v2 7 videos (bridge c24n6t 192c88b, research/Q17/BEAT_FRAMING.md): Rick puts on screen what the current words name, "
                      "new framing every ~1.5 s (p10 .5, p90 3.1). target = Rick median per class; gate = framefill.py p10..p90.")
    j["scenes"], j["frames"], j["pov"] = SCENES, 1975, POV
    j["travels"], j["calms"], j["fades"], j["reframes"] = TRAVELS, CALMS, FADES, REFRAMES
    json.dump(j, open(p, "w"), indent=1)
    from collections import Counter
    print(len(out), "beats", Counter(b["named"] for b in out), "median len", sorted(b["t1"] - b["t0"] for b in out)[len(out) // 2])
