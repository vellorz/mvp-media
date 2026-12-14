"""S200 storyprop.py: automatic near-foreground lettered story prop, one per shot, on ANY built blend.

Why: strict blind tests (FINDINGS S194-S197) show one lettered prop 1-3 m from camera in the lower third, letters
facing the camera, lifts every set from ~1/3 to 2/3 fooled. The presets place it by hand; this does it per shot.

Usage (post-pass, after rickfinish_post.py):
  blender -b x.blend -P sets-kit/storyprop.py -- [MODE=day|night|interior] [SAVE=y.blend] [SHOTS=S04,S11]
Env/args: SPOFF=S06,S12 skip shots; SPKIND_<shot>=barrel|crate|box; SPTEXT_<shot>=WORD; SPDIST=1.0,3.5 (m);
          SPSAMPLES=8 frames checked per shot; SPDEBUG=1 prints every rejected candidate.
Reads scene['shots'] (JSON {shot: [f0, f1]}) + cam_<shot>. Characters = top EMPTY objects named <shot>_<role>
(not *_SHW); obstacles = every mesh under them plus <shot>_* meshes. Set = majority first letter of what the
camera sees (W harbour, D street, G print shop, N living room, B bookshop); the prop/word follows the set.
Prints STORYPROP_OK <n placed> and STORYPROP_SKIP <shot> <reason>. Idempotent: removes earlier rkSP_* objects.
Every prop is hide_render-keyed so it only renders inside its own shot.
"""
import bpy, sys, os, math, json, random
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c

ARGS = dict(a.split("=", 1) for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in a)
def E(k, d=""): return ARGS.get(k, os.environ.get(k, d))
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "art", "fonts", "DejaVuSans-Bold.ttf")
MODE = E("MODE", "day")
KIND = {"W": ("crate", "FISKUR"), "D": ("barrel", "SALT" if MODE == "night" else "SÍLD"), "G": ("crate", "PAPPÍR"),
        "N": ("box", "SKRAUT"), "B": ("crate", "BÆKUR")}
DEFAULT = ("crate", "VÖRUR")
DMIN, DMAX = map(float, E("SPDIST", "1.0,4.5").split(","))
NS = int(E("SPSAMPLES", "8")); DEBUG = E("SPDEBUG", "0") == "1"
sc = bpy.context.scene

