"""seencheck.py - every person and thing a line names can really be seen, in the blend and in the rendered clip (track K, Dec 21,
owner-issue row 18: S16 rendered as an empty street although every size check on the blend passed).

usage: python -I seencheck.py SHOT.blend camera_plan.json OUT_DIR [--shots S16,S17] [--clips DIR]      DIR holds S16.mp4, first frame = the shot's f0

For each beat, at 1/3 and 5/6 of its time, two small stills are rendered: with the named subject and without it. The pixels that differ
are the subject as the camera sees it, so anything hidden for render, off camera, behind a wall or transparent leaves none.
  blend  UNSEEN   the subject changes under MIN_SEEN of the frame in both stills (a crowd word: all its members together)
  clip   on those pixels, distance of the clip to the still WITH the subject over its distance to the still WITHOUT it:
         NOTINCLIP  over GONE in both stills. S16's empty street gives 8-21; clips of the same blend with the subject there give 0.03-0.46
         MISMATCH   over SAME in both: neither picture fits, the clip was rendered from another version of the blend (seen: 0.5-2.1). NOT RUN
         NOCLIP     no clip for the shot: NOT RUN, never a pass
  A pass on the blend alone does not cover the render driver, which can hide a cast group: S16 passed on the blend.
Exit 0 PASS, 1 FAIL, 2 NOT RUN. The stills come from our own blend, so this cannot be run on Rick; his own figure is that the named thing is on
screen in 97.5 % of beats (Q17, 7 videos, by eye).
"""
import json, os, re, subprocess, sys
import bpy
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rickframe as R
MIN_SEEN, PCT, DIFF, SAME, GONE = 0.002, 15, 24, 0.5, 4.0


def still(path):
    sc = bpy.context.scene; sc.render.filepath = path; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(path, check_existing=False); w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
    return a.reshape(h, w, 4)[::-1, :, :3] * 255


def members(plan, b, cam):
    ob = R.subject_at(plan, b, cam)
    if ob is None: return [], None
    stem = re.sub(r"_?\d+$", "", ob.name) if b["named"] == "crowd" and re.match(r"S\d+_", ob.name) else None
    return [o for o in bpy.data.objects if o.name == ob.name or o.name.startswith(ob.name + "_") or o in ob.children_recursive or stem and re.match(re.escape(stem) + r"_?\d+(_|$)", o.name)], ob.name


def clip_frame(p, i, w, h):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "select=eq(n\\,%d),scale=%d:%d:flags=area" % (i, w, h), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(h, w, 3).astype(np.float32) if len(b) == w * h * 3 else None


def main():
    a = sys.argv[1:]; blend, planp, out = a[:3]; os.makedirs(out, exist_ok=True); clips = a[a.index("--clips") + 1] if "--clips" in a else None
    bpy.ops.wm.open_mainfile(filepath=blend); sc = bpy.context.scene; plan = json.load(open(planp))
    want = a[a.index("--shots") + 1].split(",") if "--shots" in a else [s["shot"] for s in plan["shots"]]
    shots = {s["shot"]: dict(s, cam=c) for s in plan["shots"] if s["shot"] in want for c in [R.shot_cam(s)] if c}
    r = sc.render; r.engine = "CYCLES"; sc.cycles.samples = 4; sc.cycles.use_denoising = True; sc.cycles.seed = 1; sc.cycles.use_animated_seed = False
    r.resolution_percentage = PCT; r.image_settings.file_format = "PNG"; r.use_motion_blur = False
    res, bad, notrun = [], 0, 0
    for b in plan["beats"]:
        if b["shot"] not in shots or b["named"] == "place": continue
        s = shots[b["shot"]]; cam = sc.camera = bpy.data.objects[s["cam"]]; seen, near = [], []; name = None
        lo, hi = max(b["f0"], s["f0"], sc.frame_start), min(b["f1"], s["f1"], sc.frame_end + 1); p = clips and os.path.join(clips, b["shot"] + ".mp4")
        for t in (1 / 3, 5 / 6):
            f = int(lo + (hi - lo) * t); sc.frame_set(f); obs, name = members(plan, b, cam)
            if not obs: break
            sc.timeline_markers.clear(); A = still("/tmp/seen_%d_a.png" % os.getpid()); old = [(o, o.hide_render) for o in obs]; keys = [(o, fc, fc.mute) for o in obs if o.animation_data and o.animation_data.action for fc in o.animation_data.action.fcurves if fc.data_path == "hide_render"]
            for o, fc, m in keys: fc.mute = True
            for o in obs: o.hide_render = True
            B = still("/tmp/seen_%d_b.png" % os.getpid())
            for o, h in old: o.hide_render = h
            for o, fc, m in keys: fc.mute = m
            M = np.abs(A - B).max(2) > DIFF; seen.append(float(M.mean()))
            if clips and os.path.exists(p) and M.mean() >= MIN_SEEN:
                C = clip_frame(p, f - s["f0"], A.shape[1], A.shape[0])
                if C is not None: near.append(float(np.abs(C - A)[M].mean() / max(1e-3, np.abs(C - B)[M].mean())))
        k = "MISSING" if not seen else "UNSEEN" if max(seen) < MIN_SEEN else "NOCLIP" if clips and not near else "NOTINCLIP" if near and min(near) > GONE else "MISMATCH" if near and min(near) > SAME else None
        bad += k in ("MISSING", "UNSEEN", "NOTINCLIP"); notrun += k in ("NOCLIP", "MISMATCH")
        res.append({"shot": b["shot"], "words": b["words"], "object": name, "seen": [round(100 * x, 2) for x in seen], "with_over_without": [round(x, 2) for x in near], "fault": k})
        print("%-9s %s %-40s %-18s seen %s %% clip %s" % (k or "ok", b["shot"], b["words"][:40], name, res[-1]["seen"], res[-1]["with_over_without"]), flush=True)
    json.dump(res, open(os.path.join(out, "seencheck_%s.json" % os.path.splitext(os.path.basename(blend))[0]), "w"), indent=1)
    lack = [w for w in want if w not in {x["shot"] for x in res}]
    if lack and "--shots" in a: print("NOT RUN (no camera, or only place words):", ", ".join(lack))
    code = 1 if bad else 2 if notrun or not res else 0; print("SEENCHECK", ["PASS", "FAIL", "NOT RUN"][code], bad, "faults,", notrun, "without a matching clip,", len(res), "beats", flush=True); os._exit(code)


main()
