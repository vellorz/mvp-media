"""S91 moving FX kit (Rick: ~45 % of newest-five frames carry a moving FX layer: snow/rain, smoke, steam, dust, water).
All FX are real 3D objects keyed in the scene so the video build gets motion for free; stills show them frozen with
camera motion blur. snowfall(), chimney_smoke(), steam(), lamp_flicker(), water_ripples()."""
import bpy, math, random
from mathutils import Vector
def _mat_snow():
    m = bpy.data.materials.get("fx_snow")
    if m: return m
    m = bpy.data.materials.new("fx_snow"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.92, 0.95, 1.0, 1); p.inputs["Roughness"].default_value = 0.6
    p.inputs["Emission Color"].default_value = (0.75, 0.8, 0.95, 1); p.inputs["Emission Strength"].default_value = 0.25   # flakes stay visible against the night sky
    return m
def snowfall(center, size=(30, 40, 12), count=2500, flake=0.018, fall=1.1, drift=(0.25, 0.0), frames=(1, 250), seed=7, near_boost=0.0, cam=None):
    """flakes = one particle system on a hidden emitter plane (fast, instanced ico spheres), falling `fall` m/s with drift + flutter.
    near_boost: extra big blurred flakes within 4 m of `cam` (Rick's near snow reads as soft blobs)."""
    sc = bpy.context.scene; rr = random.Random(seed)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=flake, location=(0, 0, -50)); fl = bpy.context.object; fl.name = "fx_flake"; fl.data.materials.append(_mat_snow())
    fl.hide_render = True
    bpy.ops.mesh.primitive_plane_add(size=1, location=(center[0], center[1], center[2] + size[2])); em = bpy.context.object; em.name = "fx_snow_emitter"; em.scale = (size[0], size[1], 1)
    bpy.ops.object.transform_apply(scale=True)
    ps = em.modifiers.new("snow", "PARTICLE_SYSTEM").particle_system; st = ps.settings
    st.count = count; st.frame_start = frames[0] - int(size[2] / fall * sc.render.fps) - 10; st.frame_end = frames[1]; st.lifetime = int(size[2] / fall * sc.render.fps) + 20
    st.emit_from = "FACE"; st.physics_type = "NEWTON"; st.normal_factor = 0; st.object_align_factor = (drift[0], drift[1], -fall)
    st.effector_weights.gravity = 0.0; st.brownian_factor = 0.15; st.render_type = "OBJECT"; st.instance_object = fl; st.particle_size = 1.0; st.size_random = 0.6
    st.use_rotations = False; ps.seed = seed
    em.show_instancer_for_render = False
    try: st.use_render_emitter = False
    except Exception: pass
    inv = bpy.data.materials.get("fx_invisible") or bpy.data.materials.new("fx_invisible"); inv.use_nodes = True
    Ni = inv.node_tree.nodes; [Ni.remove(n) for n in list(Ni) if n.type != "OUTPUT_MATERIAL"]; tr = Ni.new("ShaderNodeBsdfTransparent"); inv.node_tree.links.new(tr.outputs[0], Ni["Material Output"].inputs[0])
    em.data.materials.append(inv); em.visible_shadow = False   # belt and braces: the emitter plane must never show (S93 day harbour showed it as a grey lid)
    if near_boost and cam is not None:   # a few big soft flakes right in front of the lens
        nm = bpy.data.materials.get("fx_snow_near") or _mat_snow().copy(); nm.name = "fx_snow_near"
        for k in range(int(near_boost)):
            d = Vector((rr.uniform(-1.2, 1.2), rr.uniform(0.6, 3.5), rr.uniform(-1.0, 1.5)))
            loc = cam.matrix_world @ Vector((d.x, d.z, -d.y))
            bpy.ops.mesh.primitive_uv_sphere_add(radius=rr.uniform(0.008, 0.02), location=loc, segments=8, ring_count=6); o = bpy.context.object; o.data.materials.append(nm)
            o.keyframe_insert("location", frame=frames[0]); o.location.z -= fall * (frames[1] - frames[0]) / sc.render.fps * 0.3; o.location.x += drift[0] * 2
            o.keyframe_insert("location", frame=frames[1])
    return em
def _smoke_mat(rgb=(0.62, 0.64, 0.70), alpha=0.55):
    m = bpy.data.materials.get("fx_smoke")
    if m: return m
    m = bpy.data.materials.new("fx_smoke"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = 1.0; p.inputs["Alpha"].default_value = alpha
    lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.5   # soft fading edges: facing faces opaque, grazing edges clear
    mr = N.new("ShaderNodeMath"); mr.operation = "MULTIPLY"; mr.inputs[1].default_value = alpha; inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    L.new(lw.outputs["Facing"], inv.inputs[1]); L.new(inv.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], p.inputs["Alpha"])
    return m
def chimney_smoke(top, height=6.0, drift=(2.5, 0.8), r0=0.18, r1=0.9, n=18, seed=3, frames=(1, 250)):
    """ONE metaball chain (S34 lesson) rising and bending downwind, widening; the whole plume sways slowly (keyed)."""
    rr = random.Random(seed); mb = bpy.data.metaballs.new("fx_chimney"); mb.resolution = 0.12; mb.render_resolution = 0.06
    ob = bpy.data.objects.new("fx_chimney", mb); bpy.context.scene.collection.objects.link(ob); ob.location = top
    for k in range(n):
        t = k / (n - 1); e = mb.elements.new()
        e.co = (drift[0] * t ** 1.5 + rr.uniform(-.1, .1) * t, drift[1] * t ** 1.5, height * t ** 0.9)
        e.radius = r0 + (r1 - r0) * t + rr.uniform(0, 0.1)
    bpy.context.view_layer.objects.active = ob; ob.select_set(True); bpy.ops.object.convert(target="MESH"); ob = bpy.context.object
    for p in ob.data.polygons: p.use_smooth = True
    ob.data.materials.append(_smoke_mat()); ob.visible_shadow = False
    ob.rotation_euler = (0, 0, 0); ob.keyframe_insert("rotation_euler", frame=frames[0]); ob.rotation_euler = (0, 0, math.radians(8)); ob.keyframe_insert("rotation_euler", frame=frames[1])
    return ob
def lamp_flicker(light, amount=0.08, period=6, frames=(1, 250), seed=1):
    """warm practicals breathe a little (Rick's lamps are never dead flat): random +-amount energy every `period` frames"""
    rr = random.Random(seed); e0 = light.data.energy
    for f in range(frames[0], frames[1] + 1, period):
        light.data.energy = e0 * (1 + rr.uniform(-amount, amount)); light.data.keyframe_insert("energy", frame=f)
    light.data.energy = e0
def water_ripples(mat, speed=0.15, frames=(1, 250)):
    """animate the Wave texture phase of a water material so reflections crawl"""
    for n in mat.node_tree.nodes:
        if n.type == "TEX_WAVE":
            n.inputs["Phase Offset"].default_value = 0; n.inputs["Phase Offset"].keyframe_insert("default_value", frame=frames[0])
            n.inputs["Phase Offset"].default_value = speed * (frames[1] - frames[0]); n.inputs["Phase Offset"].keyframe_insert("default_value", frame=frames[1])
