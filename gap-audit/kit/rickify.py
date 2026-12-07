"""rickify: retrofit Rick's environment look onto an already-built cartoon blend (gap audit Dec 6 2026, opt-in test tool).
Run inside Blender after opening a built blend:
  blender -b scene.blend -P rickify.py -- OUTDIR FRAMES(comma) [pct] [spp] [mode]
mode: 'both' renders each frame before (as built) and after (rickified); 'after' only.
What it changes (sets only; characters, ink hulls, rigs and cameras untouched):
  1. surface materials -> CC0 PBR (Poly Haven) by material-name keyword, keeping each material's hue as a tint
  2. world lighting -> HDRI cloud sky (day exteriors) at the set's own strength balance; gradient sky cards stay where they are
  3. view transform -> AgX Base Contrast + saturation 1.15 + whites allowed to clip (Rick p98 = 1.0)
Assets download once into PH_CACHE (default D:/AI/MVP-render/phcache on Windows, /root/gap/kit/cache on Linux).
"""
import bpy, sys, os, json, math, urllib.request
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/rk"; FRAMES = ([int(x) for x in argv[1].split(",")] if argv[1][0].isdigit() else argv[1]) if len(argv) > 1 else [1]
PCT = int(argv[2]) if len(argv) > 2 else 50; SPP = int(argv[3]) if len(argv) > 3 else 32; MODE = argv[4] if len(argv) > 4 else "both"; GRADE = argv[5] if len(argv) > 5 else "std"; CALM = os.environ.get("RK_CALM", "1") == "1"
CACHE = os.environ.get("PH_CACHE", "D:/AI/MVP-render/phcache" if os.name == "nt" else "/root/gap/kit/cache")
_o = urllib.request.build_opener(); _o.addheaders = [("User-Agent", "mvp-asset-fetch/1.0")]; urllib.request.install_opener(_o)
def _get(url, dst):
    if os.path.exists(dst) and os.path.getsize(dst) > 0: return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True); urllib.request.urlretrieve(url, dst + ".part"); os.replace(dst + ".part", dst); return dst
def _files(i): return json.load(urllib.request.urlopen(f"https://api.polyhaven.com/files/{i}"))
def tex(i, res="2k"):
    f = _files(i); out = {}
    if "Diffuse" not in f:
        for alt in ("col_1", "col_01", "col_2", "col_03"):
            if alt in f: f["Diffuse"] = f[alt]; break
    for key, name in (("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough")):
        if key in f and res in f[key]:
            v = f[key][res].get("jpg") or f[key][res].get("png"); out[name] = _get(v["url"], f"{CACHE}/tex/{i}/{name}_{res}.{v['url'].rsplit('.', 1)[1]}")
    return out
def hdri(i, res="2k"):
    return _get(_files(i)["hdri"][res]["hdr"]["url"], f"{CACHE}/hdri/{i}_{res}.hdr")
# keyword -> (polyhaven id, tile metres, normal strength). First match wins; names are lower-cased.
MAP = [
    (("cobble", "street", "lane", "pave", "square"), ("cobblestone_floor_001", 1.0, 1.0)),
    (("road", "asphalt", "slush"), ("asphalt_02", 3.0, 0.8)),
    (("snow", "drift", "flake_ground"), ("snow_02", 2.5, 0.6)),
    (("wood", "plank", "floor", "counter", "shelf", "crate", "post", "table", "chair", "deck", "board", "stamp", "easel"), ("brown_planks_05", 1.4, 0.8)),
    (("tinroof", "metal_roof", "corrug"), ("box_profile_metal_sheet", 1.5, 1.0)),
    (("roof", "tile"), ("clay_roof_tiles_02", 2.0, 1.0)),
    (("brick",), ("castle_brick_01", 2.0, 1.0)),
    (("stone", "quay", "pier", "rock", "wall_st"), ("castle_wall_slates", 2.5, 1.0)),
    (("plaster", "school_wall", "hall", "facade", "wallpl"), ("beige_wall_001", 3.0, 0.7)),
    (("grass", "lawn", "verge", "field"), ("aerial_grass_rock", 4.0, 0.8)),
]
SKIP = ("hull", "ink", "card", "head", "torso", "arm", "leg", "face", "chr", "skin", "poster", "sky", "glass", "bulb", "lamp", "emit", "fx", "wp_")
def _tint_of(m):
    p = m.node_tree.nodes.get("Principled BSDF") if m.use_nodes else None
    if not p: return (1, 1, 1)
    bc = p.inputs["Base Color"]
    if not bc.is_linked: c = tuple(bc.default_value)[:3]
    else:
        rg = [n for n in m.node_tree.nodes if n.type == "RGB"]; c = tuple(rg[0].outputs[0].default_value)[:3] if rg else (0.5, 0.5, 0.5)
    # normalise to a gentle tint around the PBR texture's own value (luminance 0.5 -> 1.0)
    lum = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2] + 1e-4
    return tuple(min(2.0, max(0.25, v / lum)) * min(1.4, max(0.6, lum / 0.25)) for v in c)
