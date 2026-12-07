"""S85 detailed small buildings (no blocks): gable corrugated sheds / Nordic tin houses with trims, fascia, eaves,
framed windows with mullions + sills, plank or shutter door, downpipe, roof snow that follows the slope, base grime.
shed(loc=(x,y,0), w (along X = facing direction depth), d (along Y = frontage), h, rgb, face=+1 (front faces +X) ...)"""
import bpy, math
import detailpass as DP
from mathutils import Vector
def _box(name, loc, size, mat, rot=(0, 0, 0), bevel=0.0, col=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o
def _emit(name, rgb, s):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1); e.inputs["Strength"].default_value = s; m.node_tree.links.new(e.outputs[0], N["Material Output"].inputs[0]); return m
def _ribs(m, pitch=0.076, strength=0.5):
    """vertical corrugation ribs that read at phone size (the scan's own ribs are too fine): sine bump on world Y+X, chained after the scan normal"""
    if m.get("ribs"): return
    N, L = m.node_tree.nodes, m.node_tree.links; pb = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; L.new(sp.outputs["X"], ad.inputs[0]); L.new(sp.outputs["Y"], ad.inputs[1])
    mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = 2 * math.pi / pitch; L.new(ad.outputs[0], mu.inputs[0])
    sn = N.new("ShaderNodeMath"); sn.operation = "SINE"; L.new(mu.outputs[0], sn.inputs[0])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength; bp.inputs["Distance"].default_value = 0.01; L.new(sn.outputs[0], bp.inputs["Height"])
    if pb.inputs["Normal"].links: L.new(pb.inputs["Normal"].links[0].from_socket, bp.inputs["Normal"])
    L.new(bp.outputs[0], pb.inputs["Normal"]); m["ribs"] = 1
def shed(loc, w, d, h, rgb, face=1, pitch=22, trim=(.85, .84, .80), roof_rgb=(.20, .20, .22), win_lit=1.0, nwin=2, door=True, snow=True, seed=0):
    x, y, z = loc; parts = []
    wall = DP.colour_pbr("corrugated_iron_02", rgb, tile=0.9, keep_hue=0.15, normal=1.4); _ribs(wall)
    roofm = DP.colour_pbr("rusty_corrugated_iron", roof_rgb, tile=1.2, keep_hue=0.3, normal=1.4)
    trm = DP.colour_pbr("white_planks_clean", trim, tile=0.8)
    darkm = DP.colour_pbr("rusty_metal_02", (.10, .10, .11), tile=0.6)
    # walls: body + gable prism (ridge along Y)
    parts.append(_box("shedwall", (x, y + d / 2, h / 2), (w, d, h), wall))
    rh = math.tan(math.radians(pitch)) * w / 2
    # rebuild gable precisely as a triangle prism
    me = bpy.data.meshes.new("gable"); hw = w / 2
    vs = [(-hw, 0, 0), (hw, 0, 0), (0, 0, rh), (-hw, d, 0), (hw, d, 0), (0, d, rh)]
    me.from_pydata(vs, [], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]); me.update()
    go = bpy.data.objects.new("shedgable", me); bpy.context.scene.collection.objects.link(go); go.location = (x, y, h); me.materials.append(wall); parts.append(go)
    # roof: two sloped sheets with overhang + thickness, ridge cap
    ov = 0.35; sl = math.hypot(hw, rh) + ov; ang = math.atan2(rh, hw)
    for s in (-1, 1):
        ex_, ez_ = x + s * (hw + ov * math.cos(ang)), h - ov * math.sin(ang)
        cx, cz = (x + ex_) / 2, (h + rh + ez_) / 2 + 0.05
        nx_, nz_ = s * math.sin(ang), math.cos(ang)
        r = _box("shedroof", (cx, y + d / 2, cz), (sl, d + 2 * ov, 0.07), roofm, rot=(0, s * ang, 0), bevel=0.01); parts.append(r)
        if snow:
            sn = _box("roofsnow", (cx + nx_ * 0.09, y + d / 2, cz + nz_ * 0.09), (sl * 0.96, d + 2 * ov - 0.1, 0.12), bpy.data.materials.get("rk_psnow_h") or roofm, rot=(0, s * ang, 0), bevel=0.05); parts.append(sn)
        # fascia board under the eave
        ex = x + s * (hw + ov * math.cos(ang)); ez = h - ov * math.sin(ang) + 0.02
        parts.append(_box("fascia", (ex, y + d / 2, ez), (0.05, d + 2 * ov, 0.18), trm, bevel=0.01))
    parts.append(_box("ridgecap", (x, y + d / 2, h + rh + 0.1), (0.25, d + 2 * ov, 0.06), darkm, bevel=0.02))
    # corner trims + base sill
    for sx in (-1, 1):
        for yy in (y + 0.04, y + d - 0.04): parts.append(_box("trim", (x + sx * (hw + 0.02), yy, h / 2), (0.1, 0.1, h), trm, bevel=0.01))
    parts.append(_box("plinth", (x, y + d / 2, 0.12), (w + 0.06, d + 0.06, 0.24), DP.colour_pbr("concrete_wall_008", (.30, .30, .31), tile=1.0), bevel=0.01))
    # front face (x + face*hw): windows + door
    fx = x + face * (hw + 0.03); lit = _emit(f"rk_shedwin_{win_lit:.2f}", (1.0, 0.66, 0.32), win_lit)
    slots = [y + d * (k + 0.5) / (nwin + (1 if door else 0)) for k in range(nwin + (1 if door else 0))]
    dslot = slots.pop(len(slots) // 2) if door else None
    for wy in slots:
        parts.append(_box("swin", (fx, wy, 2.0), (0.03, 1.0, 1.1), lit))
        for dy, dz, sy, sz in ((-0.53, 0, 0.08, 1.24), (0.53, 0, 0.08, 1.24), (0, 0.6, 1.14, 0.08), (0, 0, 1.0, 0.05), (0, 0, 0.05, 1.1)):
            parts.append(_box("wframe", (fx + face * 0.03, wy + dy, 2.0 + dz), (0.06, sy, sz), trm))
        parts.append(_box("wsill", (fx + face * 0.08, wy, 1.4), (0.16, 1.24, 0.06), trm, bevel=0.01))
    if door:
        dm = DP.colour_pbr("weathered_planks", (.28, .20, .14), tile=0.8)
        parts.append(_box("sdoor", (fx + face * 0.02, dslot, 1.05), (0.06, 1.1, 2.1), dm, bevel=0.01))
        for dy, dz, sy, sz in ((-0.6, 0, 0.1, 2.2), (0.6, 0, 0.1, 2.2), (0, 1.12, 1.3, 0.1)):
            parts.append(_box("dframe", (fx + face * 0.05, dslot + dy, 1.05 + dz), (0.07, sy, sz), trm))
        parts.append(_box("dlamp", (fx + face * 0.12, dslot, 2.45), (0.12, 0.18, 0.12), _emit("rk_dlamp", (1.0, 0.7, 0.4), 18)))
        ld = bpy.data.lights.new("dl", "POINT"); ld.energy = 40; ld.color = (1, .7, .42); ld.shadow_soft_size = 0.05
        lo = bpy.data.objects.new("dl", ld); lo.location = (fx + face * 0.4, dslot, 2.35); bpy.context.scene.collection.objects.link(lo)
    # downpipe at the front corner
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.05, depth=h, location=(fx + face * 0.06, y + d - 0.2, h / 2)); bpy.context.object.data.materials.append(darkm); parts.append(bpy.context.object)
    return parts

