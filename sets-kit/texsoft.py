"""S255 texsoft: Rick-style surface softening for built blends (gap thread texture_fail_v3, Codex T194).
Why: rickcheck tex (mean |Laplacian| off-edge at 540x960) full v3 8.0 vs Rick p90 5.7. Our sets carry fine 1-3 px grey grain
from scanned PBR (sea ripples, snow banks, facade stone/clapboard, hull); Rick has larger-scale colour variation instead.
  blender -b X.blend -P sets-kit/texsoft.py -- [SAVE=out.blend] [TSDIFF=2] [TSNOR=.5] [TSSNOW=.2] [TSSEA=.3] [TSMIN=1024]
A) scanned albedo images (PolyHaven/ambientCG names: _diff _col albedo basecolor Color) >= TSMIN px on SET materials are
   downscaled by TSDIFF (bilinear upsample at render = blur ~TSDIFF texels); their normal maps by TSDIFF*2.
   Never touches lettering/poster/painted own images (no scan suffix), nor any material used by a character (S##_, CHR, SHC).
B) Normal Map / Bump strength x TSNOR on set materials (fine shading grain).
D) TSPROC=1: procedural Noise textures on set materials Detail <= TSDETAIL 1.5, Roughness <= TSROUGH .4 (street walls).
C) snow materials (name has 'snow'): normal/bump x TSSNOW, roughness >= .85 (no sparkle); sea/water: normal x TSSEA, roughness >= .35.
Idempotent (images tagged ts_done, materials ts_k). Restores the current frame before save. Prints TEXSOFT_OK."""
import bpy, sys, re
a = dict(x.split("=", 1) for x in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in x)
E = lambda k, d: a.get(k, d)
sc = bpy.context.scene; F_ORIG = sc.frame_current
DIFF = float(E("TSDIFF", "2")); NOR = float(E("TSNOR", ".5")); SNOW = float(E("TSSNOW", ".2")); SEA = float(E("TSSEA", ".3"))
MIN = int(E("TSMIN", "1024"))
SCAN = re.compile(r"(_diff|_col\b|_col_|albedo|basecolor|base_color|_color|Color)", re.I)
NORM = re.compile(r"(_nor|normal|_nrm)", re.I)
charm = set()
for o in bpy.data.objects:
    if re.match(r"^S\d\d_", o.name) or o.name.startswith(("CHR", "SHC", "HELD_")):
        for sl in getattr(o, "material_slots", []):
            if sl.material: charm.add(sl.material.name)
setm = set()
for o in bpy.data.objects:
    if o.type != "MESH": continue
    for sl in o.material_slots:
        if sl.material and sl.material.name not in charm and sl.material.use_nodes: setm.add(sl.material.name)
PROC = E("TSPROC", "1") == "1"
nimg = nnor = nsnow = nsea = nproc = 0; done = set()
def shrink(img, f):
    global nimg
    if img is None or img.get("ts_done") or img.name in done or f <= 1: return
    w, h = img.size
    if max(w, h) < MIN: return
    try:
        packed = img.packed_file is not None
        img.scale(max(8, int(w / f)), max(8, int(h / f)))
        if packed: img.pack()
        img["ts_done"] = f; done.add(img.name); nimg += 1
    except Exception as ex:
        print("TEXSOFT skip", img.name, ex)
for mn in sorted(setm):
    mt = bpy.data.materials[mn]; nt = mt.node_tree
    if mt.get("ts_k"): continue
    low = mn.lower(); snow = "snow" in low; sea = bool(re.search(r"sea|water|ocean", low))
    kn = SNOW if snow else SEA if sea else NOR
    for n in nt.nodes:
        if n.type == "TEX_IMAGE" and n.image:
            if SCAN.search(n.image.name): shrink(n.image, DIFF)
            elif NORM.search(n.image.name): shrink(n.image, DIFF * 2)
        elif n.type == "NORMAL_MAP" and not n.inputs["Strength"].is_linked:
            n.inputs["Strength"].default_value *= kn; nnor += 1
        elif n.type == "BUMP" and not n.inputs["Strength"].is_linked:
            n.inputs["Strength"].default_value *= kn; nnor += 1
        elif n.type == "TEX_NOISE" and PROC:   # procedural walls/podiums: drop the fine octaves (1-3 px grain), keep the pattern size
            d_, r_ = n.inputs["Detail"], n.inputs["Roughness"]
            if not d_.is_linked: d_.default_value = min(d_.default_value, float(E("TSDETAIL", "1.5")))
            if not r_.is_linked: r_.default_value = min(r_.default_value, float(E("TSROUGH", ".4")))
            nproc += 1
        elif n.type == "BSDF_PRINCIPLED" and (snow or sea) and not n.inputs["Roughness"].is_linked:
            r = n.inputs["Roughness"]; r.default_value = max(r.default_value, .85 if snow else .35)
    if snow: nsnow += 1
    if sea: nsea += 1
    mt["ts_k"] = kn
sc.frame_set(F_ORIG)
if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))
print("TEXSOFT_OK images", nimg, "normal/bump", nnor, "snow mats", nsnow, "sea mats", nsea, "noise nodes", nproc, "set mats", len(setm), "char mats", len(charm))