def pbr_into(m, t, tile, nstr, tint):
    N, L = m.node_tree.nodes, m.node_tree.links; p = N.get("Principled BSDF")
    if not p: return False
    for s in ("Base Color", "Roughness", "Normal"):
        for l in list(p.inputs[s].links): L.remove(l)
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / tile,) * 3; L.new(tc.outputs["Object"], mp.inputs["Vector"])
    def img(k, nc):
        it = N.new("ShaderNodeTexImage"); it.image = bpy.data.images.load(t[k], check_existing=True)
        if nc: it.image.colorspace_settings.name = "Non-Color"
        it.projection = "BOX"; it.projection_blend = 0.2; L.new(mp.outputs["Vector"], it.inputs["Vector"]); return it
    d = img("diff", False); mt = N.new("ShaderNodeMixRGB"); mt.blend_type = "MULTIPLY"; mt.inputs["Fac"].default_value = 1.0; mt.inputs["Color2"].default_value = (*tint, 1)
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.88; mr.inputs["To Max"].default_value = 1.12; L.new(nz.outputs["Fac"], mr.inputs["Value"])
    hv = N.new("ShaderNodeHueSaturation"); L.new(d.outputs["Color"], hv.inputs["Color"]); L.new(mr.outputs["Result"], hv.inputs["Value"])
    L.new(hv.outputs["Color"], mt.inputs["Color1"]); L.new(mt.outputs["Color"], p.inputs["Base Color"])
    if "rough" in t: L.new(img("rough", True).outputs["Color"], p.inputs["Roughness"])
    if "nor" in t:
        nm = N.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nstr; L.new(img("nor", True).outputs["Color"], nm.inputs["Color"]); L.new(nm.outputs["Normal"], p.inputs["Normal"])
    return True
def _base_col(m):
    """the material's own flat base colour (linear), for the calm replacements"""
    p = m.node_tree.nodes.get("Principled BSDF") if m.use_nodes else None
    if not p: return (0.5, 0.5, 0.5)
    bc = p.inputs["Base Color"]
    if not bc.is_linked: return tuple(bc.default_value)[:3]
    rg = [n for n in m.node_tree.nodes if n.type == "RGB"]
    if rg: return tuple(rg[0].outputs[0].default_value)[:3]
    # gapkit9 lesson (Dec 6): image-textured wood fell back to grey 0.5 and the warm floor came out pale grey-white planks.
    # Use the texture's own mean colour, converted to linear for byte sRGB images.
    im = [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image]
    if im:
        try:
            import numpy as np
            img = im[0].image; px = np.array(img.pixels[:], dtype=np.float32).reshape(-1, img.channels)[::97, :3]
            mean = px.mean(0)
            if img.colorspace_settings.name.lower().startswith("srgb"):   # pixels[] are linear already for float images, sRGB-encoded for byte images
                if not img.is_float: mean = np.where(mean <= 0.04045, mean / 12.92, ((mean + 0.055) / 1.055) ** 2.4)
            return tuple(float(x) for x in mean)
        except Exception as e:
            print("BASECOL_IMG_FAIL", m.name, e)
    return (0.5, 0.5, 0.5)
def _calm_tint(t, smax=0.45):
    """cap the saturation of a tint (HSV) so retrofitted surfaces stay in Rick's calm palette"""
    import colorsys
    h, sv, v = colorsys.rgb_to_hsv(*[max(0.0, min(1.0, x)) for x in t[:3]])
    return colorsys.hsv_to_rgb(h, min(sv, smax), v)

