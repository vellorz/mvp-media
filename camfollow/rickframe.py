"""rickframe.py - Rick framing for a journey's base camera (track K, pop report research/rick-pop/REPORT.md). bpy module + CLI.

Rick (pop report, by eye + lines.py/pm.py on 35 videos; INFERRED until P-A1 v2's census): low camera (knee-waist, 0.3-0.6 m),
wide lens 18-24 mm, 25-50 deg off the facade (3/4, streets run to a vanishing point), slight up-tilt so sky shows
(top-20 % sky share median 0.24), hero ~0.38 of frame height (p10 0.25), a foreground object near the lens.

  place(cam, hero, spec, frame)    base pose of `cam` at `frame`: height, lens, 3/4 yaw, distance solved so the hero is
                                   spec["hero_h"] of frame height with its feet at spec["feet_y"], hero at spec["hero_x"].
                                   The 2D rig must face THIS camera (LOCKED_TRACK target = cam, as mt_build does), then
                                   camfollow pans are safe (a pan never moves the camera position the cards track).
  foreground(cam, frame, ...)      linked copy of a set prop seated on the ground 0.8-1.4 m from the lens at the frame edge,
                                   on the side away from the hero (never over the hero box).
  measure(cam, hero, frame)        Blender-side numbers, no render: hero_h, feet_y, sky share in the top 20 % (rays that hit
                                   nothing), foreground share (rays that hit within FG_DIST m), camera height, lens.

CLI (pip bpy):  python -I rickframe.py SHOT.blend camera_plan.json OUT_DIR --shots S06,S07 [--apply] [--render]
"""
import math, re, sys, os, json
import bpy
from mathutils import Vector, Euler
from bpy_extras.object_utils import world_to_camera_view as w2c

FG_DIST = 3.0           # m: anything hit closer than this is "foreground near the lens" (INFERRED; P-A1 v2 measures Rick)
FG_KINDS = r"barrel|sack(?!_tie)|crate|basket|cart|wheel|bench|chair|stool|pot|plant|bucket|keg|box|table"
DEFAULT = dict(cam_h=0.5, lens=20.0, yaw=35.0, side=1, hero_h=0.38, feet_y=0.10, hero_x=0.5, tilt_extra=0.0, fg=True, sky=True)


def _sc(): return bpy.context.scene


_ALPHA = {}


def _alpha_box(im):
    """(u0, v0, u1, v1) of an image's visible pixels (alpha > .5); None when it has no alpha or no visible pixel."""
    if im.name not in _ALPHA:
        import numpy as np
        w, h = im.size; r = None
        if im.channels == 4 and w and h:
            a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)[:, :, 3] > 0.5
            ys, xs = np.flatnonzero(a.any(1)), np.flatnonzero(a.any(0))
            if len(xs): r = (xs[0] / w, ys[0] / h, (xs[-1] + 1) / w, (ys[-1] + 1) / h)
        _ALPHA[im.name] = r
    return _ALPHA[im.name]


def card_pts(o):
    """Corners of what a mesh shows, local space. A card is one quad with a drawing on a mostly empty canvas: trim it to the
    drawing's visible pixels, or a head measures about 1.4x its real height (found Dec 21, J2). Anything else: bound box."""
    me = o.data
    if len(me.polygons) == 1 and len(me.polygons[0].vertices) == 4 and me.uv_layers and o.active_material and o.active_material.use_nodes:
        ims = [n.image for n in o.active_material.node_tree.nodes if n.type == "TEX_IMAGE" and n.image]
        a = _alpha_box(ims[0]) if len(ims) == 1 else None
        if a:
            li = list(me.polygons[0].loop_indices); P = [me.vertices[me.loops[i].vertex_index].co for i in li]; U = [me.uv_layers.active.data[i].uv for i in li]
            e, g = U[1] - U[0], U[3] - U[0]; det = e.x * g.y - e.y * g.x
            if abs(det) > 1e-9:
                def at(u, v):
                    du, dv = u - U[0].x, v - U[0].y; s, t = (du * g.y - dv * g.x) / det, (e.x * dv - e.y * du) / det
                    return P[0] + (P[1] - P[0]) * s + (P[3] - P[0]) * t
                lo, hi = [min(q[k] for q in U) for k in (0, 1)], [max(q[k] for q in U) for k in (0, 1)]
                if lo[0] > -0.01 and lo[1] > -0.01 and hi[0] < 1.01 and hi[1] < 1.01:
                    u0, v0, u1, v1 = max(a[0], lo[0]), max(a[1], lo[1]), min(a[2], hi[0]), min(a[3], hi[1])
                    if u1 > u0 and v1 > v0: return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]
    return [Vector(c) for c in o.bound_box]


