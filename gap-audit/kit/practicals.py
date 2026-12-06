"""PP2 (proposed, props round 2 G42): visible, LIT practical sources like Rick's (lanterns/candles in 23, lamps/tubes in 02/12,
campfire/torches in 25, god rays in 02). Each helper builds a small 3D source with an emissive part AND a real light that pools
on nearby surfaces. Objects get 'noink' (rule 592) and 'practical'=1 so audit() can count them.
  import practicals as PR; PR.lantern((x,y,z)); PR.wall_lamp(loc, face_deg); PR.candle(loc); PR.torch(loc); PR.tube(loc, length)
  PR.shaft(window_center, direction, size) ; PR.audit(cam, frames) -> share of frames with a lit practical in view."""
import bpy, math, bmesh
from mathutils import Vector
WARM = (1.0, 0.62, 0.28); TUBE = (0.85, 0.93, 1.0)
def _m(name, rgb, emit=0.0, rough=0.5, metal=0.0, alpha=1.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    if emit: p.inputs["Emission Color"].default_value = (*rgb, 1); p.inputs["Emission Strength"].default_value = emit
    if alpha < 1: p.inputs["Alpha"].default_value = alpha
    return m
def _tag(o, root):
    o["noink"] = 1; o["practical"] = 1; o.parent = root; return o
def _root(name, loc):
    r = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(r); r.location = loc; r["practical"] = 1; return r
def _prim(kind, root, **kw):
    getattr(bpy.ops.mesh, "primitive_" + kind + "_add")(**kw); o = bpy.context.object; return _tag(o, root)
def _light(root, kind, energy, rgb, loc=(0, 0, 0), radius=0.05, spot=None, rot=(0, 0, 0)):
    ld = bpy.data.lights.new(root.name + "_L", kind); ld.energy = energy; ld.color = rgb; ld.shadow_soft_size = radius
    if spot: ld.spot_size = math.radians(spot); ld.spot_blend = 0.6
    o = bpy.data.objects.new(root.name + "_L", ld); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    o.parent = root; o["practical"] = 1; return o
def lantern(loc, name="lantern", energy=15, body=(0.55, 0.08, 0.06), hang=True):
    """Rick 23: red hurricane lantern: base tank, warm glass chimney inside a wire cage, cap cone, bail handle. ~0.32 m tall."""
    r = _root(name, loc); mt = _m("lan_metal", body, rough=0.35, metal=0.6); wire = _m("lan_wire", (0.12, 0.1, 0.1), rough=0.4, metal=0.8)
    t = _prim("cylinder", r, radius=0.075, depth=0.05, location=(0, 0, -0.125)); t.data.materials.append(mt)
    g = _prim("uv_sphere", r, radius=0.06, location=(0, 0, -0.01)); g.scale = (1, 1, 1.45); g.data.materials.append(_m("lan_glow", (1.0, 0.62, 0.3), emit=1.6, rough=0.1)); g.visible_shadow = False
    fl = _prim("uv_sphere", r, radius=0.014, location=(0, 0, -0.02)); fl.scale = (1, 1, 1.8); fl.data.materials.append(_m("lan_flame", (1.0, 0.85, 0.5), emit=40.0)); fl.visible_shadow = False
    for k in range(4):
        a_ = k * math.pi / 2 + math.pi / 4
        w = _prim("cylinder", r, radius=0.004, depth=0.2, location=(0.072 * math.cos(a_), 0.072 * math.sin(a_), -0.01)); w.data.materials.append(wire)
    c = _prim("cone", r, radius1=0.075, radius2=0.03, depth=0.05, location=(0, 0, 0.105)); c.data.materials.append(mt)
    _prim("cylinder", r, radius=0.032, depth=0.02, location=(0, 0, 0.135)).data.materials.append(mt)
    if hang: _prim("torus", r, major_radius=0.075, minor_radius=0.004, location=(0, 0, 0.08), rotation=(math.pi / 2, 0, 0)).data.materials.append(wire)
    _light(r, "POINT", energy, WARM, radius=0.06); return r
def candle(loc, name="candle", energy=8):
    r = _root(name, loc)
    _prim("cylinder", r, radius=0.018, depth=0.12, location=(0, 0, 0.06)).data.materials.append(_m("wax", (0.95, 0.92, 0.82), rough=0.6))
    f = _prim("uv_sphere", r, radius=0.012, location=(0, 0, 0.135)); f.scale = (1, 1, 2.0); f.data.materials.append(_m("flame", (1.0, 0.75, 0.3), emit=25.0))
    _light(r, "POINT", energy, WARM, loc=(0, 0, 0.15), radius=0.02); return r
def wall_lamp(loc, face_deg=0.0, name="walllamp", energy=40):
    """Rick 12: cone shade on an arm, bulb glowing out of the open end, warm pool on the wall."""
    r = _root(name, loc); r.rotation_euler[2] = math.radians(face_deg)
    _prim("cylinder", r, radius=0.012, depth=0.2, location=(0, -0.1, 0), rotation=(math.pi / 2, 0, 0)).data.materials.append(_m("brass", (0.8, 0.6, 0.3), rough=0.3, metal=0.9))
    s = _prim("cone", r, radius1=0.12, radius2=0.06, depth=0.16, location=(0, -0.2, -0.02), end_fill_type="NOTHING"); s.data.materials.append(_m("shade", (0.95, 0.85, 0.65), emit=1.5, rough=0.6))
    _prim("uv_sphere", r, radius=0.035, location=(0, -0.2, -0.07)).data.materials.append(_m("bulb", (1.0, 0.85, 0.6), emit=30.0))
    _light(r, "SPOT", energy * 3, WARM, loc=(0, -0.2, -0.06), spot=110, radius=0.04, rot=(0, 0, 0))   # downward pool
    _light(r, "POINT", energy * 0.5, WARM, loc=(0, -0.2, 0.05), radius=0.05)                      # wall wash above
    return r
def torch(loc, name="torch", energy=120):
    """Rick 25: pole torch with a flame head; pair with fx3d.smoke for a rising wisp."""
    r = _root(name, loc)
    _prim("cylinder", r, radius=0.03, depth=1.8, location=(0, 0, 0.9)).data.materials.append(_m("pole", (0.25, 0.16, 0.1), rough=0.8))
    for k, (sz, c) in enumerate([(0.11, (1.0, 0.45, 0.1)), (0.07, (1.0, 0.8, 0.35))]):
        f = _prim("uv_sphere", r, radius=sz, location=(0, 0, 1.88 + k * 0.03)); f.scale = (1, 1, 1.7); f.data.materials.append(_m(f"tflame{k}", c, emit=18.0 + 10 * k))
    _light(r, "POINT", energy, (1.0, 0.55, 0.2), loc=(0, 0, 1.95), radius=0.12); return r
def tube(loc, length=1.2, name="tube", energy=25):
    """Rick 02: ceiling tube fixture (cool white), visible and lighting the floor."""
    r = _root(name, loc)
    b = _prim("cube", r, size=1, location=(0, 0, 0.03)); b.scale = (length, 0.16, 0.05); b.data.materials.append(_m("fixture", (0.85, 0.87, 0.9), rough=0.4, metal=0.3))
    t = _prim("cylinder", r, radius=0.025, depth=length * 0.95, location=(0, 0, -0.01), rotation=(0, math.pi / 2, 0)); t.data.materials.append(_m("tubeglow", TUBE, emit=12.0))
    ld = _light(r, "AREA", energy * length * 4, TUBE, loc=(0, 0, -0.04)); ld.data.shape = "RECTANGLE"; ld.data.size = length; ld.data.size_y = 0.08
    return r
def shaft(center, direction=(0.3, -1.0, -0.6), size=(1.2, 1.0), length=5.0, density=0.06, name="shaft", energy=600):
    """Rick 02: god rays through a window. A spot light behind the window + a thin volume box along the beam."""
    d = Vector(direction).normalized(); c = Vector(center)
    r = _root(name, c)
    vb = _prim("cube", r, size=1, location=d * (length / 2)); vb.scale = (size[0] * 1.6, length, size[1] * 1.6)
    vb.rotation_euler = d.to_track_quat("Y", "Z").to_euler()
    m = bpy.data.materials.new(name + "_vol"); m.use_nodes = True; N = m.node_tree.nodes; N.remove(N["Principled BSDF"])
    v = N.new("ShaderNodeVolumePrincipled"); tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); m.node_tree.links.new(tc.outputs["Object"], sp.inputs[0])
    cx = N.new("ShaderNodeCombineXYZ"); m.node_tree.links.new(sp.outputs["X"], cx.inputs["X"]); m.node_tree.links.new(sp.outputs["Z"], cx.inputs["Z"])
    ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; m.node_tree.links.new(cx.outputs[0], ln.inputs[0])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.15; mr.inputs["From Max"].default_value = 0.5; mr.inputs["To Min"].default_value = density; mr.inputs["To Max"].default_value = 0.0
    m.node_tree.links.new(ln.outputs["Value"], mr.inputs["Value"])
    mr2 = N.new("ShaderNodeMapRange"); mr2.inputs["From Min"].default_value = -0.5; mr2.inputs["From Max"].default_value = 0.5; mr2.inputs["To Min"].default_value = 0.0; mr2.inputs["To Max"].default_value = 1.0
    m.node_tree.links.new(sp.outputs["Y"], mr2.inputs["Value"])
    mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; m.node_tree.links.new(mr.outputs[0], mul.inputs[0]); m.node_tree.links.new(mr2.outputs[0], mul.inputs[1])
    mul2 = N.new("ShaderNodeMath"); mul2.operation = "MULTIPLY"; mul2.inputs[1].default_value = 2.0; m.node_tree.links.new(mul.outputs[0], mul2.inputs[0])
    m.node_tree.links.new(mul2.outputs[0], v.inputs["Density"])   # soft beam: fades to 0 at the box sides and toward the far end (no box edges)
    v.inputs["Anisotropy"].default_value = 0.55; v.inputs["Color"].default_value = (1.0, 0.95, 0.85, 1); m.node_tree.links.new(v.outputs[0], N["Material Output"].inputs["Volume"])
    vb.data.materials.append(m); vb.visible_shadow = False; vb.visible_diffuse = False
    ld = _light(r, "SPOT", energy, (1.0, 0.93, 0.8), loc=-d * 0.6, spot=40, radius=0.05)
    ld.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler(); ld.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return r
