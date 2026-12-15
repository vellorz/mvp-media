"""S225 fgdress.py: near-band, edge-cropped foreground dressing on ANY built blend (Codex T113 sec 3).

Why: Codex T113 measured Rick #34/#35 vs our v8: Rick shots carry one near-band object (0.20-0.70 x actor distance)
cropped by a lower frame edge, covering 5-15 % of the frame; our S04 shows bare paving in front of the actor.
This places ONE unlettered prop group per shot (harbour W: iron bollard + rope coil; street D: barrel; interiors:
crate) in a lower corner so the frame edge crops it, keeps it clear of every character's head/torso/hands (+0.06
frame-width margin) and the shot's own props, and keys it visible only inside its shot.

Usage (post-pass, after rickfinish_post.py [+ harbourlift.py] [+ storyprop.py]):
  blender -b x.blend -P sets-kit/fgdress.py -- [SHOTS=S04,S07] [SETS=W] [SAVE=y.blend]
Args: FGBAND=0.20,0.70 (x actor distance); FGCOV=0.05,0.15 (frame-area target); FGMIN=0.9 (m from camera);
      FGOFF=S06 skip; FGDEBUG=1. Default SETS=W (harbour, the Codex priority); SETS=all for every set.
Prints FGDRESS_PLACED / FGDRESS_SKIP <shot> <why> / FGDRESS_OK n. Idempotent (removes rkFG_* first).
"""
import bpy, sys, os, math, json, re
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c

ARGS = dict(a.split("=", 1) for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in a)
def E(k, d=""): return ARGS.get(k, os.environ.get(k, d))
BAND = tuple(map(float, E("FGBAND", "0.45,0.80").split(",")))   # v2: readers reject DOF-blurred near props (S227)
COV = tuple(map(float, E("FGCOV", "0.05,0.15").split(",")))
FGMIN = float(E("FGMIN", "1.6")); SUPRE = __import__("re").compile(E("FGSUPPORT", "quay|ground|floor|street|road|pav|cobble|plank|walk|snow"), 2); DEBUG = E("FGDEBUG", "0") == "1"; MARGIN = 0.06
PROT = float(E("FGPROT", "0.38"))
sc = bpy.context.scene