def hero_box(cam, hero):
    """(x0, y0, x1, y1, depth) of the hero's visible cards on screen (root name or object)."""
    sc = _sc(); bpy.context.view_layer.update()
    name = hero if isinstance(hero, str) else hero.name
    pts = []
    for o in sc.objects:
        if (o.name == name or o.name.startswith(name + "_")) and o.type == "MESH" and not o.name.endswith(("_SHW", "_shadow")) and not o.hide_render:
            if hasattr(o, "visible_get") and not o.visible_get(): continue
            pts += [o.matrix_world @ c for c in card_pts(o)]
    if not pts: return None
    v = [w2c(sc, cam, p) for p in pts]
    return min(q.x for q in v), min(q.y for q in v), max(q.x for q in v), max(q.y for q in v), min(q.z for q in v)


def _pose(cam, target, D, yaw_deg, side, cam_h, pitch, pan=0.0):
    """Orbit: the camera stands at yaw_deg off the facade normal (0 = square-on, looking +Y at a facade facing -Y), D m
    from the hero; then pans by `pan` rad about its own position (hero_x trim) - the 3/4 angle stays."""
    a = math.radians(yaw_deg) * side
    fwd = Vector((math.sin(-a), math.cos(-a), 0))
    p = Vector((target.x, target.y, 0)) - fwd * D; p.z = cam_h
    cam.location = p
    cam.rotation_mode = "XYZ"
    cam.rotation_euler = Euler((math.pi / 2 + pitch, 0, math.atan2(-fwd.x, fwd.y) + pan), "XYZ")


def place(cam, hero, spec, frame, key=True):
    """Solve distance, pitch and yaw trim so the hero lands at spec hero_h / feet_y / hero_x. Returns measure()."""
    sc = _sc(); s = dict(DEFAULT, **(spec or {})); sc.frame_set(frame)
    cam = bpy.data.objects[cam] if isinstance(cam, str) else cam
    cam.data.lens = s["lens"]
    root = bpy.data.objects[hero] if isinstance(hero, str) else hero
    T = root.matrix_world.translation.copy()
    # P-A1 (Astra census, 26 Rick videos, 772 frames, Dec 21): the camera is LEVEL (78 % level tilt, horizon at 0.52 of
    # frame height) at about 0.72 of the character's height (horizon 0.26 hero heights above the torso centre), not low.
    # spec cam_h_rel (share of the hero's height) and tilt_deg (fixed pitch) select that measured mode.
    if s.get("cam_h_rel") is not None:
        zs = [(o.matrix_world @ c).z for o in sc.objects if (o.name == root.name or o.name.startswith(root.name + "_"))
              and o.type == "MESH" and not o.name.endswith(("_SHW", "_shadow")) and not o.hide_render for c in card_pts(o)]
        if zs: s["cam_h"] = min(zs) + s["cam_h_rel"] * (max(zs) - min(zs))
    fixed = s.get("tilt_deg") is not None
    D, pitch, yaw, pan = 3.0, math.radians(s["tilt_deg"] if fixed else 6), s["yaw"], 0.0
    for _ in range(14):
        _pose(cam, T, D, yaw, s["side"], s["cam_h"], pitch, pan)
        b = hero_box(cam, root)
        if b is None: break
        x0, y0, x1, y1, _ = b; h = y1 - y0
        if h > 1e-3: D *= max(0.6, min(1.6, h / s["hero_h"]))
        if not fixed: pitch += (y0 - s["feet_y"]) * math.radians(40)   # feet low in the frame -> camera tilts up
        pan -= ((x0 + x1) / 2 - s["hero_x"]) * math.radians(30)   # pan (not orbit) so the hero sits at hero_x
    if not fixed: pitch += math.radians(s["tilt_extra"])
    _pose(cam, T, D, yaw, s["side"], s["cam_h"], pitch, pan)
    if key:
        cam.keyframe_insert("location", frame=frame); cam.keyframe_insert("rotation_euler", frame=frame)
        cam.data.keyframe_insert("lens", frame=frame)
    P = (cam.location.copy(), cam.rotation_euler.copy(), cam.data.lens)
    m = measure(cam, root, frame); m.update(dist=round(D, 2), yaw=round(yaw, 1), pan_deg=round(math.degrees(pan), 1), pitch_deg=round(math.degrees(pitch), 1))
    cam.location, cam.rotation_euler, cam.data.lens = P   # measure()'s frame_set re-evaluates existing camera keys
    return m


def _ray_grid(cam, xs, ys, frame):
    sc = _sc(); sc.frame_set(frame); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    vf = cam.data.view_frame(scene=sc)                         # local corners at z = -d
    xs_ = sorted({v.x for v in vf}); ys_ = sorted({v.y for v in vf}); z = vf[0].z
    o = cam.matrix_world.translation; R = cam.matrix_world.to_3x3()
    out = []
    for y in ys:
        for x in xs:
            d = R @ Vector((xs_[0] + (xs_[-1] - xs_[0]) * x, ys_[0] + (ys_[-1] - ys_[0]) * y, z))
            hit, loc, nrm, i, ob, mw = sc.ray_cast(dg, o, d.normalized(), distance=500.0)
            out.append(((loc - o).length if hit else None, ob))
    return out


