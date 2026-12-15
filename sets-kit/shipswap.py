"""S242 shipswap.py: replace the harbour's scanned Dutch galleon (photoreal tell, AG T135) with the asset library's own-built
rick_galleon (ajqd7l d8626998: painted-band hull, gold stripe, cream matte sails, thick stays, no ratlines).
usage: blender -b x.blend -P sets-kit/shipswap.py -- [SAVE=y.blend] [SWLIB=.../rick_galleon.blend] [SWROOT=W_ship]
       [SWSCALE=1.0] [SWYAW=0 (deg, added to the old root yaw)] [SWDZ=0] [SWOLD=hide|keep]
Hides the old root's mesh children for render, links collection ALIB_rick_galleon from SWLIB (appended, packed-safe) and
instances it at the old root's location/yaw (base at keel, bow +X). Idempotent (tag rkSW). Prints SHIPSWAP_OK.
"""
import bpy, sys, os, math
ARGS = dict(a.split("=", 1) for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in a)
def E(k, d=""): return ARGS.get(k, os.environ.get(k, d))
LIB = E("SWLIB", "/mnt/project-files/handoff/2026-12-15_alib/rick_galleon.blend"); CN = E("SWCOLL", "ALIB_rick_galleon")
root = bpy.data.objects.get(E("SWROOT", "W_ship"))
if not root: print("SHIPSWAP_SKIP no root"); raise SystemExit
old = bpy.data.objects.get("W_rickship")
if old: bpy.data.objects.remove(old, do_unlink=True)
coll = bpy.data.collections.get(CN)
if not coll:
    with bpy.data.libraries.load(LIB, link=False) as (src, dst): dst.collections = [CN]
    coll = bpy.data.collections[CN]
if E("SWOLD", "hide") == "hide":
    for c in root.children_recursive:
        if c.type == "MESH": c.hide_render = True; c.hide_viewport = True
inst = bpy.data.objects.new("W_rickship", None); inst.instance_type = "COLLECTION"; inst.instance_collection = coll; inst["rkSW"] = 1
bpy.context.scene.collection.objects.link(inst)
loc = root.matrix_world.translation.copy(); loc.z += float(E("SWDZ", "0"))
inst.location = loc; inst.rotation_euler = (0, 0, root.matrix_world.to_euler().z + math.radians(float(E("SWYAW", "0"))))
s = float(E("SWSCALE", "1.0")); inst.scale = (s, s, s)
print("SHIPSWAP_OK", inst.location[:], round(math.degrees(inst.rotation_euler.z)), s)
if E("SAVE"): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE"))
