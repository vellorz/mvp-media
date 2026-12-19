"""rickset: environment helpers for Rick's newest-five (#21-#25) semi-real 'game-engine' sets.
Research kit (sets thread, Dec 7 2026). Builds on rickenv.py. All CC0 / procedural.
  blade_clump(name, n, h, w, seed, cols)   stylised grass clump: tapered curved blades, dark root -> light tip, translucent
  grass_mat(name, base, tip)               two-tone blade material with back-light translucency (Rick's sunlit grass glow)
  lawn_mat(name, c1, c2)                   mown lawn: smooth green with large soft value drift (no photo texture)
  field_mat(name, c1, c2, rows)            ploughed/dry field with row stripes running to the horizon
  flat_mat(name, rgb, rough)               plain principled colour
  post_and_wire(x, y0, y1, step)           fence posts + 3 wires along +Y
  cloud_cards(n, seed, dist, alt)          soft stylised cumulus billboards (2-tone, grey bellies) for a painted-style sky
  sky_grad(zen, hor, sun_dir)              gradient sky world (Rick day palette G50) + sun glow, optional HDRI lighting only
"""
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix

def flat_mat(name, rgb, rough=0.6, spec=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough
    p.inputs["Specular IOR Level"].default_value = spec; return m

def grass_mat(name="rk_grass", base=(0.05, 0.16, 0.02), tip=(0.42, 0.62, 0.10), trans=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    p = N["Principled BSDF"]; out = N["Material Output"]
    at = N.new("ShaderNodeAttribute"); at.attribute_name = "h"; at.attribute_type = "GEOMETRY"
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*base, 1); cr.color_ramp.elements[1].color = (*tip, 1)
    cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[1].position = 0.85
    L.new(at.outputs["Fac"], cr.inputs["Fac"])
    # per-instance hue/value jitter
    oi = N.new("ShaderNodeObjectInfo"); hs = N.new("ShaderNodeHueSaturation")
    mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.8; mr.inputs["To Max"].default_value = 1.15
    L.new(oi.outputs["Random"], mr.inputs["Value"]); L.new(mr.outputs["Result"], hs.inputs["Value"])
    mh = N.new("ShaderNodeMapRange"); mh.inputs["To Min"].default_value = 0.47; mh.inputs["To Max"].default_value = 0.53
    L.new(oi.outputs["Random"], mh.inputs["Value"]); L.new(mh.outputs["Result"], hs.inputs["Hue"])
    L.new(cr.outputs["Color"], hs.inputs["Color"]); L.new(hs.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.55; p.inputs["Specular IOR Level"].default_value = 0.35
    tr = N.new("ShaderNodeBsdfTranslucent"); L.new(hs.outputs["Color"], tr.inputs["Color"])
    mx = N.new("ShaderNodeMixShader"); mx.inputs["Fac"].default_value = trans
    L.new(p.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs["Surface"])
    return m

def blade_clump(name, n=24, h=(0.25, 0.45), w=0.012, spread=0.10, seed=0, mat=None, lean=0.35, segs=4):
    rnd = random.Random(seed); me = bpy.data.meshes.new(name); bm = bmesh.new()
    hl = bm.verts.layers.float.new("h")
    for b in range(n):
        H = rnd.uniform(*h); r = spread * math.sqrt(rnd.random()); a = rnd.uniform(0, 6.283)
        base = Vector((r * math.cos(a), r * math.sin(a), 0)); yaw = rnd.uniform(0, 6.283)
        d = Vector((math.cos(yaw), math.sin(yaw), 0)); side = Vector((-d.y, d.x, 0))
        bend = rnd.uniform(0.1, lean); prev = None
        for s in range(segs + 1):
            t = s / segs; ww = w * (1 - t) ** 0.8 + 0.0005
            c = base + d * (bend * H * t * t) + Vector((0, 0, H * t * (1 - 0.25 * bend * t)))
            v1 = bm.verts.new(c - side * ww); v2 = bm.verts.new(c + side * ww)
            v1[hl] = t; v2[hl] = t
            if prev: bm.faces.new((prev[0], prev[1], v2, v1))
            prev = (v1, v2)
    bm.to_mesh(me); bm.free()
    # bmesh float layer -> mesh attribute named "h"
    o = bpy.data.objects.new(name, me)
    if mat: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return o

def lawn_mat(name="rk_lawn", c1=(0.16, 0.36, 0.05), c2=(0.22, 0.42, 0.07), scale=0.08, stripes=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 2.0
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*c1, 1); cr.color_ramp.elements[1].color = (*c2, 1)
    cr.color_ramp.elements[0].position = 0.35; cr.color_ramp.elements[1].position = 0.65
    L.new(nz.outputs["Fac"], cr.inputs["Fac"])
    # fine blade speckle, very low contrast (Rick lawns read smooth at distance)
    nz2 = N.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 60; L.new(tc.outputs["Object"], nz2.inputs["Vector"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "OVERLAY"; mx.inputs["Factor"].default_value = 0.10
    L.new(cr.outputs["Color"], mx.inputs[6]); L.new(nz2.outputs["Color"], mx.inputs[7]); L.new(mx.outputs[2], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.85; p.inputs["Specular IOR Level"].default_value = 0.25
    return m

def field_mat(name="rk_field", c1=(0.42, 0.33, 0.20), c2=(0.30, 0.23, 0.14), rows=1.2, axis="Y"):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"
    wv.bands_direction = "X" if axis == "Y" else "Y"
    wv.inputs["Scale"].default_value = rows; wv.inputs["Distortion"].default_value = 0.6; wv.inputs["Detail"].default_value = 1.0
    L.new(tc.outputs["Object"], wv.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*c2, 1); cr.color_ramp.elements[1].color = (*c1, 1)
    L.new(wv.outputs["Fac"], cr.inputs["Fac"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.02; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "OVERLAY"; mx.inputs["Factor"].default_value = 0.35
    L.new(cr.outputs["Color"], mx.inputs[6]); L.new(nz.outputs["Color"], mx.inputs[7]); L.new(mx.outputs[2], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.9; return m

def post_and_wire(x=-2.0, y0=-5, y1=400, step=3.2, h=1.2, col=None):
    col = col or bpy.context.scene.collection
    pm = flat_mat("rk_post", (0.07, 0.05, 0.04), 0.8); wm = flat_mat("rk_wire", (0.15, 0.15, 0.15), 0.4, 0.5)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.05, depth=h, location=(0, 0, 0)); src = bpy.context.object
    src.data.materials.append(pm); src.location = (x, y0, h / 2); src.name = "rk_post_src"
    n = int((y1 - y0) / step); k = 0
    for i in range(1, n):
        o = src.copy(); o.location = (x, y0 + i * step, h / 2); col.objects.link(o); k += 1
    for zz in (0.45, 0.75, 1.05):
        cu = bpy.data.curves.new("wire", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.004
        sp = cu.splines.new("POLY"); sp.points.add(1); sp.points[0].co = (x, y0, zz, 1); sp.points[1].co = (x, y1, zz, 1)
        o = bpy.data.objects.new("wire", cu); o.data.materials.append(wm); col.objects.link(o)
    return k

def cloud_mat(name="rk_cloud", top=(1.0, 1.0, 1.0), belly=(0.62, 0.66, 0.74), soft=0.35, seed=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; m.blend_method = "BLEND"
    N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs[0])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 4.0; nz.inputs["Roughness"].default_value = 0.55
    nz.noise_dimensions = "4D"; nz.inputs["W"].default_value = seed
    L.new(tc.outputs["Generated"], nz.inputs["Vector"])
    # elliptical falloff
    gr = N.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"
    mp = N.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-1.0, -1.0, -0.5); mp.inputs["Scale"].default_value = (2.0, 2.0, 1)
    L.new(tc.outputs["Generated"], mp.inputs["Vector"]); L.new(mp.outputs[0], gr.inputs["Vector"])
    ad = N.new("ShaderNodeMath"); ad.operation = "MULTIPLY"; L.new(gr.outputs["Fac"], ad.inputs[0]); L.new(nz.outputs["Fac"], ad.inputs[1])
    ad2 = N.new("ShaderNodeMath"); ad2.operation = "MULTIPLY"; ad2.inputs[1].default_value = 2.6; L.new(ad.outputs[0], ad2.inputs[0])
    flat_bottom = N.new("ShaderNodeMapRange"); flat_bottom.inputs["From Min"].default_value = 0.30; flat_bottom.inputs["From Max"].default_value = 0.42
    L.new(sep.outputs["Y"], flat_bottom.inputs["Value"])
    a3 = N.new("ShaderNodeMath"); a3.operation = "MULTIPLY"; L.new(ad2.outputs[0], a3.inputs[0]); L.new(flat_bottom.outputs["Result"], a3.inputs[1])
    alpha = N.new("ShaderNodeMapRange"); alpha.inputs["From Min"].default_value = 0.30; alpha.inputs["From Max"].default_value = 0.30 + soft
    L.new(a3.outputs[0], alpha.inputs["Value"])
    # belly shading by height in card
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*belly, 1); cr.color_ramp.elements[1].color = (*top, 1)
    cr.color_ramp.elements[0].position = 0.35; cr.color_ramp.elements[1].position = 0.75
    L.new(sep.outputs["Y"], cr.inputs["Fac"])
    em = N.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 1.0; L.new(cr.outputs["Color"], em.inputs["Color"])
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
    L.new(alpha.outputs["Result"], mx.inputs["Fac"]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    lp = N.new("ShaderNodeLightPath"); mx2 = N.new("ShaderNodeMixShader")   # invisible to shadows/GI
    L.new(lp.outputs["Is Camera Ray"], mx2.inputs["Fac"]); L.new(tr.outputs[0], mx2.inputs[1]); L.new(mx.outputs[0], mx2.inputs[2])
    L.new(mx2.outputs[0], out.inputs["Surface"])
    return m

def cloud_cards(cam, n=8, seed=3, dist=(600, 1400), alt=(120, 420), size=(250, 650), yaw_span=50, brightness=1.0, belly=(0.62, 0.66, 0.74)):
    rnd = random.Random(seed); objs = []
    fwd = cam.matrix_world.to_3x3() @ Vector((0, 0, -1)); base_yaw = math.atan2(fwd.y, fwd.x)
    for i in range(n):
        d = rnd.uniform(*dist); yaw = base_yaw + math.radians(rnd.uniform(-yaw_span, yaw_span))
        pos = cam.location + Vector((math.cos(yaw) * d, math.sin(yaw) * d, 0)); pos.z = rnd.uniform(*alt)
        s = rnd.uniform(*size)
        bpy.ops.mesh.primitive_plane_add(size=1, location=pos); o = bpy.context.object
        o.scale = (s, s * rnd.uniform(0.35, 0.55), 1)
        dirv = (cam.location - pos); o.rotation_euler = (math.radians(90), 0, math.atan2(dirv.y, dirv.x) - math.radians(90) + math.pi)
        o.data.materials.append(cloud_mat(f"rk_cloud{i}", top=tuple(min(1, brightness) for _ in range(3)), belly=belly, seed=rnd.uniform(0, 50)))
        o.visible_shadow = False; objs.append(o)
    return objs

def sky_grad(zen=(0.024, 0.061, 0.356), hor=(0.48, 0.62, 0.78), strength=1.0, hdri=None, hdri_strength=1.0, sun_glow=None):
    """Camera sees a smooth gradient sky (Rick G50 day zenith sRGB (42,70,162), lighter toward the horizon);
    lighting comes from the HDRI when given. sun_glow=(dir Vector, strength) adds a soft halo."""
    w = bpy.context.scene.world or bpy.data.worlds.new("World"); bpy.context.scene.world = w
    w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links
    for x in list(N): N.remove(x)
    out = N.new("ShaderNodeOutputWorld"); tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Generated"], sep.inputs[0])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.0; mr.inputs["From Max"].default_value = 0.55
    L.new(sep.outputs["Z"], mr.inputs["Value"])
    pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 0.6; L.new(mr.outputs["Result"], pw.inputs[0])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*hor, 1); cr.color_ramp.elements[1].color = (*zen, 1)
    L.new(pw.outputs[0], cr.inputs["Fac"])
    col = cr.outputs["Color"]
    if sun_glow:
        d, s = sun_glow
        dp = N.new("ShaderNodeVectorMath"); dp.operation = "DOT_PRODUCT"; dp.inputs[1].default_value = tuple(d.normalized())
        L.new(tc.outputs["Generated"], dp.inputs[0])
        g = N.new("ShaderNodeMapRange"); g.inputs["From Min"].default_value = 0.90; g.inputs["From Max"].default_value = 1.0
        L.new(dp.outputs["Value"], g.inputs["Value"])
        g2 = N.new("ShaderNodeMath"); g2.operation = "POWER"; g2.inputs[1].default_value = 3.0; L.new(g.outputs["Result"], g2.inputs[0])
        ad = N.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; ad.inputs[7].default_value = (1.0 * s, 0.92 * s, 0.75 * s, 1)
        L.new(g2.outputs[0], ad.inputs["Factor"]); L.new(col, ad.inputs[6]); col = ad.outputs[2]
    bgc = N.new("ShaderNodeBackground"); bgc.inputs["Strength"].default_value = strength; L.new(col, bgc.inputs["Color"])
    if hdri:
        env = N.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(hdri, check_existing=True)
        bgl = N.new("ShaderNodeBackground"); bgl.inputs["Strength"].default_value = hdri_strength; L.new(env.outputs["Color"], bgl.inputs["Color"])
        lp = N.new("ShaderNodeLightPath"); mx = N.new("ShaderNodeMixShader")
        L.new(lp.outputs["Is Camera Ray"], mx.inputs["Fac"]); L.new(bgl.outputs[0], mx.inputs[1]); L.new(bgc.outputs[0], mx.inputs[2])
        L.new(mx.outputs[0], out.inputs["Surface"])
    else:
        L.new(bgc.outputs[0], out.inputs["Surface"])
    return w

def char_card(img, loc, height=1.15, yaw=0.0, name="char"):
    im = bpy.data.images.load(img, check_existing=True); ar = im.size[0] / im.size[1]
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = bpy.context.object; o.name = name
    o.scale = (height * ar, height, 1); o.rotation_euler = (math.radians(90), 0, yaw)
    o.location.z = loc[2] + height / 2
    m = bpy.data.materials.new(name + "_m"); m.use_nodes = True; m.blend_method = "CLIP"
    N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    t = N.new("ShaderNodeTexImage"); t.image = im; L.new(t.outputs["Color"], p.inputs["Base Color"]); L.new(t.outputs["Alpha"], p.inputs["Alpha"])
    p.inputs["Roughness"].default_value = 0.8; p.inputs["Specular IOR Level"].default_value = 0.1
    o.data.materials.append(m); return o

def sculpt_rock_mat(name="rk_sculptrock", base=(0.50, 0.33, 0.18), light=(0.66, 0.47, 0.28), crack=(0.16, 0.09, 0.05), plate=1.2, crack_w=0.012, speck=0.10):
    """Rick #23-style stylised-real rock: big smooth plates, thin dark cracks along plate edges, fine sandy speckle.
    Not a photo scan: realism comes from shape + light + fine grain."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord")
    wn = N.new("ShaderNodeTexNoise"); wn.inputs["Scale"].default_value = 1.5; wn.inputs["Detail"].default_value = 3
    L.new(tc.outputs["Object"], wn.inputs["Vector"])
    wm = N.new("ShaderNodeMix"); wm.data_type = "VECTOR"; wm.inputs["Factor"].default_value = 0.35
    L.new(tc.outputs["Object"], wm.inputs[4]); L.new(wn.outputs["Color"], wm.inputs[5])
    vo = N.new("ShaderNodeTexVoronoi"); vo.feature = "DISTANCE_TO_EDGE"; vo.inputs["Scale"].default_value = plate
    L.new(wm.outputs[1], vo.inputs["Vector"])
    vc = N.new("ShaderNodeTexVoronoi"); vc.inputs["Scale"].default_value = plate; L.new(wm.outputs[1], vc.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*base, 1); cr.color_ramp.elements[1].color = (*light, 1)
    L.new(vc.outputs["Distance"], cr.inputs["Fac"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 180; nz.inputs["Detail"].default_value = 4; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "OVERLAY"; mx.inputs["Factor"].default_value = speck
    L.new(cr.outputs["Color"], mx.inputs[6]); L.new(nz.outputs["Color"], mx.inputs[7])
    ck = N.new("ShaderNodeMapRange"); ck.inputs["From Min"].default_value = 0.0; ck.inputs["From Max"].default_value = crack_w
    L.new(vo.outputs["Distance"], ck.inputs["Value"])
    mx2 = N.new("ShaderNodeMix"); mx2.data_type = "RGBA"; mx2.inputs[6].default_value = (*crack, 1)
    L.new(ck.outputs["Result"], mx2.inputs["Factor"]); L.new(mx.outputs[2], mx2.inputs[7]); L.new(mx2.outputs[2], p.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; L.new(ck.outputs["Result"], bp.inputs["Height"])
    bp2 = N.new("ShaderNodeBump"); bp2.inputs["Strength"].default_value = 0.08; L.new(nz.outputs["Fac"], bp2.inputs["Height"]); L.new(bp.outputs["Normal"], bp2.inputs["Normal"])
    L.new(bp2.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = 0.85
    return m

def kb(path, loc, rz=0.0, s=1.0):
    """Kitbash: import a glTF (Poly Haven CC0) and place its roots at loc, rotated rz degrees, scaled s."""
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.parent is None:
            o.location = Vector(loc) + o.location * s; o.rotation_euler[2] += math.radians(rz); o.scale = (s, s, s)
    return new

def dry_tuft_mat():
    return grass_mat("rk_drygrass", base=(0.10, 0.08, 0.04), tip=(0.55, 0.48, 0.30), trans=0.3)

def pine_mat(name="rk_pine", c1=(0.62, 0.42, 0.20), c2=(0.50, 0.32, 0.14), boards=3.0, groove=(0.18, 0.10, 0.05)):
    """Rick-style clean stylised pine: light warm wood, soft wave grain, dark grooves between boards (object Z)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord")
    wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "X"; wv.inputs["Scale"].default_value = 3.0
    wv.inputs["Distortion"].default_value = 6.0; wv.inputs["Detail"].default_value = 3; L.new(tc.outputs["Object"], wv.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*c2, 1); cr.color_ramp.elements[1].color = (*c1, 1)
    L.new(wv.outputs["Fac"], cr.inputs["Fac"])
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sp.inputs[0])
    mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = boards; L.new(sp.outputs["Z"], mu.inputs[0])
    fr = N.new("ShaderNodeMath"); fr.operation = "FRACT"; L.new(mu.outputs[0], fr.inputs[0])
    gv = N.new("ShaderNodeMapRange"); gv.inputs["From Min"].default_value = 0.0; gv.inputs["From Max"].default_value = 0.035
    gv.inputs["To Min"].default_value = 1.0; gv.inputs["To Max"].default_value = 0.0; L.new(fr.outputs[0], gv.inputs["Value"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (*groove, 1)
    L.new(gv.outputs["Result"], mx.inputs["Factor"]); L.new(cr.outputs["Color"], mx.inputs[6]); L.new(mx.outputs[2], p.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.4; bp.invert = True; L.new(gv.outputs["Result"], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = 0.7
    return m

def stylised_crate(loc, size=(0.9, 0.6, 0.6), rz=0.0, label=None, mat=None, frame_mat=None):
    """Clean plank crate like Rick's (#23 'CANDLES 40 LBS'): bevelled body with board grooves + corner/edge battens + optional stencil."""
    mat = mat or bpy.data.materials.get("rk_pine") or pine_mat()
    frame_mat = frame_mat or bpy.data.materials.get("rk_pine_dk") or pine_mat("rk_pine_dk", c1=(0.50, 0.32, 0.15), c2=(0.40, 0.25, 0.11), boards=1.0)
    sx, sy, sz = size; objs = []
    bpy.ops.mesh.primitive_cube_add(size=1, location=(loc[0], loc[1], loc[2] + sz / 2)); b = bpy.context.object
    b.scale = size; bpy.ops.object.transform_apply(scale=True); b.data.materials.append(mat)
    bv = b.modifiers.new("bv", "BEVEL"); bv.width = 0.012; bv.segments = 2; objs.append(b)
    t = 0.045
    for ex in (-1, 1):
        for ey in (-1, 1):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(loc[0] + ex * (sx / 2 - t / 2 + 0.004), loc[1] + ey * (sy / 2 - t / 2 + 0.004), loc[2] + sz / 2))
            o = bpy.context.object; o.scale = (t, t, sz + 0.006); o.data.materials.append(frame_mat); objs.append(o)
    for ez in (0, 1):
        for ey in (-1, 1):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(loc[0], loc[1] + ey * (sy / 2 + 0.004), loc[2] + t / 2 + ez * (sz - t)))
            o = bpy.context.object; o.scale = (sx, 0.02, t); o.data.materials.append(frame_mat); objs.append(o)
    if label:
        ink = bpy.data.materials.get("rk_stencil") or flat_mat("rk_stencil", (0.12, 0.06, 0.03), 0.8)
        for k, line in enumerate(label.split("\n")):
            bpy.ops.object.text_add(location=(loc[0], loc[1] - sy / 2 - 0.006, loc[2] + sz * (0.62 - 0.2 * k)))
            tx = bpy.context.object; tx.data.body = line; tx.data.size = sz * (0.16 if k == 0 else 0.11); tx.data.align_x = "CENTER"
            tx.rotation_euler = (math.radians(90), 0, 0); tx.data.materials.append(ink); objs.append(tx)
    piv = Vector(loc)
    for o in objs:
        if rz:
            d = o.location - piv; o.location = piv + Vector((d.x * math.cos(math.radians(rz)) - d.y * math.sin(math.radians(rz)), d.x * math.sin(math.radians(rz)) + d.y * math.cos(math.radians(rz)), d.z))
            o.rotation_euler[2] += math.radians(rz)
    return objs

def bark_mat(name="rk_bark", c1=(0.16, 0.12, 0.09), c2=(0.07, 0.05, 0.04)):
    """Rick #24 grooved bark: long vertical ridges (wave bands along Z, distorted), dark grooves, strong bump."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (6, 6, 0.6)
    L.new(tc.outputs["Object"], mp.inputs[0])
    wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "X"; wv.inputs["Scale"].default_value = 1.6
    wv.inputs["Distortion"].default_value = 4.0; wv.inputs["Detail"].default_value = 4; wv.inputs["Detail Scale"].default_value = 1.5
    L.new(mp.outputs[0], wv.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*c2, 1); cr.color_ramp.elements[1].color = (*c1, 1)
    cr.color_ramp.elements[0].position = 0.35; L.new(wv.outputs["Fac"], cr.inputs["Fac"]); L.new(cr.outputs["Color"], p.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.8; bp.inputs["Distance"].default_value = 0.05
    L.new(wv.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = 0.85
    return m

def leaf_mat(name="rk_leaf", dark=(0.05, 0.14, 0.02), light=(0.30, 0.55, 0.08)):
    """Leaf card: procedural ellipse alpha, colour varies per card (Object Info random), translucent for backlight."""
    m = bpy.data.materials.new(name); m.use_nodes = True; m.blend_method = "CLIP" if hasattr(m, "blend_method") else None
    N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    uv = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(uv.outputs["UV"], sp.inputs[0])
    # ellipse: ((u-.5)/.5)^2 + ((v-.5)/.32)^2 < 1  (approx via vector length of scaled centred UV)
    mp = N.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-0.5, -0.5, 0); mp.inputs["Scale"].default_value = (2.0, 3.1, 1)
    L.new(uv.outputs["UV"], mp.inputs[0])
    ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(mp.outputs[0], ln.inputs[0])
    lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 1.0; L.new(ln.outputs["Value"], lt.inputs[0])
    L.new(lt.outputs[0], p.inputs["Alpha"])
    oi = N.new("ShaderNodeObjectInfo"); at = N.new("ShaderNodeAttribute"); at.attribute_type = "INSTANCER"; at.attribute_name = "rk_shade"
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*dark, 1); cr.color_ramp.elements[1].color = (*light, 1)
    L.new(at.outputs["Fac"], cr.inputs["Fac"]); L.new(cr.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.6
    try:
        p.inputs["Subsurface Weight"].default_value = 0.0
        tr = p.inputs.get("Transmission Weight"); 
    except Exception: pass
    return m

def stylised_tree(loc, height=7.0, trunk_r=0.35, n_clumps=9, seed=1, leaf_size=0.22, density=60.0, n_limbs=5, limb_len=(0.35, 0.55), limb_tilt=(50, 78), spread=0.25, clump_r=(0.09, 0.15), twigs=0, mass=None):
    """Rick #24-style lone tree: tapered grooved trunk, 4-5 thick branches, canopy = clumps of leaf cards on spheres
    (dark inside, light outer leaves). Returns list of objects."""
    import bmesh
    rnd = random.Random(seed); objs = []; x, y, z = loc
    bk = bpy.data.materials.get("rk_bark") or bark_mat()
    # lofted trunk: gentle taper, exponential root flare, 5 twisting lobes (Rick #24 trunk is ridged, not a cone)
    me = bpy.data.meshes.new("trunk"); bm = bmesh.new(); NS, NR = 40, 24; TH = height * 0.62; rings = []
    for j in range(NR + 1):
        h = TH * (j / NR) ** 1.3; tw = h / TH * 1.2
        rr = trunk_r * (1.0 - 0.3 * h / TH) * (1.0 + 0.9 * math.exp(-h / (0.07 * height)))
        rings.append([bm.verts.new((x + rr * (1 + 0.07 * math.sin(5 * th + tw)) * math.cos(th), y + rr * (1 + 0.07 * math.sin(5 * th + tw)) * math.sin(th), z + h - 0.05))
                      for th in [2 * math.pi * k / NS for k in range(NS)]])
    for j in range(NR):
        for k in range(NS):
            bm.faces.new((rings[j][k], rings[j][(k + 1) % NS], rings[j + 1][(k + 1) % NS], rings[j + 1][k]))
    bm.to_mesh(me); bm.free(); t = bpy.data.objects.new("trunk", me); bpy.context.collection.objects.link(t)
    for f in me.polygons: f.use_smooth = True
    t.data.materials.append(bk); objs.append(t)
    tops = []
    for i in range(n_limbs):
        ang = 2 * math.pi * i / n_limbs + rnd.uniform(-0.4, 0.4); tilt = math.radians(rnd.uniform(*limb_tilt)); ln = height * rnd.uniform(*limb_len)
        base = Vector((x, y, z + height * rnd.uniform(0.5, 0.6)))
        d = Vector((math.sin(tilt) * math.cos(ang), math.sin(tilt) * math.sin(ang), math.cos(tilt)))
        tip = base + d * ln; tip.z += ln * 0.25                      # limbs bend upward toward the tip
        midp = base + d * ln * 0.5 + Vector((0, 0, -ln * 0.05))
        cu = bpy.data.curves.new(f"limb{i}", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = trunk_r * 0.5; cu.bevel_resolution = 3
        sp = cu.splines.new("BEZIER"); sp.bezier_points.add(2)
        for k, (pt, rad) in enumerate([(base, 1.0), (midp, 0.7), (tip, 0.3)]):
            bp_ = sp.bezier_points[k]; bp_.co = pt; bp_.handle_left_type = bp_.handle_right_type = "AUTO"; bp_.radius = rad
        b = bpy.data.objects.new(f"limb{i}", cu); bpy.context.scene.collection.objects.link(b); b.data.materials.append(bk); objs.append(b)
        tops.append(tip); tops.append(base + d * ln * 0.65 + Vector((0, 0, ln * 0.2)))
        for k in range(twigs):   # oak: secondary branches off each limb, visible through canopy gaps (Rick #24)
            f_ = rnd.uniform(0.35, 0.8); p0 = base + d * ln * f_ + Vector((0, 0, ln * 0.25 * f_ * f_))
            a2 = ang + rnd.uniform(-1.2, 1.2); d2 = Vector((math.cos(a2) * 0.8, math.sin(a2) * 0.8, rnd.uniform(0.3, 0.8))).normalized(); l2 = ln * rnd.uniform(0.3, 0.5)
            cu2 = bpy.data.curves.new(f"twig{i}{k}", "CURVE"); cu2.dimensions = "3D"; cu2.bevel_depth = trunk_r * 0.22; cu2.bevel_resolution = 2
            sp2 = cu2.splines.new("POLY"); sp2.points.add(1); sp2.points[0].co = (*p0, 1); sp2.points[0].radius = 1.0; sp2.points[1].co = (*(p0 + d2 * l2), 1); sp2.points[1].radius = 0.35
            b2 = bpy.data.objects.new(f"twig{i}{k}", cu2); bpy.context.scene.collection.objects.link(b2); b2.data.materials.append(bk); objs.append(b2)
            tops.append(p0 + d2 * l2)
    lm = bpy.data.materials.get("rk_leaf") or leaf_mat()
    bpy.ops.mesh.primitive_plane_add(size=leaf_size); leaf = bpy.context.object; leaf.data.materials.append(lm)
    lc = bpy.data.collections.new(f"rk_leafsrc{seed}"); bpy.context.scene.collection.children.link(lc)
    for c_ in list(leaf.users_collection): c_.objects.unlink(leaf)
    lc.objects.link(leaf); bpy.context.view_layer.layer_collection.children[lc.name].exclude = True
    canopy_c = Vector((x, y, z + height * 0.82))
    centres = tops + [canopy_c + Vector((rnd.uniform(-1, 1) * height * spread, rnd.uniform(-1, 1) * height * spread, rnd.uniform(-0.1, 0.25) * height)) for _ in range(max(0, n_clumps - len(tops)))]
    if mass:   # oak: one continuous canopy mass = many overlapping clumps filling a wide flattened ellipsoid (rx, rz, zc as x height)
        rx, rz, zc = mass; centres = []
        while len(centres) < n_clumps:
            u, v, w_ = rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)
            if u * u + v * v + w_ * w_ > 1: continue
            if w_ < -0.3 and rnd.random() < 0.6: continue   # flatter, fuller top; open underside shows the limbs
            centres.append(Vector((x + u * rx * height, y + v * rx * height, z + (zc + w_ * rz) * height)))
    for i, c in enumerate(centres):
        r = height * rnd.uniform(*clump_r)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r, location=c); cl = bpy.context.object
        cl.scale = (1, 1, rnd.uniform(0.7, 0.9))
        inner = bpy.data.materials.get("rk_leafin") or flat_mat("rk_leafin", (0.03, 0.08, 0.015), 0.9)
        cl.data.materials.append(inner)
        ng = bpy.data.node_groups.new(f"rk_leaves{i}", "GeometryNodeTree")
        ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry"); ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
        Nn, Ll = ng.nodes, ng.links; gi = Nn.new("NodeGroupInput"); go = Nn.new("NodeGroupOutput")
        dp = Nn.new("GeometryNodeDistributePointsOnFaces"); dp.inputs["Density"].default_value = density; dp.inputs["Seed"].default_value = i
        oi = Nn.new("GeometryNodeObjectInfo"); oi.inputs["Object"].default_value = leaf
        ip = Nn.new("GeometryNodeInstanceOnPoints"); rr = Nn.new("FunctionNodeRandomValue"); rr.data_type = "FLOAT_VECTOR"
        rr.inputs["Max"].default_value = (6.3, 6.3, 6.3); rs = Nn.new("FunctionNodeRandomValue"); rs.inputs[2].default_value = 0.7; rs.inputs[3].default_value = 1.4
        # shade attribute: height within clump + random -> lighter at top/outside
        pos = Nn.new("GeometryNodeInputPosition"); sz = Nn.new("ShaderNodeSeparateXYZ"); Ll.new(pos.outputs[0], sz.inputs[0])
        mr = Nn.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -r; mr.inputs["From Max"].default_value = r; Ll.new(sz.outputs["Z"], mr.inputs["Value"])
        rnv = Nn.new("FunctionNodeRandomValue"); ad = Nn.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = 0.6
        Ll.new(mr.outputs["Result"], ad.inputs[0]); Ll.new(rnv.outputs[1], ad.inputs[2])
        st = Nn.new("GeometryNodeStoreNamedAttribute"); st.data_type = "FLOAT"; st.domain = "INSTANCE"; st.inputs["Name"].default_value = "rk_shade"
        Ll.new(gi.outputs[0], dp.inputs["Mesh"]); Ll.new(dp.outputs["Points"], ip.inputs["Points"]); Ll.new(oi.outputs["Geometry"], ip.inputs["Instance"])
        Ll.new(rr.outputs[0], ip.inputs["Rotation"]); Ll.new(rs.outputs[1], ip.inputs["Scale"])
        Ll.new(ip.outputs[0], st.inputs["Geometry"]); Ll.new(ad.outputs[0], st.inputs["Value"])
        jn = Nn.new("GeometryNodeJoinGeometry"); Ll.new(gi.outputs[0], jn.inputs[0]); Ll.new(st.outputs[0], jn.inputs[0]); Ll.new(jn.outputs[0], go.inputs[0])
        md = cl.modifiers.new("leaves", "NODES"); md.node_group = ng; objs.append(cl)
    return objs

def puff_mat(name="rk_puff", lit=(1.0, 1.0, 1.0), shade=(0.55, 0.62, 0.75), emit=0.25):
    """Rick #24 cloud: soft matte puff, bright top / blue-grey underside (Z gradient in object space), slight self-glow
    so it never goes black; no texture."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sp.inputs[0])
    cr = N.new("ShaderNodeValToRGB"); L.new(sp.outputs["Z"], cr.inputs[0])
    cr.color_ramp.elements[0].color = (*shade, 1); cr.color_ramp.elements[0].position = 0.25
    cr.color_ramp.elements[1].color = (*lit, 1); cr.color_ramp.elements[1].position = 0.75
    L.new(cr.outputs["Color"], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 1.0
    p.inputs["Emission Color"].default_value = (*shade, 1); p.inputs["Emission Strength"].default_value = emit
    try: p.inputs["Subsurface Weight"].default_value = 0.0
    except KeyError: pass
    soft = float(__import__("os").environ.get("CLOUDSOFT", "0"))
    if soft > 0:   # Rick's cumulus edges are soft: fade the silhouette (grazing faces) to transparent
        lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.5
        rm = N.new("ShaderNodeMapRange"); rm.inputs["From Min"].default_value = 1.0 - soft; rm.inputs["From Max"].default_value = 1.0
        rm.inputs["To Min"].default_value = 1.0; rm.inputs["To Max"].default_value = 0.0; L.new(lw.outputs["Facing"], rm.inputs["Value"])
        L.new(rm.outputs["Result"], p.inputs["Alpha"])
        if hasattr(m, "blend_method"): m.blend_method = "BLEND"
    return m

def stylised_cloud(loc, size=40.0, n=14, seed=0, flat=0.45, mat=None):
    """Puffy cumulus = metaball cluster converted to a smooth mesh (flat underside, lumpy top). size = width in metres."""
    n = int(os.environ.get("CLOUDLOBES", n)); flat = float(os.environ.get("CLOUDFLAT", flat))   # S101: Rick cumulus = many lobes, tall towers
    rnd = random.Random(seed); mb = bpy.data.metaballs.new(f"cl{seed}"); mb.resolution = size / 40.0; mb.render_resolution = size / 60.0
    ob = bpy.data.objects.new(f"cloud{seed}", mb); bpy.context.collection.objects.link(ob); ob.location = loc
    for i in range(n):
        e = mb.elements.new(); u = rnd.uniform(-0.5, 0.5); r = size * rnd.uniform(0.10, 0.20) * (1.2 - abs(u))
        e.co = (u * size, rnd.uniform(-0.15, 0.15) * size, abs(rnd.gauss(0, 0.12)) * size * (1.3 - abs(u)) * float(os.environ.get("CLOUDTALL", "1.0")))
        e.radius = r
    bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    bpy.ops.object.convert(target="MESH"); ob = bpy.context.object
    ob.scale = (1, 0.6, flat)
    # cut the underside flat
    import bmesh
    me = ob.data; bm = bmesh.new(); bm.from_mesh(me)
    for v in bm.verts:
        if v.co.z < 0: v.co.z *= 0.15
    bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = True
    cd_ = float(os.environ.get("CLOUDDISP", "0"))
    if cd_ > 0:   # S102: break the sphere outlines into billows (blind reader: 'sphere-built blobs')
        tx_ = bpy.data.textures.get("rk_cloudbillow") or bpy.data.textures.new("rk_cloudbillow", "CLOUDS"); tx_.noise_scale = size * 0.08; tx_.noise_depth = 2
        dm_ = ob.modifiers.new("billow", "DISPLACE"); dm_.texture = tx_; dm_.strength = size * cd_; dm_.mid_level = 0.5; dm_.texture_coords = "GLOBAL"
    me.materials.clear(); me.materials.append(mat or puff_mat()); return ob

def car_paint(name, rgb):
    """Rick car paint: saturated base, clearcoat on, low roughness -> sky reflections on the panels."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = float(os.environ.get("CARROUGH", "0.32")); p.inputs["Metallic"].default_value = 0.15
    for k, v in (("Coat Weight", float(os.environ.get("CARCOAT", "1.0"))), ("Coat Roughness", float(os.environ.get("CARCOATR", "0.06")))):   # S189 CARCOAT/CARCOATR: tame the hood sun glint
        try: p.inputs[k].default_value = v
        except KeyError: pass
    return m

def _extrude_profile(name, pts, width, y0=0.0, taper=0.0):
    """pts = [(x, z), ...] side silhouette (closed), extruded across Y (-width/2..width/2); taper narrows the top
    (tumblehome): half-width * (1 - taper * (z - zmin) / (zmax - zmin))."""
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    zs = [z for _, z in pts]; z0_, z1_ = min(zs), max(zs)
    hw = lambda z: width / 2 * (1 - taper * (z - z0_) / max(1e-6, z1_ - z0_))
    a = [bm.verts.new((x, y0 - hw(z), z)) for x, z in pts]; b = [bm.verts.new((x, y0 + hw(z), z)) for x, z in pts]
    bm.faces.new(a[::-1]); bm.faces.new(b)
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.normal_update(); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    return o

CAR_KINDS = {
    # length-wise (x) side profiles in metres, origin at ground under the car centre
    "hatch": dict(L=4.0, W=1.75, body=[(-2.0, 0.32), (2.0, 0.32), (2.02, 0.62), (1.85, 0.80), (0.75, 0.92), (-1.85, 0.95), (-2.0, 0.85)],
                  glass=[(0.70, 0.90), (-0.05, 1.40), (-1.45, 1.42), (-1.92, 0.95)], wheel_x=(1.30, -1.28), r=0.33),
    "sedan": dict(L=4.6, W=1.80, body=[(-2.3, 0.32), (2.3, 0.32), (2.32, 0.60), (2.1, 0.78), (0.95, 0.88), (-1.6, 0.92), (-2.32, 0.86)],
                  glass=[(0.90, 0.86), (0.15, 1.36), (-1.0, 1.38), (-1.70, 0.92)], wheel_x=(1.45, -1.45), r=0.33),
    "suv":   dict(L=4.8, W=1.95, body=[(-2.4, 0.42), (2.4, 0.42), (2.44, 0.85), (2.2, 1.05), (1.1, 1.12), (-2.35, 1.15), (-2.42, 1.0)],
                  glass=[(1.05, 1.10), (0.45, 1.78), (-2.25, 1.80), (-2.35, 1.14)], wheel_x=(1.55, -1.55), r=0.40),
}

def stylised_car(loc, kind="hatch", color=(0.55, 0.02, 0.02), rz=0.0, lights_on=False, roof_rgb=None, name="car"):
    """Rick-tier car (#21/#24): smooth rounded body in glossy clearcoat paint, dark tinted greenhouse with body-colour
    roof, black tyres + light alloy rims, emissive head/tail lights. Original geometry (no copied model)."""
    k = CAR_KINDS[kind]; x0, y0, z0 = loc; objs = []
    paint = car_paint(f"rk_paint_{name}", color)
    glass = bpy.data.materials.get("rk_carglass")
    if not glass:
        glass = bpy.data.materials.new("rk_carglass"); glass.use_nodes = True; gp = glass.node_tree.nodes["Principled BSDF"]
        gp.inputs["Base Color"].default_value = (0.06, 0.08, 0.11, 1); gp.inputs["Roughness"].default_value = 0.02; gp.inputs["Metallic"].default_value = 0.0
        try: gp.inputs["Coat Weight"].default_value = 1.0
        except KeyError: pass
    body = _extrude_profile(f"{name}_body", k["body"], k["W"], taper=0.10); body.data.materials.append(paint)
    bv = body.modifiers.new("bev", "BEVEL"); bv.width = 0.12; bv.segments = 4; bv.limit_method = "ANGLE"
    ss = body.modifiers.new("sub", "SUBSURF"); ss.levels = ss.render_levels = 2
    for f in body.data.polygons: f.use_smooth = True
    objs.append(body)
    gl = _extrude_profile(f"{name}_glass", k["glass"], k["W"] * 0.84, taper=0.22); gl.data.materials.append(glass)
    gb = gl.modifiers.new("bev", "BEVEL"); gb.width = 0.08; gb.segments = 3; gb.limit_method = "ANGLE"
    gs = gl.modifiers.new("sub", "SUBSURF"); gs.levels = gs.render_levels = 1
    for f in gl.data.polygons: f.use_smooth = True
    objs.append(gl)
    # roof skin in body colour over the glass top
    gx = [p[0] for p in k["glass"]]; top = max(p[1] for p in k["glass"])
    bpy.ops.mesh.primitive_cube_add(size=1, location=((max(gx[1:3]) + min(gx[1:3])) / 2, 0, top - 0.035)); rf = bpy.context.object
    rf.scale = (abs(gx[1] - gx[2]) * 0.98, k["W"] * 0.84 * 0.78, 0.06); rf.data.materials.append(car_paint(f"rk_roof_{name}", roof_rgb or color))
    rb = rf.modifiers.new("bev", "BEVEL"); rb.width = 0.03; rb.segments = 3; objs.append(rf)
    # B/C pillars in body colour over the glass sides
    gz0 = min(p[1] for p in k["glass"]); gz1 = top
    for px_ in ((gx[0] + gx[1]) / 2 * 0.2 + gx[2] * 0.0 + (gx[1] + gx[2]) / 2 * 0.8, ):
        for side in (-1, 1):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(px_, side * k["W"] * 0.40, (gz0 + gz1) / 2)); pb = bpy.context.object
            pb.scale = (0.10, 0.04, gz1 - gz0); pb.rotation_euler[0] = side * math.radians(10); pb.data.materials.append(paint); objs.append(pb)
    # side mirrors
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(gx[0] - 0.05, side * (k["W"] / 2 + 0.05), gz0 + 0.06)); mr_ = bpy.context.object
        mr_.scale = (0.10, 0.14, 0.09); mr_.data.materials.append(paint); mb = mr_.modifiers.new("b", "BEVEL"); mb.width = 0.03; mb.segments = 2; objs.append(mr_)
    # wheels
    tyre = bpy.data.materials.get("rk_tyre") or flat_mat("rk_tyre", (0.02, 0.02, 0.02), 0.8)
    rim = bpy.data.materials.get("rk_rim") or flat_mat("rk_rim", (0.65, 0.66, 0.68), 0.25, 0.9)
    r = k["r"]
    for wx in k["wheel_x"]:
        for side in (-1, 1):
            wy = side * (k["W"] / 2 - 0.12)
            bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r, depth=0.24, location=(wx, wy, r), rotation=(math.radians(90), 0, 0))
            t = bpy.context.object; t.data.materials.append(tyre); bpy.ops.object.shade_smooth(); objs.append(t)
            bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=r * 0.62, depth=0.03, location=(wx, wy + side * 0.12, r), rotation=(math.radians(90), 0, 0))
            rm = bpy.context.object; rm.data.materials.append(bpy.data.materials.get("rk_rimdark") or flat_mat("rk_rimdark", (0.08, 0.08, 0.09), 0.4, 0.8)); objs.append(rm)
            for sp in range(5):
                a_ = 2 * math.pi * sp / 5
                bpy.ops.mesh.primitive_cube_add(size=1, location=(wx + math.cos(a_) * r * 0.3, wy + side * 0.135, r + math.sin(a_) * r * 0.3))
                sk = bpy.context.object; sk.scale = (r * 0.6, 0.02, 0.07); sk.rotation_euler = (0, -a_, 0); sk.data.materials.append(rim); objs.append(sk)
            bpy.ops.mesh.primitive_torus_add(major_radius=r * 0.6, minor_radius=0.025, location=(wx, wy + side * 0.135, r), rotation=(math.radians(90), 0, 0))
            rt = bpy.context.object; rt.data.materials.append(rim); objs.append(rt)
    # lights
    def lamp(nm, rgb, strength):
        m = bpy.data.materials.get(nm)
        if not m:
            m = bpy.data.materials.new(nm); m.use_nodes = True; lp = m.node_tree.nodes["Principled BSDF"]
            lp.inputs["Base Color"].default_value = (*rgb, 1); lp.inputs["Emission Color"].default_value = (*rgb, 1); lp.inputs["Emission Strength"].default_value = strength
        return m
    fx = max(p[0] for p in k["body"]); bx = min(p[0] for p in k["body"]); lz = k["body"][2][1] - 0.08
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(fx + 0.0, side * k["W"] * 0.36, lz)); h = bpy.context.object
        h.scale = (0.06, 0.32, 0.10); h.data.materials.append(lamp("rk_head", (1.0, 0.97, 0.9), 8 if lights_on else 1.5)); objs.append(h)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(bx - 0.0, side * k["W"] * 0.38, lz + 0.08)); tl = bpy.context.object
        tl.scale = (0.06, 0.30, 0.09); tl.data.materials.append(lamp("rk_tail", (0.9, 0.03, 0.02), 6 if lights_on else 1.0)); objs.append(tl)
    # dark lower trim / bumpers
    trim = bpy.data.materials.get("rk_trim") or flat_mat("rk_trim", (0.03, 0.03, 0.035), 0.5)
    for xx in (fx - 0.02, bx + 0.02):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(xx, 0, k["body"][0][1] + 0.08)); bt = bpy.context.object
        bt.scale = (0.12, k["W"] * 0.98, 0.14); bt.data.materials.append(trim); objs.append(bt)
    # place: rotate group about origin then move
    c, s_ = math.cos(math.radians(rz)), math.sin(math.radians(rz))
    for o in objs:
        px, py, pz = o.location; o.location = (x0 + px * c - py * s_, y0 + px * s_ + py * c, z0 + pz); o.rotation_euler[2] += math.radians(rz)
    return objs

CAR2 = {
    # L, W, ride (bottom z), belt front/mid/rear, cabin x-range (0 = rear, 1 = front) with roof height, wheel x (fraction), wheel r
    "hatch": dict(L=4.0, W=1.76, bot=0.30, belt=(0.66, 0.90, 0.95), cab=(0.04, 0.66), roof=1.42, wsh=0.16, rwin=0.11, wx=(0.18, 0.80), r=0.32),
    "sedan": dict(L=4.7, W=1.82, bot=0.30, belt=(0.66, 0.88, 0.92), cab=(0.24, 0.66), roof=1.40, wsh=0.15, rwin=0.12, wx=(0.18, 0.80), r=0.33),
    "suv":   dict(L=4.8, W=1.96, bot=0.42, belt=(0.95, 1.12, 1.15), cab=(0.04, 0.72), roof=1.82, wsh=0.12, rwin=0.03, wx=(0.17, 0.81), r=0.40),
}

def stylised_car2(loc, kind="sedan", color=(0.42, 0.004, 0.025), rz=0.0, lights_on=False, name="car2", driver=None):
    """Lofted car body: cross-sections along the length (rocker, shoulder, beltline, roof) -> subdivision surface, so the
    body, hood, greenhouse and roof are one smooth shell like a production car. Glass = faces of the greenhouse band
    between pillars (A, B, C kept in paint). Wheel arches are boolean cut. Original geometry."""
    import bmesh
    k = CAR2[kind]; L, W = k["L"], k["W"]; x0, y0, z0 = loc
    paint = car_paint(f"rk_paint_{name}", color)
    glass = bpy.data.materials.get("rk_carglass2")
    if not glass:
        glass = bpy.data.materials.new("rk_carglass2"); glass.use_nodes = True; gp = glass.node_tree.nodes["Principled BSDF"]
        gp.inputs["Base Color"].default_value = (0.05, 0.07, 0.09, 1); gp.inputs["Roughness"].default_value = 0.02
        for kk, v in (("Transmission Weight", 0.55), ("Coat Weight", 1.0), ("IOR", 1.45)):
            try: gp.inputs[kk].default_value = v
            except KeyError: pass
    c0, c1 = k["cab"]; NX = 26
    def belt(t):
        bf, bm_, br = k["belt"]
        return bm_ + (bf - bm_) * max(0, (t - c1) / (1 - c1)) ** 1.2 if t >= c1 else bm_ + (br - bm_) * max(0, (c0 - t) / max(c0, 1e-3)) ** 1.5
    def top(t):
        if c0 + k["rwin"] <= t <= c1 - k["wsh"]: return k["roof"]
        if c1 - k["wsh"] < t < c1: return belt(t) + (k["roof"] - belt(t)) * ((c1 - t) / k["wsh"]) ** 0.8
        if c0 < t < c0 + k["rwin"]: return belt(t) + (k["roof"] - belt(t)) * ((t - c0) / k["rwin"]) ** 0.7
        return belt(t) + 0.03
    def endround(t):          # pull the bottom/shoulder in at the very ends
        e = min(t, 1 - t); lo_ = 0.95 if os.environ.get("CARBLUNT", "0") == "1" else 0.86
        return 1.0 if e > 0.04 else lo_ + (1 - lo_) * e / 0.04
    me = bpy.data.meshes.new(name); bm = bmesh.new(); rings = []
    ts = [i / (NX - 1) for i in range(NX)]
    for t in ts:
        x = (t - 0.5) * L; b = belt(t); tp = top(t); er = endround(t); incab = c0 < t < c1
        hb, hs, hr = W / 2 * 0.95 * er, W / 2 * er, W / 2 * (0.74 if incab else 0.9) * er
        zt = tp if incab else b + 0.03; zb = k["bot"] + (0.08 if min(t, 1 - t) < 0.05 else 0)
        prof = [(-hb, zb), (-hs, zb + (b - zb) * 0.45), (-hs * 0.99, b), (-hr, zt - 0.02), (-hr * 0.5, zt + 0.02), (0, zt + 0.03),
                (hr * 0.5, zt + 0.02), (hr, zt - 0.02), (hs * 0.99, b), (hs, zb + (b - zb) * 0.45), (hb, zb), (0, zb - 0.02)]
        rings.append([bm.verts.new((x, y, z)) for y, z in prof])
    n = len(rings[0]); rings_idx = {v: (i, j) for i, rg in enumerate(rings) for j, v in enumerate(rg)}
    pill = lambda t: (abs(t - (c1 - k["wsh"])) < 0.035) or (abs(t - (c0 + k["rwin"])) < 0.035) or (abs(t - (c0 + c1) / 2) < 0.02)
    for i in range(NX - 1):
        tm = (ts[i] + ts[i + 1]) / 2; incab = c0 < tm < c1
        for j in range(n):
            f = bm.faces.new((rings[i][j], rings[i + 1][j], rings[i + 1][(j + 1) % n], rings[i][(j + 1) % n]))
            side_glass = j in (2, 7) and incab and not pill(tm)
            top_glass = j in (3, 4, 5, 6) and incab and (tm > c1 - k["wsh"] + 0.02 or tm < c0 + k["rwin"] - 0.01)
            f.material_index = 1 if (side_glass or top_glass) else 0
    # end caps: one inset ring 4 cm beyond each end (profile scaled 0.6 about its centroid) -> quads + a small n-gon
    blunt = os.environ.get("CARBLUNT", "0") == "1"
    for end, dx in ((0, -0.04), (NX - 1, 0.04)):
        rg = rings[end]; cy = sum(v.co.y for v in rg) / n; cz = sum(v.co.z for v in rg) / n
        f_ = 0.85 if blunt else 0.6
        inner = [bm.verts.new((v.co.x + dx * (0.5 if blunt else 1), cy + (v.co.y - cy) * f_, cz + (v.co.z - cz) * f_)) for v in rg]
        for j in range(n):
            f = bm.faces.new((rg[j], rg[(j + 1) % n], inner[(j + 1) % n], inner[j])); f.material_index = 0
        bm.faces.new(inner)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    # creases: beltline + roof rails along the length and the two end loops keep production-car edges under subsurf
    try:
        cl = bm.edges.layers.float.get("crease_edge") or bm.edges.layers.float.new("crease_edge")
        for e in bm.edges:
            vi = [rings_idx.get(v) for v in e.verts]
            if None in vi: continue
            (i1, j1), (i2, j2) = vi
            if j1 == j2 and j1 in (2, 8, 3, 7): e[cl] = 0.75
            if i1 == i2 and i1 in (0, NX - 1): e[cl] = 0.6
    except Exception as ex:
        print("crease skipped", ex)
    bm.to_mesh(me); bm.free()
    body = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(body)
    me.materials.append(paint); me.materials.append(glass)
    for f in me.polygons: f.use_smooth = True
    ss = body.modifiers.new("sub", "SUBSURF"); ss.levels = ss.render_levels = 2
    objs = [body]
    tyre = bpy.data.materials.get("rk_tyre") or flat_mat("rk_tyre", (0.02, 0.02, 0.02), 0.8)
    rim = bpy.data.materials.get("rk_rim") or flat_mat("rk_rim", (0.65, 0.66, 0.68), 0.25, 0.9)
    arch = bpy.data.materials.get("rk_arch") or flat_mat("rk_arch", (0.01, 0.01, 0.012), 0.9)
    r = k["r"]; cut = []
    for wt in k["wx"]:
        wx = (wt - 0.5) * L
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r + 0.07, depth=W + 0.2, location=(wx, 0, r), rotation=(math.radians(90), 0, 0))
        cutter = bpy.context.object; cutter.hide_render = True; cutter.display_type = "WIRE"; cut.append(cutter)
        bo = body.modifiers.new("arch", "BOOLEAN"); bo.object = cutter; bo.operation = "DIFFERENCE"
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r + 0.065, depth=W * 0.86, location=(wx, 0, r), rotation=(math.radians(90), 0, 0))
        ai = bpy.context.object; ai.data.materials.append(arch); objs.append(ai)   # dark wheel-well liner
        for side in (-1, 1):
            wy = side * (W / 2 - 0.13)
            bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r, depth=0.24, location=(wx, wy, r), rotation=(math.radians(90), 0, 0))
            t_ = bpy.context.object; t_.data.materials.append(tyre); bpy.ops.object.shade_smooth()
            tb = t_.modifiers.new("b", "BEVEL"); tb.width = 0.05; tb.segments = 3; objs.append(t_)
            rr = flat_mat("rk_rimdark", (0.08, 0.08, 0.09), 0.4, 0.8) if not bpy.data.materials.get("rk_rimdark") else bpy.data.materials["rk_rimdark"]
            bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r * 0.66, depth=0.02, location=(wx, wy + side * 0.121, r), rotation=(math.radians(90), 0, 0))
            d_ = bpy.context.object; d_.data.materials.append(rr); objs.append(d_)
            for sp in range(6):
                a_ = 2 * math.pi * sp / 6
                bpy.ops.mesh.primitive_cube_add(size=1, location=(wx + math.cos(a_) * r * 0.32, wy + side * 0.13, r + math.sin(a_) * r * 0.32))
                sk = bpy.context.object; sk.scale = (r * 0.62, 0.025, 0.06); sk.rotation_euler = (0, -a_, 0); sk.data.materials.append(rim); objs.append(sk)
            bpy.ops.mesh.primitive_torus_add(major_radius=r * 0.64, minor_radius=0.03, location=(wx, wy + side * 0.13, r), rotation=(math.radians(90), 0, 0))
            rt = bpy.context.object; rt.data.materials.append(rim); objs.append(rt)
    def lamp(nm, rgb, strength):
        m = bpy.data.materials.get(nm)
        if not m:
            m = bpy.data.materials.new(nm); m.use_nodes = True; lp = m.node_tree.nodes["Principled BSDF"]
            lp.inputs["Base Color"].default_value = (*rgb, 1); lp.inputs["Emission Color"].default_value = (*rgb, 1); lp.inputs["Emission Strength"].default_value = strength
        return m
    hz = belt(1.0) - 0.08; tz = belt(0.0) - 0.08
    for side in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(L / 2 - 0.0, side * W * 0.33, hz)); h = bpy.context.object
        h.scale = (0.12, 0.30, 0.09); h.data.materials.append(lamp("rk_head2", (1.0, 0.97, 0.9), 10 if lights_on else 2.0)); objs.append(h)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(-L / 2 - 0.02, side * W * 0.34, tz)); tl = bpy.context.object
        tl.scale = (0.10, 0.34, 0.09); tl.data.materials.append(lamp("rk_tail2", (0.85, 0.02, 0.02), 8 if lights_on else 1.2)); objs.append(tl)
    trim = bpy.data.materials.get("rk_trim") or flat_mat("rk_trim", (0.03, 0.03, 0.035), 0.5)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(L / 2 - 0.08, 0, k["bot"] + 0.12)); g_ = bpy.context.object; g_.scale = (0.1, W * 0.5, 0.14); g_.data.materials.append(trim); objs.append(g_)
    for side in (-1, 1):   # mirrors at the A-pillar foot
        ax = ((c1 - k["wsh"]) - 0.5) * L + 0.15
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(ax, side * (W / 2 + 0.06), belt(c1 - k["wsh"]) + 0.08)); m_ = bpy.context.object
        m_.scale = (0.12, 0.16, 0.11); m_.data.materials.append(paint); objs.append(m_)
    if os.environ.get("CARDETAIL", "0") == "1":   # S68: Rick game-car detail: LED strip lamps in dark housings, slatted grille, lower intake, door seams, sills, black window trim
        dk = bpy.data.materials.get("rk_cardark") or flat_mat("rk_cardark", (0.012, 0.012, 0.014), 0.25, 0.3)
        chrome = bpy.data.materials.get("rk_chrome") or flat_mat("rk_chrome", (0.8, 0.8, 0.82), 0.12, 1.0)
        led = lamp("rk_led", (1.0, 0.98, 0.95), 25 if lights_on else float(os.environ.get("CARLED", "6.0"))); ledr = lamp("rk_ledr", (0.9, 0.02, 0.03), 12 if lights_on else float(os.environ.get("CARLED", "6.0")) * 0.5)   # S189 CARLED: day DRL glare
        def bx(nm, loc_, sc_, mat, bev=0.01):
            bpy.ops.mesh.primitive_cube_add(size=1, location=loc_); o = bpy.context.object; o.name = nm; o.scale = sc_
            if bev: bb_ = o.modifiers.new("bv", "BEVEL"); bb_.width = bev; bb_.segments = 2
            o.data.materials.append(mat); objs.append(o); return o
        for o in list(objs):   # hide the old blob lamps
            if o.data and o.data.materials and o.data.materials[0].name in ("rk_head2", "rk_tail2"): o.hide_render = True
        dg = bpy.context.evaluated_depsgraph_get()
        def surf(y_, z_, front=True):   # x of the body surface at (y, z), ray from outside along -x / +x
            ox = L if front else -L; ok, loc_, nrm, idx = body.ray_cast((ox, y_, z_), (-1 if front else 1, 0, 0), depsgraph=dg)
            return loc_.x if ok else (L / 2 if front else -L / 2)
        fx = surf(0, hz); rx_ = surf(0, tz, False)
        _bx = bx
        def bx(nm, loc_, sc_, mat, bev=0.01):   # snap each front/rear part onto the surface at its own (y, z)
            x_, y_, z_ = loc_
            if abs(x_ - fx) < 0.1: x_ = surf(y_, z_) + (x_ - fx) - 0.01
            elif abs(x_ - rx_) < 0.1: x_ = surf(y_, z_, False) + (x_ - rx_) + 0.01
            return _bx(nm, (x_, y_, z_), sc_, mat, bev)
        for side in (-1, 1):
            bx("hlhouse", (fx, side * W * 0.31, hz), (0.06, W * 0.22, 0.11), dk)
            bx("hlled", (fx + 0.03, side * W * 0.31, hz + 0.03), (0.02, W * 0.20, 0.018), led, 0.004)
            bx("hlproj", (fx + 0.025, side * W * 0.36, hz - 0.015), (0.02, 0.07, 0.05), chrome, 0.01)
            bx("tlhouse", (rx_, side * W * 0.31, tz + 0.02), (0.06, W * 0.24, 0.10), dk)
            bx("tlled", (rx_ - 0.03, side * W * 0.31, tz + 0.02), (0.02, W * 0.23, 0.03), ledr, 0.004)
            bx("sill", (0, side * (W / 2 - 0.02), k["bot"] + 0.05), (L * 0.55, 0.04, 0.07), dk, 0.015)
        bx("grille", (fx, 0, hz - 0.02), (0.05, W * 0.30, 0.13), dk)
        for gz in range(4): bx("slat", (fx + 0.028, 0, hz - 0.07 + gz * 0.033), (0.012, W * 0.29, 0.008), chrome, 0.0)
        bx("intake", (fx - 0.02, 0, k["bot"] + 0.12), (0.06, W * 0.55, 0.09), dk, 0.02)
        bx("rdiff", (rx_ - 0.01, 0, k["bot"] + 0.09), (0.05, W * 0.55, 0.07), dk, 0.02)
        bx("plate_f", (fx + 0.035, 0, k["bot"] + 0.22), (0.01, 0.36, 0.09), flat_mat("rk_plate", (0.85, 0.85, 0.8), 0.5), 0.0)
        if os.environ.get("PLATETXT", "0") == "1":   # S175 blind readers praise Rick's 'detailed car with plate': own Icelandic-style plate (blue rim, black letters), front + rear
            _rq = random.Random(name); _pt = os.environ.get("PLATESTR") or "%s%s %d" % (_rq.choice("ARKSYTUM"), _rq.choice("BEHJLNPZ"), _rq.randint(100, 999)); _pf = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
            bx("plate_r", (rx_ - 0.035, 0, k["bot"] + 0.30), (0.01, 0.36, 0.09), flat_mat("rk_plate", (0.85, 0.85, 0.8), 0.5), 0.0)
            for _fr in (True, False):
                _z = k["bot"] + (0.22 if _fr else 0.30); _sg = 1 if _fr else -1
                bx("platerim", ((fx + 0.034) if _fr else (rx_ - 0.034), 0, _z), (0.008, 0.38, 0.105), flat_mat("rk_platerim", (0.02, 0.10, 0.45), 0.5), 0.0)
                bpy.ops.object.text_add(location=(surf(0, _z, _fr) + _sg * 0.032, 0, _z)); _t = bpy.context.object
                _t.data.body = _pt; _t.data.size = 0.075; _t.data.align_x = "CENTER"; _t.data.align_y = "CENTER"; _t.data.extrude = 0.001
                _t.data.font = bpy.data.fonts.load(_pf, check_existing=True); _t.rotation_euler = (math.radians(90), 0, math.radians(90 * _sg))
                _t.data.materials.append(flat_mat("rk_platetxt", (0.01, 0.01, 0.01), 0.5)); _t.visible_shadow = False
                bpy.context.view_layer.update()
                if _t.dimensions.x > 0.30: _t.data.size *= 0.30 / _t.dimensions.x
                objs.append(_t)
        # door seams + door handles via the paint material (object X bands under the beltline)
        pm = paint.copy(); pm.name = paint.name + "_seam"; body.data.materials[0] = pm
        N_, L_ = pm.node_tree.nodes, pm.node_tree.links; pb = N_["Principled BSDF"]
        tc = N_.new("ShaderNodeTexCoord"); sp = N_.new("ShaderNodeSeparateXYZ"); L_.new(tc.outputs["Object"], sp.inputs[0])
        seams = [((c1 - k["wsh"]) - 0.5) * L + 0.05, ((c0 + c1) / 2 - 0.5) * L, ((c0 + k["rwin"]) - 0.5) * L - 0.03]
        acc = None
        for xs in seams:
            d = N_.new("ShaderNodeMath"); d.operation = "SUBTRACT"; d.inputs[1].default_value = xs; L_.new(sp.outputs["X"], d.inputs[0])
            a = N_.new("ShaderNodeMath"); a.operation = "ABSOLUTE"; L_.new(d.outputs[0], a.inputs[0])
            lt = N_.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0.007; L_.new(a.outputs[0], lt.inputs[0])
            if acc is None: acc = lt
            else:
                mx = N_.new("ShaderNodeMath"); mx.operation = "MAXIMUM"; L_.new(acc.outputs[0], mx.inputs[0]); L_.new(lt.outputs[0], mx.inputs[1]); acc = mx
        zl = N_.new("ShaderNodeMath"); zl.operation = "LESS_THAN"; zl.inputs[1].default_value = belt(0.5) + 0.02; L_.new(sp.outputs["Z"], zl.inputs[0])
        zh = N_.new("ShaderNodeMath"); zh.operation = "GREATER_THAN"; zh.inputs[1].default_value = k["bot"] + 0.08; L_.new(sp.outputs["Z"], zh.inputs[0])
        m1 = N_.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; L_.new(acc.outputs[0], m1.inputs[0]); L_.new(zl.outputs[0], m1.inputs[1])
        m2 = N_.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; L_.new(m1.outputs[0], m2.inputs[0]); L_.new(zh.outputs[0], m2.inputs[1])
        mix = N_.new("ShaderNodeMix"); mix.data_type = "RGBA"; L_.new(m2.outputs[0], mix.inputs["Factor"])
        mix.inputs["A"].default_value = pb.inputs["Base Color"].default_value[:]; mix.inputs["B"].default_value = (0.01, 0.01, 0.01, 1)
        L_.new(mix.outputs["Result"], pb.inputs["Base Color"])
        for xs in seams[:2]:   # chrome door handles just behind each seam, under the beltline
            for side in (-1, 1):
                bx("handle", (xs - 0.25, side * (W / 2 + 0.005), belt(0.5) - 0.12), (0.16, 0.02, 0.025), chrome, 0.008)
    # dark interior box so the glass reads with depth
    bpy.ops.mesh.primitive_cube_add(size=1, location=(((c0 + c1) / 2 - 0.5) * L, 0, (belt(0.5) + k["roof"]) / 2 - 0.2)); ib = bpy.context.object
    ib.scale = ((c1 - c0) * L * 0.7, W * 0.62, k["roof"] - belt(0.5) + 0.1); ib.data.materials.append(flat_mat("rk_interior", (0.03, 0.025, 0.025), 0.8)); objs.append(ib)
    if driver:
        objs.append(char_card(driver, (((c1 - k["wsh"]) - 0.5) * L - 0.55, -W * 0.18, belt(0.5) - 0.25), height=0.75, yaw=math.radians(-90), name=name + "_drv"))
    c, s_ = math.cos(math.radians(rz)), math.sin(math.radians(rz))
    for o in objs + cut:
        px, py, pz = o.location; o.location = (x0 + px * c - py * s_, y0 + px * s_ + py * c, z0 + pz); o.rotation_euler[2] += math.radians(rz)
    return objs

def siding_mat(name="rk_siding", rgb=(0.80, 0.82, 0.84), board=0.18):
    """Lap siding: horizontal boards with a dark shadow line at each lap (object Z bands) + bump."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    mu = N.new("ShaderNodeMath"); mu.operation = "DIVIDE"; mu.inputs[1].default_value = board; L.new(sp.outputs["Z"], mu.inputs[0])
    fr = N.new("ShaderNodeMath"); fr.operation = "FRACT"; L.new(mu.outputs[0], fr.inputs[0])
    cr = N.new("ShaderNodeValToRGB"); L.new(fr.outputs[0], cr.inputs[0])
    cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (rgb[0] * 0.55, rgb[1] * 0.55, rgb[2] * 0.58, 1)
    cr.color_ramp.elements[1].position = 0.12; cr.color_ramp.elements[1].color = (*rgb, 1)
    L.new(cr.outputs[0], p.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; bp.inputs["Distance"].default_value = 0.02; L.new(fr.outputs[0], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.55; return m

def shingle_mat(name="rk_shingle", rgb=(0.22, 0.23, 0.26)):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); bk = N.new("ShaderNodeTexBrick"); bk.inputs["Scale"].default_value = 3.0
    bk.inputs["Color1"].default_value = (*rgb, 1); bk.inputs["Color2"].default_value = (rgb[0] * 0.8, rgb[1] * 0.8, rgb[2] * 0.85, 1)
    bk.inputs["Mortar"].default_value = (rgb[0] * 0.4, rgb[1] * 0.4, rgb[2] * 0.45, 1); bk.inputs["Mortar Size"].default_value = 0.012
    bk.inputs["Brick Width"].default_value = 0.35; bk.inputs["Row Height"].default_value = 0.12
    L.new(tc.outputs["UV"], bk.inputs["Vector"]); L.new(bk.outputs["Color"], p.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.5; L.new(bk.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.85; return m

def suburban_house(loc, w=10.0, d=8.0, h=3.0, pitch=32, rz=0.0, siding=(0.80, 0.82, 0.84), roof=(0.22, 0.23, 0.26), garage=True, name="house"):
    """Rick #21 suburban house: white lap siding, grey shingle gable roof with overhang, white trim, dark windows with
    white frames + mullions, round gable vent, panel garage door, porch with columns. Front faces -Y. Returns objects."""
    x0, y0, z0 = loc; objs = []
    sid = siding_mat(f"rk_siding_{name}", siding); trim = flat_mat("rk_trimwhite", (0.88, 0.88, 0.86), 0.4)
    win = bpy.data.materials.get("rk_window") or flat_mat("rk_window", (0.02, 0.03, 0.05), 0.08, 0.6)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, h / 2)); b = bpy.context.object; b.scale = (w, d, h)
    bpy.ops.object.transform_apply(scale=True); b.data.materials.append(sid); objs.append(b)
    # gable (triangular prism) on the short sides + roof slopes
    import bmesh
    rh = math.tan(math.radians(pitch)) * d / 2
    me = bpy.data.meshes.new("gable"); bm = bmesh.new()
    v = [bm.verts.new(p) for p in [(-w / 2, -d / 2, h), (-w / 2, d / 2, h), (-w / 2, 0, h + rh), (w / 2, -d / 2, h), (w / 2, d / 2, h), (w / 2, 0, h + rh)]]
    bm.faces.new((v[0], v[1], v[2])); bm.faces.new((v[3], v[5], v[4])); bm.faces.new((v[0], v[3], v[4], v[1]))
    bm.faces.new((v[0], v[2], v[5], v[3])); bm.faces.new((v[1], v[4], v[5], v[2]))
    bm.to_mesh(me); bm.free(); g = bpy.data.objects.new("gable", me); bpy.context.collection.objects.link(g); g.data.materials.append(sid); objs.append(g)
    sl = math.hypot(d / 2, rh) + 0.5; ang = math.atan2(rh, d / 2)
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, side * (d / 4 + 0.22 * math.cos(ang)), h + rh / 2 + 0.12)); r_ = bpy.context.object
        r_.scale = (w + 0.7, sl, 0.12); r_.rotation_euler[0] = -side * ang
        bpy.ops.object.transform_apply(scale=True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
        r_.data.materials.append(shingle_mat(f"rk_shingle_{name}", roof)); objs.append(r_)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, side * (d / 2 + 0.35), h - 0.05)); fa = bpy.context.object; fa.scale = (w + 0.7, 0.06, 0.2); fa.data.materials.append(trim); objs.append(fa)
    # corner boards
    for cx in (-w / 2, w / 2):
        for cy in (-d / 2, d / 2):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, h / 2)); cb = bpy.context.object; cb.scale = (0.14, 0.14, h); cb.data.materials.append(trim); objs.append(cb)
    shut = flat_mat(f"rk_shutter_{name}", (0.03, 0.05, 0.10), 0.5)
    def window(cx, cz, ww=1.0, wh=1.3, face_y=-d / 2):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, face_y - 0.02, cz)); g_ = bpy.context.object; g_.scale = (ww, 0.04, wh); g_.data.materials.append(win); objs.append(g_)
        for sx_ in (-1, 1):
            bpy.ops.mesh.primitive_cube_add(size=1, location=(cx + sx_ * (ww / 2 + 0.28), face_y - 0.06, cz)); st = bpy.context.object; st.scale = (0.36, 0.05, wh + 0.1); st.data.materials.append(shut); objs.append(st)
        for dx, dz, sx, sz in [(0, wh / 2, ww + 0.2, 0.1), (0, -wh / 2, ww + 0.3, 0.12), (-ww / 2, 0, 0.1, wh), (ww / 2, 0, 0.1, wh), (0, 0, ww, 0.05), (0, 0, 0.05, wh)]:
            bpy.ops.mesh.primitive_cube_add(size=1, location=(cx + dx, face_y - 0.07, cz + dz)); f_ = bpy.context.object; f_.scale = (sx, 0.06, sz); f_.data.materials.append(trim); objs.append(f_)
    gx = w / 2 - 2.0
    xs = [-w / 2 + 1.4, -w / 2 + 3.0, -w / 2 + 6.2] + ([] if garage else [gx - 0.6, gx + 1.0])
    for cx in xs:
        window(cx, 1.5)
    if h > 4.5:
        for cx in xs + ([gx - 0.9, gx + 0.9] if garage else []):
            window(cx, h * 0.74, 0.9, 1.1)
    # front door
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-w / 2 + 4.6, -d / 2 - 0.03, 1.05)); dr = bpy.context.object; dr.scale = (0.95, 0.06, 2.1)
    dr.data.materials.append(flat_mat(f"rk_door_{name}", (0.10, 0.16, 0.30), 0.4)); objs.append(dr)
    if garage:
        gm = bpy.data.materials.new("rk_garage"); gm.use_nodes = True; N, L = gm.node_tree.nodes, gm.node_tree.links; gp = N["Principled BSDF"]
        tc = N.new("ShaderNodeTexCoord"); bk = N.new("ShaderNodeTexBrick"); bk.inputs["Scale"].default_value = 1.0; bk.offset = 0.0
        bk.inputs["Color1"].default_value = (0.86, 0.86, 0.85, 1); bk.inputs["Color2"].default_value = (0.84, 0.84, 0.83, 1); bk.inputs["Mortar"].default_value = (0.45, 0.45, 0.45, 1)
        bk.inputs["Mortar Size"].default_value = 0.02; bk.inputs["Brick Width"].default_value = 0.6; bk.inputs["Row Height"].default_value = 0.52
        L.new(tc.outputs["Generated"], bk.inputs["Vector"]); L.new(bk.outputs["Color"], gp.inputs["Base Color"])
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.5; L.new(bk.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], gp.inputs["Normal"])
        bpy.ops.mesh.primitive_cube_add(size=1, location=(gx, -d / 2 - 0.03, 1.15)); gd = bpy.context.object; gd.scale = (3.0, 0.06, 2.3); gd.data.materials.append(gm); objs.append(gd)
    # gable vent (round) on the front-facing gable side (x = -w/2 side faces -X; vent on +Y-facing slope area instead -> on front wall top)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.07, location=(-w / 2 - 0.05, 0, h + rh * 0.45), rotation=(0, math.radians(90), 0))
    vt = bpy.context.object; vt.data.materials.append(trim); objs.append(vt)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.38, depth=0.04, location=(-w / 2 - 0.02, 0, h + rh * 0.45), rotation=(0, math.radians(90), 0))
    vd = bpy.context.object; vd.data.materials.append(win); objs.append(vd)
    # front-facing cross gable over the garage (Rick #21): triangular wall + 2 roof slopes, round vent in the triangle
    cgw = 4.6; crh = math.tan(math.radians(pitch + 6)) * cgw / 2; cy0 = -d / 2 - 0.25; cy1 = 0.6
    me2 = bpy.data.meshes.new("xgable"); bm2 = bmesh.new()
    q = [bm2.verts.new(p) for p in [(gx - cgw / 2, cy0, h), (gx + cgw / 2, cy0, h), (gx, cy0, h + crh), (gx - cgw / 2, cy1, h), (gx + cgw / 2, cy1, h), (gx, cy1, h + crh)]]
    bm2.faces.new((q[0], q[1], q[2])); bm2.faces.new((q[0], q[2], q[5], q[3])); bm2.faces.new((q[1], q[4], q[5], q[2]))
    bm2.to_mesh(me2); bm2.free(); xg = bpy.data.objects.new("xgable", me2); bpy.context.collection.objects.link(xg); xg.data.materials.append(sid); objs.append(xg)
    xl = math.hypot(cgw / 2, crh) + 0.4; xa = math.atan2(crh, cgw / 2)
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(gx + side * (cgw / 4 + 0.15), (cy0 + cy1) / 2 - 0.2, h + crh / 2 + 0.12)); xr = bpy.context.object
        xr.scale = (xl, cy1 - cy0 + 0.6, 0.12); xr.rotation_euler[1] = side * xa
        bpy.ops.object.transform_apply(scale=True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
        xr.data.materials.append(shingle_mat(f"rk_shingle_{name}", roof)); objs.append(xr)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.40, minor_radius=0.07, location=(gx, cy0 - 0.06, h + crh * 0.42), rotation=(math.radians(90), 0, 0))
    vt2 = bpy.context.object; vt2.data.materials.append(trim); objs.append(vt2)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.36, depth=0.04, location=(gx, cy0 - 0.03, h + crh * 0.42), rotation=(math.radians(90), 0, 0))
    vd2 = bpy.context.object; vd2.data.materials.append(win); objs.append(vd2)
    for k_ in range(5):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(gx, cy0 - 0.07, h + crh * 0.42 - 0.24 + 0.12 * k_)); sl_ = bpy.context.object; sl_.scale = (0.62, 0.03, 0.035); sl_.data.materials.append(trim); objs.append(sl_)
    # porch roof + columns
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-w / 2 + 3.2, -d / 2 - 1.1, h - 0.1)); pr = bpy.context.object; pr.scale = (4.2, 2.2, 0.15); pr.data.materials.append(trim); objs.append(pr)
    for cx in (-w / 2 + 1.3, -w / 2 + 5.1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.09, depth=h - 0.2, location=(cx, -d / 2 - 2.0, (h - 0.2) / 2)); co = bpy.context.object; co.data.materials.append(trim); objs.append(co)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-w / 2 + 3.2, -d / 2 - 1.1, 0.1)); pd = bpy.context.object; pd.scale = (4.2, 2.2, 0.2); pd.data.materials.append(flat_mat("rk_porchdeck", (0.55, 0.55, 0.53), 0.7)); objs.append(pd)
    c, s_ = math.cos(math.radians(rz)), math.sin(math.radians(rz))
    for o in objs:
        px, py, pz = o.location; o.location = (x0 + px * c - py * s_, y0 + px * s_ + py * c, z0 + pz); o.rotation_euler[2] += math.radians(rz)
    return objs