def _is_hero(ob, hero):
    n = hero if isinstance(hero, str) else getattr(hero, "name", None)
    return bool(n) and ob is not None and (ob.name == n or ob.name.startswith(n + "_"))


def measure(cam, hero=None, frame=None):
    sc = _sc(); frame = sc.frame_current if frame is None else frame; sc.frame_set(frame)
    cam = bpy.data.objects[cam] if isinstance(cam, str) else cam
    sky = _ray_grid(cam, [i / 11 for i in range(12)], [0.8 + 0.2 * j / 5 for j in range(6)], frame)
    allr = _ray_grid(cam, [(i + .5) / 14 for i in range(14)], [(j + .5) / 24 for j in range(24)], frame)
    m = {"frame": frame, "cam_z": round(cam.matrix_world.translation.z, 2), "lens": round(cam.data.lens, 1),
         "sky_top20": round(sum(1 for d, _ in sky if d is None) / len(sky), 2),
         "fg_share": round(sum(1 for d, ob in allr if d is not None and d < FG_DIST and not _is_hero(ob, hero)) / len(allr), 3)}
    if hero is not None:
        b = hero_box(cam, hero)
        if b: m.update(hero_h=round(b[3] - b[1], 3), feet_y=round(b[1], 3), hero_x=round((b[0] + b[2]) / 2, 2))
    return m


def _box(cam, ob):
    sc = _sc(); bpy.context.view_layer.update()
    pts = [m.matrix_world @ Vector(c) for m in [ob] + list(ob.children_recursive) if m.type == "MESH" for c in m.bound_box]
    v = [w2c(sc, cam, p) for p in pts]
    if any(q.z <= 0.05 for q in v): return None
    return min(q.x for q in v), min(q.y for q in v), max(q.x for q in v), max(q.y for q in v)


def _clip_area(b):
    if b is None: return 0.0
    return max(0, min(1, b[2]) - max(0, b[0])) * max(0, min(1, b[3]) - max(0, b[1]))


def foreground(cam, frame, hero=None, kinds=FG_KINDS, cover=(0.05, 0.22), exclude=()):
    """Linked copy of a set prop near the lens (0.7-3 m), seated on the ground at the frame edge away from the hero:
    the first (distance, edge) where it covers `cover` of the frame, overlaps the hero box < 15 % and is not cut by
    the bottom edge only (Rick's foreground is a big partial shape at the side). Returns its placement or None."""
    sc = _sc(); sc.frame_set(frame); cam = bpy.data.objects[cam] if isinstance(cam, str) else cam
    rx = re.compile(kinds, re.I)
    src = [o for o in sc.objects if o.type == "MESH" and rx.search(o.name) and not o.name.startswith("FG_") and o.name not in exclude
           and (o.parent is None or o.parent.type == "EMPTY") and max(o.dimensions) > 0.3]
    if not src: return None
    src.sort(key=lambda o: -o.dimensions.z)                 # tallest first: a low camera tilting up misses short props
    hb = hero_box(cam, hero) if hero else None
    # every character on screen, not just the hero (S07 test: the barrel covered the shop man)
    chars = [o for o in sc.objects if o.parent is None and o.type == "EMPTY" and ("chr" in o.keys() or any(k.type == "LOCKED_TRACK" for k in o.constraints))]
    cboxes = [b for b in (hero_box(cam, o) for o in chars) if b and b[4] > 0]
    sides = [0.12, 0.88] if not hb else ([0.88, 0.12] if (hb[0] + hb[2]) / 2 < 0.5 else [0.12, 0.88])
    o0 = cam.matrix_world.translation.copy(); R = cam.matrix_world.to_3x3()
    fwd = R @ Vector((0, 0, -1)); fwd.z = 0; fwd.normalize(); right = Vector((fwd.y, -fwd.x, 0))
    vf = cam.data.view_frame(scene=sc); tx = max(abs(v.x) for v in vf) / abs(vf[0].z)
    dg = bpy.context.evaluated_depsgraph_get()
    s = src[0]
    new = s.copy(); new.name = "FG_" + s.name; sc.collection.objects.link(new); new.parent = None; new.animation_data_clear()
    new.matrix_world = s.matrix_world.copy()
    for ch in s.children:
        c = ch.copy(); sc.collection.objects.link(c); c.parent = new; c.matrix_parent_inverse = ch.matrix_parent_inverse.copy()
    best = None
    for sx in sides:
        for d in (0.7, 0.9, 1.1, 1.4, 1.7, 2.0, 2.4, 3.0):
            p = o0 + fwd * d + right * (math.tan(math.atan(tx)) * d * (sx * 2 - 1))
            new.hide_set(True); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
            gz, src_ = None, Vector((p.x, p.y, o0.z + 0.4))      # lowest surface under the spot = the ground (not a sill or ledge)
            for _ in range(8):
                hit, loc, *_ = sc.ray_cast(dg, src_, Vector((0, 0, -1)))
                if not hit: break
                gz = loc.z; src_ = loc - Vector((0, 0, 0.002))
            new.hide_set(False); gz = 0.0 if gz is None else gz; bpy.context.view_layer.update()
            zmin = min((m.matrix_world @ Vector(c)).z for m in [new] + list(new.children_recursive) if m.type == "MESH" for c in m.bound_box)
            new.matrix_world.translation += Vector((p.x - new.matrix_world.translation.x, p.y - new.matrix_world.translation.y, gz - zmin))
            b = _box(cam, new); area = _clip_area(b)
            if b is None or not (cover[0] <= area <= cover[1]): continue
            ov = 0.0
            if hb:
                ox = max(0, min(b[2], hb[2]) - max(b[0], hb[0])) * max(0, min(b[3], hb[3]) - max(b[1], hb[1]))
                ov = ox / max(1e-6, (hb[2] - hb[0]) * (hb[3] - hb[1]))
            if ov > 0.15: continue
            if any(max(0, min(b[2], c[2]) - max(b[0], c[0])) * max(0, min(b[3], c[3]) - max(b[1], c[1])) > 0.10 * (c[2] - c[0]) * (c[3] - c[1]) for c in cboxes): continue
            best = (sx, d, area, ov); break
        if best: break
    if not best:
        bpy.data.objects.remove(new); return None
    sx, d, area, ov = best
    return {"prop": new.name, "from": s.name, "dist": d, "edge_x": sx, "cover": round(area, 3), "hero_overlap": round(ov, 2),
            "at": tuple(round(v, 2) for v in new.matrix_world.translation)}