def rope_mat(rgb=(.55, .42, .25)):
    """twisted rope: diagonal stripes along the strand (UV from curve) + bump"""
    nm = "rk_rope_%.2f" % rgb[0]
    if nm in bpy.data.materials: return bpy.data.materials[nm]
    m = bpy.data.materials.new(nm); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord")
    w = N.new("ShaderNodeTexWave"); w.wave_type = "BANDS"; w.bands_direction = "DIAGONAL"; w.inputs["Scale"].default_value = 90.0; w.inputs["Distortion"].default_value = 1.5; L.new(tc.outputs["Object"], w.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); L.new(w.outputs["Fac"], cr.inputs[0]); cr.color_ramp.elements[0].color = (*[c * .45 for c in rgb], 1); cr.color_ramp.elements[1].color = (*rgb, 1)
    L.new(cr.outputs[0], p.inputs["Base Color"]); bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; L.new(w.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.85; return m
def rope_coil(loc, r0=0.12, r1=0.32, turns=5, layers=2, thick=0.022, rgb=(.55, .42, .25)):
    """flat coiled rope (spiral, stacked layers) like a mooring line on a quay"""
    cu = bpy.data.curves.new("coil", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = thick; cu.bevel_resolution = 3
    sp = cu.splines.new("POLY"); pts = []
    for L_ in range(layers):
        n = turns * 32
        for i in range(n):
            t = i / n; a = t * turns * 2 * math.pi; r = r0 + (r1 - r0) * (t if L_ % 2 == 0 else 1 - t)
            pts.append((math.cos(a) * r, math.sin(a) * r, thick + L_ * thick * 1.8))
    sp.points.add(len(pts) - 1)
    for p_, (x, y, z) in zip(sp.points, pts): p_.co = (x, y, z, 1)
    o = bpy.data.objects.new("ropecoil", cu); bpy.context.scene.collection.objects.link(o); o.location = loc; cu.materials.append(rope_mat(rgb)); return o
def net_drape(loc, size=(1.6, 1.0), sag=0.35, rgb=(.10, .30, .28), mesh_cells=40, seed=1):
    """fishing net heaped over a crate/stack: subdivided plane pushed down at edges + noisy folds, wire grid alpha"""
    import random; rr = random.Random(seed)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=36, y_subdivisions=24, size=1, location=loc); o = bpy.context.object; o.name = "net"; o.scale = (*size, 1); bpy.ops.object.transform_apply(scale=True)
    for v in o.data.vertices:
        ex = max(abs(v.co.x) / (size[0] / 2), abs(v.co.y) / (size[1] / 2)); v.co.z -= sag * ex ** 2 + rr.uniform(0, 0.04) + 0.05 * math.sin(v.co.x * 9 + v.co.y * 5)
    for p in o.data.polygons: p.use_smooth = True
    m = bpy.data.materials.new("rk_net"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]; m.blend_method = "HASHED" if hasattr(m, "blend_method") else None
    tc = N.new("ShaderNodeTexCoord"); bk = N.new("ShaderNodeTexBrick"); bk.inputs["Scale"].default_value = mesh_cells; bk.inputs["Mortar Size"].default_value = 0.08; bk.offset = 0.0; bk.inputs["Brick Width"].default_value = 1.0; bk.inputs["Row Height"].default_value = 1.0
    bk.inputs["Color1"].default_value = (0, 0, 0, 1); bk.inputs["Color2"].default_value = (0, 0, 0, 1); bk.inputs["Mortar"].default_value = (1, 1, 1, 1); L.new(tc.outputs["UV"] if False else tc.outputs["Generated"], bk.inputs["Vector"])
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = 0.8; L.new(bk.outputs["Color"], p.inputs["Alpha"])
    o.data.materials.append(m); sol = o.modifiers.new("th", "SOLIDIFY"); sol.thickness = 0.01; return o
