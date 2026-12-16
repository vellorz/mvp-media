"""S254 v4sets: owner review Dec 16 20:42Z, set notes for Reykjavik v4 (drop-in, headless, idempotent, saves only with SAVE=).
  blender -b rvk7r_day_v3.blend      -P sets-kit/v4sets.py -- [SAVE=out.blend]      (13 s: floating FISKUR crate, S07)
  blender -b rvk7r_interior_v3.blend -P sets-kit/v4sets.py -- [SAVE=out.blend]      (46 s: interiors too bright, S21 lamp)
  blender -b rvk7n_nightx_v3.blend   -P sets-kit/v4sets.py -- [SAVE=out.blend]      (S27 poster glow, night lamps near camera)
Run AFTER everything else, before the gates.
A) SUPPORT CHECK (V4SUP=1): every storyprop group rkSP_<shot>_* is ray-tested straight down from its lowest point on every 4th
   frame of its shot. A gap > V4GAP (0.08 m) to set geometry = floating (S07: the FISKUR crate hung 2.2 m over the water beside the
   hull after the v3 reframing). Floating groups are switched off for good (hide_render True, hide keys removed). V4DROP=1 instead
   drops the group onto the support when the gap is < 0.6 m.
B) BRIGHTNESS (V4INT=1): per shot V4ROOM "SHOT:kind=k,..." (kinds ceil/wall/floor = camera ray-grid surfaces covering >= 4 %
   of the frame, albedo x k, shared room materials change for the whole room; near = non-character lights within V4LR 6 m of the
   camera x k; *_CHR character key lights are never touched). V4MATS "mat=k" named albedo trims (S21 white desk + reams),
   V4GLOW "mat:k" Principled emission trims (S27 payoff poster). V4LNAME "light:k" (S15 N_treekey .5).
   Measured target (gap thread LIGHT_FINDINGS, Rick #34/#35): clipped share L>.92 <= ~.10, top brighter than bottom.
C) The current frame is restored before saving: a v3 blend saved on another frame renders characters as dark ink smears.
Prints V4SETS_OK."""
import bpy, sys, re, json
from mathutils import Vector
a = dict(x.split("=", 1) for x in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in x)
E = lambda k, d: a.get(k, d)
sc = bpy.context.scene; O = bpy.data.objects
shots = json.loads(sc["shots"]) if isinstance(sc.get("shots"), str) else dict(sc["shots"])
F_ORIG = sc.frame_current   # restored before save: a saved blend left on another frame renders characters with the wrong ink state

def solid(ob):
    n = ob.name
    return not n.startswith(("rkSP_", "CS_")) and not re.match(r"^S\d\d_", n) and not n.endswith("_SHW") and "shadow" not in n.lower()

# ---------- A) storyprop support ----------
nsup = 0
if E("V4SUP", "1") == "1":
    roots = [o for o in O if re.match(r"^rkSP_(S\d\d)_root$", o.name)]
    for r in roots:
        shot = r.name.split("_")[1]
        if shot not in shots: continue
        grp = [o for o in O if o.name.startswith("rkSP_%s_" % shot)]
        meshes = [o for o in grp if o.type in ("MESH", "FONT")]
        if not meshes: continue
        f0, f1 = shots[shot]; worst = 0.0; wf = f0
        hid = {o.name: o.hide_viewport for o in grp}
        for f in range(f0, f1 + 1, 4):
            sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
            pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
            zmin = min(p.z for p in pts); cx = sum(p.x for p in pts) / len(pts); cy = sum(p.y for p in pts) / len(pts)
            best = None
            for dx, dy in ((0, 0), (.12, 0), (-.12, 0), (0, .12), (0, -.12)):
                org = Vector((cx + dx, cy + dy, zmin + 0.01)); left = 40.0
                while left > 0:
                    h, loc, n, i, ob, m = sc.ray_cast(dg, org, Vector((0, 0, -1)), distance=left)
                    if not h: break
                    if solid(ob.original):
                        g = zmin - loc.z; best = g if best is None else min(best, g); break
                    left -= (org.z - loc.z) + 0.002; org = loc - Vector((0, 0, 0.002))
            g = 99.0 if best is None else best
            if g > worst: worst, wf = g, f
        if worst <= float(E("V4GAP", "0.08")): print("V4SUP ok", shot, round(worst, 3)); continue
        if E("V4DROP", "0") == "1" and worst < 0.6:
            for o in grp:
                if o.parent is None or o.parent not in grp: o.location.z -= worst
            print("V4SUP dropped", shot, round(worst, 3)); nsup += 1; continue
        for o in grp:
            ad = o.animation_data
            if ad and ad.action:
                fc = ad.action.fcurves.find("hide_render")
                if fc: ad.action.fcurves.remove(fc)
            o.hide_render = True
        nsup += 1; print("V4SUP OFF", shot, "gap", round(worst, 2), "at f%d" % wf, [o.name for o in meshes][:3])