MOVE_F = 18   # Rick chained move length (CAM2 p50 17-20 f): base pose change at a "move" join eases over this many frames


def place_journeys(plan, hero_of=None, clear=True):
    """Key every plan camera's BASE path, one pose per shot, the way Rick's journey camera moves:
    each shot holds its own pose (solved at f0 + at*(f1-f0)) from its f0 to its end; at a "move" join the camera eases
    from the previous pose to the new one over the last MOVE_F frames before the join (no cut, one continuous move);
    at whip / cut / dissolve joins the pose switches on the join frame (CONSTANT key; the whip blur hides it).
    Foreground props are shown only inside their own shot (hide_render keys). hero_of(shot) -> object name (default:
    plan subjects[frame_spec.hero]). Run BEFORE camfollow.apply_plan. Returns one measure() dict per shot."""
    sc = _sc(); subj = plan.get("subjects", {}); out = []
    bycam = {}
    for s in plan["shots"]: bycam.setdefault(s["cam"], []).append(s)
    for cname, shots in bycam.items():
        cam = bpy.data.objects.get(cname)
        if cam is None: continue
        shots.sort(key=lambda s: s["f0"])
        if clear:
            if cam.animation_data and cam.animation_data.action:
                for fc in list(cam.animation_data.action.fcurves):
                    if fc.data_path in ("location", "rotation_euler"): cam.animation_data.action.fcurves.remove(fc)
            if cam.data.animation_data and cam.data.animation_data.action:
                for fc in list(cam.data.animation_data.action.fcurves):
                    if fc.data_path == "lens": cam.data.animation_data.action.fcurves.remove(fc)
        poses = []
        for s in shots:
            fs = s.get("frame_spec") or {}
            hero = hero_of(s) if hero_of else subj.get(fs.get("hero"), fs.get("hero"))
            f = s["f0"] + int((s["f1"] - s["f0"]) * fs.get("at", 0.3))
            if fs.get("kind") == "insert" or not hero or hero not in bpy.data.objects:
                poses.append(None); out.append({"shot": s["shot"], "skipped": "insert or no hero (shot keeps the builder pose)"}); continue
            m = place(cam, hero, fs, f, key=False)
            fg = foreground(cam, f, hero) if fs.get("fg") else None
            if fg:
                o = bpy.data.objects[fg["prop"]]
                for ob in [o] + list(o.children_recursive):
                    for fr, h in ((s["f0"] - 1, True), (s["f0"], False), (s["f1"] - 1, False), (s["f1"], True)):   # f1 = next shot f0
                        ob.hide_render = h; ob.keyframe_insert("hide_render", frame=fr)
                        ob.hide_viewport = h; ob.keyframe_insert("hide_viewport", frame=fr)
                m = measure(cam, hero, f)
            poses.append((cam.location.copy(), cam.rotation_euler.copy(), cam.data.lens))
            out.append(dict(m, shot=s["shot"], fg=fg))
        last = None
        for s, P in zip(shots, poses):
            if P is None: continue
            def put(fr, pose, interp="BEZIER"):
                cam.location, cam.rotation_euler, cam.data.lens = pose
                for idb, path in ((cam, "location"), (cam, "rotation_euler"), (cam.data, "lens")):
                    idb.keyframe_insert(path, frame=fr)
                    fcs = [fc for fc in idb.animation_data.action.fcurves if fc.data_path == path]
                    for fc in fcs:
                        for kp in fc.keyframe_points:
                            if int(kp.co[0]) == fr: kp.interpolation = interp
            if last is None or s.get("join_in") != "move":
                if last is not None: put(s["f0"] - 1, last, "CONSTANT")
                put(s["f0"], P)
            else:
                pv_f0 = last_f0; fm = max(pv_f0 + 1, s["f0"] - MOVE_F)
                put(fm, last); put(s["f0"], P)
            put(s["f1"], P); last = P; last_f0 = s["f0"]
    return out


