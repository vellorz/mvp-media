"""reactpush.py - every big reaction and quoted line in the script has its close framing in the camera plan, before anything is built
(track K, Dec 21; owner: the belly laugh was tiny and the camera did nothing).

usage: python -I reactpush.py camera_plan.json      exit 0 PASS, 1 FAIL, 2 NOT RUN (no beats)

A beat whose words hold a reaction word (REACT) must carry kind "reaction"; words listed as spoken by a character kind "quote".
  reaction  the actor is the named subject and shows at >= SMALLEST of frame height. The video's MAIN reaction (beat "main": true, exactly
            one when there are reactions) also needs the actor at >= CLOSE or the face at >= CLOSE_FACE; for the others that is a WARN.
            No push-in = WARN: Rick's camera pushes 0-11 % on reactions, and our rejected J2 v1 laugh did push (9 %, then 17 %) at
            33 % actor height, so size was the fault; the owner asked for a small zoom on the laugh.
  quote     the speaker is the named subject and their face is planned inside FACE
Rick (rick7/quotes_reactions.csv, off stills, about +-1.5 %): 18 of 18 reactions reach 28 %; the biggest reaction of each video reaches 40 % or
a 15 % face in 10 of 10 videos (11 is the lowest: 33 % actor, 21 % face). Quotes 16 of 16, 8 videos. The limits were set on these same clips.
beatcheck.py applies the same rule to the built blend.
"""
import json, re, sys
SMALLEST, CLOSE, CLOSE_FACE, PUSH, FACE = 0.28, 0.40, 0.15, 0.03, (0.14, 0.25)
REACT = re.compile(r"\b(laugh(s|ed)|scream(s|ed)?|gasp(s|ed)?|cr(y|ies|ied)|faint(s|ed)?|panic(s|ked)?|burst(s)? out|cheer(s|ed)?|jump(s|ed)? for joy|furious|terrified)\b", re.I)
NOT = re.compile(r"\b(never|stopped|not|no longer)\s+(laugh|scream|cry)", re.I)


def push(b):
    z = [g for _, g in b.get("zoom_keys", [])]
    return max(z[i] / min(z[:i]) for i in range(1, len(z))) - 1 if len(z) > 1 else b.get("hold_zoom", 0.0)


def visible(b):
    """Planned visible height: with the level camera at cam_h_rel of the body the top is at .5 + h (1 - rel), the feet at .5 - h rel."""
    h = b["target"].get("char_h", 0); r = (b.get("spec") or {}).get("cam_h_rel", 0.72)
    return min(1, .5 + h * (1 - r)) - max(0, .5 - h * r)


def reaction_ok(actor_h, face_h): return actor_h >= CLOSE or face_h >= CLOSE_FACE


def check(plan):
    out = []
    for b in plan["beats"]:
        k, w = b.get("kind"), b["words"]; bad = None
        if REACT.search(w) and not NOT.search(w) and k != "reaction": bad = "a reaction in the words but the plan does not treat it as one"
        elif k == "reaction":
            if b["named"] not in ("char", "char_action") or not b.get("subject"): bad = "no actor named"
            elif visible(b) < SMALLEST: bad = "actor planned %.0f %% high, Rick's smallest is 28 %%" % (100 * visible(b))
            elif not reaction_ok(visible(b), b["target"].get("face_h", 0)) and not b.get("main"): print("  WARN small reaction on", w)
            elif not reaction_ok(visible(b), b["target"].get("face_h", 0)): bad = "actor planned %.0f %% high: needs %d %%, or a face of %d %%" % (100 * visible(b), 100 * CLOSE, 100 * CLOSE_FACE)
            elif push(b) < PUSH: print("  WARN no push-in on", w)
        elif k == "quote":
            if b.get("speaker") != b.get("subject"): bad = "speaker is not the subject"
            elif not FACE[0] <= b["target"].get("face_h", 0) <= FACE[1]: bad = "speaker's face planned at %.0f %%" % (100 * b["target"].get("face_h", 0))
        if k in ("quote", "reaction") or bad: out.append((b["shot"], w, k, bad, round(visible(b), 2), round(push(b), 2)))
    R = [b for b in plan["beats"] if b.get("kind") == "reaction"]
    if R and sum(bool(b.get("main")) for b in R) != 1: out.append((R[0]["shot"], R[0]["words"], "reaction", "mark exactly one reaction as main", 0, 0))
    return out


if __name__ == "__main__":
    plan = json.load(open(sys.argv[1]))
    if not plan.get("beats"): print("REACTPUSH NOT RUN: the plan has no beats"); sys.exit(2)
    r = check(plan); n = sum(1 for x in r if x[3])
    for s, w, k, bad, v, p in r: print("  %-4s %-9s actor %.2f push %+.2f  %s  %s" % (s, k, v, p, "FAIL " + bad if bad else "ok", w))
    print("REACTPUSH", "FAIL" if n else "PASS", n, "faults,", len(r), "beats judged of", len(plan["beats"])); sys.exit(1 if n else 0)