def mat(name, rgb, rough=0.6, metal=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    return m
def grimy(name, c1, c2, scale=14):
    """Two-tone noise paint so the prop is not one flat colour (S197 reader tell)."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 6
    L.new(tc.outputs["Object"], nz.inputs["Vector"]); cr = N.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[1].position = .7
    cr.color_ramp.elements[0].color = (*c2, 1); cr.color_ramp.elements[1].color = (*c1, 1)
    L.new(nz.outputs["Fac"], cr.inputs["Fac"]); L.new(cr.outputs["Color"], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.75
    return m
def _own(o, col, root, parts):
    for c in o.users_collection: c.objects.unlink(o)
    col.objects.link(o); o.parent = root; parts.append(o)

def build(kind, col, letter="?"):
    """Local frame, base at origin. Returns root, radius, height."""
    root = bpy.data.objects.new("rkFG_root", None); col.objects.link(root); parts = []
    if kind == "bollard":
        iron = grimy("rkFG_iron3", (.07, .15, .12), (.11, .08, .05), 5)   # v2: painted green-black iron with rust patches (v1 flat grey read "clay")
        bpy.ops.mesh.primitive_cylinder_add(radius=.17, depth=.38, location=(0, 0, .19), vertices=32); b = bpy.context.object
        b.data.materials.append(iron); bv = b.modifiers.new("bv", "BEVEL"); bv.width = .02; bv.segments = 3; _own(b, col, root, parts)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.22, location=(0, 0, .40), segments=32, ring_count=16); c = bpy.context.object
        c.scale = (1, 1, .45); c.data.materials.append(iron); bpy.ops.object.shade_smooth(); _own(c, col, root, parts)
        bpy.ops.mesh.primitive_cylinder_add(radius=.21, depth=.06, location=(0, 0, .03), vertices=32); _own(bpy.context.object, col, root, parts); bpy.context.object.data.materials.append(iron)
        rope = grimy("rkFG_rope", (.70, .52, .28), (.42, .28, .13), 40)
        for k in range(4):   # coil on the quay beside the bollard
            bpy.ops.mesh.primitive_torus_add(major_radius=.30 - .035 * k, minor_radius=.028, location=(.48, .05, .03 + .05 * k), major_segments=48, minor_segments=10)
            t = bpy.context.object; t.data.materials.append(rope); bpy.ops.object.shade_smooth(); _own(t, col, root, parts)
        bpy.ops.mesh.primitive_torus_add(major_radius=.20, minor_radius=.026, location=(0, 0, .30), major_segments=40, minor_segments=10)   # loop round the bollard
        t = bpy.context.object; t.rotation_euler.x = .25; t.data.materials.append(rope); bpy.ops.object.shade_smooth(); _own(t, col, root, parts)
        return root, parts, .80, .50
    if kind == "barrel":
        bpy.ops.mesh.primitive_cylinder_add(radius=.30, depth=.80, location=(0, 0, .40), vertices=40); b = bpy.context.object
        b.data.materials.append(grimy("rkFG_staves", (.42, .27, .13), (.25, .15, .07), 25)); _own(b, col, root, parts)
        for hz in (.08, .72):
            bpy.ops.mesh.primitive_torus_add(major_radius=.305, minor_radius=.012, location=(0, 0, hz)); bpy.context.object.data.materials.append(mat("rkFG_hoop", (.05, .05, .055), .5, .5)); _own(bpy.context.object, col, root, parts)
        return root, parts, .32, .82
    # S236 slatted wooden crate (v1 plain box read as a cork/cheese block): dark inner box, 3 boards per side, corner posts,
    # and a stack of paper reams + twine on top in the print shop (FGTOP=paper), else a rope coil.
    W_, D_, H_ = .66, .48, .44; wd = grimy("rkFG_board", (.50, .32, .16), (.30, .18, .08), 18); dk = mat("rkFG_dark", (.06, .04, .03), .9)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, H_ / 2)); b = bpy.context.object; b.scale = (W_ - .03, D_ - .03, H_ - .02); b.data.materials.append(dk); _own(b, col, root, parts)
    for k in range(3):
        z = .07 + k * .145
        for (sx, sy, lx, ly) in ((W_, .02, 0, -D_ / 2), (W_, .02, 0, D_ / 2), (.02, D_, -W_ / 2, 0), (.02, D_, W_ / 2, 0)):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(lx, ly, z)); o = bpy.context.object; o.scale = (sx, sy, .12); o.data.materials.append(wd)
            bv = o.modifiers.new("bv", "BEVEL"); bv.width = .008; _own(o, col, root, parts)
    for cx in (-1, 1):
        for cy in (-1, 1):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(cx * (W_ / 2 - .02), cy * (D_ / 2 - .02), H_ / 2)); o = bpy.context.object; o.scale = (.05, .05, H_)
            o.data.materials.append(grimy("rkFG_post", (.36, .22, .10), (.22, .13, .06), 18)); _own(o, col, root, parts)
    if E("FGTOP", "paper" if letter == "G" else "none") == "paper":
        for k, (c, rz) in enumerate((((.86, .83, .74), .05), ((.80, .74, .60), -.12), ((.90, .88, .82), .18))):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(.02 * k - .02, 0, H_ + .045 + .09 * k)); o = bpy.context.object; o.scale = (.42, .30, .085); o.rotation_euler.z = rz
            o.data.materials.append(mat("rkFG_ream%d" % k, c, .8)); bv = o.modifiers.new("bv", "BEVEL"); bv.width = .006; _own(o, col, root, parts)
            bpy.ops.mesh.primitive_cube_add(size=1, location=(.02 * k - .02, 0, H_ + .045 + .09 * k)); t = bpy.context.object; t.scale = (.012, .31, .088); t.rotation_euler.z = rz
            t.data.materials.append(mat("rkFG_twine", (.55, .40, .22), .9)); _own(t, col, root, parts)
    return root, parts, .42, .46 + (.27 if E("FGTOP", "paper" if letter == "G" else "none") == "paper" else 0)

def shot_frames(f0, f1, n=6):
    """Codex T136: sample the whole keyed interval incl. both dissolve edges (old version trimmed 6 f and broke short shots)."""
    # S237: the outer 6 f are the cross-dissolve (other shot dominant); judge from f0+3/f1-3 so the reader-winning
    # placements stay legal, and clamp so short shots never sample outside themselves (Codex T136 table).
    a, b = (f0 + 3, f1 - 3) if f1 - f0 > 12 else (f0, f1)
    n = max(2, n); return sorted({int(round(a + (b - a) * i / (n - 1))) for i in range(n)})
def chars(shot):
    return [o for o in bpy.data.objects if o.type == "EMPTY" and o.name.startswith(shot + "_") and not o.name.endswith("_SHW") and "_fl" not in o.name
            and (o.parent is None or not o.parent.name.startswith(shot + "_"))]
def sbox(cam, objs):
    xs, ys = [], []
    for o in objs:
        if o.type != "MESH" or o.hide_render or "shadow" in o.name.lower() or o.name.endswith("_SHW") or o.name.startswith("CS_"): continue
        for c in o.bound_box:
            v = w2c(sc, cam, o.matrix_world @ Vector(c))
            if v.z > 0: xs.append(v.x); ys.append(v.y)
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None
def _skip(o, dg):
    """Codex T136: other shots' cards, shadow planes, our own dressing and render-hidden objects never stop a probe ray."""
    if o is None: return True
    n = o.name
    if n.startswith(("CS_", "rkFG_", "rkSP_")) or n.endswith("_SHW") or "shadow" in n.lower() or re.match(r"^S\d\d_", n): return True
    k = o.parent
    while k is not None:
        if re.match(r"^S\d\d_", k.name): return True
        k = k.parent
    try: return o.original.hide_render if hasattr(o, "original") else o.hide_render
    except Exception: return False
def cast(dg, org, d, tries=8):
    for _ in range(tries):
        hit, loc, n, idx, o, m = sc.ray_cast(dg, org, d)
        if not hit: return False, None, None, None
        oo = o.original if hasattr(o, "original") else o
        if not _skip(oo, dg): return True, loc, n, oo
        org = loc + d * 0.01
    return False, None, None, None
def set_letter(cam):
    dg = bpy.context.evaluated_depsgraph_get(); cnt = {}; M = cam.matrix_world
    tr, br, bl, tl = [M @ p for p in cam.data.view_frame(scene=sc)]
    for i in range(7):
        for j in range(7):
            p = bl + (br - bl) * (0.1 + 0.8 * i / 6) + (tl - bl) * (0.05 + 0.6 * j / 6)
            hit, loc, n, o = cast(dg, M.translation, (p - M.translation).normalized())
            if hit and o and o.name[:1].isupper() and not o.name.startswith("CS_"): cnt[o.name[0]] = cnt.get(o.name[0], 0) + 1
    return max(cnt, key=cnt.get) if cnt else "?"
def clipped_area(b):
    x0, y0, x1, y1 = max(b[0], 0), max(b[1], 0), min(b[2], 1), min(b[3], 1)
    return max(0, x1 - x0) * max(0, y1 - y0)

def check(parts, cam, frames, crs, obs, f_mid):
    """'' if OK. Prop must be edge-cropped (bbox crosses a side or bottom edge), cover COV of the frame at f_mid, and on
    every frame stay clear of each character's protected box (whole body above the lower-leg quarter, + MARGIN) and props."""
    cov = 0
    for f in frames:
        sc.frame_set(f); bpy.context.view_layer.update()
        b = sbox(cam, parts)
        if not b or clipped_area(b) <= 0: continue
        if f == f_mid:
            cov = clipped_area(b)
            if not (b[0] < 0 or b[2] > 1 or b[1] < 0): return "not_edge_cropped"
            ba = max(1e-6, (b[2] - b[0]) * (b[3] - b[1]))
            if clipped_area(b) / ba < float(E("FGVIS", "0.6")): return "mostly_off_frame %.2f" % (clipped_area(b) / ba)   # readers want it readable (S226/S237)
        for c in crs:
            cb = sbox(cam, [k for k in c.children_recursive])
            if not cb: continue
            legs = cb[1] + PROT * (cb[3] - cb[1])   # protect face, torso, hands (hands hang at ~0.45 of height)
            if not (b[2] < cb[0] - MARGIN or b[0] > cb[2] + MARGIN or b[3] < legs - MARGIN or b[1] > cb[3] + MARGIN): return "protect %s f%d" % (c.name, f)
        for o in obs:
            ob = sbox(cam, [o])
            if ob and not (b[2] < ob[0] - MARGIN or b[0] > ob[2] + MARGIN or b[3] < ob[1] - MARGIN or b[1] > ob[3] + MARGIN): return "prop %s f%d" % (o.name, f)
    if not (COV[0] <= cov <= COV[1]): return "coverage %.3f" % cov
    return ""

def key_visible(objs, f0, f1):
    for o in objs:
        for fr, hid in ((sc.frame_start - 1, True), (f0, False), (f1 + 1, True)):
            o.hide_render = hid; o.keyframe_insert("hide_render", frame=fr)
        fc = o.animation_data.action.fcurves.find("hide_render")
        for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

def main():
    _w = [x for x in E("SHOTS", "").split(",") if x]
    for o in [o for o in bpy.data.objects if o.name.startswith("rkFG_") and (not _w or any(o.name.startswith("rkFG_%s_" % x) for x in _w) or o.name.startswith("rkFG_root"))]: bpy.data.objects.remove(o, do_unlink=True)
    col = bpy.data.collections.get("rkFG") or bpy.data.collections.new("rkFG")
    if col.name not in sc.collection.children: sc.collection.children.link(col)
    shots = json.loads(sc.get("shots", "{}")); want = [s for s in E("SHOTS", "").split(",") if s]
    off = set(s for s in E("FGOFF", "").split(",") if s); sets = E("SETS", "WG")   # S236: print shop (G) slatted crate + paper reams won 4/4
    dg = bpy.context.evaluated_depsgraph_get(); ok = 0; keep = sc.frame_current
    for shot, (f0, f1) in sorted(shots.items()):
        if (want and shot not in want) or shot in off: continue
        cam = bpy.data.objects.get("cam_" + shot)
        if not cam: continue
        mid = (f0 + f1) // 2; sc.frame_set(mid); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()   # Codex T136: depsgraph at the query frame
        letter = set_letter(cam)
        if sets != "all" and letter not in sets: continue
        crs = chars(shot)
        if not crs: print("FGDRESS_SKIP", shot, "no_characters"); continue
        org = cam.matrix_world.translation
        inview = [c for c in crs if (lambda v: v.z > 0 and -0.05 < v.x < 1.05)(w2c(sc, cam, c.matrix_world.translation))] or crs
        ad = min((c.matrix_world.translation - org).xy.length for c in inview)   # nearest ON-SCREEN actor
        kind = E("FGKIND_" + shot, {"W": "bollard", "D": "barrel"}.get(letter, "crate"))
        obs = [o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith(shot + "_") and not o.name.endswith("_SHW") and "_fl" not in o.name
               and not any(o in c.children_recursive for c in crs)] + [o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith("rkSP_" + shot)]   # keep clear of storyprop's lettered prop
        M = cam.matrix_world; tr, br, bl, tl = [M @ p for p in cam.data.view_frame(scene=sc)]
        cands = []
        for v in (0.06, 0.12, 0.02, 0.18, 0.25):
            for u in (0.04, 0.96, 0.10, 0.90, 0.16, 0.84):
                p = bl + (br - bl) * u + (tl - bl) * v
                hit, loc, n, o = cast(dg, org, (p - org).normalized())
                if not hit or n.z < 0.7 or not o or not SUPRE.search(o.name): continue   # v2: only real set ground (not a ship deck by the water)
                d = (loc - org).xy.length
                if BAND[0] * ad <= d <= BAND[1] * ad and d >= FGMIN: cands.append((abs(d - 0.62 * ad), u, v, loc.copy(), d))
        cands.sort(key=lambda c: c[0])
        if getattr(cam.data, "dof", None) and cam.data.dof.use_dof:   # keep the prop inside the in-focus range (sharp like Rick's cones/carts)
            fd = cam.data.dof.focus_distance if not cam.data.dof.focus_object else (cam.data.dof.focus_object.matrix_world.translation - org).length
            cands = [c for c in cands if c[4] >= float(E("FGFOCUS", "0.55")) * fd]
        if not cands: print("FGDRESS_SKIP", shot, "no_floor_in_band actor %.1fm set %s" % (ad, letter)); continue
        root, parts, rad, hgt = build(kind, col, letter); frames = sorted(set(shot_frames(f0, f1)) | {mid}); placed = None; last = ""
        for _, u, v, loc, d in cands:
            # push the prop outward by ~half its radius so the frame edge crops it
            cr = (cam.matrix_world.to_3x3() @ Vector((1, 0, 0))); cr.z = 0; cr.normalize()
            side = cr * (-1 if u < .5 else 1)   # Codex T136: push OUTWARD (left corner -> camera-left)
            for push in (0.0, 0.3):
                for k in (1.0, 1.25, 0.8, 1.5):
                    root.location = loc + side * (push * rad * k); root.rotation_euler.z = math.atan2(org.x - loc.x, loc.y - org.y) + (0.6 if u < .5 else -0.6)
                    root.scale = (k, k, k); sc.frame_set(mid); bpy.context.view_layer.update()
                    why = check(parts, cam, frames, crs, obs, mid)
                    if DEBUG: print("FGDRESS_CAND", shot, u, v, round(d, 2), push, k, why or "OK")
                    if not why: placed = (u, v, d, push, k); break
                    last = why
                if placed: break
            if placed: break
        if not placed:
            for o in [root] + parts: bpy.data.objects.remove(o, do_unlink=True)
            print("FGDRESS_SKIP", shot, "no_clear_spot", last, "actor %.1fm" % ad); continue
        key_visible([root] + parts, f0, f1)
        for o in [root] + parts: o.name = "rkFG_%s_%s" % (shot, o.name.replace("rkFG_", "").split(".")[0])
        sc.frame_set(mid); bpy.context.view_layer.update(); cov = clipped_area(sbox(cam, parts))
        ok += 1; print("FGDRESS_PLACED", shot, "set", letter, kind, "u %.2f v %.2f dist %.2fm (actor %.2fm) push %.1f scale %.2f cover %.3f" % (*placed[:2], placed[2], ad, placed[3], placed[4], cov))
    sc.frame_set(keep); print("FGDRESS_OK", ok)
    if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))

main()