BEAT_MOVE = 7    # frames: a beat change lands inside its word (Q17: landings within ~0.5 s of the word, not frame-locked);
                 # Rick moves between nouns by fast whip / crash zoom, so the change is a short snap move
BEAT_LEAD = 2    # the move starts 2 f before the word onset and lands 5 f after it


def _obj(name):
    return bpy.data.objects.get(name) if name else None


def resolve(plan, shot, role):
    """Object for a plan role in one shot: the shot's own rig (S05_monk) first, then the plan's subjects map, then the
    role name itself, then the only other rig of that role in the blend (nearest shot number)."""
    if not role: return None
    name = plan.get("subjects_by_shot", {}).get(shot, {}).get(role) or plan.get("subjects", {}).get(role, role); tail = name.split("_", 1)[-1] if re.match(r"S\d+_", name) else name
    for n in (shot + "_" + tail, shot + "_" + role, name, role):
        if n in bpy.data.objects: return bpy.data.objects[n]
    c = _rigs(tail, role); cam = next((s["cam"] for s in plan["shots"] if s["shot"] == shot), None)
    num = lambda n: int(re.match(r"S(\d+)_", n).group(1))       # rigs that face this shot's camera first, then the nearest shot number
    return min(c, key=lambda o: (not _faces(o, cam), abs(num(o.name) - num(shot + "_")), len(o.name), o.name)) if c else None


def _rigs(*roles): return [o for o in bpy.data.objects if re.match(r"S\d+_(%s)_?\d*$" % "|".join(re.escape(x) for x in roles), o.name)]


def _faces(o, cam): return any(c.type == "LOCKED_TRACK" and c.target and c.target.name == cam for c in o.constraints)


def subject_at(plan, b, cam):
    """resolve() for one beat at the current frame; for a crowd word the member nearest the middle of the frame."""
    ob = resolve(plan, b["shot"], b.get("subject"))
    if b["named"] != "crowd": return ob
    stem = re.sub(r"_?\d+$", "", ob.name) if ob is not None and re.match(r"S\d+_", ob.name) else None
    m = [o for o in bpy.data.objects if re.match(re.escape(stem) + r"_?\d+$", o.name)] if stem else _rigs("crowd", "extra", "family")
    bx = [(abs((q[0] + q[2]) / 2 - .5) + abs((q[1] + q[3]) / 2 - .5), o.name) for o in m for q in [hero_box(cam, o)] if q and q[4] > 0]
    return bpy.data.objects[min(bx)[1]] if bx else ob


def shot_cam(s):
    """The plan's camera for a shot, else the one bound to the timeline marker that covers it (journeys built one shot per blend)."""
    if s["cam"] in bpy.data.objects: return s["cam"]
    m = [m for m in _sc().timeline_markers if m.camera and m.frame <= s["f0"] + 5 and m.name == s["shot"]]
    return m[-1].camera.name if m else None


def _head_box(cam, root):
    sc = _sc(); n = root.name; pts = []
    for o in sc.objects:
        if (o.name.startswith(n + "_head") or o.name.startswith(n + "_d_") or o.name.startswith(n + "_face")) and o.type == "MESH" \
                and not o.name.endswith("_SHW") and not o.hide_render:
            pts += [o.matrix_world @ c for c in card_pts(o)]
    if not pts: return None
    v = [w2c(sc, cam, p) for p in pts]
    return min(q.x for q in v), min(q.y for q in v), max(q.x for q in v), max(q.y for q in v)


def _obj_box(cam, ob):
    sc = _sc(); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); pts = []
    for m in [ob] + list(ob.children_recursive):
        if m.type == "MESH" and not m.hide_render: pts += [m.evaluated_get(dg).matrix_world @ c for c in card_pts(m)]
    if not pts: pts = [ob.matrix_world.translation.copy()]
    v = [w2c(sc, cam, p) for p in pts]
    if any(q.z <= 0.02 for q in v): return None
    return min(q.x for q in v), min(q.y for q in v), max(q.x for q in v), max(q.y for q in v)