def audit(cam=None, frames=None, min_frac=0.0005):
    """Share of sampled frames where a lit practical (emissive part with practical=1) projects to >= min_frac of the frame."""
    from bpy_extras.object_utils import world_to_camera_view as w2c
    sc = bpy.context.scene; cam = cam or sc.camera
    frames = frames or list(range(sc.frame_start, sc.frame_end + 1, 12))
    em = [o for o in bpy.data.objects if o.get("practical") and o.type == "MESH" and any("glow" in s.material.name or "flame" in s.material.name or "flame" in s.material.name or "bulb" in s.material.name
          or "tubeglow" in s.material.name for s in o.material_slots if s.material)]
    hit = 0
    for f in frames:
        sc.frame_set(f); ok = False
        for o in em:
            if o.hide_render: continue
            pts = [w2c(sc, cam, o.matrix_world @ Vector(c)) for c in o.bound_box]
            if any(p.z <= 0 for p in pts): continue
            xs = [min(max(p.x, 0), 1) for p in pts]; ys = [min(max(p.y, 0), 1) for p in pts]
            if (max(xs) - min(xs)) * (max(ys) - min(ys)) >= min_frac: ok = True; break
        hit += ok
    share = hit / max(1, len(frames)); print(f"PRACTICALS_AUDIT {hit}/{len(frames)} = {share:.0%} (Rick ~57 %, PP2 aim >= 45 %)"); return share
