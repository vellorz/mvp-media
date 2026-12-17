"""S257 v5sets: Thursday set tells from the v4 blind test (AG T225 12/12 tellable; AG T218 props; Codex T221 day fill).
  blender -b <blend> -P sets-kit/v5sets.py -- [SAVE=out.blend] [V5INK=1] [V5FLAKE=.4] [V5FILL=1.5]
A) V5INK=1: set/prop inverted-hull ink (*_ink meshes NOT in character collections CHR_/SHC_/LL_chr*) render off. Rick's newest
   semi-real tier (owner card Dec 14: no ink on sets) has no outlines on sets or props (AG T218: our mailboxes have one).
B) V5FLAKE=k: falling snow flakes (S##_fl<n>, 4-5 cm spheres) scaled x k: read as "floating white orbs" (T225, 2/33/53 s).
C) V5FILL=k (day blends only, filename has 'day'): world lighting key at frame 0 x k (Codex T221: fill/sun .25 vs Rick .39);
   sun unchanged. 0/1 = off.
Idempotent (stored originals). Restores the current frame. Prints V5SETS_OK."""
import bpy, sys, re, os
a = dict(x.split("=", 1) for x in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in x)
E = lambda k, d: a.get(k, d)
sc = bpy.context.scene; F = sc.frame_current; O = bpy.data.objects
nink = nfl = 0
if E("V5INK", "1") == "1":
    for o in O:
        if o.type != "MESH" or not o.name.endswith("_ink"): continue
        if any(c.name.startswith(("CHR_", "SHC_", "LL_chr")) for c in o.users_collection): continue
        if not o.hide_render:
            o.hide_render = True; nink += 1
        ad = o.animation_data
        if ad and ad.action:
            fc = ad.action.fcurves.find("hide_render")
            if fc and ad.action.users <= 1: ad.action.fcurves.remove(fc)
k = float(E("V5FLAKE", ".4"))
for o in O:
    if re.match(r"^S\d\d_fl\d+$", o.name):
        if "v5s" not in o: o["v5s"] = list(o.scale)
        o.scale = [v * k for v in o["v5s"]]; nfl += 1
fill = float(E("V5FILL", "1.5"))
if fill not in (0, 1) and "day" in os.path.basename(bpy.data.filepath).lower():
    wa = sc.world.node_tree.animation_data
    for fc in (wa.action.fcurves if wa and wa.action else []):
        k0 = fc.keyframe_points[0]
        if "v5fill0" not in sc: sc["v5fill0"] = k0.co[1]
        d = sc["v5fill0"] * fill - k0.co[1]; k0.co[1] += d; k0.handle_left[1] += d; k0.handle_right[1] += d; fc.update()
        print("V5FILL world key0", round(sc["v5fill0"], 3), "->", round(k0.co[1], 3))
sc.frame_set(F)
if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))
print("V5SETS_OK ink_off", nink, "flakes", nfl)