def place_prop(cam, ob, fill, spec, frame, down_deg=20.0):
    """Insert framing on a prop (Q17: prop words get the prop big, bbox area median 43 % of the frame): camera on the
    shot's 3/4 side looking DOWN down_deg at the prop centre (Rick inserts: 35 % tilted down), distance solved so the
    clipped bbox area = fill."""
    sc = _sc(); s = dict(DEFAULT, **(spec or {})); sc.frame_set(frame)
    cam.data.lens = s.get("lens", 24)
    def centre():     # held props turn with the camera-facing cards, so the centre moves while the camera is being placed
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
        pts = [m.evaluated_get(dg).matrix_world @ c for m in [ob] + list(ob.children_recursive) if m.type == "MESH" for c in card_pts(m)]
        return (sum(pts, Vector((0, 0, 0))) / len(pts)) if pts else ob.matrix_world.translation.copy()
    C = centre()
    a = math.radians(s.get("yaw", 20)) * s.get("side", 1); fwd = Vector((math.sin(-a), math.cos(-a), 0))
    D = 1.5; dn = math.radians(down_deg)
    for _ in range(40):
        p = C - fwd * D * math.cos(dn) + Vector((0, 0, D * math.sin(dn)))
        cam.location = p; cam.rotation_mode = "XYZ"; cam.rotation_euler = (C - p).to_track_quat("-Z", "Y").to_euler()
        C = C.lerp(centre(), 0.5); b = _obj_box(cam, ob)
        if b is None: D *= 1.3; continue
        area = max(1e-4, (min(1, b[2]) - max(0, b[0])) * (min(1, b[3]) - max(0, b[1])))
        D = max(0.25, D * math.sqrt(area / fill) ** 0.4)
    p = C - fwd * D * math.cos(dn) + Vector((0, 0, D * math.sin(dn)))
    cam.location = p; cam.rotation_euler = (C - p).to_track_quat("-Z", "Y").to_euler()
    return {"dist": round(D, 2)}


def _hold_pose(cam, pose, who, f, gain, box):
    """The beat's pose at frame f of its hold: same position, lens x gain, panned (yaw/pitch about the camera) so the
    subject keeps the place in frame it has at the beat's middle frame (box = its centre there; None = no tracking)."""
    sc = _sc(); sc.frame_set(f)
    loc, rot, lens = pose; cam.location, cam.rotation_euler, cam.data.lens = loc, rot.copy(), lens
    if who is not None and box is not None:
        for _ in range(6):
            b = _track_box(cam, who)
            if b is None: break
            vf = cam.data.view_frame(scene=sc); w = max(v.x for v in vf) - min(v.x for v in vf); h = max(v.y for v in vf) - min(v.y for v in vf); d = -vf[0].z
            cam.rotation_euler.z -= math.atan((b[0] - box[0]) * w / d); cam.rotation_euler.x += math.atan((b[1] - box[1]) * h / d)
            bpy.context.view_layer.update()
    return loc.copy(), cam.rotation_euler.copy(), lens * gain


def _track_box(cam, who):
    b = hero_box(cam, who)
    if b: return (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    b = _obj_box(cam, who)
    return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) if b else None


def _clamp_beats(plan, cname, beats):
    """Beats follow the words, shots follow the cut plan, so a beat can start or end a few frames outside the frames its
    camera shows. Clamp each to its no-cut run on this camera (and the scene range) before any pose is solved: past the
    run the subject is hidden or gone and the pose is wrong. The first beat of a run starts on the run's first frame."""
    runs = []
    for s in sorted((s for s in plan["shots"] if s["cam"] == cname), key=lambda s: s["f0"]):
        if runs and s.get("join_in") == "move" and runs[-1][1] == s["f0"]: runs[-1][1] = s["f1"]; runs[-1][2].add(s["shot"])
        else: runs.append([s["f0"], s["f1"], {s["shot"]}])
    end = _sc().frame_end + 1; out = []; seen = set()
    for b in sorted(beats, key=lambda b: b["f0"]):
        i, r = next((i, r) for i, r in enumerate(runs) if b["shot"] in r[2])
        f0, f1 = max(b["f0"], r[0]), min(b["f1"], r[1], max(end, r[0] + 2))
        if i not in seen: f0 = r[0]; seen.add(i)
        if f1 - f0 >= 2: out.append(dict(b, f0=f0, f1=f1, run=i))
    return out