def stone_block_mat(name="rk_stoneblock", c1=(0.36, 0.36, 0.38), c2=(0.26, 0.26, 0.28), mortar=(0.12, 0.12, 0.13), scale=1.0):
    """Rick #22 fort wall: rectangular grey blocks, varied grey per block, recessed mortar, soft chipped bump."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (scale, scale, scale)
    L.new(tc.outputs["UV"], mp.inputs[0])
    bk = N.new("ShaderNodeTexBrick"); bk.inputs["Scale"].default_value = 1.0; bk.offset = 0.5
    bk.inputs["Color1"].default_value = (*c1, 1); bk.inputs["Color2"].default_value = (*c2, 1); bk.inputs["Mortar"].default_value = (*mortar, 1)
    bk.inputs["Mortar Size"].default_value = 0.025; bk.inputs["Mortar Smooth"].default_value = 0.3; bk.inputs["Bias"].default_value = 0.0
    bk.inputs["Brick Width"].default_value = 0.9; bk.inputs["Row Height"].default_value = 0.42
    L.new(mp.outputs[0], bk.inputs["Vector"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9; nz.inputs["Detail"].default_value = 6; L.new(mp.outputs[0], nz.inputs["Vector"])
    mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "OVERLAY"; mx.inputs[0].default_value = 0.25; L.new(bk.outputs["Color"], mx.inputs[1]); L.new(nz.outputs["Color"], mx.inputs[2])
    L.new(mx.outputs[0], p.inputs["Base Color"])
    hm = N.new("ShaderNodeMath"); hm.operation = "MULTIPLY_ADD"; L.new(nz.outputs["Fac"], hm.inputs[0]); hm.inputs[1].default_value = 0.15; L.new(bk.outputs["Fac"], hm.inputs[2])
    inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0; L.new(hm.outputs[0], inv.inputs[1])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.7; bp.inputs["Distance"].default_value = 0.05; L.new(inv.outputs[0], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.85; return m

def banner_mat(name="rk_banner", field=(0.03, 0.08, 0.35), trim=(0.75, 0.55, 0.10), crest=(0.85, 0.85, 0.88), crest_img=None, crest_scale=1.35):
    """Heraldic hanging banner: navy field, gold border + chevron near the bottom, pale crest blob in the upper middle
    (an original abstract beast shape from noise, not a copied emblem)."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["UV"], sp.inputs[0])
    def mth(op, a=None, b=None, ia=None, ib=None):
        n = N.new("ShaderNodeMath"); n.operation = op
        if ia is not None: L.new(ia, n.inputs[0])
        else: n.inputs[0].default_value = a
        if ib is not None: L.new(ib, n.inputs[1])
        elif b is not None: n.inputs[1].default_value = b
        return n
    u, v = sp.outputs["X"], sp.outputs["Y"]
    du = mth("ABSOLUTE", ia=mth("SUBTRACT", ia=u, b=0.5).outputs[0])
    border = mth("GREATER_THAN", ia=du.outputs[0], b=0.42)
    # chevron: v ~ 0.18 + |u-0.5|*0.5 band
    ch = mth("ABSOLUTE", ia=mth("SUBTRACT", ia=v, ib=mth("MULTIPLY_ADD", ia=du.outputs[0], b=0.6).outputs[0]).outputs[0])
    chi = N.new("ShaderNodeMath"); chi.operation = "MULTIPLY_ADD"; L.new(du.outputs[0], chi.inputs[0]); chi.inputs[1].default_value = 0.6; chi.inputs[2].default_value = 0.12
    chd = mth("ABSOLUTE", ia=mth("SUBTRACT", ia=v, ib=chi.outputs[0]).outputs[0]); chev = mth("LESS_THAN", ia=chd.outputs[0], b=0.035)
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.5; nz.inputs["Detail"].default_value = 2; L.new(tc.outputs["UV"], nz.inputs["Vector"])
    cx = N.new("ShaderNodeCombineXYZ"); L.new(mth("SUBTRACT", ia=u, b=0.5).outputs[0], cx.inputs[0]); L.new(mth("MULTIPLY", ia=mth("SUBTRACT", ia=v, b=0.6).outputs[0], b=0.8).outputs[0], cx.inputs[1])
    ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(cx.outputs[0], ln.inputs[0])
    blob = mth("LESS_THAN", ia=mth("SUBTRACT", ia=ln.outputs["Value"], ib=mth("MULTIPLY", ia=nz.outputs["Fac"], b=0.25).outputs[0]).outputs[0], b=0.08)
    if crest_img:   # drawn decal (kit/crest.py, own shapes): alpha mask, scaled about the crest centre (0.5, 0.66)
        mp = N.new("ShaderNodeMapping"); L.new(tc.outputs["UV"], mp.inputs["Vector"]); k = 1.0 / crest_scale
        mp.inputs["Scale"].default_value = (k, k, 1); mp.inputs["Location"].default_value = (0.5 - 0.5 * k, 0.66 - 0.66 * k, 0)
        it = N.new("ShaderNodeTexImage"); it.image = bpy.data.images.load(crest_img, check_existing=True); it.extension = "CLIP"
        L.new(mp.outputs[0], it.inputs[0]); blob = it; bo = it.outputs["Alpha"]
    else: bo = blob.outputs[0]
    c = N.new("ShaderNodeMixRGB"); c.inputs[1].default_value = (*field, 1); c.inputs[2].default_value = (*crest, 1); L.new(bo, c.inputs[0])
    g1 = mth("MAXIMUM", ia=border.outputs[0], ib=chev.outputs[0])
    c2 = N.new("ShaderNodeMixRGB"); L.new(g1.outputs[0], c2.inputs[0]); L.new(c.outputs[0], c2.inputs[1]); c2.inputs[2].default_value = (*trim, 1)
    L.new(c2.outputs[0], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.8
    return m


def patchwork_mat():
    """Rick #22/#24 aerial patchwork farmland (moved from test_aerial.py G10 for 360 hub worlds). Env knobs CELLX/CELLY/ROWS/STRIPDIR."""
    import os; E = os.environ.get
    m = bpy.data.materials.new("rk_patch"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (float(E("CELLX", "0.0028")), float(E("CELLY", "0.0045")), 0)
    mp.inputs["Rotation"].default_value[2] = math.radians(8); L.new(tc.outputs["Object"], mp.inputs[0])
    vo = N.new("ShaderNodeTexVoronoi"); vo.voronoi_dimensions = "2D"; vo.distance = "CHEBYCHEV"; vo.inputs["Randomness"].default_value = 0.5; L.new(mp.outputs[0], vo.inputs["Vector"])
    ve = N.new("ShaderNodeTexVoronoi"); ve.voronoi_dimensions = "2D"; ve.distance = "CHEBYCHEV"; ve.feature = "DISTANCE_TO_EDGE"; ve.inputs["Randomness"].default_value = 0.5; L.new(mp.outputs[0], ve.inputs["Vector"])
    # cell colour -> palette (constant ramp)
    sep = N.new("ShaderNodeSeparateColor"); L.new(vo.outputs["Color"], sep.inputs[0])
    pal = N.new("ShaderNodeValToRGB"); pal.color_ramp.interpolation = "CONSTANT"; L.new(sep.outputs[0], pal.inputs[0])
    cols = [(0.0, (0.07, 0.34, 0.02)), (0.28, (0.17, 0.50, 0.04)), (0.46, (0.72, 0.50, 0.09)), (0.64, (0.10, 0.40, 0.03)),
            (0.78, (0.30, 0.12, 0.06)), (0.90, (0.26, 0.07, 0.06))]
    el = pal.color_ramp.elements; el[0].position, el[0].color = cols[0][0], (*cols[0][1], 1); el[1].position, el[1].color = cols[1][0], (*cols[1][1], 1)
    for pos, c in cols[2:]:
        e = el.new(pos); e.color = (*c, 1)
    # crop rows: stripes along the cell, stronger on the straw cells
    wv = N.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 40.0; wv.inputs["Distortion"].default_value = 0.0
    if E("STRIPDIR", "0") == "1":   # per-field row direction from the cell's random G value (Rick #22: strips in varied orientations)
        def mth(op, a_, b_=None):
            n_ = N.new("ShaderNodeMath"); n_.operation = op
            for i_, v_ in enumerate((a_, b_)):
                if v_ is None: continue
                if isinstance(v_, (int, float)): n_.inputs[i_].default_value = v_
                else: L.new(v_, n_.inputs[i_])
            return n_.outputs[0]
        ang = mth("MULTIPLY", sep.outputs[1], 3.1416); sx_ = N.new("ShaderNodeSeparateXYZ"); L.new(mp.outputs[0], sx_.inputs[0])
        u_ = mth("ADD", mth("MULTIPLY", sx_.outputs[0], mth("COSINE", ang)), mth("MULTIPLY", sx_.outputs[1], mth("SINE", ang)))
        cx_ = N.new("ShaderNodeCombineXYZ"); L.new(u_, cx_.inputs[0]); L.new(cx_.outputs[0], wv.inputs["Vector"])
        wv.inputs["Scale"].default_value = float(E("ROWS", "60"))
    else: L.new(mp.outputs[0], wv.inputs["Vector"])
    wr = N.new("ShaderNodeMapRange"); wr.inputs["To Min"].default_value = float(E("ROWMIN", "0.84")); wr.inputs["To Max"].default_value = 1.06; L.new(wv.outputs["Fac"], wr.inputs[0])
    mul = N.new("ShaderNodeMixRGB"); mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 1.0
    L.new(pal.outputs["Color"], mul.inputs[1]); cm = N.new("ShaderNodeCombineColor"); L.new(wr.outputs[0], cm.inputs[0]); L.new(wr.outputs[0], cm.inputs[1]); L.new(wr.outputs[0], cm.inputs[2]); L.new(cm.outputs[0], mul.inputs[2])
    # hedge edges: darker green line where distance to edge is small
    he = N.new("ShaderNodeMapRange"); he.inputs["From Min"].default_value = 0.0; he.inputs["From Max"].default_value = 0.02
    he.inputs["To Min"].default_value = 1.0; he.inputs["To Max"].default_value = 0.0; L.new(ve.outputs["Distance"], he.inputs[0])
    hm = N.new("ShaderNodeMixRGB"); L.new(he.outputs[0], hm.inputs[0]); L.new(mul.outputs[0], hm.inputs[1]); hm.inputs[2].default_value = (0.04, 0.12, 0.02, 1)
    # fine grass noise
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.8; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    nr = N.new("ShaderNodeMapRange"); nr.inputs["To Min"].default_value = 0.9; nr.inputs["To Max"].default_value = 1.1; L.new(nz.outputs["Fac"], nr.inputs[0])
    m2 = N.new("ShaderNodeMixRGB"); m2.blend_type = "MULTIPLY"; m2.inputs[0].default_value = 1.0; L.new(hm.outputs[0], m2.inputs[1])
    cm2 = N.new("ShaderNodeCombineColor"); [L.new(nr.outputs[0], cm2.inputs[i]) for i in range(3)]; L.new(cm2.outputs[0], m2.inputs[2])
    L.new(m2.outputs[0], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.9
    return m


def strata_cliff(loc, width=30.0, height=12.0, depth=4.0, layers=9, seed=0, mat=None, wobble=0.9, step=0.35, pines=0):
    """Rick #23 sandstone cliff: stacked rounded horizontal strata (each layer a bevelled slab with a wobbling front edge,
    alternately stepped in/out), so sun catches ledge tops and faces fall into shade. Optional small pines on ledges.
    loc = centre of the cliff foot front face; cliff extends +Y (behind) and up."""
    rnd = random.Random(seed); mat = mat or sculpt_rock_mat(name="rk_strata", base=(0.50, 0.32, 0.17), light=(0.72, 0.52, 0.31), crack=(0.20, 0.11, 0.05), plate=1.4, crack_w=0.004, speck=0.4)
    objs = []; z = 0.0
    for i in range(layers):
        h = height / layers * rnd.uniform(0.75, 1.25); inset = (i * step * rnd.uniform(0.4, 1.0)) + rnd.uniform(-0.4, 0.4)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(loc[0], loc[1] + inset + depth / 2, loc[2] + z + h / 2)); o = bpy.context.object
        o.scale = (width * rnd.uniform(0.92, 1.05), depth, h * 0.98); bpy.ops.object.transform_apply(scale=True)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.subdivide(number_cuts=int(width / 0.6))
        bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode="OBJECT")
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = min(h * 0.35, 0.6); bv.segments = 3; bv.limit_method = "ANGLE"
        tx = bpy.data.textures.new(f"strat{seed}_{i}", "CLOUDS"); tx.noise_scale = rnd.uniform(2.5, 5.0)
        dm = o.modifiers.new("d", "DISPLACE"); dm.texture = tx; dm.strength = wobble; dm.direction = "Y"; dm.texture_coords = "GLOBAL"
        for f in o.data.polygons: f.use_smooth = True
        o.data.materials.append(mat); objs.append(o)
        if pines and i < layers - 1:
            for k in range(rnd.randint(0, pines)):
                ph = rnd.uniform(0.8, 1.8); x = loc[0] + rnd.uniform(-width / 2.2, width / 2.2)
                bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=ph * 0.25, depth=ph, location=(x, loc[1] + inset + 0.5, loc[2] + z + h + ph / 2))
                c = bpy.context.object; c.data.materials.append(bpy.data.materials.get("rk_ledgepine") or flat_mat("rk_ledgepine", (0.04, 0.12, 0.06), 0.8)); objs.append(c)
        z += h
    return objs