def planks(name, tint, width=0.16, length=2.4, line=0.006):
    """Rick-style planks: long smooth boards, thin dark joints, faint board-to-board shade change, no grain photo."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); br = N.new("ShaderNodeTexBrick"); br.offset = 0.37
    br.inputs["Scale"].default_value = 1.0; br.inputs["Brick Width"].default_value = length; br.inputs["Row Height"].default_value = width
    br.inputs["Mortar Size"].default_value = line; br.inputs["Mortar Smooth"].default_value = 0.2; br.inputs["Bias"].default_value = 0.0
    c1 = tuple(tint); c2 = tuple(0.9 * x for x in tint); mo = tuple(0.45 * x for x in tint)
    br.inputs["Color1"].default_value = (*c1, 1); br.inputs["Color2"].default_value = (*c2, 1); br.inputs["Mortar"].default_value = (*mo, 1)
    L.new(tc.outputs["Object"], br.inputs["Vector"]); L.new(br.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.6
    return m

def im_blur_px(m):
    """blur radius ~0.3 % of the facade image width (3 px at 1024): removes paint grain, keeps windows and signs"""
    t = [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image and n.image.size[0] > 0]
    return int(round(0.003 * t[0].image.size[0])) if t else 3

def calm_image(m, amount=0.5, scale=1.0, blur=0):
    """gapkit5 lesson (Dec 6): painted facade cards (fac*) and wallpapers (wp_*) carry fine grain / dense small patterns, so
    shots stay at texture 8-11 (Rick 3.6-5.7). Mix each image toward its own mean colour (halves the grain/pattern contrast)
    and, for wallpapers, scale the pattern up (scale < 1 = bigger motifs). Returns True when a texture was calmed."""
    import numpy as np
    N, L = m.node_tree.nodes, m.node_tree.links; hit = False
    for t in [n for n in N if n.type == "TEX_IMAGE" and n.image and n.image.size[0] > 0]:
        im = t.image; px = np.empty(len(im.pixels), dtype=np.float32); im.pixels.foreach_get(px); px = px.reshape(-1, 4)
        if blur:   # gapkit6 lesson: mixing a facade toward its mean greyed the painted lit windows. Blur the grain away instead.
            w_, h_ = im.size; a = px.reshape(h_, w_, 4).copy()
            for _ in range(2):
                for ax in (0, 1):
                    c = np.cumsum(np.pad(a, [(blur + 1, blur) if i == ax else (0, 0) for i in range(3)], mode="edge"), axis=ax)
                    a = (np.take(c, range(2 * blur + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * blur - 1), axis=ax)) / (2 * blur + 1)
            o_ = px.reshape(h_, w_, 4); lum = a[..., :3].mean(2)   # keep real shapes crisp: edges of the BLURRED image are
            gy, gx = np.gradient(lum); g_ = np.hypot(gx, gy)          # windows/signs, not grain; take the original pixels there
            mk = np.clip((g_ - 0.004) / 0.012, 0, 1)[..., None]; a = o_ * mk + a * (1 - mk)
            nb = bpy.data.images.new(im.name + "_calm", w_, h_, alpha=True); nb.colorspace_settings.name = im.colorspace_settings.name
            nb.pixels.foreach_set(a.astype(np.float32).ravel()); t.image = nb; hit = True; continue
        mean = tuple(float(v) for v in px[:, :3].mean(0))
        if im.colorspace_settings.name.lower().startswith("srgb"):   # pixels are sRGB-encoded; a socket colour is linear
            mean = tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in mean)
        outs = [l for l in L if l.from_node == t and l.from_socket.name == "Color"]
        if not outs: continue
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs["Factor"].default_value = amount
        mx.inputs[7].default_value = (*mean, 1.0)
        L.new(t.outputs["Color"], mx.inputs[6])
        for l in outs: to = l.to_socket; L.remove(l); L.new(mx.outputs[2], to)
        if scale != 1.0:
            mp = [n for n in N if n.type == "MAPPING"]
            if mp: mp[0].inputs["Scale"].default_value = tuple(v * scale for v in mp[0].inputs["Scale"].default_value)
        hit = True
    return hit

def paint_sky(w, zen=(0.13, 0.36, 0.85), hor=(0.62, 0.80, 0.96), strength=1.0, clouds=0.55, seed=3.0):
    """rickify v8 (gap audit G35, Antigravity T013: Rick's skies are a two-tone gradient 10/10 with painted clouds 8/10, photo
    sky 0/10). The HDRI keeps LIGHTING the scene; camera rays see a painted sky: gradient by elevation + flat-edged clouds
    (noise thresholded with a short soft edge, a cooler grey underside), denser near the horizon band. Returns True when done."""
    if not (w and w.use_nodes): return False
    _pal = os.environ.get("RK_SKYPAL", "")   # v17: Rick-sampled sky palettes (G50: smooth sky tops in all 24 videos, 0.5 fps, median sRGB)
    if _pal:   # day top (42,70,162) / band (86,104,159) n=186; dusk (193,145,114)/(202,162,122) n=38; night (32,23,31)/(74,61,63) n=32
        _P = {"day": ((42, 70, 162), (86, 104, 159)), "dusk": ((193, 145, 114), (202, 162, 122)), "night": ((32, 23, 31), (74, 61, 63))}
        _l = lambda c: tuple((v / 255.0) ** 2.2 for v in c)
        if _pal in _P: zen, hor = _l(_P[_pal][0]), _l(_P[_pal][1])
    _ss = float(os.environ.get("RK_SKYSAT", "1.0" if os.environ.get("RK_COLOUR", "0") != "1" else "0.75"))   # v14 (G46): gapkit12 top-third chroma 33 vs Rick 18-28
    if _ss != 1.0:
        _y = lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
        zen = tuple(_y(zen) + _ss * (v - _y(zen)) for v in zen); hor = tuple(_y(hor) + _ss * (v - _y(hor)) for v in hor)
    N, L = w.node_tree.nodes, w.node_tree.links
    out = [n for n in N if n.type == "OUTPUT_WORLD"]
    if not out or not out[0].inputs["Surface"].links: return False
    src = out[0].inputs["Surface"].links[0].from_socket
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs[0])
    el = N.new("ShaderNodeMapRange"); el.inputs["From Min"].default_value = 0.0; el.inputs["From Max"].default_value = 0.55
    L.new(sep.outputs["Z"], el.inputs["Value"])
    gr = N.new("ShaderNodeValToRGB"); gr.color_ramp.elements[0].color = hor + (1,); gr.color_ramp.elements[1].color = zen + (1,)
    L.new(el.outputs["Result"], gr.inputs["Fac"])
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.4, 1.4, 2.6); mp.inputs["Location"].default_value = (seed, seed * 0.7, 0)
    L.new(tc.outputs["Generated"], mp.inputs["Vector"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 2.5; nz.inputs["Roughness"].default_value = 0.5
    L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    band = N.new("ShaderNodeMapRange"); band.inputs["From Min"].default_value = 0.02; band.inputs["From Max"].default_value = 0.45
    band.inputs["To Min"].default_value = 0.10; band.inputs["To Max"].default_value = -0.06; L.new(sep.outputs["Z"], band.inputs["Value"])
    th = N.new("ShaderNodeMath"); th.operation = "ADD"; L.new(nz.outputs["Fac"], th.inputs[0]); L.new(band.outputs["Result"], th.inputs[1])
    th.inputs[1].default_value = 0.0
    cm = N.new("ShaderNodeValToRGB"); e = cm.color_ramp.elements; e[0].position = 1.0 - clouds * 0.78; e[0].color = (0, 0, 0, 1)
    e[1].position = e[0].position + 0.025; e[1].color = (1, 1, 1, 1); L.new(th.outputs[0], cm.inputs["Fac"])
    sh = N.new("ShaderNodeValToRGB"); e = sh.color_ramp.elements; e[0].position = 1.0 - clouds * 0.78; e[0].color = (0.70, 0.75, 0.86, 1)
    e[1].position = e[0].position + 0.09; e[1].color = (0.98, 0.98, 0.99, 1); L.new(th.outputs[0], sh.inputs["Fac"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(cm.outputs["Color"], mx.inputs[0])
    L.new(gr.outputs["Color"], mx.inputs[6]); L.new(sh.outputs["Color"], mx.inputs[7])
    bgp = N.new("ShaderNodeBackground"); bgp.inputs["Strength"].default_value = strength; L.new(mx.outputs[2], bgp.inputs["Color"])
    lp = N.new("ShaderNodeLightPath"); ms = N.new("ShaderNodeMixShader")
    L.new(lp.outputs["Is Camera Ray"], ms.inputs[0]); L.new(src, ms.inputs[1]); L.new(bgp.outputs[0], ms.inputs[2])
    L.new(ms.outputs[0], out[0].inputs["Surface"]); return True

def rickify(sky_id="kloofendal_48d_partly_cloudy_puresky", world_strength=None, sat=None):
    sat = sat if sat is not None else float(os.environ.get("RK_SAT", "1.08" if GRADE == "std" else "1.15"))   # v18: RK_SAT (G46 top chroma 32 vs Rick 18-28)
    TX = {}; done = []
    # gapkit3 lesson (Dec 6): name keywords hit costume materials (a police uniform went grey). Protect every material on any
    # object inside a character / shadow / FX collection, whatever its name.
    PROT = set()
    for c in bpy.data.collections:
        if c.name.upper().startswith(("CHR", "SHC", "FX", "CAST")):
            for o in c.all_objects:
                for sl in getattr(o, "material_slots", []):
                    if sl.material: PROT.add(sl.material.name)
    for m in bpy.data.materials:
        n = m.name.lower()
        if os.environ.get("RK_CALMIMG", "1") == "1" and m.use_nodes and m.name not in PROT and n.startswith(("fac", "wp_")):
            k = calm_image(m, 0.45, 0.5, 0) if n.startswith("wp_") else calm_image(m, 0.0, 1.0, max(2, im_blur_px(m)))
            if k: done.append((m.name, "calm_img")); continue
        if not m.use_nodes or any(s in n for s in SKIP) or m.name in PROT: continue
        # gapkit8/9 lesson (Dec 6): "street" matched Poly Haven's modular_street_seating (a bench): slab in v8, cobblestone PBR in v9.
        # Poly Haven models ship designed materials: leave them alone entirely.
        PROPS_ = ("seating", "timber", "support", "connector", "bench", "modular_")
        if any(k in n for k in PROPS_) and not any(k in n for k in ("pier",)): continue
        if os.environ.get("RK_SLAB", "1") == "1" and any(k in n for k in ("cobble", "street", "lane", "pave", "square")) and not any(k in n for k in PROPS_):
            # gapkit3 lesson: photo cobbles doubled texture (G2); swap to the calm slab look, tinted from the old colour
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rickenv
            t = _tint_of(m); c1 = tuple(min(1, 0.55 * v) for v in t); c2 = tuple(min(1, 0.48 * v) for v in t); mo = tuple(0.5 * v for v in c2)
            # gapkit8 lesson: on snow-lit sets the slab read near-white (detail lost); cap the base value (linear) at 0.42
            _k = 0.42 / max(max(c1), 1e-6)
            if _k < 1: c1, c2, mo = (tuple(v * _k for v in c) for c in (c1, c2, mo))
            if os.environ.get("RK_COLOUR", "0") == "1":   # G46/PK1: Rick's ground is as colourful as his walls (bottom-third chroma 17-27); keep a hue, sat >= 0.32
                import colorsys
                h_, s_, v_ = colorsys.rgb_to_hsv(*c1)
                if s_ < 0.12: h_ = 0.07   # grey source -> warm sandstone
                s_ = max(s_, float(os.environ.get("RK_GROUNDSAT", "0.45"))); c1 = colorsys.hsv_to_rgb(h_, s_, v_); c2 = colorsys.hsv_to_rgb(h_, s_ * 1.05, v_ * 0.87); mo = tuple(0.5 * v for v in c2)
                done.append((m.name, "slab_colour"))
            sm = rickenv.slab(m.name + "_slab", 1.1, c1, c2, mo)
            m.user_remap(sm); done.append((m.name, "slab")); continue
        if os.environ.get("RK_SLAB", "1") == "1" and any(k in n for k in ("road", "asphalt", "slush")) and not any(k in n for k in PROPS_):
            # gapkit4 lesson (Dec 6): photo asphalt_02 raised a road shot's texture 8.1 -> 12.0 (Rick 3.6-5.7). Roads become one
            # calm tinted surface with rare faint seams.
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rickenv
            t = _calm_tint(_base_col(m), 0.3); sm = rickenv.slab(m.name + "_calm", 4.0, t, tuple(0.95 * v for v in t), tuple(0.8 * v for v in t), line=0.004, bump=0.03, noise=0.04)
            m.user_remap(sm); done.append((m.name, "calm_road")); continue
        if os.environ.get("RK_WOOD", "1") == "1" and any(k in n for k in MAP[3][0]):
            # gapkit4 lesson: photo brown_planks_05 made floors busy and back panels orange (colourfulness 121). Wood becomes
            # long smooth planks with thin joints, tinted from the old colour at capped saturation.
            t = _calm_tint(_base_col(m), 0.72); pm = planks(m.name + "_planks", t)
            m.user_remap(pm); done.append((m.name, "calm_planks")); continue
        for keys, (pid, tile, nstr) in MAP:
            if any(k in n for k in keys):
                if pid not in TX: TX[pid] = tex(pid)
                calm = 1.6 if CALM else 1.0   # gap audit G2: Rick's near surfaces are calm (texture 3.6-5.7); bigger tiles, half normal
                if pbr_into(m, TX[pid], tile * calm, nstr / calm ** 1.5, _tint_of(m)): done.append((m.name, pid))
                break
    # G40 (Dec 6): Rick's newest five ink only the characters; sets and props are semi-real with no outline. RK_NOPROPINK=1 hides
    # every ink hull (lib.ink '<name>_ink', GN modifier 'hull') whose source object is not part of a character.
    if os.environ.get("RK_NOPROPINK", "1") == "1":   # rule 592: default ON
        nh = 0
        for o in bpy.data.objects:
            if not (o.name.endswith("_ink") and any(md.name == "hull" for md in getattr(o, "modifiers", []))): continue
            src = o.parent
            if src is not None and (src.get("chr") or any(c.name.upper().startswith(("CAST",)) for c in src.users_collection)): continue
            if o.animation_data and o.animation_data.action:
                for fc in [fc for fc in o.animation_data.action.fcurves if fc.data_path == "hide_render"]: o.animation_data.action.fcurves.remove(fc)
            o.hide_render = True; nh += 1
        done.append(("prop_ink_hidden", nh))
    # G45 (Dec 6): character ink/outline/hair at render. Rick: one near-neutral warm dark line (36,25,30), 0.057 head width per side;
    # ours: card line + compositor ring stacked = 0.098, violet (46,20,55), hair filled with violet ink. RK_CHARINK=1 (default 0 until the
    # owner approves PC2): ring colour -> Rick ink, ring dilate/translate RK_RING px (default 2), and character card darks desaturated.
    if os.environ.get("RK_CHARINK", "0") == "1":
        RICK_INK = (0.0176, 0.0097, 0.0123, 1.0)   # sRGB (36,25,30) linear
        sc_ = bpy.context.scene; nr = 0
        if sc_.node_tree:
            ring = int(os.environ.get("RK_RING", "2"))
            for nd in sc_.node_tree.nodes:
                if nd.type == "MIX_RGB" and nd.blend_type == "MIX" and tuple(round(v, 3) for v in nd.inputs[2].default_value[:3]) == (0.027, 0.011, 0.036):
                    nd.inputs[2].default_value = RICK_INK; nr += 1
                if nd.type == "DILATEERODE" and nd.name.startswith("ink_dil"): nd.distance = ring
                if nd.type == "TRANSLATE" and nd.name.startswith("ink_tr"): nd.inputs["X"].default_value = ring if nd.inputs["X"].default_value > 0 else -ring
        nc = 0
        for m in bpy.data.materials:
            if not m.use_nodes: continue
            N, L = m.node_tree.nodes, m.node_tree.links
            ims = [n for n in N if n.type == "TEX_IMAGE" and n.image and any(k in n.image.name for k in ("_h_", "_body", "_arm", "_legs", "_btop", "_blegs", "_hand"))]
            if not ims or "rk_charink" in N: continue
            it = ims[0]; outs = [l for l in L if l.from_node == it and l.from_socket.name == "Color"]
            if not outs: continue
            hs = N.new("ShaderNodeHueSaturation"); hs.name = "rk_charink"; hs.inputs["Saturation"].default_value = 0.35
            bw = N.new("ShaderNodeRGBToBW"); cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = float(os.environ.get("RK_DESAT_LO", "0.06")); cr.color_ramp.elements[0].color = (1, 1, 1, 1)
            cr.color_ramp.elements[1].position = float(os.environ.get("RK_DESAT_HI", "0.16")); cr.color_ramp.elements[1].color = (0, 0, 0, 1)
            L.new(it.outputs["Color"], hs.inputs["Color"]); L.new(it.outputs["Color"], bw.inputs["Color"]); L.new(bw.outputs["Val"], cr.inputs["Fac"])
            mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "MIX"; L.new(cr.outputs["Color"], mx.inputs["Fac"]); L.new(it.outputs["Color"], mx.inputs[1]); L.new(hs.outputs["Color"], mx.inputs[2])
            for l in outs:
                to = l.to_socket; L.remove(l); L.new(mx.outputs["Color"], to)
            nc += 1
        # gapkit11 lesson: the violet is lib rule 341's ink emission (INK_RGB 62,36,72, pre-compensated for AgX) on every texel darker
        # than linear 0.022-0.036 (outline, features AND dark hair); under Standard + Medium High Contrast it renders (50,20,55).
        # Re-aim it: RK_INKRGB (sRGB, default 50,40,45 -> renders about (36,25,30), Rick's ink).
        def _lin(c): return ((c / 255.0) / 12.92) if c / 255.0 <= 0.04045 else (((c / 255.0) + 0.055) / 1.055) ** 2.4
        old_inks = [tuple(_lin(v) for v in (62, 36, 72)), tuple((v / 255.0) ** 2.2 for v in (62, 36, 72))]; new_ink = tuple((int(v) / 255.0) ** 2.2 for v in os.environ.get("RK_INKRGB", "50,40,45").split(","))   # v16: lib.lin is a plain 2.2 power (gapkit13 gate fail: 818 nodes at (0.0446,0.0135,0.0619))
        ne = 0
        for m in bpy.data.materials:
            if not m.use_nodes: continue
            for nd in m.node_tree.nodes:
                if nd.type == "EMISSION" and any(all(abs(a - b) < 0.006 for a, b in zip(nd.inputs["Color"].default_value[:3], oi_)) for oi_ in old_inks):
                    nd.inputs["Color"].default_value = (*new_ink, 1.0); ne += 1
        done.append(("charink_ring_nodes", nr)); done.append(("charink_card_mats", nc)); done.append(("charink_emit_nodes", ne))
    _hm = float(os.environ.get("RK_CHARHULL", "1.0"))   # v20 (G45/rule 603a): character ink hull thickness; gapkit19 RING=0 still read 0.0855 HW (Rick 0.057) = lib.ink hull on head discs
    if _hm != 1.0:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import inkchars
        nh_ = 0
        for o in bpy.data.objects:
            gm_ = o.modifiers.get("hull") if o.type == "MESH" else None
            if not (gm_ and gm_.node_group and o.name.endswith("_ink") and o.parent is not None and inkchars._is_char(o.parent)): continue
            k_ = gm_.node_group.interface.items_tree["T"].identifier; gm_[k_] = gm_[k_] * _hm; o.update_tag(); nh_ += 1
        done.append(("charhull_scaled", nh_))
    if os.environ.get("RK_HEADRAMP", "0") == "1":   # v15 (G49b headshade.py): Rick heads L 96.5-97, unclipped, soft ramp ~7 L across the head
        # (spread p95-p5 8.6-9.4 L); ours (rvk4c) L 100 with 85 % clipped, slope 2.7. Multiply head card colour (emission + base) by
        # fill * (1 - k * r), r = 0 at the upper lit corner .. 1 at the lower far corner (UV), before the grade.
        fill = float(os.environ.get("RK_HEADFILL", "0.92")); k = float(os.environ.get("RK_HEADK", "0.20")); nh = 0
        for m in bpy.data.materials:
            if not (m.use_nodes and m.node_tree): continue
            N, Lk = m.node_tree.nodes, m.node_tree.links.new
            its = [n for n in N if n.type == "TEX_IMAGE" and n.image and "_h_" in n.image.name]
            ps = [n for n in N if n.type == "BSDF_PRINCIPLED"]
            if not its or not ps or "rk_headramp" in N: continue
            tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); Lk(tc.outputs["UV"], sp.inputs[0])
            inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0; Lk(sp.outputs["Y"], inv.inputs[1])
            r_ = N.new("ShaderNodeMath"); r_.operation = "ADD"; Lk(sp.outputs["X"], r_.inputs[0]); Lk(inv.outputs[0], r_.inputs[1])
            g_ = N.new("ShaderNodeMapRange"); g_.clamp = True; g_.inputs["From Min"].default_value = 0.4; g_.inputs["From Max"].default_value = 1.6
            g_.inputs["To Min"].default_value = fill; g_.inputs["To Max"].default_value = fill * (1 - k); Lk(r_.outputs[0], g_.inputs["Value"])
            g_.name = "rk_headramp"
            for sock in ("Base Color", "Emission Color"):
                si = ps[0].inputs.get(sock)
                if not si or not si.links: continue
                src = si.links[0].from_socket; mu = N.new("ShaderNodeMixRGB"); mu.blend_type = "MULTIPLY"; mu.inputs["Fac"].default_value = 1.0
                Lk(src, mu.inputs["Color1"]); Lk(g_.outputs[0], mu.inputs["Color2"]); Lk(mu.outputs["Color"], si)
            nh += 1
        done.append(("headramp_mats", nh))
    # world: HDRI lighting for day exteriors; the camera keeps seeing whatever sky cards the set has, else the HDRI
    w = bpy.context.scene.world
    if w and w.use_nodes:
        N, L = w.node_tree.nodes, w.node_tree.links; bg = [n for n in N if n.type == "BACKGROUND"]
        if bg:
            env = N.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(hdri(sky_id), check_existing=True)
            for b_ in bg:   # lighting background AND the camera-ray sky background (our sets3 world has both)
                for l in list(b_.inputs["Color"].links): L.remove(l)
                L.new(env.outputs["Color"], b_.inputs["Color"])
            if world_strength is not None: bg[0].inputs["Strength"].default_value = world_strength
            if os.environ.get("RK_COLOUR", "0") == "1":   # G46/PK3: shadows near neutral/cool, never orange: cool the sky fill, the sun stays warm
                for b_ in bg:
                    mul = N.new("ShaderNodeMixRGB"); mul.blend_type = "MULTIPLY"; mul.inputs["Fac"].default_value = 1.0; mul.inputs[2].default_value = (0.80, 0.91, 1.15, 1)
                    for l in list(b_.inputs["Color"].links): L.remove(l)
                    L.new(env.outputs["Color"], mul.inputs[1]); L.new(mul.outputs["Color"], b_.inputs["Color"])
                done.append(("world", "cool_fill"))
        if os.environ.get("RK_PAINTSKY", "1") == "1" and paint_sky(w): done.append(("world", "painted_sky"))
    sc = bpy.context.scene
    if GRADE == "std":   # gap audit G16: Standard + Medium High Contrast reaches Rick's whites/brightness; AgX keeps whites grey
        sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "Medium High Contrast"
    else:
        sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Base Contrast"
    if sc.use_nodes and sc.node_tree:
        N, L = sc.node_tree.nodes, sc.node_tree.links; comp = [n for n in N if n.type == "COMPOSITE"]
        if comp and comp[0].inputs["Image"].links:
            src = comp[0].inputs["Image"].links[0].from_socket; hs = N.new("CompositorNodeHueSat"); hs.inputs["Saturation"].default_value = sat
            L.new(src, hs.inputs["Image"]); L.new(hs.outputs["Image"], comp[0].inputs["Image"])
    return done
def gpu():
    try:
        pr = bpy.context.preferences.addons["cycles"].preferences
        for t in ("OPTIX", "CUDA"):
            try:
                pr.compute_device_type = t; pr.get_devices()
                if any(d.type == t for d in pr.devices):
                    for d in pr.devices: d.use = d.type == t
                    bpy.context.scene.cycles.device = "GPU"; print("GPU", t); return
            except Exception: pass
    except Exception as e: print("GPU setup failed", e)
def topfall(path, amt=0.22, reach=0.32):
    """G46/PK2: Rick's frame top is 9-14 L darker than the band at 27-30 % H; a soft multiplicative falloff (grade step; here on the still)."""
    import numpy as np
    im = bpy.data.images.load(path); w, h = im.size; px = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)
    y = 1.0 - (np.arange(h) / h)   # Blender rows run bottom-up
    g = 1.0 - amt * np.clip(1.0 - y / reach, 0, 1) ** 1.6
    px[..., :3] *= g[:, None, None]; im.pixels[:] = px.ravel(); im.filepath_raw = path; im.file_format = "PNG"; im.save(); bpy.data.images.remove(im)