# ---------------- materials ----------------
def mat(name, rgb, rough=0.6, metal=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    return m
def wood(name, c1, c2):
    """Board-striped wood (noise + wave bands) so the prop is not a flat-colour block (reader tell S197)."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); wv = N.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 3.0; wv.inputs["Distortion"].default_value = 6
    L.new(tc.outputs["Object"], wv.inputs["Vector"]); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 40; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs["Fac"].default_value = 0.35; L.new(wv.outputs["Color"], mx.inputs["Color1"]); L.new(nz.outputs["Color"], mx.inputs["Color2"])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*c2, 1); cr.color_ramp.elements[1].color = (*c1, 1); L.new(mx.outputs["Color"], cr.inputs["Fac"])
    L.new(cr.outputs["Color"], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.7
    return m

# ---------------- prop builders (local frame: base at origin, lettered face toward -Y) ----------------
def _link(o, col):
    for c in o.users_collection: c.objects.unlink(o)
    col.objects.link(o)
def _text(word, loc, size, m, col, maxw):
    cu = bpy.data.curves.new("rkSP_txt", "FONT"); cu.body = word; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.size = size
    try: cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    except Exception: pass
    o = bpy.data.objects.new("rkSP_text", cu); col.objects.link(o); o.location = loc; o.rotation_euler = (math.radians(90), 0, 0)
    cu.materials.append(m); o.visible_shadow = False
    bpy.context.view_layer.update(); w = o.dimensions.x
    if w > maxw: cu.size = size * maxw / w
    return o
def build(kind, word, col):
    """Returns (root empty, face centre local, face half extents (w, h) local, footprint radius, height)."""
    root = bpy.data.objects.new("rkSP_root", None); col.objects.link(root)
    parts = []
    if kind == "barrel":
        h, r = (0.5, 0.26) if MODE == "night" else (0.78, 0.30)
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=(0, 0, h / 2), vertices=40); b = bpy.context.object
        b.data.materials.append(wood("rkSP_wood", (.40, .26, .13), (.26, .16, .08))); bv = b.modifiers.new("bv", "BEVEL"); bv.width = 0.02; parts.append(b)
        for hz in (0.1 * h, 0.9 * h):
            bpy.ops.mesh.primitive_torus_add(major_radius=r + 0.004, minor_radius=0.012, location=(0, 0, hz)); bpy.context.object.data.materials.append(mat("rkSP_hoop", (.05, .05, .055), .5, .5)); parts.append(bpy.context.object)
        t = _text(word, (0, -(r + 0.006), 0.53 * h), 0.13, mat("rkSP_ink_red", (.55, .06, .04), .8), col, 0.34); parts.append(t)
        face, ext, foot, hh = (0, -r, 0.53 * h), (0.17, 0.08), r, h
    else:
        w, d, h = (0.56, 0.38, 0.30) if kind == "box" else (0.62, 0.44, 0.38)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, h / 2)); b = bpy.context.object; b.scale = (w, d, h); bpy.ops.object.transform_apply(scale=True)
        b.data.materials.append(wood("rkSP_crate", (.46, .30, .15), (.34, .21, .10))); bv = b.modifiers.new("bv", "BEVEL"); bv.width = 0.012; parts.append(b)
        if kind == "box":
            for i, (ox, oy, c) in enumerate(((-0.14, .02, (.6, .03, .03)), (0, -.04, (.75, .55, .08)), (.14, .03, (.05, .30, .12)), (-.04, .08, (.55, .55, .6)))):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(ox, oy, h + 0.01)); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(mat("rkSP_bauble%d" % i, c, .15, .9)); parts.append(bpy.context.object)
            ink = mat("rkSP_ink_red", (.45, .04, .03), .8)
        elif word.startswith("FISK") or word == "SÍLD":   # fish crate: silver fish on crushed ice, not paper
            bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, h - 0.02)); o = bpy.context.object; o.scale = (w * 0.9, d * 0.85, 0.06); o.data.materials.append(mat("rkSP_ice", (.82, .88, .92), .35)); parts.append(o)
            for k in range(5):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(-0.2 + 0.1 * k, (-1) ** k * 0.05, h + 0.03)); o = bpy.context.object
                o.scale = (0.6, 2.6, 0.45); o.rotation_euler.z = 0.3 * (-1) ** k; bpy.ops.object.shade_smooth(); o.data.materials.append(mat("rkSP_fish", (.55, .60, .66), .25, .7)); parts.append(o)
            ink = mat("rkSP_ink", (.05, .05, .06), .8)
        else:
            for k, (ox, c) in enumerate(((-0.05, (.80, .76, .66)), (0.02, (.70, .62, .48)))):
                bpy.ops.mesh.primitive_cube_add(size=1, location=(ox, 0.02, h + 0.05 + 0.09 * k)); o = bpy.context.object; o.scale = (0.42 - 0.02 * k, 0.30, 0.09); o.rotation_euler.z = 0.12 - 0.2 * k
                o.data.materials.append(mat("rkSP_ream%d" % k, c, .7)); parts.append(o)
            ink = mat("rkSP_ink", (.05, .05, .06), .8)
        t = _text(word, (0, -(d / 2 + 0.004), h / 2), 0.11, ink, col, w * 0.78); parts.append(t)
        face, ext, foot, hh = (0, -d / 2, h / 2), (w * 0.4, 0.07), math.hypot(w, d) / 2, h + 0.2
    for p in parts:
        _link(p, col); p.parent = root; p.name = "rkSP_" + p.name.split(".")[0]
    return root, Vector(face), ext, foot, hh

# ---------------- scene helpers ----------------
def shot_frames(f0, f1):
    f0, f1 = f0 + 6, f1 - 6   # shots overlap 6 f for the dissolve: judge the shot's own frames
    n = max(2, NS); return sorted({int(round(f0 + (f1 - f0) * i / (n - 1))) for i in range(n)})
def chars(shot):
    return [o for o in bpy.data.objects if o.type == "EMPTY" and o.name.startswith(shot + "_") and not o.name.endswith("_SHW") and "_fl" not in o.name
            and (o.parent is None or not o.parent.name.startswith(shot + "_"))]
def obstacle_meshes(shot):
    out = []
    for o in bpy.data.objects:
        if o.type != "MESH" or not o.name.startswith(shot + "_") or "_fl" in o.name or o.name.endswith("_SHW"): continue
        out.append(o)
    return out
def screen_box(cam, objs):
    xs, ys = [], []
    for o in objs:
        if o.hide_render or "shadow" in o.name.lower() or o.name.endswith("_SHW") or o.name.startswith("CS_"): continue
        for c in o.bound_box:
            v = w2c(sc, cam, o.matrix_world @ Vector(c))
            if v.z > 0: xs.append(v.x); ys.append(v.y)
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None
def set_letter(cam):
    dg = bpy.context.evaluated_depsgraph_get(); cnt = {}
    M = cam.matrix_world; fr = [M @ p for p in cam.data.view_frame(scene=sc)]; tr, br, bl, tl = fr
    for i in range(7):
        for j in range(7):
            p = bl + (br - bl) * (0.1 + 0.8 * i / 6) + (tl - bl) * (0.05 + 0.6 * j / 6)
            hit, loc, n, idx, o, _ = sc.ray_cast(dg, M.translation, (p - M.translation).normalized())
            if hit and o and not o.name.startswith("S") and o.name[:1].isupper(): cnt[o.name[0]] = cnt.get(o.name[0], 0) + 1
    return max(cnt, key=cnt.get) if cnt else "?"
def floor_candidates(cam):
    dg = bpy.context.evaluated_depsgraph_get(); M = cam.matrix_world; out = []
    tr, br, bl, tl = [M @ p for p in cam.data.view_frame(scene=sc)]
    for v in (0.12, 0.18, 0.08, 0.24, 0.05, 0.30, 0.36):
        for u in (0.22, 0.78, 0.30, 0.70, 0.15, 0.85, 0.08, 0.92, 0.40, 0.60, 0.50):
            p = bl + (br - bl) * u + (tl - bl) * v
            hit, loc, n, idx, o, _ = sc.ray_cast(dg, M.translation, (p - M.translation).normalized())
            if not hit or n.z < 0.75 or loc.z > M.translation.z - 0.4: continue
            dh = math.hypot(loc.x - M.translation.x, loc.y - M.translation.y)
            if DMIN <= dh <= DMAX and not (o and o.name.startswith("rkSP_")): out.append((u, v, loc.copy()))
    return out

def check(root, face_w, ext, foot, hh, shot, cam, frames, crs, obs):
    """Letters complete in frame on >= SPINFRAC of the sample frames (a pan may carry the prop out, like a real set);
    on every frame where the prop is on screen it must be clear of character boxes/roots and its face unoccluded."""
    inside = 0
    for f in frames:
        sc.frame_set(f); bpy.context.view_layer.update()
        mw = root.matrix_world
        fc = [mw @ (face_w + Vector((sx * ext[0], 0, sz * ext[1]))) for sx in (-1, 1) for sz in (-1, 1)]
        pv = [w2c(sc, cam, p) for p in fc]
        full = all(v.z > 0 and 0.04 < v.x < 0.96 and 0.03 < v.y < 0.97 for v in pv); inside += full
        body = [mw @ Vector((sx * foot, sy * foot, z)) for sx in (-1, 1) for sy in (-1, 1) for z in (0, hh)]
        bv = [w2c(sc, cam, p) for p in body]
        if all(v.z <= 0 for v in bv): continue
        bx = (min(v.x for v in bv), min(v.y for v in bv), max(v.x for v in bv), max(v.y for v in bv))
        if bx[2] < 0 or bx[0] > 1 or bx[1] > 1: continue   # off screen this frame
        if any(0 < v.x < 1 for v in pv) and not full and any(v.z > 0 and 0.0 < v.y < 1 and abs(v.x - 0.5) < 0.5 for v in pv) and f == frames[len(frames) // 2]:
            return "letters_cut_mid f%d" % f
        org = cam.matrix_world.translation; pd = (mw.translation - org).xy.length
        for c in crs:
            if (c.matrix_world.translation - mw.translation).xy.length < foot + 0.30: return "near_root %s f%d" % (c.name, f)
            if pd > (c.matrix_world.translation - org).xy.length + foot + 0.2: continue   # prop stands BEHIND this character: layering is fine, the occlusion ray guards the letters
            kids = [k for k in c.children_recursive if k.type == "MESH"]
            sb = screen_box(cam, kids)
            if sb:
                legs = sb[1] + float(E("SPLEGS", "0.25")) * (sb[3] - sb[1])   # a prop may cover the lower legs only (head/torso/arms stay clear)
                if not (bx[2] < sb[0] - 0.01 or bx[0] > sb[2] + 0.01 or bx[3] < sb[1] - 0.01 or bx[1] > sb[3] + 0.01) and bx[3] > legs:
                    return "overlaps_char %s f%d" % (c.name, f)
        for o in obs:
            if (o.matrix_world.translation - mw.translation).xy.length < foot + 0.25 and not o.hide_render: return "near_obstacle %s f%d" % (o.name, f)
        if full:
            dg = bpy.context.evaluated_depsgraph_get(); ctr = mw @ face_w; org = cam.matrix_world.translation
            hit, loc, n, idx, o, _ = sc.ray_cast(dg, org, (ctr - org).normalized(), distance=(ctr - org).length + 0.05)
            if hit and o and not o.name.startswith("rkSP_"): return "occluded_by %s f%d" % (o.name, f)
    if inside < float(E("SPINFRAC", "0.6")) * len(frames): return "letters_in_frame_only %d/%d" % (inside, len(frames))
    return ""

def key_visible(objs, f0, f1):
    for o in objs:
        for fr, hid in ((sc.frame_start - 1, True), (f0, False), (f1 + 1, True)):
            o.hide_render = hid; o.hide_viewport = False; o.keyframe_insert("hide_render", frame=fr)
        fc = o.animation_data.action.fcurves.find("hide_render") if o.animation_data and o.animation_data.action else None
        if fc:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

def main():
    for o in [o for o in bpy.data.objects if o.name.startswith("rkSP_")]: bpy.data.objects.remove(o, do_unlink=True)
    col = bpy.data.collections.get("rkSP") or bpy.data.collections.new("rkSP")
    if col.name not in sc.collection.children: sc.collection.children.link(col)
    shots = json.loads(sc.get("shots", "{}")); want = [s for s in E("SHOTS", "").split(",") if s]; off = set(s for s in E("SPOFF", "").split(",") if s)
    ok = 0; f_keep = sc.frame_current
    for shot, (f0, f1) in sorted(shots.items()):
        if (want and shot not in want) or shot in off: continue
        cam = bpy.data.objects.get("cam_" + shot)
        if not cam: continue
        mid = (f0 + f1) // 2; sc.frame_set(mid); bpy.context.view_layer.update()
        crs = chars(shot)
        if not crs: print("STORYPROP_SKIP", shot, "no_characters_here"); continue
        letter = set_letter(cam); kind, word = KIND.get(letter, DEFAULT)
        if letter not in KIND:   # unknown set: vary the word per shot so one video does not repeat VÖRUR (all short, Í/Ö safe)
            word = ("VÖRUR", "KAFFI", "EPLI", "KOL", "SALT", "TE", "SÍLD")[sum(map(ord, shot)) % 7]
        kind = E("SPKIND_" + shot, kind); word = E("SPTEXT_" + shot, word)
        cands = []
        for fq in (mid, f0 + (f1 - f0) // 4, f0 + 3 * (f1 - f0) // 4):
            sc.frame_set(fq); bpy.context.view_layer.update(); cands += floor_candidates(cam)
        if not cands: print("STORYPROP_SKIP", shot, "no_floor_1-3m_in_lower_third set", letter); continue
        obs = obstacle_meshes(shot); frames = shot_frames(f0, f1); placed = None; last = ""
        root, face, ext, foot, hh = build(kind, word, col)
        for (u, v, loc) in cands:
            sc.frame_set(mid); c = cam.matrix_world.translation
            root.location = loc; root.rotation_euler = (0, 0, math.atan2(c.x - loc.x, loc.y - c.y)); root.scale = (1, 1, 1)
            bpy.context.view_layer.update(); mw = root.matrix_world
            a, b = w2c(sc, cam, mw @ Vector((-0.5, 0, 0))), w2c(sc, cam, mw @ Vector((0.5, 0, 0)))
            spm = abs(b.x - a.x)   # frame widths per metre at this spot
            k = max(0.5, min(1.0, float(E("SPWIDTH", "0.26")) / max(spm * 2 * foot, 1e-3))); root.scale = (k, k, k)
            why = check(root, face, ext, foot, hh, shot, cam, frames, crs, obs)
            if DEBUG: print("STORYPROP_CAND", shot, round(u, 2), round(v, 2), why or "OK")
            if not why: placed = (u, v, loc); break
            last = why
        if not placed:
            for o in [root] + list(root.children_recursive): bpy.data.objects.remove(o, do_unlink=True)
            print("STORYPROP_SKIP", shot, "no_clear_spot", last, "set", letter); continue
        key_visible([root] + list(root.children_recursive), f0, f1)
        for o in [root] + list(root.children_recursive): o.name = "rkSP_%s_%s" % (shot, o.name.replace("rkSP_", "").split(".")[0])
        ok += 1; print("STORYPROP_PLACED", shot, "set", letter, kind, word, "at", tuple(round(x, 2) for x in placed[2]), "screen", round(placed[0], 2), round(placed[1], 2))
    sc.frame_set(f_keep)
    print("STORYPROP_OK", ok)
    if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))

main()
