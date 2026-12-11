import os
"""rickenv: Rick-look environment kit for our Blender cartoon engine (gap audit Dec 6 2026).
Rick's sets (newest videos #21-#25 and most of 01-19) are stylised-realistic 3D: CC0-grade PBR surfaces with
normal maps (cobbles, brick, plaster, planks, roof tiles), real 3D grass and trees, an HDRI sky with real clouds,
a warm sun key, aerial haze and bloom, and no vignette. Our sets are flat-coloured boxes with procedural grain.
Functions (all opt-in; nothing here touches the character rig):
  world_hdri(path, strength, rot_deg)            sky + ambient from an HDRI (Poly Haven, CC0)
  sun(elev_deg, az_deg, energy, color, angle)    sun key matched to the HDRI's sun
  pbr(name, tex, tile, tint, hue_jitter)         PBR material from a phfetch.tex() dict, object-space box projection
  scatter(ground, src_coll, density, scale, seed, max_n)   GN scatter of instances (grass tufts, flowers, pebbles)
  import_gltf(path, name)                        import a Poly Haven glTF model into its own collection (hidden source)
  haze(density, color)                           world volume for depth haze and sun shafts
  grade_rick(scene)                              AgX (base contrast), bloom, no vignette
Asset licences: Poly Haven = CC0 (log ids in ASSETS_LICENCE.md).
"""
import bpy, math, os
from mathutils import Vector

def world_hdri(path, strength=1.0, rot_deg=0.0, bg_strength=None):
    w = bpy.context.scene.world or bpy.data.worlds.new("World"); bpy.context.scene.world = w
    w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links
    for n in list(N): N.remove(n)
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value[2] = math.radians(rot_deg)
    env = N.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(path, check_existing=True)
    bg = N.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = strength
    out = N.new("ShaderNodeOutputWorld")
    L.new(tc.outputs["Generated"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], env.inputs["Vector"]); L.new(env.outputs["Color"], bg.inputs["Color"])
    if bg_strength is None:
        L.new(bg.outputs[0], out.inputs["Surface"])
    else:  # camera sees the sky at bg_strength, lighting uses strength
        bg2 = N.new("ShaderNodeBackground"); bg2.inputs["Strength"].default_value = bg_strength; L.new(env.outputs["Color"], bg2.inputs["Color"])
        lp = N.new("ShaderNodeLightPath"); mx = N.new("ShaderNodeMixShader")
        L.new(lp.outputs["Is Camera Ray"], mx.inputs["Fac"]); L.new(bg.outputs[0], mx.inputs[1]); L.new(bg2.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs["Surface"])
    return w

def sun(elev_deg=38, az_deg=-35, energy=4.5, color=(1.0, 0.93, 0.82), angle_deg=1.5):
    d = bpy.data.lights.new("rk_sun", "SUN"); d.energy = energy; d.color = color; d.angle = math.radians(angle_deg)
    o = bpy.data.objects.new("rk_sun", d); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = (math.radians(90 - elev_deg), 0, math.radians(az_deg)); return o

