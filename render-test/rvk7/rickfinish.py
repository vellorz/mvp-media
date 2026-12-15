"""Rick finish (Dec 9 2026, sets thread): one shared look layer for every preset, aimed at the blind-reader gap list
(S100/S104): even lighting -> warm key / cool fill split; flat skies + sphere clouds -> painted cloud layer in the
world shader; no atmosphere -> depth haze + wide bloom + vignette. Called by rickenv.grade_rick() when RKFIN=1.
All knobs are env vars so presets stay data. Measured on stills vs Rick #21-#25, see FINDINGS S105+."""
import bpy, os, math

def E(k, d): return os.environ.get(k, d)
def f3(k, d): return tuple(float(x) for x in E(k, d).split(","))

def painted_sky(world):
    """Mix a painted cloud layer into whatever colour feeds the world Background node. Clouds sit on a flat layer
    (dome projection x/z, y/z) so they flatten and thin toward the horizon like Rick's #24/#25 skies; low-detail noise
    with soft ramp edges = brushy, not puffy spheres. PSKY=1 also hides metaball puff clouds."""
    if not world or not world.use_nodes: return
    N, L = world.node_tree.nodes, world.node_tree.links
    bg = next((n for n in N if n.type == "BACKGROUND"), None)
    if bg is None or not bg.inputs["Color"].is_linked: return
    src = bg.inputs["Color"].links[0].from_socket
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sp.inputs[0])
    zc = N.new("ShaderNodeMath"); zc.operation = "MAXIMUM"; zc.inputs[1].default_value = 0.0; L.new(sp.outputs["Z"], zc.inputs[0])
    zd = N.new("ShaderNodeMath"); zd.operation = "ADD"; zd.inputs[1].default_value = float(E("PSKYFLAT", "0.12")); L.new(zc.outputs[0], zd.inputs[0])
    u = N.new("ShaderNodeMath"); u.operation = "DIVIDE"; L.new(sp.outputs["X"], u.inputs[0]); L.new(zd.outputs[0], u.inputs[1])
    v = N.new("ShaderNodeMath"); v.operation = "DIVIDE"; L.new(sp.outputs["Y"], v.inputs[0]); L.new(zd.outputs[0], v.inputs[1])
    sx, sy = f3("PSKYSTR", "1.0,2.2")          # stretch: streaky along one axis (Rick night skies are long bands)
    uu = N.new("ShaderNodeMath"); uu.operation = "MULTIPLY"; uu.inputs[1].default_value = sx; L.new(u.outputs[0], uu.inputs[0])
    vv = N.new("ShaderNodeMath"); vv.operation = "MULTIPLY"; vv.inputs[1].default_value = sy; L.new(v.outputs[0], vv.inputs[0])
    cx = N.new("ShaderNodeCombineXYZ"); L.new(uu.outputs[0], cx.inputs[0]); L.new(vv.outputs[0], cx.inputs[1]); cx.inputs[2].default_value = float(E("PSKYSEED", "3.7"))
    sc = float(E("PSKYSC", "0.9"))
    big = N.new("ShaderNodeTexNoise"); big.inputs["Scale"].default_value = sc; big.inputs["Detail"].default_value = 3.0
    big.inputs["Roughness"].default_value = 0.5; big.inputs["Distortion"].default_value = float(E("PSKYDIST", "0.6")); L.new(cx.outputs[0], big.inputs["Vector"])
    fine = N.new("ShaderNodeTexNoise"); fine.inputs["Scale"].default_value = sc * 4.0; fine.inputs["Detail"].default_value = 5.0
    fine.inputs["Roughness"].default_value = 0.55; L.new(cx.outputs[0], fine.inputs["Vector"])
    mixn = N.new("ShaderNodeMix"); mixn.data_type = "FLOAT"; mixn.inputs[0].default_value = 0.3
    L.new(big.outputs["Fac"], mixn.inputs[2]); L.new(fine.outputs["Fac"], mixn.inputs[3])
    cov = float(E("PSKYCOV", "0.5"))            # 0 = clear, 1 = overcast
    ramp = N.new("ShaderNodeValToRGB"); e0, e1 = ramp.color_ramp.elements
    e0.position = 0.62 - 0.25 * cov; e1.position = e0.position + float(E("PSKYSOFT", "0.14"))
    e0.color = (0, 0, 0, 1); e1.color = (1, 1, 1, 1); L.new(mixn.outputs[0], ramp.inputs[0])
    # horizon fade (clouds vanish into haze at the horizon) and zenith thinning
    hz = N.new("ShaderNodeMapRange"); hz.inputs["From Min"].default_value = 0.0; hz.inputs["From Max"].default_value = float(E("PSKYHZ", "0.10"))
    L.new(sp.outputs["Z"], hz.inputs["Value"])
    m1 = N.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; L.new(ramp.outputs["Color"], m1.inputs[0]); L.new(hz.outputs[0], m1.inputs[1])
    m2 = N.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; m2.inputs[1].default_value = float(E("PSKYOP", "0.9")); L.new(m1.outputs[0], m2.inputs[0])
    # cloud shading: lit tops vs blue-grey bellies from a second offset noise sample (fake light direction)
    shade = N.new("ShaderNodeValToRGB"); s0, s1 = shade.color_ramp.elements
    s0.position = 0.35; s1.position = 0.7
    s0.color = (*f3("PSKYB", ".55,.60,.72"), 1); s1.color = (*f3("PSKYL", "1.0,.97,.93"), 1)
    off = N.new("ShaderNodeVectorMath"); off.operation = "ADD"; off.inputs[1].default_value = (0.08, 0.05, 0.0); L.new(cx.outputs[0], off.inputs[0])
    big2 = N.new("ShaderNodeTexNoise"); [setattr(big2.inputs[k], "default_value", big.inputs[k].default_value) for k in ("Scale", "Detail", "Roughness", "Distortion")]
    L.new(off.outputs[0], big2.inputs["Vector"])
    dif = N.new("ShaderNodeMath"); dif.operation = "SUBTRACT"; L.new(big.outputs["Fac"], dif.inputs[0]); L.new(big2.outputs["Fac"], dif.inputs[1])
    dd = N.new("ShaderNodeMath"); dd.operation = "MULTIPLY_ADD"; dd.inputs[1].default_value = 4.0; dd.inputs[2].default_value = 0.5
    L.new(dif.outputs[0], dd.inputs[0]); L.new(dd.outputs[0], shade.inputs[0])
    mc = N.new("ShaderNodeMix"); mc.data_type = "RGBA"; L.new(m2.outputs[0], mc.inputs[0]); L.new(src, mc.inputs[6]); L.new(shade.outputs["Color"], mc.inputs[7])
    out = mc.outputs[2]
    g = float(E("PSKYGLOW", "0"))   # Rick #24 day sky: warm haze glow around the sun, low in the sky
    sun = next((o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN" and not o.hide_render), None)
    if g > 0 and sun is not None:
        import mathutils
        d = (sun.matrix_world.to_3x3() @ mathutils.Vector((0, 0, 1))).normalized()
        nv = N.new("ShaderNodeVectorMath"); nv.operation = "NORMALIZE"; L.new(tc.outputs["Generated"], nv.inputs[0])
        dt = N.new("ShaderNodeVectorMath"); dt.operation = "DOT_PRODUCT"; dt.inputs[1].default_value = tuple(d); L.new(nv.outputs[0], dt.inputs[0])
        cl = N.new("ShaderNodeMath"); cl.operation = "MAXIMUM"; cl.inputs[1].default_value = 0.0; L.new(dt.outputs["Value"], cl.inputs[0])
        pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = float(E("PSKYGLOWK", "6")); L.new(cl.outputs[0], pw.inputs[0])
        gm = N.new("ShaderNodeMath"); gm.operation = "MULTIPLY"; gm.inputs[1].default_value = g; L.new(pw.outputs[0], gm.inputs[0])
        ad = N.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; L.new(gm.outputs[0], ad.inputs[0])
        L.new(out, ad.inputs[6]); ad.inputs[7].default_value = (*f3("PSKYGLOWC", "1.0,.88,.70"), 1); out = ad.outputs[2]
    L.new(out, bg.inputs["Color"])
    for o in bpy.data.objects:      # metaball puffs read as sphere clouds (S100 readers); the painted layer replaces them
        if o.type in ("META", "MESH") and o.name.startswith("cloud"): o.hide_render = True

def comp_finish(N, L, img):
    """Compositor tail: warm key / cool fill split-tone (lift cool, gain warm), vignette. Returns new image socket."""
    cb = N.new("CompositorNodeColorBalance"); cb.correction_method = "LIFT_GAMMA_GAIN"
    cb.lift = f3("FINLIFT", ".975,.99,1.035"); cb.gamma = f3("FINGAMMA", "1.0,1.0,1.0"); cb.gain = f3("FINGAIN", "1.035,1.0,.955")
    L.new(img, cb.inputs["Image"]); img = cb.outputs["Image"]
    vig = float(E("FINVIG", "0.28"))
    if vig > 0:
        em = N.new("CompositorNodeEllipseMask"); r_ = bpy.context.scene.render   # S130: mask_width/height (node.width is the UI width! the old line made a tiny sharp centre ellipse)
        em.mask_width = 0.95; em.mask_height = 0.95 * r_.resolution_y / max(1, r_.resolution_x)
        z0 = N.new("CompositorNodeMath"); z0.operation = "MULTIPLY"; z0.inputs[1].default_value = 0.0   # Dec 10 S130: the mask needs an input
        L.new(img, z0.inputs[0]); L.new(z0.outputs[0], em.inputs["Mask"])   # carrying the render size, else it is a tiny sharp ellipse at frame centre
        bl = N.new("CompositorNodeBlur"); bl.filter_type = "FAST_GAUSS"; bl.use_relative = True; bl.factor_x = bl.factor_y = 30.0; bl.size_x = bl.size_y = 400   # factor is PERCENT (S130)
        L.new(em.outputs["Mask"], bl.inputs["Image"])
        mr = N.new("CompositorNodeMapRange"); mr.inputs["To Min"].default_value = 1.0 - vig; mr.inputs["To Max"].default_value = 1.0
        L.new(bl.outputs["Image"], mr.inputs["Value"])
        mu = N.new("CompositorNodeMixRGB"); mu.blend_type = "MULTIPLY"; mu.inputs[0].default_value = 1.0
        L.new(img, mu.inputs[1]); L.new(mr.outputs[0], mu.inputs[2]); img = mu.outputs[0]
    return img

def fg_sliver(sc, names=None, side=None, dist=None, frac=None):
    """S110 fuller lower thirds (Rick: near object edge-cut in ~80 % of frames, DRESSING_S65 R1-R8): copy an existing
    scene prop (first name match) to a camera-relative spot in a lower corner so ~FGFRAC of it is cut by the frame edge.
    FGD=1 turns it on; FGNAMES=crate,barrel,... FGSIDE=1|-1 FGDIST metres."""
    import mathutils
    names = (names or E("FGNAMES", "crate,barrel,bin,bollard,box,chest,lifebuoy,postbox,chair,plant")).split(",")
    side = side if side is not None else float(E("FGSIDE", "1")); dist = dist or float(E("FGDIST", "1.3"))
    bpy.context.view_layer.update(); cam = sc.camera; src = None
    for n in names:
        src = next((o for o in sc.objects if o.type == "MESH" and n in o.name.lower() and not o.hide_render and o.dimensions.z > 0.25), None)
        if src: break
    if not src or not cam: return None
    o = src.copy(); o.data = src.data; sc.collection.objects.link(o); o.parent = None
    o.matrix_world = src.matrix_world.copy()
    m = cam.matrix_world; fwd = (m.to_3x3() @ mathutils.Vector((0, 0, -1))); fwd.z = 0; fwd.normalize()
    right = mathutils.Vector((fwd.y, -fwd.x, 0))
    half = dist * math.tan(cam.data.angle_x / 2) if sc.render.resolution_x >= sc.render.resolution_y else dist * math.tan(cam.data.angle / 2) * sc.render.resolution_x / sc.render.resolution_y
    dg = bpy.context.evaluated_depsgraph_get(); spot = None
    for sd in (side, -side):   # rule 372: props stand ON a surface -> ray down, never water/void; try the other corner
        for dd in (dist, dist * 0.8, dist * 1.3):
            p = m.translation + fwd * dd + right * sd * (half * float(E("FGEDGE", "1.0")))
            hit, loc, nrm, idx, ho, _ = sc.ray_cast(dg, mathutils.Vector((p.x, p.y, m.translation.z + float(E("FGRAYZ", "0.0")))), mathutils.Vector((0, 0, -1)))
            if hit and ho is not src and nrm.z > 0.8 and not any(w in (ho.name + "".join(s_.material.name for s_ in ho.material_slots if s_.material)).lower() for w in ("water", "sea", "ocean")):
                spot = loc; break
        if spot: break
    if spot is None:
        bpy.data.objects.remove(o); print("FGSLIVER none: no solid ground in the lower corners"); return None
    o.location = spot
    o.rotation_euler[2] += float(E("FGROT", "0.4")); print("FGSLIVER", src.name, tuple(round(v, 2) for v in o.location)); return o

def fire_barrel(loc, power=None):
    """S120 warm ground source (Rick #25 camp fires light the ground from below at night): steel drum with
    emissive flame tongues + an orange point light just above the rim. FIREB="x,y,z" in env (z = ground)."""
    import random
    x, y, z = loc; power = power or float(E("FIREW", "450")); rnd = random.Random(5)
    col = bpy.context.scene.collection
    dm = bpy.data.materials.new("rk_drum"); dm.use_nodes = True; p = dm.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (.09, .05, .03, 1); p.inputs["Roughness"].default_value = .7; p.inputs["Metallic"].default_value = .6
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.29, depth=0.88, location=(x, y, z + 0.44)); d = bpy.context.object; d.name = "firebarrel"; d.data.materials.append(dm)
    for zz in (0.2, 0.68):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.295, minor_radius=0.015, location=(x, y, z + zz)); bpy.context.object.data.materials.append(dm)
    # flame = 3 crossed cards: vertical gradient (yellow core -> orange -> transparent tip) x stretched noise mask
    fm = bpy.data.materials.new("rk_flame"); fm.use_nodes = True; fm.blend_method = "BLEND"; N, L = fm.node_tree.nodes, fm.node_tree.links
    for n in list(N): N.remove(n)
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["UV"], sp.inputs[0])
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (3.0, 1.2, 1.0); L.new(tc.outputs["UV"], mp.inputs[0])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.5; nz.inputs["Detail"].default_value = 4; nz.inputs["Distortion"].default_value = 1.2; L.new(mp.outputs[0], nz.inputs["Vector"])
    # shape: wide at bottom, narrow at top -> |u-.5| < .45*(1-v)
    du = N.new("ShaderNodeMath"); du.operation = "SUBTRACT"; du.inputs[1].default_value = 0.5; L.new(sp.outputs["X"], du.inputs[0])
    ab = N.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; L.new(du.outputs[0], ab.inputs[0])
    iv = N.new("ShaderNodeMath"); iv.operation = "SUBTRACT"; iv.inputs[0].default_value = 1.0; L.new(sp.outputs["Y"], iv.inputs[1])
    wd = N.new("ShaderNodeMath"); wd.operation = "MULTIPLY"; wd.inputs[1].default_value = 0.5; L.new(iv.outputs[0], wd.inputs[0])
    sh = N.new("ShaderNodeMath"); sh.operation = "SUBTRACT"; L.new(wd.outputs[0], sh.inputs[0]); L.new(ab.outputs[0], sh.inputs[1])
    nzm = N.new("ShaderNodeMath"); nzm.operation = "MULTIPLY_ADD"; nzm.inputs[1].default_value = 0.35; nzm.inputs[2].default_value = -0.17; L.new(nz.outputs["Fac"], nzm.inputs[0])
    sh2 = N.new("ShaderNodeMath"); sh2.operation = "ADD"; L.new(sh.outputs[0], sh2.inputs[0]); L.new(nzm.outputs[0], sh2.inputs[1])
    mask = N.new("ShaderNodeMath"); mask.operation = "GREATER_THAN"; mask.inputs[1].default_value = 0.0; L.new(sh2.outputs[0], mask.inputs[0])
    cr = N.new("ShaderNodeValToRGB"); e0, e1 = cr.color_ramp.elements; e0.color = (1.0, .85, .35, 1); e1.position = 0.8; e1.color = (1.0, .28, .03, 1)
    L.new(sp.outputs["Y"], cr.inputs[0])
    em = N.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 14; L.new(cr.outputs["Color"], em.inputs["Color"])
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); L.new(mask.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    out = N.new("ShaderNodeOutputMaterial"); L.new(mx.outputs[0], out.inputs[0])
    for i in range(3):
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, z + 0.88 + 0.32), rotation=(math.radians(90), 0, math.radians(60 * i)))
        c = bpy.context.object; c.scale = (0.55, 0.65, 1); c.data.materials.append(fm); c.visible_shadow = False; c.name = "flamecard"
    ld = bpy.data.lights.new("firelight", "POINT"); ld.energy = power; ld.color = (1.0, .55, .22); ld.shadow_soft_size = 0.25
    lo = bpy.data.objects.new("firelight", ld); lo.location = (x, y, z + 1.15); col.objects.link(lo)
    print("FIREBARREL", loc); return d

