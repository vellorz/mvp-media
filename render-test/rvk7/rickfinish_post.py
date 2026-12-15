"""Rick finish as a POST-PASS on an existing .blend (Dec 9 2026, sets thread).
  blender -b scene.blend -P rickfinish_post.py -- [KEY=VAL ...]      (then render / save as usual)
  blender -b scene.blend -P rickfinish_post.py -- SAVE=out.blend MODE=day
Everything is ON by default; flags only turn pieces OFF: SKY=0 (painted sky), GRADE=0 (split tone/vignette/bloom),
LIGHTS=0 (set-light presets: interiors G,N = fill x.55, bounce x.7, practicals x2 in N (PRACK=N:2), spot key cone <=50 deg;
exterior lamp lights = warm 1,.5,.2 pools). Pilot: day blend MODE=day, print shop + living room blends MODE=interior.
Does, for every scene (or SCENES=a,b): painted cloud layer in the world (PSKY=1 default; needs a world whose
Background colour comes from a node, e.g. a gradient; a plain colour gets a gradient first), warm-key/cool-fill
split + vignette + bloom inserted just before the Composite node. MODE=day|night|interior picks Rick-measured
defaults (env/args still override). Idempotent: nodes are tagged rkfin and replaced on a re-run."""
import bpy, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
kv = dict(a.split("=", 1) for a in args if "=" in a)
MODES = {   # S105 tuning on presets vs Rick #21/#23/#25
    "day": dict(EXPOADJ="-0.2", PSKY="1", PSKYCOV="0.5", PSKYSTR="1.0,1.3", PSKYSC="1.3", PSKYL="1.0,.97,.93", PSKYB=".55,.60,.72", FINVIG="0.15", GLOWMIX="-0.3", GLOWTH="0.7", FINGAIN="1.08,1.0,.90", GLOWSIZE="7"),   # S154/S155 day bloom + warm gain (blind day street 1/3 -> 2/3)
    "night": dict(EXPOADJ="-0.7", PSKY="1", PSKYCOV="0.55", PSKYL=".30,.34,.46", PSKYB=".07,.09,.16", FINVIG="0.4", FINLIFT=".96,.98,1.06", FINGAIN="1.07,1.0,.92", GLOWMIX="0.0", GLOWSIZE="9", GLOWTH="0.5"),
    "interior": dict(EXPOADJ="0.3", GRIME="0.45", PSKY="0", FLOORFILL="0", FINVIG="0.25", FINLIFT="1.0,1.0,.98", FINGAIN="1.05,1.0,.93", GLOWMIX="-0.85", GLOWSIZE="8", GLOWTH="0.7"),  # S128 blind r11: less orange, darker edges  # S232 pilot print shop S09/S10 +0.5 stop, lighter vignette: luma 86/68 -> 107/83 (Rick interiors 78-137), won 8/8 two-order reads
}
for k, v in MODES.get(kv.get("MODE", "day"), {}).items(): os.environ.setdefault(k, v)
for k, v in kv.items(): os.environ[k] = v
import rickfinish as RF

def world_ready(w):
    w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links
    for n in [n for n in N if n.get("rkfin")]: N.remove(n)
    bg = next((n for n in N if n.type == "BACKGROUND"), None)
    if bg and not bg.inputs["Color"].is_linked:   # plain colour -> rgb node so the painted layer has a source
        c = N.new("ShaderNodeRGB"); c["rkfin"] = 1; c.outputs[0].default_value = bg.inputs["Color"].default_value; L.new(c.outputs[0], bg.inputs["Color"])
    return bg

def comp(sc):
    sc.use_nodes = True; N, L = sc.node_tree.nodes, sc.node_tree.links
    old = [n for n in N if n.get("rkfin")]
    up = next((l.from_socket for n in old for i in n.inputs for l in i.links if not l.from_node.get("rkfin")), None)  # re-run: what fed the old finish
    for n in old: N.remove(n)
    cp = next((n for n in N if n.type == "COMPOSITE"), None)
    if cp is not None and up is not None and not cp.inputs["Image"].is_linked: L.new(up, cp.inputs["Image"])
    if cp is None:
        rl = N.new("CompositorNodeRLayers"); cp = N.new("CompositorNodeComposite"); L.new(rl.outputs["Image"], cp.inputs["Image"])
    src = cp.inputs["Image"].links[0].from_socket
    before = set(N)
    img = RF.comp_finish(N, L, src)
    gl = N.new("CompositorNodeGlare"); gl.glare_type = "FOG_GLOW"; gl.quality = "MEDIUM"
    gl.threshold = float(os.environ.get("GLOWTH", "0.85")); gl.size = int(os.environ.get("GLOWSIZE", "7")); gl.mix = float(os.environ.get("GLOWMIX", "-0.7"))
    L.new(img, gl.inputs["Image"]); L.new(gl.outputs["Image"], cp.inputs["Image"])
    for n in set(N) - before: n["rkfin"] = 1
    for v in [n for n in N if n.type == "VIEWER"]: L.new(gl.outputs["Image"], v.inputs[0])

