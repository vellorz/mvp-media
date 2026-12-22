"""beatcheck.py - per-beat export + camera check of a BUILT blend in beat mode (track K, Dec 21).

usage: python -I beatcheck.py SHOT.blend camera_plan.json OUT_DIR [--shots S05,S06]

OUT_DIR/beats_<blend>.csv      Q17 framefill.py input (vid,t0,t1,words,named,match,char_h,face_h,prop_fill,move_in) plus
                              shot, object, land_f = frames after the word until the named thing is framed at its size
OUT_DIR/beatcheck_<blend>.json faults, each {shot, f0, f1, kind, text, value}
Faults (frames are sampled every 2; joins and snaps between beats are left out of LOST/HIDDEN):
  UNMEASURED  the named prop is only a marker, so nothing was checked for this beat
  MISSING  the named thing has no object in the blend          LATE    framed later than 15 f after the word (Q17: 0.5 s)
  LOST     its centre is off screen (a prop: shows under 2 % of the frame) in > 5 % of the hold       HIDDEN  scenery (not another character) blocks > 50 % of its sample rays in > 20 % of the hold
  INSIDE   scenery closer than 0.15 m fills > 20 % of frame    JUMP    camera leaps in one frame where the plan has no cut or whip
  SAME     character beats in a row keep one size (< 1.2x change) for > 4.5 s (Rick p90 3.0 s, longest 4.5 s; > 3.0 s = WARN)
  QUOTE    a quoted line (beat kind "quote") without the speaker's face at 14-25 % of frame height (16 quotes, 8 Rick videos), or
           the speaker is not the named subject. REACTION a big reaction (kind "reaction") whose actor shows outside 28-78 % of frame height
           (18 Rick reactions), or the video's main reaction (beat "main") under 40 % and face under 15 % (10 of 10 Rick videos). See reactpush.py. Rick: rick7/quotes_reactions.csv. Under our own
           aim (quote face 18 %, reaction 60 %) = WARN: Rick himself is below 60 % in 14 of 18, so that cannot be a gate.
           "UNTAGGED": the plan's words hold a quote or laugh word but the beat has no kind
  BELLY    a char beat's face is off screen (rule: land on faces, props or actions, never the torso)
Bars are ours (INFERRED) except LATE; they need our scene's geometry, so they cannot be run on Rick's videos.
"""
import csv, json, math, os, sys
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rickframe as R
import reactpush

QUOTE_FACE, REACT_ACTOR = (14, 25), (28, 78)


def family(ob):
    return {ob.name} | {o.name for o in ob.children_recursive} | {o.name for o in bpy.data.objects if o.name.startswith(ob.name + "_")}


def box(cam, ob, named):
    b = (R._obj_box(cam, ob) if named == "prop" else None) or R.hero_box(cam, ob)
    return b[:4] if b else R._obj_box(cam, ob)


def size(b, named):
    w, h = min(1, b[2]) - max(0, b[0]), min(1, b[3]) - max(0, b[1])
    return max(0, w) * max(0, h) if named == "prop" else b[3] - b[1]


def see_through():
    """Objects a ray may pass: character cards (their boxes are mostly transparent canvas) and volume-only haze boxes."""
    rigs = tuple(o.name for o in bpy.data.objects if any(c.type == "LOCKED_TRACK" for c in o.constraints)); out = set()
    for o in bpy.data.objects:
        if any(o.name == r or o.name.startswith(r + "_") for r in rigs): out.add(o.name); continue
        ms = [m.material for m in o.material_slots if m.material and m.material.use_nodes]
        surf = [n.inputs["Surface"].is_linked for m in ms for n in m.node_tree.nodes if n.type == "OUTPUT_MATERIAL"]
        if surf and not any(surf): out.add(o.name)
    return out


def ray(sc, dg, o, d, dist, skip):
    """First render-visible hit that is not in skip and not a shadow catcher / effect card."""
    left = dist
    for _ in range(12):
        ok, p, n, i, ob, m = sc.ray_cast(dg, o, d, distance=left)
        if not ok: return None
        if ob.name not in skip and not ob.hide_render and ob.visible_camera and not any(k in ob.name.lower() for k in ("_shw", "fx", "haze", "dust", "cloud", "glass")): return (p - o).length
        step = (p - o).length + 1e-3; o = o + d * step; left -= step
        if left <= 0: return None
    return None


