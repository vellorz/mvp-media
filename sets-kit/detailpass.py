"""S85 detail pass (owner 21:51Z: 'everything simple looks like blocks'): after a set is built, give every plain
low-detail mesh a scanned surface (colour kept) + bevelled edges, so no box reads as a block.
usage inside a build script:  import detailpass as DP; DP.run(RULES)   RULES = [(match, texname, rgb, tile), ...]
match = substring of object name OR material name (first rule that matches wins). rgb = the LINEAR albedo the surface should average to (dark wood ~(.09,.035,.012); sRGB-looking numbers come out pale)."""
import bpy, os, numpy as np
import rickenv as R
os.environ.setdefault("PH_CACHE", "/home/user/kit/cache")
import phfetch as P
_means = {}
def _mean_luma(path):
    if path not in _means:
        im = bpy.data.images.load(path, check_existing=True); a = np.empty(len(im.pixels), dtype=np.float32); im.pixels.foreach_get(a)
        a = a.reshape(-1, 4)[::97, :3]; a = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)   # pixels of a byte image are sRGB-encoded: linearise (PC v5 lesson: else ~3x too dark/grey)
        _means[path] = float((a @ np.array([.2126, .7152, .0722], dtype=np.float32)).mean())
    return max(_means[path], 0.05)
def colour_pbr(texname, rgb, tile=1.0, keep_hue=0.25, normal=1.0):
    """scanned surface whose AVERAGE colour equals rgb: diff is mostly desaturated (keep_hue) then scaled by rgb / mean luma"""
    nm = f"dp_{texname}_{'%.2f_%.2f_%.2f' % tuple(rgb)}"
    if nm in bpy.data.materials: return bpy.data.materials[nm]
    t = P.tex(texname); k = 1.0 / _mean_luma(t["diff"])
    m = R.pbr(nm, t, tile=tile, tint=tuple(min(c * k, 4.0) for c in rgb), hue_jitter=0.02, normal=normal)
    for n in m.node_tree.nodes:
        if n.type == "HUE_SAT": n.inputs["Saturation"].default_value = keep_hue
    return m
def _textured(o):
    return any(s.material and s.material.use_nodes and any(n.type == "TEX_IMAGE" for n in s.material.node_tree.nodes) for s in o.material_slots)
def run(rules, max_verts=300, bevel=True, verbose=True):
    n_sw = n_bv = 0
    for o in list(bpy.context.scene.objects):
        if o.type != "MESH" or len(o.data.vertices) >= max_verts or (o.parent and o.parent.name.startswith("ph_")): continue
        if not _textured(o):
            mats = " ".join(s.material.name for s in o.material_slots if s.material)
            for match, tex, rgb, tile in rules:
                if match in o.name or match in mats:
                    mat = colour_pbr(tex, rgb, tile)
                    for i in range(len(o.material_slots)): o.material_slots[i].material = mat
                    n_sw += 1; break
        if bevel and len(o.data.vertices) <= 64 and not any(md.type == "BEVEL" for md in o.modifiers):
            d = min(o.dimensions) if min(o.dimensions) > 0 else max(o.dimensions)
            if d > 0.004:
                b = o.modifiers.new("dp_bv", "BEVEL"); b.width = min(0.03, d * 0.18); b.segments = 3; b.limit_method = "ANGLE"; n_bv += 1
                for p in o.data.polygons: p.use_smooth = True
                if hasattr(o.data, "use_auto_smooth"): o.data.use_auto_smooth = True
                o.modifiers.new("dp_wn", "WEIGHTED_NORMAL")
    if verbose: print(f"DETAILPASS swapped {n_sw} surfaces, bevelled {n_bv}")