def place_beats(plan, hero_of=None, clear=True):
    """Q17 beat framing: one camera pose per narrated beat, so the screen shows what the current words name at Rick's
    size: char (hero .58 of frame height), char_action (.55), crowd (.35), place (wide, hero .12 here: Rick .08 but our
    sets are small), prop (insert, bbox area .43). Inside a shot and on "move" joins the camera snaps between beat poses
    over BEAT_MOVE frames starting BEAT_LEAD before the word; at whip/cut/dissolve joins the pose switches on the join.
    A beat whose subject is not in the blend falls back to the shot's frame_spec hero framing (reported as missing).
    Set plan["beat_mode"] so camfollow.apply_plan drops the planned crashes (the beat snaps are the zooms) and keeps the
    authored lens. During the hold the camera keeps moving like Rick's (beatpush.py, 7 videos, 174 holds): lens drift of
    b["hold_zoom"] (share, + in / - out, centred on the beat's middle so the measured fill holds there) plus a pan that
    keeps a moving subject where it was framed. Run BEFORE camfollow.apply_plan. Returns one dict per beat."""
    sc = _sc(); subj = plan.get("subjects", {}); shots = {s["shot"]: s for s in plan["shots"]}; out = []
    bycam = {}
    for b in plan.get("beats", []):
        s = shots[b["shot"]]; bycam.setdefault(s["cam"], []).append(b)
    for cname, beats in bycam.items():
        cam = bpy.data.objects.get(cname)
        if cam is None: continue
        beats = _clamp_beats(plan, cname, beats)
        if clear:
            for idb, paths in ((cam, ("location", "rotation_euler", "delta_location", "delta_rotation_euler", "delta_rotation_quaternion")),
                               (cam.data, ("lens", "shift_x", "shift_y"))):   # camfollow re-adds its deltas afterwards
                if idb.animation_data and idb.animation_data.action:
                    for fc in list(idb.animation_data.action.fcurves):
                        if fc.data_path in paths: idb.animation_data.action.fcurves.remove(fc)
        prev = None; prev_run = None
        for b in beats:
            s = shots[b["shot"]]; fs = dict(s.get("frame_spec") or {}); f = (b["f0"] + b["f1"]) // 2
            hero = hero_of(s) if hero_of else getattr(resolve(plan, b["shot"], fs.get("hero")), "name", None)
            ob = resolve(plan, b["shot"], b.get("subject")); note = None; who = None
            if b["named"] == "prop" and ob is not None:
                who = ob; ps = dict(fs, **(b.get("spec") or {})); place_prop(cam, ob, b["target"]["prop_fill"], ps, f, ps.get("down", 20.0))
            else:
                who = ob if (ob is not None and b["named"] != "prop") else _obj(hero)
                if who is None:
                    note = "no subject or hero in blend: kept the previous pose"
                    if prev is None: out.append(dict(b, missing=note)); continue
                    cam.location, cam.rotation_euler, cam.data.lens = prev
                else:
                    hh = b["target"].get("char_h", 0.4)
                    if b["named"] == "place": hh = 0.10   # Q17 v2: characters <= 15 % high on place words
                    if b["named"] == "prop": note = "prop not in blend: framed the hero"
                    spec = dict(fs, hero_h=hh, hero_x=0.5); spec.update(b.get("spec") or {})
                    place(cam, who, spec, f, key=False)
                    if b.get("kind") == "quote":        # a quoted line is sized on the speaker's face, not the body
                        bpy.context.view_layer.update(); hd = _head_box(cam, who)
                        if hd and hd[3] - hd[1] > 1e-3: place(cam, who, dict(spec, hero_h=hh * b["target"]["face_h"] / (hd[3] - hd[1])), f, key=False)
            pose = (cam.location.copy(), cam.rotation_euler.copy(), cam.data.lens)
            same_run = prev is not None and prev_run == b["run"] and not b.get("cut")   # b["cut"]: hard cut to a new view
            h0 = b["f0"] - BEAT_LEAD + BEAT_MOVE if same_run else b["f0"]     # the hold: first and last settled frame
            h1 = max(b["f1"] - BEAT_LEAD - 1, h0 + 1)
            g = math.sqrt(1 + b.get("hold_zoom", 0.0)); trk = who if b["named"] in ("char", "char_action", "prop") else None
            bpy.context.view_layer.update(); box = _track_box(cam, trk) if trk is not None else None
            A, Z = _hold_pose(cam, pose, trk, h0, 1 / g, box), _hold_pose(cam, pose, trk, h1, g, box)
            def put(fr, P, interp="BEZIER"):
                cam.location, cam.rotation_euler, cam.data.lens = P
                for idb, path in ((cam, "location"), (cam, "rotation_euler"), (cam.data, "lens")):
                    idb.keyframe_insert(path, frame=fr)
                    for fc in idb.animation_data.action.fcurves:
                        if fc.data_path == path:
                            for kp in fc.keyframe_points:
                                if int(round(kp.co[0])) == fr: kp.interpolation = interp
            if prev is not None and not same_run: put(b["f0"] - 1, prev, "CONSTANT")
            put(h0, A, "LINEAR"); put(h1, Z)
            zk = [(max(h0, min(h1, fr)), g_) for fr, g_ in b.get("zoom_keys", [])]   # [[frame, lens gain], ...] replaces the even drift
            for fr, g_ in zk:
                Z = _hold_pose(cam, pose, trk, fr, g_, box); put(fr, Z)
            if zk and zk[0][0] > h0: put(h0, _hold_pose(cam, pose, trk, h0, zk[0][1], box))
            if zk and zk[-1][0] < h1: Z = _hold_pose(cam, pose, trk, h1, zk[-1][1], box); put(h1, Z)
            # prev beat's last key (h1) eases over BEAT_MOVE into this h0
            prev, prev_run = Z, b["run"]
            out.append(dict(b, missing=note, at=f))
    plan["beat_mode"] = True
    return out