def ore_cart(loc, text="BESSIE", rz=0.0, color=(0.55, 0.06, 0.03), font="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", name="orecart"):
    """Rick #23 ore cart: red plank box (board grooves, dark iron corner straps + rim), white serif name on the side,
    wooden underframe, 4 spoked iron wheels sized for 0.76 m gauge rails. loc = centre on the rail top; faces +X."""
    import bmesh as _bm
    objs = []
    red = bpy.data.materials.get("rk_cartred") or pine_mat("rk_cartred", c1=color, c2=tuple(c * 0.8 for c in color), boards=5.0, groove=(0.12, 0.02, 0.01))
    iron = bpy.data.materials.get("rk_cartiron") or flat_mat("rk_cartiron", (0.05, 0.05, 0.055), 0.4, 0.5)
    wood = bpy.data.materials.get("rk_cartwood") or pine_mat("rk_cartwood", c1=(0.32, 0.20, 0.10), c2=(0.24, 0.14, 0.07), boards=2.0)
    white = bpy.data.materials.get("rk_cartpaint") or flat_mat("rk_cartpaint", (0.85, 0.82, 0.75), 0.6)
    L, Wd, Hh, z0 = 1.6, 1.0, 0.75, 0.42
    def box(l, s, m, bev=0.0):
        bpy.ops.mesh.primitive_cube_add(size=1, location=l); o = bpy.context.object; o.scale = s; bpy.ops.object.transform_apply(scale=True)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.cube_project(cube_size=0.5); bpy.ops.object.mode_set(mode="OBJECT")
        if bev: b = o.modifiers.new("bv", "BEVEL"); b.width = bev; b.segments = 2
        o.data.materials.append(m); objs.append(o); return o
    box((0, 0, z0 + Hh / 2 + 0.05), (L, Wd, Hh), red, 0.015)
    box((0, 0, z0 + Hh + 0.07), (L + 0.06, Wd + 0.06, 0.05), iron)            # top rim
    for sx in (-1, 1):
        for sy in (-1, 1): box((sx * (L / 2 + 0.005), sy * (Wd / 2 + 0.005), z0 + Hh / 2 + 0.05), (0.06, 0.06, Hh + 0.02), iron)
    for sy in (-1, 1): box((0, sy * (Wd / 2 + 0.01), z0 + Hh / 2 + 0.05), (0.06, 0.02, Hh), iron)   # middle strap
    box((0, 0, z0 - 0.02), (L + 0.1, Wd - 0.1, 0.12), wood)                    # underframe
    for sy in (-1, 1):
        cu = bpy.data.curves.new("ct", "FONT"); cu.body = text; cu.size = 0.22; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.extrude = 0.004
        try: cu.font = bpy.data.fonts.load(font)
        except Exception: pass
        t = bpy.data.objects.new("carttxt", cu); bpy.context.collection.objects.link(t); t.data.materials.append(white)
        t.location = (0.0, sy * (Wd / 2 + 0.012), z0 + Hh / 2 + 0.08); t.rotation_euler = (math.radians(90), 0, 0 if sy < 0 else math.radians(180)); objs.append(t)
    for sx in (-0.5, 0.5):
        for sy in (-0.38, 0.38):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.19, minor_radius=0.035, location=(sx, sy, 0.21), rotation=(math.radians(90), 0, 0)); o = bpy.context.object; o.data.materials.append(iron); objs.append(o)
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.05, depth=0.06, location=(sx, sy, 0.21), rotation=(math.radians(90), 0, 0)); o = bpy.context.object; o.data.materials.append(iron); objs.append(o)
            for a in range(6):
                bpy.ops.mesh.primitive_cube_add(size=1, location=(sx, sy, 0.21), rotation=(0, math.radians(a * 30), 0)); o = bpy.context.object; o.scale = (0.02, 0.02, 0.36); o.data.materials.append(iron); objs.append(o)
    piv = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(piv)
    for o in objs: o.parent = piv
    piv.location = loc; piv.rotation_euler = (0, 0, rz); return piv