def pbr(name, tex, tile=2.0, tint=(1, 1, 1), hue_jitter=0.04, rough_mul=1.0, normal=1.0, bump_disp=0.0):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / tile,) * 3
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    def img(key, non_color):
        it = N.new("ShaderNodeTexImage"); it.image = bpy.data.images.load(tex[key], check_existing=True)
        if non_color: it.image.colorspace_settings.name = "Non-Color"
        it.projection = "BOX"; it.projection_blend = 0.2; L.new(mp.outputs["Vector"], it.inputs["Vector"]); return it
    d = img("diff", False)
    # large-scale tint/value variation so repeats don't read as a tile (Rick's surfaces vary across a wall)
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    hv = N.new("ShaderNodeHueSaturation"); L.new(d.outputs["Color"], hv.inputs["Color"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.88; mr.inputs["To Max"].default_value = 1.12; L.new(nz.outputs["Fac"], mr.inputs["Value"])
    L.new(mr.outputs["Result"], hv.inputs["Value"])
    mh = N.new("ShaderNodeMapRange"); mh.inputs["To Min"].default_value = 0.5 - hue_jitter; mh.inputs["To Max"].default_value = 0.5 + hue_jitter; L.new(nz.outputs["Color"], mh.inputs["Value"]); L.new(mh.outputs["Result"], hv.inputs["Hue"])
    ti = N.new("ShaderNodeMixRGB"); ti.blend_type = "MULTIPLY"; ti.inputs["Fac"].default_value = 1.0; ti.inputs["Color2"].default_value = (*tint, 1)
    L.new(hv.outputs["Color"], ti.inputs["Color1"]); L.new(ti.outputs["Color"], p.inputs["Base Color"])
    if "rough" in tex:
        r = img("rough", True); rm = N.new("ShaderNodeMath"); rm.operation = "MULTIPLY"; rm.inputs[1].default_value = rough_mul
        L.new(r.outputs["Color"], rm.inputs[0]); L.new(rm.outputs[0], p.inputs["Roughness"])
    if "nor" in tex:
        n_ = img("nor", True); nm = N.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = normal
        L.new(n_.outputs["Color"], nm.inputs["Color"]); L.new(nm.outputs["Normal"], p.inputs["Normal"])
    p.inputs["Specular IOR Level"].default_value = 0.35
    return m

def import_gltf(path, name):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c)
    for o in new:
        for uc in list(o.users_collection): uc.objects.unlink(o)
        c.objects.link(o)
    return c, new

def hide_source(c):
    # a collection used only as an instance source sits outside the view layer
    lc = bpy.context.view_layer.layer_collection.children.get(c.name)
    if lc: lc.exclude = True

def scatter(ground, src_coll, density=60.0, scale=(0.8, 1.3), seed=0, max_n=None, align=True, mask_vgroup=None):
    ng = bpy.data.node_groups.new("rk_scatter_" + src_coll.name, "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, L = ng.nodes, ng.links
    gi = N.new("NodeGroupInput"); go = N.new("NodeGroupOutput")
    dp = N.new("GeometryNodeDistributePointsOnFaces"); dp.distribute_method = "POISSON"
    dp.inputs["Density Max"].default_value = density; dp.inputs["Distance Min"].default_value = 0.0; dp.inputs["Seed"].default_value = seed
    ci = N.new("GeometryNodeCollectionInfo"); ci.inputs["Collection"].default_value = src_coll; ci.inputs["Separate Children"].default_value = True; ci.inputs["Reset Children"].default_value = True
    ip = N.new("GeometryNodeInstanceOnPoints"); ip.inputs["Pick Instance"].default_value = True
    rr = N.new("FunctionNodeRandomValue"); rr.data_type = "FLOAT_VECTOR"; rr.inputs["Max"].default_value = (0, 0, 6.283); rr.inputs["Seed"].default_value = seed + 1
    rs = N.new("FunctionNodeRandomValue"); rs.data_type = "FLOAT"; rs.inputs[2].default_value = scale[0]; rs.inputs[3].default_value = scale[1]; rs.inputs["Seed"].default_value = seed + 2
    ri = N.new("FunctionNodeRandomValue"); ri.data_type = "INT"; ri.inputs[4].default_value = 0; ri.inputs[5].default_value = 999; ri.inputs["Seed"].default_value = seed + 3
    jn = N.new("GeometryNodeJoinGeometry")
    L.new(gi.outputs[0], dp.inputs["Mesh"]); L.new(dp.outputs["Points"], ip.inputs["Points"]); L.new(ci.outputs[0], ip.inputs["Instance"])
    L.new(rr.outputs[0], ip.inputs["Rotation"]); L.new(rs.outputs[1], ip.inputs["Scale"]); L.new(ri.outputs[2], ip.inputs["Instance Index"])
    L.new(gi.outputs[0], jn.inputs[0]); L.new(ip.outputs[0], jn.inputs[0]); L.new(jn.outputs[0], go.inputs[0])
    md = ground.modifiers.new("rk_scatter", "NODES"); md.node_group = ng
    return md

def haze(start=12.0, depth=120.0, amount=0.35, color=(0.72, 0.80, 0.93)):
    """Aerial haze via the mist pass (a world or box VOLUME blocks the sun and blacks out the HDRI sky in Cycles:
    tested Dec 6). Call before grade_rick(); grade_rick mixes far pixels toward the haze colour."""
    sc = bpy.context.scene; sc.view_layers[0].use_pass_mist = True; sc.view_layers[0].use_pass_z = True
    w = sc.world; w.mist_settings.start = start; w.mist_settings.depth = depth; w.mist_settings.falloff = "QUADRATIC"
    sc["rk_haze"] = (amount, *color)

def grade_rick(scene=None, look="AgX - Base Contrast", exposure=0.0, bloom=True, sat=1.15, dark_desat=0.0, dark_lift=0.0, dark_edge=0.06, tint=None):
    """dark_desat: pull pixels below linear luminance dark_edge toward grey (Rick newest tier darks are ~neutral);
    dark_lift: linear offset added to the darks only (Rick lifts blacks, p2 ~.10-.14 display)."""
    sc = scene or bpy.context.scene
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = look; sc.view_settings.exposure = exposure
    sc.use_nodes = True; nt = sc.node_tree; N, L = nt.nodes, nt.links
    for n in list(N): N.remove(n)
    rl = N.new("CompositorNodeRLayers"); comp = N.new("CompositorNodeComposite"); img = rl.outputs["Image"]
    if "rk_haze" in sc.keys():
        a, *c = sc["rk_haze"]
        mx = N.new("CompositorNodeMixRGB"); mx.inputs[2].default_value = (*c, 1)
        mm = N.new("CompositorNodeMath"); mm.operation = "MULTIPLY"; mm.inputs[1].default_value = a
        sky = N.new("CompositorNodeMath"); sky.operation = "LESS_THAN"; sky.inputs[1].default_value = 5000.0   # haze geometry only, the sky keeps its blue
        L.new(rl.outputs["Depth"], sky.inputs[0]); m2 = N.new("CompositorNodeMath"); m2.operation = "MULTIPLY"
        L.new(rl.outputs["Mist"], mm.inputs[0]); L.new(mm.outputs[0], m2.inputs[0]); L.new(sky.outputs[0], m2.inputs[1]); L.new(m2.outputs[0], mx.inputs[0]); L.new(img, mx.inputs[1]); img = mx.outputs[0]
    if dark_desat or dark_lift:
        bw = N.new("CompositorNodeRGBToBW"); L.new(img, bw.inputs[0])
        mr = N.new("CompositorNodeMapRange"); mr.use_clamp = True
        mr.inputs["From Min"].default_value = 0.0; mr.inputs["From Max"].default_value = dark_edge
        mr.inputs["To Min"].default_value = 1.0; mr.inputs["To Max"].default_value = 0.0; L.new(bw.outputs[0], mr.inputs[0])
        if dark_desat:
            f = N.new("CompositorNodeMath"); f.operation = "MULTIPLY"; f.inputs[1].default_value = dark_desat; L.new(mr.outputs[0], f.inputs[0])
            mx = N.new("CompositorNodeMixRGB"); L.new(f.outputs[0], mx.inputs[0]); L.new(img, mx.inputs[1]); L.new(bw.outputs[0], mx.inputs[2]); img = mx.outputs[0]
        if dark_lift:
            f2 = N.new("CompositorNodeMath"); f2.operation = "MULTIPLY"; f2.inputs[1].default_value = dark_lift; L.new(mr.outputs[0], f2.inputs[0])
            ad = N.new("CompositorNodeMixRGB"); ad.blend_type = "ADD"; ad.inputs[0].default_value = 1.0
            L.new(img, ad.inputs[1]); L.new(f2.outputs[0], ad.inputs[2]); img = ad.outputs[0]
    if tint:   # whole-frame colour cast, e.g. Rick #21 dusk magenta (multiply, before saturation)
        tm = N.new("CompositorNodeMixRGB"); tm.blend_type = "MULTIPLY"; tm.inputs[0].default_value = 1.0; tm.inputs[2].default_value = (*tint, 1)
        L.new(img, tm.inputs[1]); img = tm.outputs[0]
    if os.environ.get("RKFIN") == "1":   # Dec 9 Rick finish layer (rickfinish.py)
        import rickfinish as _rf
        if os.environ.get("PSKY") == "1": _rf.painted_sky(sc.world)
        if os.environ.get("HEROCU") == "1": _rf.hero_cumulus(sc)   # S176 one big lit volumetric cumulus (Rick #24 day sky)
        sc.cycles.light_sampling_threshold = float(os.environ.get("LIGHTTHR", "0.01"))   # S121: tested 0, did not cause the deck disc; Blender default kept
        img = _rf.comp_finish(N, L, img)
        if os.environ.get("FGD") == "1": _rf.fg_sliver(sc)
        if float(os.environ.get("GROUNDW", "0")) > 0: _rf.warm_ground(sc)
        if os.environ.get("FLATMAT", "0") == "1": _rf.flatten_mats(sc)
        if float(os.environ.get("DOFF", "0")) > 0: print("RKDOF focus", _rf.dof(sc))
        if float(os.environ.get("STYLISE", "0")) > 0: print("STYLISED", _rf.stylise_textures(float(os.environ["STYLISE"])))
        if os.environ.get("FIREB"): _rf.fire_barrel(tuple(float(v) for v in os.environ["FIREB"].split(",")))
    if sat != 1.0:
        hs = N.new("CompositorNodeHueSat"); hs.inputs["Saturation"].default_value = sat; L.new(img, hs.inputs["Image"]); img = hs.outputs["Image"]
    if bloom:
        gl = N.new("CompositorNodeGlare"); gl.glare_type = "FOG_GLOW"; gl.threshold = float(os.environ.get("GLOWTH", "0.85")); gl.size = int(os.environ.get("GLOWSIZE", "7")); gl.mix = float(os.environ.get("GLOWMIX", "-0.7")); gl.quality = "MEDIUM"
        L.new(img, gl.inputs["Image"]); img = gl.outputs["Image"]
    L.new(img, comp.inputs["Image"])

def gpu():
    """Use the GPU on the PC (OPTIX, else CUDA); stays on CPU where none exists (cloud)."""
    import os
    if os.name != "nt": return False
    pr = bpy.context.preferences.addons["cycles"].preferences
    for t in ("OPTIX", "CUDA"):
        try:
            pr.compute_device_type = t; pr.get_devices()
            if any(d.type == t for d in pr.devices):
                for d in pr.devices: d.use = d.type == t
                bpy.context.scene.cycles.device = "GPU"; print("GPU", t); return True
        except Exception: pass
    return False

def slab(name, size=1.1, c1=(0.62, 0.46, 0.28), c2=(0.54, 0.39, 0.23), mortar=(0.30, 0.22, 0.16), line=0.012, bump=0.15, noise=0.06):
    """Rick-style ground: big smooth slabs, thin dark joints, low-frequency colour drift only (gap audit G2: Rick's
    non-edge texture 4.6 vs 8 for photo cobbles). Object-space so it needs no UVs."""
    import bpy
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); br = N.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 1.0 / size; br.inputs["Mortar Size"].default_value = line; br.inputs["Mortar Smooth"].default_value = 0.3
    br.inputs["Brick Width"].default_value = 1.0; br.inputs["Row Height"].default_value = 0.7; br.offset = 0.5
    br.inputs["Color1"].default_value = (*c1, 1); br.inputs["Color2"].default_value = (*c2, 1); br.inputs["Mortar"].default_value = (*mortar, 1)
    L.new(tc.outputs["Object"], br.inputs["Vector"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35; nz.inputs["Detail"].default_value = 1.0
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "OVERLAY"; mix.inputs["Factor"].default_value = noise
    L.new(br.outputs["Color"], mix.inputs[6]); L.new(nz.outputs["Color"], mix.inputs[7]); L.new(mix.outputs[2], p.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; L.new(br.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.75
    return m