def book_spines(prefix="rk_book", tex="fabric_leather_02", tile=0.25, darken=0.55):
    """S85: plain book boxes -> cloth/leather bound spines: scanned leather grain at the book's colour (darkened, Rick's
    book colours are deep not pastel), two dark bands near top and bottom, one gold title strip. Generated Z = spine height."""
    t = P.tex(tex); k = 1.0 / _mean_luma(t["diff"]); n_ = 0
    for m in [m for m in bpy.data.materials if m.name.startswith(prefix) and not m.name.endswith("_lth") and not m.get("spined")]:
        m["spined"] = 1
        p = m.node_tree.nodes.get("Principled BSDF")
        if p is None: continue
        rgb = tuple(p.inputs["Base Color"].default_value)[:3]
        rgb = tuple(c * darken for c in rgb)
        base = R.pbr(m.name + "_lth", t, tile=tile, tint=tuple(min(c * k, 4) for c in rgb), hue_jitter=0.0)
        for nd in base.node_tree.nodes:
            if nd.type == "HUE_SAT": nd.inputs["Saturation"].default_value = 0.2
        N, L = base.node_tree.nodes, base.node_tree.links; pb = N["Principled BSDF"]
        src = pb.inputs["Base Color"].links[0].from_socket
        tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sp.inputs[0])
        cr = N.new("ShaderNodeValToRGB"); L.new(sp.outputs["Z"], cr.inputs[0]); cr.color_ramp.interpolation = "CONSTANT"
        E_ = cr.color_ramp.elements; E_[0].position = 0.0; E_[0].color = (0, 0, 0, 1); E_[1].position = 0.08; E_[1].color = (1, 1, 1, 1)
        for pos, c in ((0.11, (0, 0, 0, 1)), (0.13, (1, 1, 1, 1)), (0.62, (2, 2, 2, 1)), (0.70, (1, 1, 1, 1)), (0.87, (0, 0, 0, 1)), (0.89, (1, 1, 1, 1)), (0.93, (0, 0, 0, 1))):
            e = E_.new(pos); e.color = c
        # value 0 = dark band, 1 = cloth, 2 = gold strip
        dark = N.new("ShaderNodeMixRGB"); dark.blend_type = "MULTIPLY"; dark.inputs["Fac"].default_value = 1; L.new(src, dark.inputs["Color1"]); dark.inputs["Color2"].default_value = (.35, .35, .35, 1)
        sep = N.new("ShaderNodeSeparateColor"); L.new(cr.outputs["Color"], sep.inputs[0])
        isd = N.new("ShaderNodeMath"); isd.operation = "LESS_THAN"; isd.inputs[1].default_value = 0.5; L.new(sep.outputs[0], isd.inputs[0])
        isg = N.new("ShaderNodeMath"); isg.operation = "GREATER_THAN"; isg.inputs[1].default_value = 1.5; L.new(sep.outputs[0], isg.inputs[0])
        m1 = N.new("ShaderNodeMixRGB"); L.new(isd.outputs[0], m1.inputs["Fac"]); L.new(src, m1.inputs["Color1"]); L.new(dark.outputs[0], m1.inputs["Color2"])
        m2 = N.new("ShaderNodeMixRGB"); L.new(isg.outputs[0], m2.inputs["Fac"]); L.new(m1.outputs[0], m2.inputs["Color1"]); m2.inputs["Color2"].default_value = (0.75, 0.55, 0.18, 1)
        L.new(m2.outputs[0], pb.inputs["Base Color"])
        mt = N.new("ShaderNodeMath"); mt.operation = "MULTIPLY"; mt.inputs[1].default_value = 0.9; L.new(isg.outputs[0], mt.inputs[0]); L.new(mt.outputs[0], pb.inputs["Metallic"])
        for o in bpy.context.scene.objects:
            for s in o.material_slots:
                if s.material == m: s.material = base
        n_ += 1
    print(f"DETAILPASS book_spines {n_} materials")

def add_grain(mat, tex, tile=0.6, normal=1.0, amount=1.0):
    """S85: keep a procedural pattern's colours but lay a scanned surface's grain + normal over it (rugs, painted signs)"""
    if isinstance(mat, str): mat = bpy.data.materials.get(mat)
    if mat is None or not mat.use_nodes: return
    t = P.tex(tex); k = 1.0 / _mean_luma(t["diff"]); N, L = mat.node_tree.nodes, mat.node_tree.links; pb = N.get("Principled BSDF")
    if pb is None: return
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / tile,) * 3; L.new(tc.outputs["Object"], mp.inputs[0])
    di = N.new("ShaderNodeTexImage"); di.image = bpy.data.images.load(t["diff"], check_existing=True); L.new(mp.outputs[0], di.inputs[0])
    bw = N.new("ShaderNodeRGBToBW"); L.new(di.outputs[0], bw.inputs[0]); sc_ = N.new("ShaderNodeMath"); sc_.operation = "MULTIPLY"; sc_.inputs[1].default_value = k; L.new(bw.outputs[0], sc_.inputs[0])
    mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs["Fac"].default_value = amount
    bc = pb.inputs["Base Color"]
    if bc.links: L.new(bc.links[0].from_socket, mx.inputs["Color1"])
    else: mx.inputs["Color1"].default_value = bc.default_value
    L.new(sc_.outputs[0], mx.inputs["Color2"]); L.new(mx.outputs[0], bc)
    if "nor" in t and not pb.inputs["Normal"].links:
        ni = N.new("ShaderNodeTexImage"); ni.image = bpy.data.images.load(t["nor"], check_existing=True); ni.image.colorspace_settings.name = "Non-Color"; L.new(mp.outputs[0], ni.inputs[0])
        nm = N.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = normal; L.new(ni.outputs[0], nm.inputs["Color"]); L.new(nm.outputs[0], pb.inputs["Normal"])
    print("DETAILPASS grain", mat.name, tex)