def scale_energy(o, k):   # scales base value AND any keyed values; idempotent via stored original
    d = o.data
    if "rkorig" not in d: d["rkorig"] = d.energy
    d.energy = d["rkorig"] * k
    ad = d.animation_data
    for fc in (ad.action.fcurves if ad and ad.action else []):
        if fc.data_path != "energy": continue
        for kp in fc.keyframe_points:
            if "rkorig_%d" % int(kp.co[0]) not in d: d["rkorig_%d" % int(kp.co[0])] = kp.co[1]
            v = d["rkorig_%d" % int(kp.co[0])] * k; kp.co[1] = v; kp.handle_left[1] = v; kp.handle_right[1] = v

def set_lights(sc):
    """Rick set-light presets by set prefix (S113/S118/S121/S128). INTSETS = interior set letters (default G,N),
    NIGHTSETS = exterior sets whose lamps get the warm-pool colour (default all *lampkey/*lampglow/*nlamp lights)."""
    ints = os.environ.get("INTSETS", "G,N").split(","); n = 0
    fill_k, bounce_k, prac = float(os.environ.get("FILLK", "0.55")), float(os.environ.get("BOUNCEK", "0.7")), dict(kv.split(":") for kv in os.environ.get("PRACK", "N:2").split(",") if ":" in kv)
    cone = float(os.environ.get("KEYCONE", "50"))
    for o in sc.objects:
        if o.type != "LIGHT": continue
        pre, nm = o.name.split("_")[0], o.name.split(".")[0]
        if pre in ints:   # Rick interiors: one warm focused source, little fill, practicals carry the room
            if nm.endswith(("_fill", "_fill_CHR")): scale_energy(o, fill_k); n += 1
            elif nm.endswith(("_bounce",)): scale_energy(o, bounce_k); n += 1
            elif "lampkey" in nm or "treekey" in nm: scale_energy(o, float(prac.get(pre, 1))); n += 1
            elif nm.endswith(("_key", "_key_CHR")) and o.data.type == "SPOT":
                if "rkcone" not in o.data: o.data["rkcone"] = o.data.spot_size
                import math; o.data.spot_size = min(o.data["rkcone"], math.radians(cone)); o.data.spot_blend = max(o.data.spot_blend, 0.4); n += 1
        elif any(t in nm for t in ("lampkey", "lampglow", "nlamp")):   # S121: warm pools, no AgX white hot spot
            o.data.color = tuple(float(v) for v in os.environ.get("LAMPC", "1,.5,.2").split(",")); n += 1
    for L_ in ints:   # S143 opt-in FLOORFILL=W (pilot rooms already sit at bottom luma ~90, inside the Rick band 56-116; use only when the lower third is < 56). Rick interiors keep the floor/rug lit (lower third luma 56-116, ours 26) -> warm soft overhead fill on the cast's floor area
        key = sc.objects.get(L_ + "_key"); ff = float(os.environ.get("FLOORFILL", "0"))
        if key is None or ff <= 0: continue
        kx = key.matrix_world.translation.x
        cs = [o.matrix_world.translation for o in sc.objects if o.name.startswith("CS_") and abs(o.matrix_world.translation.x - kx) < 4]
        c = (sum(v.x for v in cs) / len(cs), sum(v.y for v in cs) / len(cs), min(v.z for v in cs)) if cs else tuple(key.matrix_world.translation)
        o = sc.objects.get(L_ + "_rkfloorfill")
        if o is None:
            d = bpy.data.lights.new(L_ + "_rkfloorfill", "AREA"); d.size = 2.6; d.color = (1.0, .80, .58)
            o = bpy.data.objects.new(L_ + "_rkfloorfill", d); sc.collection.objects.link(o); o.visible_camera = False; o.visible_glossy = False
        o.data.energy = ff; o.location = (c[0], c[1] - 0.3, c[2] + 2.6); o.rotation_euler = (0, 0, 0); n += 1
    return n