# ---------- B) interior light + bright planes ----------
# Measured (gap thread LIGHT_FINDINGS + our v3 stills, 272x480): clipped share L>.92 S24 .40, S10 .26 (page, intended), S21 .14,
# S16 .07, S03 .07; top-minus-bottom luma S19 -.20, S03 -.13, S16 -.12, S21 -.06 (Rick median +.16, ours should be >= +.05).
# Per shot: camera ray grid at the mid frame finds the surfaces that fill the frame; ceilings (normal z < -.7), walls and floors
# (normal z > .7, includes desk tops) covering >= V4MINSHARE (4 %) get their albedo multiplied (shared room materials: the whole
# room changes consistently). Walls/ceilings only when light (base value > .5). Lights: "near" = within V4LR of the camera.
ROOM = E("V4ROOM", "S24:wall=.5,floor=.70;S21:floor=.70,wall=.85,near=.55;S03:ceil=.40,floor=.78;S16:ceil=.40,floor=.78;"
         "S19:floor=.72;S15:ceil=.40,floor=.85;S24:near=.35;S27:near=.5;S03:near=.7;S10:near=.8;S16:near=.75")
MATTE = E("V4MATTE", "doorblue=.85")
# Rick interiors: ONE directional key, fill ~1/4 (Codex T197 / AG T202). Fill/bounce lights of the interior sets x V4FILL k
FILL = E("V4FILL", "Y,A,O,G,H,N:.5")
GLOW = E("V4GLOW", "poster:0.3")   # S27 payoff poster: Principled emission (texture-driven) x .3 so the sky/top keep their colour
MATS = E("V4MATS", "metal_office_desk=.55,reamwhite=.62,clipboard=.8,pagecream=.8")   # S21 desk top + paper reams (white, clip under the lamp)
LNAME = E("V4LNAME", "N_treekey:.5")
nl = npl = npap = 0