def stylise_textures(k=0.5, skip=("rk_rugart", "char", "ca")):
    """S134 readers: 'photographic, game-asset furniture/textures' -> pull every image-textured Base Color toward the
    texture's own mean colour by k (keeps hue/value, drops high-frequency photo detail; Rick props read as simple colour
    planes with mild texture). STYLISE=k turns it on (grade_rick hook)."""
    import numpy as np
    means = {}
    for m in bpy.data.materials:
        if not m.use_nodes or any(m.name.startswith(s) for s in skip) or m.get("rkstyl"): continue
        N, L = m.node_tree.nodes, m.node_tree.links
        for n in [n for n in N if n.type == "BSDF_PRINCIPLED"]:
            inp = n.inputs["Base Color"]
            if not inp.is_linked: continue
            src = inp.links[0].from_socket; tex = src.node
            if tex.type != "TEX_IMAGE" or tex.image is None: continue
            im = tex.image
            if im.name not in means:
                try:
                    px = np.empty(len(im.pixels), dtype=np.float32); im.pixels.foreach_get(px)
                    means[im.name] = px.reshape(-1, 4)[::7, :3].mean(0)
                except Exception: continue
            mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs["Factor"].default_value = k
            mx.inputs["B"].default_value = (*[float(c) for c in means[im.name]], 1.0)
            L.new(src, mx.inputs["A"]); L.new(mx.outputs["Result"], inp); m["rkstyl"] = 1
    return len(means)