def render(tag):
    global FRAMES
    sc = bpy.context.scene; sc.render.resolution_percentage = PCT; sc.cycles.samples = SPP
    if os.environ.get("RK_NOMB", "0") == "1": sc.render.use_motion_blur = False; print("rickify: RK_NOMB motion blur off")   # v21 G58: MB + hashed-alpha cards stipple at preview spp
    if isinstance(FRAMES, str) and "shots" not in sc.keys(): FRAMES = [sc.frame_current]
    if isinstance(FRAMES, str) and FRAMES.startswith("auto"):   # autoN: mid-frame of N shots spread over the video
        SH = sorted(json.loads(sc["shots"]).items(), key=lambda kv: kv[1][0]); k = int(FRAMES[4:] or 9)
        pick = [SH[round(i * (len(SH) - 1) / max(k - 1, 1))] for i in range(min(k, len(SH)))]
        FRAMES = [(a + b) // 2 for _, (a, b) in pick]; print("AUTO FRAMES", FRAMES, flush=True)
    for f in FRAMES:
        sc.frame_set(f)
        if "shots" in sc.keys():   # our shot-built blends (pcrender.py layout): camera cam_<shot>, only that shot's CHR_/SHC_ cast enabled
            SH = json.loads(sc["shots"]); n = next((k for k, (a, b) in SH.items() if a <= f <= b), None)
            if n and bpy.data.objects.get("cam_" + n):
                vl = bpy.context.view_layer
                for lc in vl.layer_collection.children:
                    if lc.name.startswith("CHR_"): lc.exclude = (lc.name != "CHR_" + n)
                    if lc.name.startswith("SHC_"): lc.exclude = (lc.name != "SHC_" + n)
                    if lc.name == "CHR_" + n:
                        for ch_ in lc.children: ch_.exclude = False
                sc.camera = bpy.data.objects["cam_" + n]; print("SHOT", n, "frame", f, flush=True)
        cm = [] if "shots" in sc.keys() else sorted([m for m in sc.timeline_markers if m.camera and m.frame <= f], key=lambda m: m.frame)
        if cm: sc.camera = cm[-1].camera
        elif sc.camera is None:
            cams = [o for o in sc.objects if o.type == "CAMERA"]
            if cams: sc.camera = cams[0]
        if sc.camera is None: print("NO CAMERA at", f); continue
        sc.render.filepath = f"{OUT}/{tag}_{f:04d}.png"; bpy.ops.render.render(write_still=True)
        if tag == "after" and os.environ.get("RK_COLOUR", "0") == "1": topfall(sc.render.filepath, amt=float(os.environ.get("RK_TOPAMT", "0.36")))   # v14: gapkit12 topgrad -5.9 at 0.22; sim says ~0.36 reaches Rick -9
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if os.name == "nt": gpu()
    if MODE == "both": render("before")
    d = rickify(); print("RICKIFIED", len(d), d[:60]); print("RK_ENV", {k: v for k, v in os.environ.items() if k.startswith("RK_")}, [x for x in d if x[0] in ("prop_ink_hidden", "world", "charink_ring_nodes", "charink_card_mats", "charink_emit_nodes", "headramp_mats", "charhull_scaled")]+[x for x in d if x[1] == "slab_colour"][:3]); render("after"); print("RICKIFY_DONE")