def framefill_rows(plan, hero_of=None, vid="ours"):
    """Measure every beat at its middle frame on the scene camera of its shot -> rows in Q17 framefill.py's CSV format
    (percent units): match (named thing on screen), char_h / face_h of the named character (else the shot hero),
    prop_fill (clipped bbox area of the named prop)."""
    sc = _sc(); subj = plan.get("subjects", {}); shots = {s["shot"]: s for s in plan["shots"]}; rows = []
    for b in plan.get("beats", []):
        s = shots[b["shot"]]; cam = bpy.data.objects.get(s["cam"]) or sc.camera; f = (b["f0"] + b["f1"]) // 2; sc.frame_set(f)
        fs = s.get("frame_spec") or {}
        hero = hero_of(s) if hero_of else getattr(resolve(plan, b["shot"], fs.get("hero")), "name", None)
        ob = subject_at(plan, b, cam); who = ob if (ob is not None and b["named"] != "prop") else _obj(hero)
        ch = fh = pf = 0.0; match = 0
        if who is not None:
            hb = hero_box(cam, who)
            if hb and hb[4] > 0:
                ch = max(0, min(1, hb[3]) - max(0, hb[1])); match = int(0 <= (hb[0] + hb[2]) / 2 <= 1 and 0 <= (hb[1] + hb[3]) / 2 <= 1)
            hd = _head_box(cam, who)
            if hd: fh = max(0, min(1, hd[3]) - max(0, hd[1]))
        if b["named"] == "prop":
            match = 0
            if ob is not None:
                pb = _obj_box(cam, ob)
                if pb:
                    pf = max(0, min(1, pb[2]) - max(0, pb[0])) * max(0, min(1, pb[3]) - max(0, pb[1])); match = int(pf > 0.02)
        if b["named"] == "place": match = 1
        rows.append({"vid": vid, "t0": b["t0"], "t1": b["t1"], "words": b["words"], "named": b["named"], "match": match,
                     "char_h": round(100 * ch), "face_h": round(100 * fh), "prop_fill": round(100 * pf), "move_in": "beat"})
    return rows


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    bpy.ops.wm.open_mainfile(filepath=a[0]); plan = json.load(open(a[1])); out = a[2]; os.makedirs(out, exist_ok=True)
    shots = a[a.index("--shots") + 1].split(",") if "--shots" in a else [s["shot"] for s in plan["shots"]]
    rep = []
    if "--journeys" in a:
        rep = place_journeys(plan); print(json.dumps(rep, indent=0)); shots = []
    if "--beats" in a:
        sel = a[a.index("--only") + 1].split(",") if "--only" in a else None
        if sel: plan["beats"] = [b for b in plan["beats"] if b["shot"] in sel]
        rep = place_beats(plan); print(json.dumps([{k: r.get(k) for k in ("shot", "words", "named", "missing")} for r in rep], indent=0)); shots = []
    if "--framefill" in a:
        import csv
        sel = a[a.index("--only") + 1].split(",") if "--only" in a else None
        if sel: plan["beats"] = [b for b in plan["beats"] if b["shot"] in sel]
        rows = framefill_rows(plan)
        with open(os.path.join(out, "beats_ours.csv"), "w", newline="") as fh_:
            w_ = csv.DictWriter(fh_, fieldnames=list(rows[0])); w_.writeheader(); w_.writerows(rows)
        for r in rows: print(r)
        shots = []
    for s in plan["shots"]:
        if s["shot"] not in shots or not s.get("frame_spec"): continue
        fs = s["frame_spec"]; cam = bpy.data.objects.get(s["cam"]) or _sc().camera
        hero = plan.get("subjects", {}).get(fs.get("hero"), fs.get("hero"))
        f = s["f0"] + int((s["f1"] - s["f0"]) * fs.get("at", 0.3))
        before = measure(cam, hero, f) if hero in bpy.data.objects else measure(cam, None, f)
        r = {"shot": s["shot"], "cam": cam.name, "before": before}
        if "--apply" in a and hero in bpy.data.objects:
            r["after"] = place(cam, hero, fs, f)
            if fs.get("fg"): r["fg"] = foreground(cam, f, hero); r["after"] = measure(cam, hero, f)
        rep.append(r); print(json.dumps(r))
        if "--render" in a:
            sc = _sc(); sc.camera = cam; sc.frame_set(f); sc.render.resolution_percentage = 25
            sc.cycles.samples = 8; sc.render.image_settings.file_format = "JPEG"
            sc.render.filepath = os.path.join(out, s["shot"] + ("_after" if "--apply" in a else "_before") + ".jpg")
            bpy.ops.render.render(write_still=True)
    json.dump(rep, open(os.path.join(out, "rickframe.json"), "w"), indent=1)
    if "--apply" in a: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "rickframe_applied.blend"))
