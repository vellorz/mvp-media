"""S252 nightext: drop-in for NIGHT EXTERIOR shots of the Reykjavik full video (Dec 16, Thursday render).
The night blend carries MODE=interior (for S12); night exteriors S20 (WN harbour), S25/S27 (MN street), S26 (PN square)
need the night finish + Rick-like ground. Recipe (4th blend):
  blender -b rvk7n_night.blend -P sets-kit/rickfinish_post.py -- MODE=night GLOWMIX=-0.35 SAVE=rvk7n_nightx.blend
  blender -b rvk7n_nightx.blend -P sets-kit/nightext.py -- SAVE=rvk7n_nightx.blend
then render S20 S25 S26 S27 from rvk7n_nightx.blend (S12 keeps rvk7n_night).
What this pass does, per shot in NXSHOTS (default S20,S25,S26,S27):
  1) ground = object under the lower-centre of the frame (camera rays at v .08-.25); hex-tile ground (game-asset tell,
     S231 audit) -> procedural stone flags (Rick dock/yard ground r22_019/r23_007), darker night stone NXQC1/NXQC2.
     Per-object material slots (link=OBJECT) so day shots that share the mesh are untouched.
  2) glossy walls: any frame-centre hit whose material has roughness < NXROUGH (0.45) gets roughness 0.85
     (S26 blue glazed tiles read as a bathroom; Rick facades are matte plaster/wood).
Flags: NXSHOTS, NXFLOOR=0, NXMATTE=0, NXQC1, NXQC2, SAVE. Idempotent. Prints NIGHTEXT_OK."""
import bpy, sys, json
a = dict(x.split("=", 1) for x in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []) if "=" in x)
E = lambda k, d: a.get(k, d)
sc = bpy.context.scene
shots = json.loads(sc["shots"]) if isinstance(sc.get("shots"), str) else dict(sc["shots"])
want = [s for s in E("NXSHOTS", "S20,S25,S26,S27").split(",") if s in shots]

def setobj(ob):
    n = ob.name
    return n[:1].isupper() and not (n[:1] == "S" and n[1:3].isdigit()) and not n.startswith(("CS_", "rk"))

def hits(shot, us, vs):
    cam = bpy.data.objects.get("cam_" + shot)
    if cam is None: return []
    f0, f1 = shots[shot]; sc.frame_set((f0 + f1) // 2); dg = bpy.context.evaluated_depsgraph_get()
    mw = cam.matrix_world; o = mw.translation; fr = [mw @ v for v in cam.data.view_frame(scene=sc)]
    out = []
    for u in us:
        for v in vs:
            p = fr[2].lerp(fr[1], u).lerp(fr[3].lerp(fr[0], u), v)
            h, loc, nrm, i, ob, m = sc.ray_cast(dg, o, (p - o).normalized(), distance=300)
            ob = ob.original if ob else None
            if h and ob and setobj(ob): out.append((ob, nrm))
    return out

def flags_mat():
    m = bpy.data.materials.get("rkNX_flags")
    if m: return m
    m = bpy.data.materials.new("rkNX_flags"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); br = N.new("ShaderNodeTexBrick"); br.offset = 0.5; br.squash = 1.0
    c1 = [float(x) for x in E("NXQC1", ".30,.29,.28").split(",")]; c2 = [float(x) for x in E("NXQC2", ".23,.22,.22").split(",")]
    br.inputs["Color1"].default_value = (*c1, 1); br.inputs["Color2"].default_value = (*c2, 1)
    br.inputs["Mortar"].default_value = (c2[0] * .78, c2[1] * .78, c2[2] * .80, 1)
    br.inputs["Mortar Size"].default_value = 0.012; br.inputs["Brick Width"].default_value = 1.1
    br.inputs["Row Height"].default_value = 0.7; br.inputs["Mortar Smooth"].default_value = 0.3; br.inputs["Scale"].default_value = 1.0
    L.new(tc.outputs["Object"], br.inputs["Vector"]); L.new(br.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.8
    return m

nf = nm = 0; done = set()
for n in [x for x in E("NXFLOOROBJ", "W_quay").split(",") if x and E("NXFLOOR", "1") == "1"]:   # named grounds (S20 harbour quay) always swapped
    ob = bpy.data.objects.get(n)
    if ob and ob.type == "MESH":
        for sl in ob.material_slots: sl.link = "OBJECT"; sl.material = flags_mat()
        done.add(n); nf += 1; print("NIGHTEXT flags named", n)
for s in want:
    if E("NXFLOOR", "1") == "1":
        for ob, nrm in hits(s, (.35, .5, .65), (.08, .16, .25)):
            if ob.name in done or nrm.z < 0.7 or ob.type != "MESH": continue
            done.add(ob.name)
            mats = [sl.material for sl in ob.material_slots]
            tag = " ".join((mt.name if mt else "") for mt in mats).lower()
            if E("NXFORCE", "0") != "1" and not any(k in tag for k in ("hex", "tile", "pav", "cobble", "stone", "floor", "ground", "quay")) and ob.name not in E("NXFLOOROBJ", "W_quay").split(","):
                print("NIGHTEXT skip ground", s, ob.name, tag[:60]); continue
            for sl in ob.material_slots: sl.link = "OBJECT"; sl.material = flags_mat()
            nf += 1; print("NIGHTEXT flags", s, ob.name, "was", tag[:60])
    if E("NXMATTE", "1") == "1":
        for ob, nrm in hits(s, (.2, .5, .8), (.55, .75, .9)):
            for sl in ob.material_slots:
                mt = sl.material
                if not mt or not mt.use_nodes or mt.get("rkNX"): continue
                p = next((n for n in mt.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
                if p and not p.inputs["Roughness"].is_linked and p.inputs["Roughness"].default_value < float(E("NXROUGH", "0.45")):
                    mt["rkNX"] = p.inputs["Roughness"].default_value; p.inputs["Roughness"].default_value = 0.85; nm += 1
                    print("NIGHTEXT matte", s, ob.name, mt.name)
if E("SAVE", ""): bpy.ops.wm.save_as_mainfile(filepath=E("SAVE", ""))
print("NIGHTEXT_OK shots", want, "floors", nf, "matte", nm)
