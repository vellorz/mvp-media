"""PX1 (proposed, G41/T015): Rick's impact FX are 3D (dust puffs, smoke, sparks) animated on ONES; only emotion marks stay 2D.
Procedural, no assets. Call inside a build after the set exists:
  import fx3d; fx3d.dust_puff('S03_dust', (x,y,z), f0, dur=30, size=0.5, col=(0.78,0.70,0.58), coll=None)
  fx3d.smoke('S14_smoke', loc, f0, dur=70, size=0.8)            # rises and drifts, greyer, slower
  fx3d.sparks('S09_spark', loc, f0, dur=15, n=14, col=(1,0.75,0.3))  # emissive streaks with gravity
Dust/smoke = a cluster of soft-shaded lumpy spheres (Principled, rough, slight SSS-like wrap via emission mix), growing fast then
slowing (Rick's puff: out in ~6 f, linger, fade by shrinking + alpha), every frame keyed (ones). Median Rick hold: dust 1.0 s,
smoke 2.4 s, sparks 0.5 s. Objects get ['noink']=1 (Rick's 3D FX carry no outline) and cast no shadow."""
import bpy, math, random
def _mat(name, col, emit=0.0, alpha=True):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    p = N["Principled BSDF"]; p.inputs["Base Color"].default_value = col + (1,); p.inputs["Roughness"].default_value = 0.9
    if emit: p.inputs["Emission Color"].default_value = col + (1,); p.inputs["Emission Strength"].default_value = emit
    if alpha:
        p.inputs["Alpha"].default_value = 1.0
        try: m.blend_method = "HASHED"
        except Exception: pass
    return m
def _link(o, coll):
    (coll or bpy.context.scene.collection).objects.link(o); o["noink"] = 1; o.visible_shadow = False
def _ease(t): return 1 - (1 - t) ** 3
def _blob(name, r, mat, seed):
    me = bpy.data.meshes.new(name); import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r)
    rnd = random.Random(seed)
    for v in bm.verts: v.co *= 1 + 0.12 * math.sin(3 * v.co.x / r + rnd.random() * 6) * math.cos(3 * v.co.z / r + rnd.random() * 6)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); o.data.materials.append(mat); return o
def _cluster(tag, loc, f0, dur, size, col, rise, drift, nb, seed, coll, alpha_mat):
    rnd = random.Random(seed); mat = _mat(f"fx3d_{tag}_m", col); objs = []
    for i in range(nb):
        a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0.2, 1.0) * size; r = size * rnd.uniform(0.28, 0.5)
        o = _blob(f"{tag}_{i}", r, mat, seed + i); _link(o, coll); objs.append(o)
        tgt = (math.cos(a) * d + drift, math.sin(a) * d * 0.4, rnd.uniform(0, 0.4) * size + rise)
        for f in range(f0 - 1, f0 + dur + 2):   # ones
            t = max(0.0, min(1.0, (f - f0) / dur)); g = _ease(min(1.0, t / 0.22))
            o.location = (loc[0] + tgt[0] * g + drift * t, loc[1] + tgt[1] * g, loc[2] + tgt[2] * g + rise * t * size)
            s = 0.0 if f < f0 else (0.35 + 0.65 * g) * (1 - max(0.0, (t - 0.55) / 0.45) ** 1.5)
            o.scale = (s, s, s); o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
        o.hide_render = True; o.keyframe_insert("hide_render", frame=f0 - 1); o.hide_render = False; o.keyframe_insert("hide_render", frame=f0)
        o.hide_render = True; o.keyframe_insert("hide_render", frame=f0 + dur + 1)
    return objs
def dust_puff(tag, loc, f0, dur=30, size=0.5, col=(0.78, 0.70, 0.58), coll=None, seed=1):
    return _cluster(tag, loc, f0, dur, size, col, rise=0.15, drift=0.0, nb=9, seed=seed, coll=coll, alpha_mat=True)
def smoke(tag, loc, f0, dur=70, size=0.8, col=(0.62, 0.62, 0.66), coll=None, seed=2):
    return _cluster(tag, loc, f0, dur, size, col, rise=0.7, drift=0.25 * size, nb=12, seed=seed, coll=coll, alpha_mat=True)
def sparks(tag, loc, f0, dur=15, n=14, col=(1.0, 0.55, 0.12), coll=None, seed=3, speed=2.2):
    rnd = random.Random(seed); mat = _mat(f"fx3d_{tag}_m", col, emit=3.0, alpha=False); objs = []
    for i in range(n):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.015, segments=8, ring_count=4); o = bpy.context.object; o.name = f"{tag}_{i}"
        for c in o.users_collection: c.objects.unlink(o)
        _link(o, coll); o.data.materials.append(mat); objs.append(o)
        a = rnd.uniform(0, 2 * math.pi); e = rnd.uniform(0.3, 1.2); v = speed * rnd.uniform(0.6, 1.0)
        vx, vy, vz = math.cos(a) * math.cos(e) * v, math.sin(a) * math.cos(e) * v * 0.5, math.sin(e) * v
        for f in range(f0 - 1, f0 + dur + 2):
            t = max(0, f - f0) / 30.0; o.location = (loc[0] + vx * t, loc[1] + vy * t, loc[2] + vz * t - 4.9 * t * t)
            st = 1.0 + 3.0 * math.hypot(vx, vz - 9.8 * t) / speed   # streak along the motion
            ang = math.atan2(vz - 9.8 * t, vx); o.rotation_euler = (0, -ang, 0); o.scale = (st if f >= f0 else 0, 1, 1) if f <= f0 + dur else (0, 0, 0)
            o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); o.keyframe_insert("scale", frame=f)
    return objs