def main():
    a = sys.argv[1:]; blend, planp, out = a[:3]; os.makedirs(out, exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=blend); sc = bpy.context.scene; plan = json.load(open(planp))
    want = set(a[a.index("--shots") + 1].split(",")) if "--shots" in a else {s["shot"] for s in plan["shots"]}
    plan["shots"] = [dict(s, cam=c) for s in plan["shots"] if s["shot"] in want for c in [R.shot_cam(s)] if c]
    ok = {s["shot"]: s for s in plan["shots"]}; plan["beats"] = [b for b in plan["beats"] if b["shot"] in ok]
    rows = R.framefill_rows(plan); faults = []; clear = see_through()
    def fault(b, f0, f1, kind, text, value): faults.append({"shot": b["shot"], "f0": f0, "f1": f1, "kind": kind, "text": text, "value": value})
    for b, row in zip(plan["beats"], rows):
        s = ok[b["shot"]]; cam = bpy.data.objects[s["cam"]]; named = b["named"]; sc.frame_set((b["f0"] + b["f1"]) // 2); ob = R.subject_at(plan, b, cam)
        row.update(shot=b["shot"], object=ob.name if ob else "", land_f="")
        if ob is None:
            if named != "place": fault(b, b["f0"], b["f1"], "MISSING", "no object for '%s' (%s)" % (b.get("subject"), b["words"]), b.get("subject"))
            continue
        if named == "prop" and not any(o.type in ("MESH", "CURVE") for o in [ob] + list(ob.children_recursive)):
            fault(b, b["f0"], b["f1"], "UNMEASURED", "%s is a marker without a mesh: size and visibility not checked" % ob.name, None); continue
        fam = family(ob); mid = (b["f0"] + b["f1"]) // 2; sc.frame_set(mid); m = box(cam, ob, named); target = size(m, named) if m else 0
        land, lost, hid, noface, hold = None, 0, 0, 0, 0; pov = any(v["f0"] == b["f0"] for v in plan.get("pov", []))   # povcheck.py judges the framing there
        for f in range(b["f0"], b["f1"] - R.BEAT_LEAD, 2):
            sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); q = box(cam, ob, named)
            on = size(q, named) > 0.02 if q is not None and named == "prop" else q is not None and 0 <= (q[0] + q[2]) / 2 <= 1 and 0 <= (q[1] + q[3]) / 2 <= 1
            if land is None and on and target and (pov or 0.67 <= size(q, named) / target <= 1.5): land = f - b["f0"]
            if f < b["f0"] + R.BEAT_MOVE: continue
            hold += 1; lost += not on
            if not on: continue
            vf = [cam.matrix_world @ v for v in cam.data.view_frame(scene=sc)]; o = cam.matrix_world.translation.copy()
            xs, ys = [p.x for p in cam.data.view_frame(scene=sc)], [p.y for p in cam.data.view_frame(scene=sc)]; z = cam.data.view_frame(scene=sc)[0].z
            pts = [ob.matrix_world.translation] if named == "prop" else []
            meshes = [x for x in bpy.data.objects if x.name in fam and x.type == "MESH" and not x.hide_render and not x.name.endswith("_SHW")]
            C = [x.matrix_world @ (sum((Vector(c) for c in x.bound_box), Vector()) / 8) for x in meshes] or [ob.matrix_world.translation]
            if named == "prop" and len(C) < 9:      # few meshes: sample the inside of their boxes, one ray at the centre is not enough
                C = [x.matrix_world @ Vector([min(c[k] for c in x.bound_box) * (1 - w[k]) + max(c[k] for c in x.bound_box) * w[k] for k in range(3)])
                     for x in meshes for w in ((i / 4, .5, j / 4) for i in range(1, 4) for j in range(1, 4))] or C
            blocked = 0
            for p in C:
                d = p - o; blocked += ray(sc, dg, o, d.normalized(), d.length - 0.05, fam | clear) is not None
            hid += blocked > 0.5 * len(C)
            if named in ("char", "char_action"):
                h = R._head_box(cam, ob); noface += h is not None and not (0 <= (h[0] + h[2]) / 2 <= 1 and 0 <= (h[1] + h[3]) / 2 <= 1)
            near = 0
            for i in range(5):
                for j in range(5):
                    v = Vector((min(xs) + (max(xs) - min(xs)) * (i + .5) / 5, min(ys) + (max(ys) - min(ys)) * (j + .5) / 5, z))
                    near += ray(sc, dg, o, (cam.matrix_world.to_3x3() @ v).normalized(), 0.15, clear) is not None
            if near > 5 and not any(x["kind"] == "INSIDE" and x["f0"] == b["f0"] for x in faults):
                fault(b, b["f0"], b["f1"], "INSIDE", "camera is inside or against scenery at f%d (%s)" % (f, b["words"]), near / 25)
        row["land_f"] = "" if land is None else land; hold = max(1, hold)
        if land is None or land > 15: fault(b, b["f0"], b["f1"], "LATE", "%s not framed within 15 f of '%s'" % (ob.name, b["words"]), land)
        if lost > 0.05 * hold: fault(b, b["f0"], b["f1"], "LOST", "%s leaves the screen while named ('%s')" % (ob.name, b["words"]), round(lost / hold, 2))
        if hid > 0.2 * hold: fault(b, b["f0"], b["f1"], "HIDDEN", "%s is behind scenery ('%s')" % (ob.name, b["words"]), round(hid / hold, 2))
        if noface > 0.05 * hold: fault(b, b["f0"], b["f1"], "BELLY", "%s's face is off screen ('%s')" % (ob.name, b["words"]), round(noface / hold, 2))
    for b, row in zip(plan["beats"], rows):
        cam = bpy.data.objects[ok[b["shot"]]["cam"]]; row["_push"] = 0.0; L = []      # push = lens change x approach to the subject over the hold
        if b.get("kind") == "reaction" and row.get("object"):
            for f in range(b["f0"] + R.BEAT_MOVE, b["f1"] - R.BEAT_LEAD, 3):
                sc.frame_set(f); L.append(cam.data.lens / max(1e-3, (cam.matrix_world.translation - bpy.data.objects[row["object"]].matrix_world.translation).length))
            if len(L) > 1: row["_push"] = max(L[i] / min(L[:i]) for i in range(1, len(L))) - 1
        k = b.get("kind"); fh, ch = row["face_h"], row["char_h"]
        if k == "quote":
            if b.get("speaker") and b["speaker"] != b.get("subject"): fault(b, b["f0"], b["f1"], "QUOTE", "'%s' does not show its speaker (%s)" % (b["words"], b["speaker"]), b.get("subject"))
            if not QUOTE_FACE[0] <= fh <= QUOTE_FACE[1]: fault(b, b["f0"], b["f1"], "QUOTE", "speaker's face %d %% high on '%s', Rick 14-25 %%" % (fh, b["words"]), fh)
            elif fh < 18: print("WARN QUOTE", b["shot"], b["words"], "face", fh, "% (aim 18+)")
        if k == "reaction":
            if ch < 100 * reactpush.SMALLEST or ch > REACT_ACTOR[1] or b.get("main") and not reactpush.reaction_ok(ch / 100, fh / 100):
                fault(b, b["f0"], b["f1"], "REACTION", "actor %d %% and face %d %% high on '%s': %s" % (ch, fh, b["words"], "the main reaction needs 40 % or 15 %" if b.get("main") else "Rick 28-78 %"), ch)
            elif not reactpush.reaction_ok(ch / 100, fh / 100): print("WARN REACTION under 40 % and face under 15 %:", b["words"], ch, fh)
            if row["_push"] < reactpush.PUSH: print("WARN REACTION no push-in on", b["words"])
            if ch < 60: print("WARN REACTION", b["shot"], b["words"], "actor", ch, "% (aim 60+)")
        if not k and reactpush.REACT.search(b["words"]) and not reactpush.NOT.search(b["words"]): print("WARN UNTAGGED", b["shot"], b["words"])
    run = []
    for b, row in list(zip(plan["beats"], rows)) + [(None, None)]:
        h = row["char_h"] if row and row["named"] in ("char", "char_action") and row["match"] else 0
        if run and h and b["f0"] - run[-1][0]["f1"] < 3 and max([h] + [x[1] for x in run]) / min([h] + [x[1] for x in run]) < 1.2: run.append((b, h)); continue
        if len(run) > 1:
            sec = (run[-1][0]["f1"] - run[0][0]["f0"]) / 30
            if sec > 4.5: fault(run[0][0], run[0][0]["f0"], run[-1][0]["f1"], "SAME", "%d beats in a row at one character size" % len(run), round(sec, 1))
            elif sec > 3.0: print("WARN SAME", run[0][0]["shot"], run[0][0]["f0"], run[-1][0]["f1"], round(sec, 1), "s")
        run = [(b, h)] if h else []
    # one-frame camera leaps: view direction or position, compared with the frames around them
    for s in plan["shots"]:
        cam = bpy.data.objects[s["cam"]]; pv, sp = None, []
        for f in range(s["f0"], s["f1"]):      # f1 is the next shot, a planned join
            sc.frame_set(f); M = cam.matrix_world; p, d = M.translation.copy(), -M.col[2].to_3d().normalized()
            if pv: sp.append((f, math.degrees(d.angle(pv[1], 0)) + 20 * (p - pv[0]).length))
            pv = (p, d)
        n = (s.get("whip_in") or {}).get("frames", 0); cuts = {b["f0"] for b in plan["beats"] if b.get("cut")} | set(plan.get("fades", []))      # a blend in the joined video is a planned change of view
        for i, (f, v) in enumerate(sp):
            near = [w for g, w in sp[max(0, i - 2):i + 3] if g != f]
            if v > 12 and v > 4 * (max(near) if near else 0) and f > s["f0"] + n + 1 and f not in cuts: fault({"shot": s["shot"]}, f, f, "JUMP", "camera leaps in one frame", round(v, 1))
    name = os.path.splitext(os.path.basename(blend))[0]
    with open(os.path.join(out, "beats_%s.csv" % name), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["vid", "t0", "t1", "words", "named", "match", "char_h", "face_h", "prop_fill", "move_in", "shot", "object", "land_f"], extrasaction="ignore")
        w.writeheader(); w.writerows(rows)
    json.dump({"blend": blend, "beats": len(rows), "faults": faults}, open(os.path.join(out, "beatcheck_%s.json" % name), "w"), indent=1)
    for x in faults: print("FAULT", x["shot"], x["f0"], x["f1"], x["kind"], x["value"], x["text"])
    miss = sorted(want - {b["shot"] for b in plan["beats"]})
    if miss and "--shots" in a: print("NOT RUN: no camera or no beats for", ", ".join(miss))
    print("BEATCHECK", "NOT RUN" if not rows else "PASS" if not faults else "FAIL", len(faults), "faults,", len(rows), "beats", flush=True)


main()