def stylised_pine(loc, height=8.0, tiers=6, seed=0, mat=None, trunk=True, radius=0.30, base=0.12):
    """Rick #23 conifer: stacked drooping cone tiers (each a little narrower), slightly offset, cool blue-green, thin trunk.
    radius = base radius as a fraction of height."""
    rnd = random.Random(seed); objs = []
    mat = mat or bpy.data.materials.get("rk_pineneedle") or flat_mat("rk_pineneedle", (0.10, 0.20, 0.18), 0.8)
    for t in range(tiers):
        f = t / tiers; r = height * radius * (1 - f * 0.82) * rnd.uniform(0.9, 1.1); z0 = height * (base + f * (0.90 - base))
        d = height * 0.30 * (1 - f * 0.4)
        bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=r, radius2=0.0, depth=d, location=(loc[0] + rnd.uniform(-.05, .05), loc[1] + rnd.uniform(-.05, .05), loc[2] + z0 + d / 2))
        o = bpy.context.object; o.rotation_euler = (0, 0, rnd.uniform(0, 6.3)); o.data.materials.append(mat); objs.append(o)
    if trunk:
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=height * 0.025, depth=height * 0.3, location=(loc[0], loc[1], loc[2] + height * 0.15))
        o = bpy.context.object; o.data.materials.append(bpy.data.materials.get("rk_pinetrunk") or flat_mat("rk_pinetrunk", (0.12, 0.07, 0.04), 0.9)); objs.append(o)
    return objs