def painted_planks(name="rk_paintplank", c1=(0.30, 0.15, 0.06), c2=(0.22, 0.10, 0.04), seam=(0.05, 0.025, 0.012), plank=0.19, length=1.4, rough=0.55):
    """S135 readers: 'photoreal (scanned) wood floor' -> Rick-style painted planks: flat two-tone boards, crisp dark seams,
    soft long grain streaks, low gloss. Object coords (apply scale first). Returns the material."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); L.new(tc.outputs["Object"], mp.inputs[0])
    mp.inputs["Rotation"].default_value = (0, 0, 1.5708)
    br = N.new("ShaderNodeTexBrick"); br.offset = 0.5; br.squash = 1.0
    br.inputs["Color1"].default_value = (*c1, 1); br.inputs["Color2"].default_value = (*c2, 1); br.inputs["Mortar"].default_value = (*seam, 1)
    br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = 0.006; br.inputs["Brick Width"].default_value = length; br.inputs["Row Height"].default_value = plank
    br.inputs["Bias"].default_value = 0.0; L.new(mp.outputs[0], br.inputs["Vector"])
    ms = N.new("ShaderNodeMapping"); ms.inputs["Scale"].default_value = (0.15, 6.0, 1.0); L.new(mp.outputs[0], ms.inputs[0])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 3; L.new(ms.outputs[0], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.85; mr.inputs["To Max"].default_value = 1.12; L.new(nz.outputs["Fac"], mr.inputs["Value"])
    mu = N.new("ShaderNodeMix"); mu.data_type = "RGBA"; mu.blend_type = "MULTIPLY"; mu.inputs["Factor"].default_value = 1.0
    L.new(br.outputs["Color"], mu.inputs["A"]); L.new(mr.outputs[0], mu.inputs["B"]); out = mu.outputs["Result"]
    g = float(os.environ.get("GRIME", "0"))
    if g > 0:   # S140 readers: 'floor lacks wear/grime, too tidy' -> soft dark wear patches + worn lighter traffic lanes
        gn = N.new("ShaderNodeTexNoise"); gn.inputs["Scale"].default_value = 0.9; gn.inputs["Detail"].default_value = 5; gn.inputs["Roughness"].default_value = 0.65; L.new(tc.outputs["Object"], gn.inputs["Vector"])
        gr = N.new("ShaderNodeMapRange"); gr.inputs["From Min"].default_value = 0.35; gr.inputs["From Max"].default_value = 0.75; gr.inputs["To Min"].default_value = 1.0 - g; gr.inputs["To Max"].default_value = 1.0 + 0.4 * g; L.new(gn.outputs["Fac"], gr.inputs["Value"])
        gm = N.new("ShaderNodeMix"); gm.data_type = "RGBA"; gm.blend_type = "MULTIPLY"; gm.inputs["Factor"].default_value = 1.0
        L.new(out, gm.inputs["A"]); L.new(gr.outputs[0], gm.inputs["B"]); out = gm.outputs["Result"]
    L.new(out, p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = rough
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.3; bp.invert = True; L.new(br.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], p.inputs["Normal"])
    return m


def warm_ground(sc, energy=None, dist=None, color=None, size=None, height=None):
    """S144 strict blind round: Rick night exteriors = WARM orange-lit ground under a cool navy sky (r25_004/012);
    ours read 'cold uniform blue-white'. Warm soft area light over the ground in front of the camera, hidden from camera/glossy."""
    import bpy, math
    from mathutils import Vector
    cam = sc.camera
    if cam is None: return None
    bpy.context.view_layer.update()
    e = float(energy if energy is not None else E("GROUNDW", "0"))
    if e <= 0: return None
    fwd = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1)); fwd.z = 0
    if fwd.length < 1e-6: fwd = Vector((0, 1, 0))
    fwd.normalize(); d = float(dist if dist is not None else E("GROUNDD", "3.5"))
    p = cam.matrix_world.translation + fwd * d
    ld = bpy.data.lights.new("rk_groundwarm", "AREA"); ld.energy = e; ld.size = float(size if size is not None else E("GROUNDS", "5"))
    ld.color = color or f3("GROUNDC", "1,.55,.25")
    o = bpy.data.objects.new("rk_groundwarm", ld); sc.collection.objects.link(o)
    o.location = (p.x, p.y, float(height if height is not None else E("GROUNDH", "4")))
    o.visible_camera = False; o.visible_glossy = False
    return o


def dof(sc, fstop=None, dist=None):
    """S148 strict blind: Rick night/camp frames keep a heavily blurred near foreground band (lens DOF focused on the cast);
    ours are sharp to the bottom edge. Focus on the nearest character card (name 'ca*'/'char*') unless DOFD is given."""
    import bpy
    cam = sc.camera
    if cam is None: return None
    bpy.context.view_layer.update()
    d = float(dist if dist is not None else E("DOFD", "0"))
    if d <= 0:
        cs = [o for o in sc.objects if o.type == "MESH" and o.name.lower().startswith(("ca", "char"))]
        if not cs: return None
        d = min((o.matrix_world.translation - cam.matrix_world.translation).length for o in cs)
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = d; cam.data.dof.aperture_fstop = float(fstop if fstop is not None else E("DOFF", "2.8"))
    return d


def flatten_mats(sc=None, k=None, skip=None):
    """S165 blind readers vs tent r25_008: 'photoreal scanned PBR' vs Rick 'flat graphic painted surfaces'. Generalises the
    painted_planks win: every scanned colour image on set objects is pulled toward its own mean colour (FLATK 0..1; 1 = flat
    paint), and bump/normal detail is cut by the same factor. Characters, lettering/art images and alpha cut-outs are left alone."""
    import bpy, re
    import numpy as np
    sc = sc or bpy.context.scene
    k = float(os.environ.get("FLATK", "0.75")) if k is None else k
    skip = re.compile(skip or os.environ.get("FLATSKIP", r"sign|text|font|art|rug|banner|poster|label|spine|book|face|char|card|ink|leaf|leaves|grass|hdr|sky|moon|cloud|decal|crest"), re.I)
    mats = set()
    for o in sc.objects:
        if o.type != "MESH" or o.name.lower().startswith(("ca", "char")): continue
        for s in o.material_slots:
            if s.material and s.material.use_nodes and not skip.search(s.material.name): mats.add(s.material)
    mean_cache, n_tex = {}, 0
    for m in mats:
        N, L = m.node_tree.nodes, m.node_tree.links
        for t in [n for n in N if n.type == "TEX_IMAGE" and n.image]:
            im = t.image
            if skip.search(im.name) or im.colorspace_settings.name.lower().startswith("non"): continue
            if any(l.from_socket.name == "Alpha" for l in t.outputs["Alpha"].links): continue
            if im.name not in mean_cache:
                try:
                    px = np.array(im.pixels[:], dtype=np.float32)
                    if px.size == 0: continue
                    px = px.reshape(-1, 4)[:: max(1, px.size // 4 // 20000)]
                    c3 = px[:, :3]
                    if not im.is_float:   # byte images hand back sRGB-encoded values: linearise before averaging
                        c3 = np.where(c3 <= 0.04045, c3 / 12.92, ((c3 + 0.055) / 1.055) ** 2.4)
                    mean_cache[im.name] = tuple(c3.mean(0))
                except Exception:
                    continue
            outs = [l for l in t.outputs["Color"].links]
            if not outs: continue
            rgb = N.new("ShaderNodeRGB"); rgb.outputs[0].default_value = (*mean_cache[im.name], 1)
            mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs["Factor"].default_value = k
            L.new(t.outputs["Color"], mx.inputs["A"]); L.new(rgb.outputs[0], mx.inputs["B"])
            for l in outs:
                to = l.to_socket; L.remove(l); L.new(mx.outputs["Result"], to)
            n_tex += 1
        fr = float(os.environ.get("FLATR", "0"))
        for n in N:
            if fr > 0 and n.type == "BSDF_PRINCIPLED" and not n.inputs["Metallic"].is_linked and n.inputs["Transmission Weight"].default_value < 0.1:   # matte paint: no glossy GI sheen
                rs = n.inputs["Roughness"]
                for l in list(rs.links): L.remove(l)
                rs.default_value = max(rs.default_value, fr); n.inputs["Coat Weight"].default_value = 0.0
            if n.type == "NORMAL_MAP": n.inputs["Strength"].default_value *= (1 - k)
            elif n.type == "BUMP": n.inputs["Strength"].default_value *= (1 - k)
    print("FLATMAT", len(mats), "materials", n_tex, "textures flattened k", k)
    return n_tex


def hero_cumulus(sc=None, dist=None, side=None, z=None, size=None, dens=None, seed=None):
    """S176 blind readers (day street vs Rick #24 town): Rick's day sky carries ONE big lit volumetric cumulus; ours is a flat
    saturated blue with painted streaks. Metaball cluster -> mesh, displaced edge, Principled Volume with noise density,
    placed relative to the camera (dist m ahead, side m to the right, z m up). HEROCU=1 turns it on (grade_rick hook)."""
    import bpy, random
    from mathutils import Vector
    sc = sc or bpy.context.scene; cam = sc.camera; bpy.context.view_layer.update()
    dist = dist or float(E("HEROD", "160")); side = side if side is not None else float(E("HEROX", "40"))
    z = z or float(E("HEROZ", "38")); size = size or float(E("HEROS", "26")); dens = dens or float(E("HERODEN", "0.06"))
    rnd = random.Random(seed or int(E("HEROSEED", "3")))
    f = cam.matrix_world.to_3x3() @ Vector((0, 0, -1)); f.z = 0; f.normalize(); r = Vector((f.y, -f.x, 0))
    c = cam.matrix_world.translation.copy(); c.z = 0; c = c + f * dist + r * side; c.z = z
    mb = bpy.data.metaballs.new("cloudhero_mb"); mb.resolution = size / 14; mb.threshold = 0.6
    ob = bpy.data.objects.new("hero_cu", mb); sc.collection.objects.link(ob); ob.location = c
    for i in range(int(E("HERON", "14"))):   # flat-ish base, piled taller lobes on top
        e = mb.elements.new(); u = rnd.uniform(-1, 1); v = rnd.uniform(-0.4, 0.4)
        e.co = (u * size * 0.9, v * size * 0.5, abs(rnd.gauss(0, 0.35)) * size * (1.2 - abs(u) * 0.7)); e.radius = size * rnd.uniform(0.35, 0.6)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    mo = bpy.data.objects.new("hero_cu_mesh", me); sc.collection.objects.link(mo); mo.location = c
    bpy.data.objects.remove(ob)
    m = bpy.data.materials.new("rk_herocu"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    for n in list(N):
        if n.type != "OUTPUT_MATERIAL": N.remove(n)
    out = [n for n in N if n.type == "OUTPUT_MATERIAL"][0]
    pv = N.new("ShaderNodeVolumePrincipled"); pv.inputs["Color"].default_value = (*f3("HEROC", "1,.98,.96"), 1)
    pv.inputs["Anisotropy"].default_value = 0.35
    pv.inputs["Emission Color"].default_value = (*f3("HEROEC", "1,.97,.92"), 1)   # cheap multiple-scatter: keeps lit tops white under a low sun
    tc = N.new("ShaderNodeTexCoord"); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0 / size * 4; nz.inputs["Detail"].default_value = 6
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.38; mr.inputs["From Max"].default_value = 0.62
    mr.inputs["To Min"].default_value = 0.0; mr.inputs["To Max"].default_value = dens
    L.new(nz.outputs["Fac"], mr.inputs["Value"]); L.new(mr.outputs["Result"], pv.inputs["Density"])
    em = N.new("ShaderNodeMath"); em.operation = "MULTIPLY"; em.inputs[1].default_value = float(E("HEROE", "6")); L.new(mr.outputs["Result"], em.inputs[0])
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])   # belly darker: emission ramps up with height
    hz = N.new("ShaderNodeMapRange"); hz.inputs["From Min"].default_value = -size * 0.2; hz.inputs["From Max"].default_value = size * 0.6
    hz.inputs["To Min"].default_value = 0.35; hz.inputs["To Max"].default_value = 1.0; L.new(sep.outputs["Z"], hz.inputs["Value"])
    em2 = N.new("ShaderNodeMath"); em2.operation = "MULTIPLY"; L.new(em.outputs[0], em2.inputs[0]); L.new(hz.outputs["Result"], em2.inputs[1])
    L.new(em2.outputs[0], pv.inputs["Emission Strength"])
    L.new(pv.outputs["Volume"], out.inputs["Volume"]); me.materials.append(m)
    mo.visible_shadow = False
    print("HEROCU at", tuple(round(x, 1) for x in c))
    return mo


def tin_ceiling_mat(name="rk_ceiltin"):
    """S181: pressed-tin ceiling (S124 living room) shared with the shop interiors (Rick #23 assay office r23_009)."""
    import bpy
    ceil = bpy.data.materials.new(name); ceil.use_nodes = True; Nc, Lc = ceil.node_tree.nodes, ceil.node_tree.links; pc = Nc["Principled BSDF"]
    pc.inputs["Base Color"].default_value = (*f3("CEILTC", ".42,.33,.20"), 1); pc.inputs["Metallic"].default_value = 0.55; pc.inputs["Roughness"].default_value = 0.42
    tcc = Nc.new("ShaderNodeTexCoord"); mpc = Nc.new("ShaderNodeMapping"); _ct = float(E("CEILTILE", "0.3")); mpc.inputs["Scale"].default_value = (1 / _ct, 1 / _ct, 1); Lc.new(tcc.outputs["Object"], mpc.inputs[0])
    frc = Nc.new("ShaderNodeVectorMath"); frc.operation = "FRACTION"; Lc.new(mpc.outputs[0], frc.inputs[0])
    off = Nc.new("ShaderNodeVectorMath"); off.operation = "SUBTRACT"; off.inputs[1].default_value = (0.5, 0.5, 0); Lc.new(frc.outputs[0], off.inputs[0])
    sep = Nc.new("ShaderNodeSeparateXYZ"); Lc.new(off.outputs[0], sep.inputs[0])
    ax = Nc.new("ShaderNodeMath"); ax.operation = "ABSOLUTE"; Lc.new(sep.outputs["X"], ax.inputs[0]); ay = Nc.new("ShaderNodeMath"); ay.operation = "ABSOLUTE"; Lc.new(sep.outputs["Y"], ay.inputs[0])
    mxx = Nc.new("ShaderNodeMath"); mxx.operation = "MAXIMUM"; Lc.new(ax.outputs[0], mxx.inputs[0]); Lc.new(ay.outputs[0], mxx.inputs[1])   # square rings
    sq = Nc.new("ShaderNodeMath"); sq.operation = "MULTIPLY"; sq.inputs[1].default_value = 14.0; Lc.new(mxx.outputs[0], sq.inputs[0])
    sn = Nc.new("ShaderNodeMath"); sn.operation = "SINE"; Lc.new(sq.outputs[0], sn.inputs[0])
    ln = Nc.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; Lc.new(off.outputs[0], ln.inputs[0])
    ro = Nc.new("ShaderNodeMath"); ro.operation = "MULTIPLY"; ro.inputs[1].default_value = 30.0; Lc.new(ln.outputs[0], ro.inputs[0])
    rs = Nc.new("ShaderNodeMath"); rs.operation = "SINE"; Lc.new(ro.outputs[0], rs.inputs[0])
    msk = Nc.new("ShaderNodeMath"); msk.operation = "LESS_THAN"; msk.inputs[1].default_value = 0.2; Lc.new(ln.outputs[0], msk.inputs[0])
    rr2 = Nc.new("ShaderNodeMath"); rr2.operation = "MULTIPLY"; Lc.new(rs.outputs[0], rr2.inputs[0]); Lc.new(msk.outputs[0], rr2.inputs[1])
    hh = Nc.new("ShaderNodeMath"); hh.operation = "ADD"; Lc.new(sn.outputs[0], hh.inputs[0]); Lc.new(rr2.outputs[0], hh.inputs[1])
    bpc = Nc.new("ShaderNodeBump"); bpc.inputs["Strength"].default_value = 0.6; bpc.inputs["Distance"].default_value = 0.01; Lc.new(hh.outputs[0], bpc.inputs["Height"]); Lc.new(bpc.outputs[0], pc.inputs["Normal"])
    return ceil


def stove(loc, cam_xy, ceil_h=3.0, glow=None, watts=None, name="stove"):
    """S183: own pot-belly stove (S182 print shop) as a shared builder: iron body + brass bands + dome + pipe to the
    ceiling + deep-orange glowing door turned to the camera + warm point light. AgX whites out strong emission: keep ~1.6."""
    import bpy, math
    sx, sy = loc; ang = math.atan2(cam_xy[1] - sy, cam_xy[0] - sx); dx, dy = math.cos(ang), math.sin(ang)
    def mat(nm, rgb, r, m=0.0):
        x = bpy.data.materials.get(nm)
        if x: return x
        x = bpy.data.materials.new(nm); x.use_nodes = True; p = x.node_tree.nodes["Principled BSDF"]
        p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = r; p.inputs["Metallic"].default_value = m; return x
    iron = mat("rk_stoveiron", (0.025, 0.025, 0.03), 0.45, 0.6); brass = mat("rk_stovebrass", (0.28, 0.17, 0.05), 0.35, 0.9)
    g = bpy.data.materials.new(name + "_glow"); g.use_nodes = True; N = g.node_tree.nodes; e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (1.0, 0.22, 0.02, 1); e.inputs["Strength"].default_value = glow or float(E("STOVEE", "1.6"))
    g.node_tree.links.new(e.outputs[0], N["Material Output"].inputs[0])
    def cyl(nm, r, d, l, m, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=l, rotation=rot, vertices=32); o = bpy.context.object; o.name = nm; o.data.materials.append(m); return o
    for i in range(4):
        a = math.radians(45 + 90 * i); cyl(name + "_leg", 0.025, 0.18, (sx + 0.17 * math.cos(a), sy + 0.17 * math.sin(a), 0.09), iron)
    cyl(name + "_base", 0.27, 0.06, (sx, sy, 0.21), iron); b = cyl(name + "_body", 0.23, 0.52, (sx, sy, 0.50), iron)
    bv = b.modifiers.new("bv", "BEVEL"); bv.width = 0.02; bv.segments = 3
    cyl(name + "_band", 0.245, 0.04, (sx, sy, 0.70), brass); cyl(name + "_band2", 0.245, 0.03, (sx, sy, 0.30), brass)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(sx, sy, 0.76)); d = bpy.context.object; d.name = name + "_dome"; d.scale = (1, 1, 0.45); d.data.materials.append(iron)
    cyl(name + "_knob", 0.05, 0.06, (sx, sy, 0.89), brass)
    cyl(name + "_pipe", 0.065, ceil_h - 0.9, (sx, sy, 0.9 + (ceil_h - 0.9) / 2), iron); cyl(name + "_pipering", 0.075, 0.04, (sx, sy, ceil_h - 0.6), brass)
    rr = (math.radians(90), 0, ang + math.radians(90))
    cyl(name + "_door", 0.085, 0.02, (sx + dx * 0.235, sy + dy * 0.235, 0.47), g, rot=rr); cyl(name + "_doorrim", 0.10, 0.015, (sx + dx * 0.228, sy + dy * 0.228, 0.47), brass, rot=rr)
    bpy.ops.object.light_add(type="POINT", location=(sx + dx * 0.40, sy + dy * 0.40, 0.42)); l = bpy.context.object
    l.data.energy = watts or float(E("STOVEW", "60")); l.data.color = (1.0, 0.45, 0.15); l.data.shadow_soft_size = 0.1
    print("STOVE", name, "at", sx, sy)