def _base(mt):
    if not mt or not mt.use_nodes: return None, None
    p = next((n for n in mt.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    return p, (p.inputs["Base Color"] if p else None)

def darken(mt, k):
    p, bc = _base(mt)
    if bc is None or mt.get("v4k"): return False
    if bc.is_linked:
        N, L = mt.node_tree.nodes, mt.node_tree.links; src = bc.links[0].from_socket
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.0
        mx.inputs[7].default_value = (k, k, k, 1); L.new(src, mx.inputs[6]); L.new(mx.outputs[2], bc); mx["v4"] = 1
    else:
        c = bc.default_value; bc.default_value = (c[0] * k, c[1] * k, c[2] * k, c[3])
    mt["v4k"] = k; return True

def light_val(mt):
    p, bc = _base(mt)
    if bc is None: return 0
    if bc.is_linked: return 0.6   # textured: assume mid-light, wallpaper/planks
    c = bc.default_value; return max(c[0], c[1], c[2])

FAC = {}   # light name -> factor on the stored original energy (idempotent: always from d["v4orig"])
if E("V4INT", "1") == "1":
    for spec in [x for x in ROOM.split(";") if ":" in x]:
        shot, kv = spec.split(":", 1); kv = dict(t.split("=") for t in kv.split(","))
        if shot not in shots or ("cam_" + shot) not in O: continue
        f0, f1 = shots[shot]; sc.frame_set((f0 + f1) // 2); dg = bpy.context.evaluated_depsgraph_get()
        cam = O["cam_" + shot]; mw = cam.matrix_world; org = mw.translation; fr = [mw @ v for v in cam.data.view_frame(scene=sc)]
        tally = {}; NU, NV = 12, 20
        for iu in range(NU):
            for iv in range(NV):
                u, v = (iu + .5) / NU, (iv + .5) / NV
                pt = fr[2].lerp(fr[1], u).lerp(fr[3].lerp(fr[0], u), v)
                h, loc, nrm, idx, ob, m = sc.ray_cast(dg, org, (pt - org).normalized(), distance=60)
                if not h or not solid(ob.original): continue
                ob = ob.original; slot = ob.material_slots[ob.data.polygons[idx].material_index] if ob.type == "MESH" and len(ob.material_slots) and idx < len(ob.data.polygons) else None
                mt = slot.material if slot else None
                if mt is None: continue
                kind = "ceil" if nrm.z < -.7 else "floor" if nrm.z > .7 else "wall"
                tally[(mt.name, kind)] = tally.get((mt.name, kind), 0) + 1
        for (mn, kind), cnt in sorted(tally.items(), key=lambda t: -t[1]):
            share = cnt / (NU * NV); mt = bpy.data.materials[mn]
            if share < float(E("V4MINSHARE", "0.04")) or kind not in kv: continue
            if kind in ("wall", "ceil") and light_val(mt) <= 0.5: continue
            if darken(mt, float(kv[kind])): npl += 1; print("V4INT plane", shot, kind, mn, "share %.2f" % share, "x", kv[kind])
        if "near" in kv:
            cp = org
            for o in O:
                if o.type != "LIGHT" or o.name.startswith("rkHL") or (o.matrix_world.translation - cp).length > float(E("V4LR", "6")): continue
                if "_CHR" in o.name or o.name.endswith("CHR"): continue   # character key lights keep the drawn card values (cut them = dark faces)
                FAC[o.name] = min(FAC.get(o.name, 1.0), float(kv["near"])); print("V4INT near", shot, o.name, kv["near"])
        if shot in E("V4PAPERSHOTS", "S21").split(","):
            for o in O:
                if o.type != "MESH" or o.hide_render or not solid(o) or (o.matrix_world.translation - org).length > float(E("V4LR", "6")): continue
                if not re.search(E("V4PAPERNAMES", "paper|ream|sheet|stack|letter|form|ledger"), o.name.lower()): continue
                for sl in o.material_slots:
                    mt = sl.material; p, bc = _base(mt)
                    if bc is None or bc.is_linked or mt.get("v4pap"): continue
                    c = bc.default_value
                    if max(c[0], c[1], c[2]) > 0.85:
                        s_ = float(E("V4PAPER", "0.72")) / max(c[0], c[1], c[2]); mt["v4pap"] = 1
                        bc.default_value = (c[0] * s_, c[1] * s_, c[2] * s_, c[3]); npap += 1; print("V4INT paper", shot, o.name, mt.name)
    for t in [x for x in GLOW.split(",") if ":" in x]:
        n, k = t.split(":"); mt = bpy.data.materials.get(n); p_, bc_ = _base(mt)
        if p_ is not None and not mt.get("v4glow"):
            es = p_.inputs["Emission Strength"]; mt["v4glow"] = es.default_value; es.default_value *= float(k); npl += 1
            print("V4INT glow", n, round(mt["v4glow"], 2), "->", round(es.default_value, 2))
    for t in [x for x in MATS.split(",") if "=" in x]:
        n, k = t.split("="); mt = bpy.data.materials.get(n)
        if mt and darken(mt, float(k)): npl += 1; print("V4INT mat", n, "x", k)
    for t in [x for x in LNAME.split(",") if ":" in x]:
        n, k = t.split(":"); o = O.get(n)
        if o and o.type == "LIGHT": FAC[n] = FAC.get(n, 1.0) * float(k)
    for t in [x for x in FILL.split(";") if ":" in x]:
        pre, k = t.split(":"); pre = tuple(pre.split(","))
        for o in O:
            nm = o.name.lower()
            if o.type == "LIGHT" and o.name.startswith(pre) and o.name[1:2] == "_" and ("fill" in nm or "bounce" in nm) and "chr" not in nm:
                FAC[o.name] = FAC.get(o.name, 1.0) * float(k)
    for n, f in FAC.items():
        d = O[n].data
        if "v4orig" not in d: d["v4orig"] = d.energy
        d.energy = d["v4orig"] * f; nl += 1; print("V4INT light", n, round(d["v4orig"], 1), "x %.2f" % f, "->", round(d.energy, 1))
        fc = d.animation_data.action.fcurves.find("energy") if d.animation_data and d.animation_data.action else None
        if fc:   # keyed energy (S15 dim/ramp keys, s15hold moves them later): scale every key from its stored original
            if "v4keys" not in d: d["v4keys"] = [k.co[1] for k in fc.keyframe_points]
            for k, v0 in zip(fc.keyframe_points, d["v4keys"]):
                k.co[1] = v0 * f; k.handle_left[1] = v0 * f; k.handle_right[1] = v0 * f
            print("V4INT keyed", n, len(fc.keyframe_points), "keys x %.2f" % f)
    for t in [x for x in MATTE.split(",") if "=" in x]:   # glossy hot spots (S24 blue door): roughness up
        n, r = t.split("="); mt = bpy.data.materials.get(n); p_, bc_ = _base(mt)
        if p_ is not None and not p_.inputs["Roughness"].is_linked:
            p_.inputs["Roughness"].default_value = max(p_.inputs["Roughness"].default_value, float(r)); npl += 1; print("V4INT matte", n, r)
sc.frame_set(F_ORIG)
if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))
print("V4SETS_OK support_fixed", nsup, "planes", npl, "lights", nl, "paper", npap)