def set_floors(sc):
    """S135/S141: interior set floors -> painted planks (scanned/photo wood reads photoreal); a bold own-design rug under
    the cast in RUGSETS. Floors are found by bbox containing the set's <L>_key light. Idempotent (rkfloor tag)."""
    from mathutils import Vector
    ints = os.environ.get("INTSETS", "G,N").split(","); rugs = os.environ.get("RUGSETS", "N").split(","); n = 0
    floors = [o for o in sc.objects if o.type == "MESH" and "floor" in o.name.lower()]
    for L_ in ints:
        key = sc.objects.get(L_ + "_key")
        if key is None: continue
        kx, ky = key.matrix_world.translation.x, key.matrix_world.translation.y
        for f in floors:
            bb = [f.matrix_world @ Vector(c) for c in f.bound_box]
            if not (min(v.x for v in bb) <= kx <= max(v.x for v in bb) and min(v.y for v in bb) <= ky <= max(v.y for v in bb)): continue
            if f.get("rkfloor") is None:
                f["rkfloor"] = f.material_slots[0].material.name if f.material_slots and f.material_slots[0].material else ""
            m = RF.painted_planks(name="rk_paintplank_" + f.name, c1=tuple(float(v) for v in os.environ.get("PLANKC1", ".16,.08,.035").split(",")), c2=tuple(float(v) for v in os.environ.get("PLANKC2", ".12,.06,.025").split(",")))
            mpn = next(nd for nd in m.node_tree.nodes if nd.type == "MAPPING"); mpn.inputs["Scale"].default_value = tuple(f.scale)   # object coords of an unapplied scale
            for sl in f.material_slots: sl.material = m
            n += 1
            if L_ in rugs and os.environ.get("RUG", "1") == "1" and sc.objects.get("rk_rug_" + L_) is None:
                cs = [o.matrix_world.translation for o in sc.objects if o.name.startswith("CS_") and abs(o.matrix_world.translation.x - kx) < 4]
                cx = sum(v.x for v in cs) / len(cs) if cs else kx; cy = sum(v.y for v in cs) / len(cs) if cs else ky
                bpy.ops.mesh.primitive_plane_add(size=1, location=(cx + float(os.environ.get("RUGDX", "0")), cy + float(os.environ.get("RUGDY", "0")), max(v.z for v in bb) + 0.004))
                rg = bpy.context.object; rg.name = "rk_rug_" + L_; rg.scale = (2.6, 1.9, 1); rg.rotation_euler.z = math.radians(float(os.environ.get("RUGRZ", "0")))
                rm = bpy.data.materials.new("rk_rugart_post"); rm.use_nodes = True; Nn, Ll = rm.node_tree.nodes, rm.node_tree.links; pb = Nn["Principled BSDF"]
                ti = Nn.new("ShaderNodeTexImage"); ti.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art", "rug_bold.png")); ti.image.pack()
                hs = Nn.new("ShaderNodeHueSaturation"); hs.inputs["Value"].default_value = 0.55; Ll.new(ti.outputs["Color"], hs.inputs["Color"]); Ll.new(hs.outputs["Color"], pb.inputs["Base Color"]); pb.inputs["Roughness"].default_value = 0.95
                rg.data.materials.append(rm)
                for c in list(rg.users_collection): c.objects.unlink(rg)
                (f.users_collection[0] if f.users_collection else sc.collection).objects.link(rg); n += 1
    return n

names = kv.get("SCENES")
for sc in bpy.data.scenes:
    if names and sc.name not in names.split(","): continue
    if os.environ.get("PSKY") == "1" and sc.world and kv.get("SKY", "1") == "1":
        w = sc.world
        if world_ready(w): 
            nb = set(w.node_tree.nodes); RF.painted_sky(w)
            for n in set(w.node_tree.nodes) - nb: n["rkfin"] = 1
    sc.cycles.light_sampling_threshold = float(os.environ.get("LIGHTTHR", "0.01"))
    nl = set_lights(sc) if kv.get("LIGHTS", "1") == "1" else 0
    if kv.get("FLOORS", "1") == "1": nl += set_floors(sc)
    if kv.get("GRADE", "1") == "1":
        comp(sc)
        if "rkexp0" not in sc: sc["rkexp0"] = sc.view_settings.exposure   # S130: the fixed vignette no longer darkens the whole frame; keep the old overall brightness
        sc.view_settings.exposure = sc["rkexp0"] + float(os.environ.get("EXPOADJ", "0"))
    print("RKFIN post-pass applied to", sc.name, kv.get("MODE", "day"), "lights changed", nl)
if "SAVE" in kv: bpy.ops.wm.save_as_mainfile(filepath=kv["SAVE"])
