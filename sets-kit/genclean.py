"""S240 genclean.py: make a built blend generator-friendly before keyframe stills (video-generator pivot, Dec 15).

AI start/end-frame clips (LTX / Wan) flicker or melt thin detail that is only 1-3 px wide at 544x960:
hanging cables, wire lines, string lights, thin poles. This hides SET objects (letter prefix X_, never S## shot
characters, never CS_ contact items) that are long and very thin, plus anything named like a wire.
Props stay put (same in every keyframe of a shot), so the generator sees stable silhouettes.
usage: import genclean; genclean.run()   or   blender -b x.blend -P sets-kit/genclean.py -- [SAVE=y.blend]
flags: GCTHIN=0.03 (m, max of the two smallest dims), GCLEN=0.5 (m), GCNAMES=cable,wire,line,string,strand,bulbs
       GCKEEP=crossbar,leg (substrings never hidden), GCMB=0 (scene motion blur off), GCSNOW=1 (falling snow S##_fl# off), GCCS=1 (csoff: CS_ contact-shadow planes off), GC=0 (do nothing)
Prints GC hide <name> and GC_OK n.
"""
import bpy, sys, os, re
ARGS = dict(a.split("=", 1) for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in a)
def E(k, d=""): return ARGS.get(k, os.environ.get(k, d))
def run():
    if E("GC", "1") != "1": print("GC_OK 0 (off)"); return 0
    sc = bpy.context.scene; thin = float(E("GCTHIN", "0.03")); ln = float(E("GCLEN", "0.5"))
    names = [x for x in E("GCNAMES", "cable,wire,line,string,strand,bulbs").split(",") if x]
    keep = [x for x in E("GCKEEP", "crossbar,leg").split(",") if x]
    n = 0
    for o in bpy.data.objects:
        if o.type not in ("MESH", "CURVE") or o.hide_render: continue
        if not re.match(r"^[A-Z]_", o.name) or re.match(r"^S\d", o.name) or o.name.startswith("CS_"): continue
        if any(k in o.name for k in keep): continue
        d = sorted(o.dimensions); low = o.name.lower()
        named = any(re.search(r"(^|_)%s(_|\d|$)" % re.escape(k), low[2:]) for k in names)
        if (d[2] > ln and d[1] < thin) or (named and d[1] < 0.1):
            o.hide_render = True; o.hide_viewport = True; n += 1; print("GC hide", o.name, [round(x, 3) for x in d])
    if E("GCSNOW", "1") == "1":   # falling snow dots (<shot>_fl<N> in CHR_ collections) shimmer in AI clips; snow goes in post (pipeline Dec 15)
        for o in bpy.data.objects:
            if re.match(r"^S\d+_fl\d+$", o.name):
                ad = o.animation_data   # flakes key hide_render per shot: drop that curve or frame_set re-shows them
                if ad and ad.action:
                    for fc in [fc for fc in ad.action.fcurves if fc.data_path == "hide_render"]: ad.action.fcurves.remove(fc)
                o.hide_render = True; n += 1
        print("GC snow off", flush=True)
    if E("GCCS", "1") == "1":   # csoff (Reykjavik v8, owner v6 note): CS_<inst>_shadow planes + <shot>_<ch>_shadow cards = dark rectangle + dirt haze at the feet
        for o in bpy.data.objects:
            if o.type == "MESH" and (o.name.startswith("CS_") or re.match(r"S\d\d_.+_shadow$", o.name)):
                ad = o.animation_data
                if ad and ad.action:
                    for fc in [fc for fc in ad.action.fcurves if fc.data_path in ("hide_render", "hide_viewport")]: ad.action.fcurves.remove(fc)
                o.hide_render = True; o.visible_camera = False; n += 1
        print("GC contact shadows off", flush=True)
    if E("GCMB", "0") == "0": sc.render.use_motion_blur = False
    print("GC_OK", n); return n
if __name__ == "__main__":
    run()
    if E("SAVE"): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE"))
