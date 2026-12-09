"""S85 detailed small buildings (no blocks): gable corrugated sheds / Nordic tin houses with trims, fascia, eaves,
framed windows with mullions + sills, plank or shutter door, downpipe, roof snow that follows the slope, base grime.
shed(loc=(x,y,0), w (along X = facing direction depth), d (along Y = frontage), h, rgb, face=+1 (front faces +X) ...)"""
import bpy, math
import detailpass as DP, os
E_ = os.environ.get   # S92 T029: Rick house walls/doors are CLEAN (wear none 22/27): default to clean scans, rust/weathered only on request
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
    roofm = DP.colour_pbr(E_("ROOFTEX", "corrugated_iron"), roof_rgb, tile=1.2, keep_hue=0.1, normal=1.4); _ribs(roofm, pitch=0.12)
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
        dm = DP.colour_pbr(E_("DOORTEX", "white_planks_clean"), (.10, .05, .025), tile=0.8)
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

def fishing_boat(loc, length=11.0, beam=3.4, hull_rgb=(.60, .05, .04), rz=0.0, name="fb", seed=0):
    """S86 own-built Icelandic fishing boat (no blocks): lofted hull from 14 rounded cross-sections with sheer + flare,
    painted-steel scan at hull colour, white topsides band, waterline boot stripe, deck, bulwark rails with stanchions,
    wheelhouse with framed windows + roof + radar mast, tyre fenders, bow light. Origin = waterline amidships."""
    import bmesh, random
    rr = random.Random(seed); bm = bmesh.new(); rings = []; NS = 14; NR = 16
    for i in range(NS):
        t = i / (NS - 1); y = (t - 0.5) * length
        w = beam / 2 * (1 - (max(0, t - 0.55) / 0.45) ** 1.8) * (1 - 0.25 * (max(0, 0.15 - t) / 0.15))   # bow pinches to a stem, stern slightly narrower
        w = max(w, 0.04); keel = -1.2 * (1 - 0.6 * (max(0, t - 0.7) / 0.3)); sheer = 1.0 + 0.6 * (t ** 3)   # bow sheer rises
        ring = []
        for j in range(NR + 1):
            a = math.pi * j / NR   # 0 = port deck edge, pi = starboard deck edge, through the keel
            sx = -math.cos(a); sz = -math.sin(a)
            x = sx * w * (1.0 if sz > -0.4 else (1 + sz * 0.35)); z = sheer + (sz * (sheer - keel)) if sz < 0 else sheer
            ring.append(bm.verts.new((x, y, z)))
        rings.append(ring)
    for i in range(NS - 1):
        for j in range(NR): bm.faces.new((rings[i][j], rings[i][j + 1], rings[i + 1][j + 1], rings[i + 1][j]))
    bm.faces.new(list(reversed(rings[0])))   # transom
    me = bpy.data.meshes.new(name + "_hull"); bm.to_mesh(me); bm.free()
    hull = bpy.data.objects.new(name + "_hull", me); bpy.context.scene.collection.objects.link(hull)
    for p in me.polygons: p.use_smooth = True
    sub = hull.modifiers.new("s", "SUBSURF"); sub.levels = 2; sub.render_levels = 2
    # hull paint: boot stripe at waterline, hull colour, white band near the sheer (Object Z)
    m = DP.colour_pbr("rusty_painted_metal", hull_rgb, tile=1.5, keep_hue=0.1, normal=0.6)
    m = m.copy(); m.name = name + "_hullpaint"; N, L = m.node_tree.nodes, m.node_tree.links; pb = N["Principled BSDF"]; src = pb.inputs["Base Color"].links[0].from_socket
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.interpolation = "CONSTANT"; mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -1.5; mr.inputs["From Max"].default_value = 2.0; L.new(sp.outputs["Z"], mr.inputs["Value"]); L.new(mr.outputs[0], cr.inputs[0])
    E_ = cr.color_ramp.elements; E_[0].position = 0; E_[0].color = (.05, .05, .05, 1); E_[1].position = (0.12 + 1.5) / 3.5; E_[1].color = (1, 1, 1, 1)
    e = E_.new((0.75 + 1.5) / 3.5); e.color = (2, 2, 2, 1)
    sep = N.new("ShaderNodeSeparateColor"); L.new(cr.outputs[0], sep.inputs[0])
    w1 = N.new("ShaderNodeMath"); w1.operation = "GREATER_THAN"; w1.inputs[1].default_value = 1.5; L.new(sep.outputs[0], w1.inputs[0])
    b1 = N.new("ShaderNodeMath"); b1.operation = "LESS_THAN"; b1.inputs[1].default_value = 0.5; L.new(sep.outputs[0], b1.inputs[0])
    mx1 = N.new("ShaderNodeMixRGB"); L.new(w1.outputs[0], mx1.inputs["Fac"]); L.new(src, mx1.inputs["Color1"]); mx1.inputs["Color2"].default_value = (.82, .82, .80, 1)
    mx2 = N.new("ShaderNodeMixRGB"); L.new(b1.outputs[0], mx2.inputs["Fac"]); L.new(mx1.outputs[0], mx2.inputs["Color1"]); mx2.inputs["Color2"].default_value = (.06, .06, .07, 1)
    L.new(mx2.outputs[0], pb.inputs["Base Color"]); me.materials.append(m)
    white = DP.colour_pbr("painted_plaster_wall", (.86, .86, .84), tile=1.5, keep_hue=0.0, normal=0.3)
    deckm = DP.colour_pbr("worn_planks", (.30, .26, .22), tile=0.8); dark = DP.colour_pbr("rusty_metal_02", (.08, .08, .09), tile=0.5)
    glass = bpy.data.materials.get("rk_boatglass") or bpy.data.materials.new("rk_boatglass"); glass.use_nodes = True
    gp = glass.node_tree.nodes["Principled BSDF"]; gp.inputs["Base Color"].default_value = (.02, .03, .05, 1); gp.inputs["Roughness"].default_value = 0.05
    win = bpy.data.materials.get("rk_wwin_lit") or bpy.data.materials.new("rk_wwin_lit"); win.use_nodes = True
    if not win.get("ok"):
        Nw = win.node_tree.nodes; em = Nw.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1, .68, .35, 1); em.inputs["Strength"].default_value = 0.9
        win.node_tree.links.new(em.outputs[0], Nw["Material Output"].inputs[0]); win["ok"] = 1
    parts = [hull]
    def b(n, l, s_, mat, bev=0.02): o = _box(f"{name}_{n}", l, s_, mat, bevel=bev); parts.append(o); return o
    b("deck", (0, -0.6, 0.98), (beam * 0.92, length * 0.78, 0.06), deckm, 0.01)
    # bulwark rail + stanchions both sides
    for sx in (-1, 1):
        b("rail", (sx * beam * 0.46, -0.8, 1.55), (0.06, length * 0.70, 0.06), white, 0.02)
        for k in range(9): b("stan", (sx * beam * 0.46, -0.8 + (k - 4) * length * 0.70 / 8, 1.27), (0.04, 0.04, 0.55), white, 0.0)
        for k in range(3):   # tyre fenders hanging on the side
            bpy.ops.mesh.primitive_torus_add(major_radius=0.28, minor_radius=0.1, location=(sx * (beam / 2 + 0.08), -2 + k * 2.2, 0.55), rotation=(0, math.radians(90), 0))
            to = bpy.context.object; to.data.materials.append(dark); parts.append(to)
    # wheelhouse: body + framed windows + roof with overhang + radar mast
    wy = -length * 0.12; wb = b("wheel", (0, wy, 2.05), (beam * 0.66, 2.8, 2.1), white, 0.06)
    for k in range(3):
        b("wwin", (-beam * 0.22 + k * beam * 0.22, wy + 1.45, 2.45), (beam * 0.18, 0.04, 0.6), win, 0.0)
        b("wfr", (-beam * 0.22 + k * beam * 0.22, wy + 1.43, 2.45), (beam * 0.20, 0.03, 0.66), dark, 0.005)
    for sx in (-1, 1): b("swin", (sx * beam * 0.335, wy + 0.3, 2.45), (0.04, 1.4, 0.55), win, 0.0)
    for sx in (-1, 1): b("awin", (sx * beam * 0.18, wy - 1.45, 2.5), (0.5, 0.04, 0.45), win, 0.0); b("afr", (sx * beam * 0.18, wy - 1.43, 2.5), (0.56, 0.03, 0.51), dark, 0.005)
    b("adoor", (0, wy - 1.42, 1.75), (0.7, 0.05, 1.5), DP.colour_pbr("metal_plate", hull_rgb, tile=0.4), 0.02)
    b("lifering", (beam * 0.335 + 0.02, wy - 0.6, 2.0), (0.05, 0.6, 0.6), DP.colour_pbr("metal_plate", (.85, .35, .05), tile=0.3), 0.2)
    b("wroof", (0, wy + 0.15, 3.16), (beam * 0.74, 3.2, 0.12), white, 0.03)
    b("wroofband", (0, wy + 0.15, 3.07), (beam * 0.75, 3.22, 0.06), DP.colour_pbr("metal_plate", hull_rgb, tile=0.5), 0.01)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.06, depth=2.6, location=(0, wy - 0.4, 4.4)); bpy.context.object.data.materials.append(white); parts.append(bpy.context.object)
    b("radar", (0, wy - 0.4, 5.0), (1.2, 0.12, 0.08), dark, 0.02); b("lightbox", (0, wy - 0.4, 5.7), (0.16, 0.16, 0.2), win, 0.02)
    # foremast + boom + gantry aft
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.08, depth=5.0, location=(0, length * 0.25, 3.4)); bpy.context.object.data.materials.append(white); parts.append(bpy.context.object)
    b("gantry_l", (-beam * 0.38, -length * 0.40, 2.3), (0.12, 0.12, 2.6), hull and DP.colour_pbr("metal_plate", (.70, .55, .08), tile=0.5), 0.02)
    b("gantry_r", (beam * 0.38, -length * 0.40, 2.3), (0.12, 0.12, 2.6), DP.colour_pbr("metal_plate", (.70, .55, .08), tile=0.5), 0.02)
    b("gantry_t", (0, -length * 0.40, 3.6), (beam * 0.80, 0.14, 0.14), DP.colour_pbr("metal_plate", (.70, .55, .08), tile=0.5), 0.02)
    ld = bpy.data.lights.new(name + "_wl", "POINT"); ld.energy = 60; ld.color = (1, .7, .4); lo = bpy.data.objects.new(name + "_wl", ld); lo.location = (0, wy + 2.0, 2.6); bpy.context.scene.collection.objects.link(lo); parts.append(lo)
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    for o in parts: o.parent = root
    root.location = loc; root.rotation_euler = (0, 0, math.radians(rz)); return root

def _stripes_mat(name, c1, c2, scale=6.0, axis="X"):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = scale; L.new(sp.outputs[axis], mu.inputs[0])
    fr = N.new("ShaderNodeMath"); fr.operation = "FRACT"; L.new(mu.outputs[0], fr.inputs[0]); gt = N.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.5; L.new(fr.outputs[0], gt.inputs[0])
    mx = N.new("ShaderNodeMixRGB"); L.new(gt.outputs[0], mx.inputs["Fac"]); mx.inputs["Color1"].default_value = (*c1, 1); mx.inputs["Color2"].default_value = (*c2, 1); L.new(mx.outputs[0], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.4; return m
def boom_barrier(loc, length=4.0, rz=0.0, open_deg=0.0):
    """customs boom gate: base cabinet + red/white striped round arm (pivot at the cabinet) + rest post. Built in local coords, parented to one host."""
    host = bpy.data.objects.new("boom_root", None); bpy.context.scene.collection.objects.link(host); host.location = loc; host.rotation_euler = (0, 0, math.radians(rz))
    piv = bpy.data.objects.new("boom_pivot", None); bpy.context.scene.collection.objects.link(piv); piv.parent = host; piv.location = (0, 0, 0.95); piv.rotation_euler = (0, -math.radians(open_deg), 0)
    cab = DP.colour_pbr("metal_plate", (.55, .55, .52), tile=0.4)
    for o in (_box("bb_cab", (0, 0, 0.5), (0.35, 0.35, 1.0), cab, bevel=0.03), _box("bb_cap", (0, 0, 1.03), (0.42, 0.42, 0.06), DP.colour_pbr("metal_plate", (.08, .08, .09), tile=0.3), bevel=0.02)): o.parent = host
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.055, depth=length, location=(length / 2 + 0.2, 0, 0), rotation=(0, math.radians(90), 0))
    arm = bpy.context.object; arm.name = "bb_arm"; arm.data.materials.append(_stripes_mat("rk_boomstripe", (.75, .03, .02), (.85, .85, .83), scale=2.2, axis="Z")); arm.parent = piv
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.04, depth=0.85, location=(length + 0.2, 0, 0.42)); rp = bpy.context.object; rp.data.materials.append(cab); rp.parent = host
    return host
def customs_hut(loc, rgb=(.70, .70, .66), trim_rgb=(.50, .03, .02), sign_text="TOLLUR"):
    """small customs booth: buildings.shed scaled down (gable, trims, windows on 3 sides, door) + a sign board"""
    parts = shed(loc, 2.8, 2.6, 2.5, rgb, face=1, pitch=25, trim=trim_rgb, nwin=1, door=True, win_lit=0.6)
    x, y, z = loc
    sg = _box("hut_sign", (x + 1.48, y + 1.3, 2.85), (0.06, 1.6, 0.36), DP.colour_pbr("white_planks_clean", (.80, .80, .78), tile=0.5), bevel=0.01); parts.append(sg)
    try:
        bpy.ops.object.text_add(location=(x + 1.52, y + 1.3, 2.85), rotation=(math.radians(90), 0, math.radians(90))); t = bpy.context.object; t.data.body = sign_text
        t.data.align_x = "CENTER"; t.data.align_y = "CENTER"; t.data.size = 0.24; t.data.extrude = 0.005
        f = os.environ.get("FONT", "/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/kit/fonts/Poppins-Bold.ttf")
        if os.path.exists(f): t.data.font = bpy.data.fonts.load(f, check_existing=True)
        tm = bpy.data.materials.new("rk_hutsigntext"); tm.use_nodes = True; tm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.05, .08, .25, 1); t.data.materials.append(tm); parts.append(t)
    except Exception as ex: print("hut sign text skipped", ex)
    return parts
def fish_stall(loc, rz=0.0, awning=((.75, .05, .04), (.85, .85, .83))):
    """quay fish stall: plank table on trestles, ice trays with rows of silver fish, striped awning on poles, chalk price board"""
    host = bpy.data.objects.new("fishstall_root", None); bpy.context.scene.collection.objects.link(host); host.location = loc; host.rotation_euler = (0, 0, math.radians(rz))
    x, y, z = 0.0, 0.0, 0.0; parts = []; wood = DP.colour_pbr("wood_table_001", (.12, .05, .02), tile=0.6)
    parts.append(_box("fs_top", (x, y, z + 0.85), (2.2, 0.9, 0.06), wood, bevel=0.01))
    for sx in (-0.95, 0.95):
        for sy in (-0.35, 0.35): parts.append(_box("fs_leg", (x + sx, y + sy, z + 0.42), (0.07, 0.07, 0.84), wood, bevel=0.005))
    ice = bpy.data.materials.get("rk_ice") or bpy.data.materials.new("rk_ice"); ice.use_nodes = True; ip = ice.node_tree.nodes["Principled BSDF"]; ip.inputs["Base Color"].default_value = (.85, .9, .95, 1); ip.inputs["Roughness"].default_value = 0.15
    fishm = bpy.data.materials.get("rk_fish") or bpy.data.materials.new("rk_fish"); fishm.use_nodes = True; fp = fishm.node_tree.nodes["Principled BSDF"]; fp.inputs["Base Color"].default_value = (.55, .58, .62, 1); fp.inputs["Metallic"].default_value = 0.6; fp.inputs["Roughness"].default_value = 0.25
    for k, tx in enumerate((-0.6, 0.15, 0.85)):
        parts.append(_box("fs_tray", (x + tx, y, z + 0.92), (0.62, 0.7, 0.08), ice, bevel=0.02))
        for j in range(5):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x + tx, y - 0.26 + j * 0.13, z + 0.98), segments=12, ring_count=8)
            f_ = bpy.context.object; f_.scale = (3.8, 1.0, 0.55); f_.rotation_euler = (0, 0, math.radians(8 * (j % 2 * 2 - 1))); f_.data.materials.append(fishm); parts.append(f_)
            bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.07, depth=0.1, location=(x + tx + 0.25, y - 0.26 + j * 0.13, z + 0.98), rotation=(0, math.radians(90), 0)); bpy.context.object.data.materials.append(fishm); parts.append(bpy.context.object)
    pole = DP.colour_pbr("metal_plate", (.08, .08, .09), tile=0.3)
    for sx in (-1.1, 1.1):
        for sy in (-0.5, 0.5):
            bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.025, depth=2.2, location=(x + sx, y + sy, z + 1.1)); bpy.context.object.data.materials.append(pole); parts.append(bpy.context.object)
    aw = _box("fs_awning", (x, y - 0.1, z + 2.15), (2.4, 1.3, 0.03), _stripes_mat("rk_awning", awning[0], awning[1], scale=4.0, axis="X"), rot=(math.radians(-12), 0, 0)); parts.append(aw)
    parts.append(_box("fs_valance", (x, y - 0.75, z + 2.03), (2.4, 0.02, 0.18), _stripes_mat("rk_awning", awning[0], awning[1], scale=4.0, axis="X")))
    parts.append(_box("fs_board", (x - 1.35, y - 0.3, z + 0.55), (0.04, 0.5, 0.7), DP.colour_pbr("metal_plate", (.02, .02, .025), tile=0.3), rot=(0, math.radians(-12), 0), bevel=0.01))
    for o in parts: o.parent = host
    return host


def _text(body, loc, rot, size, rgb, name="rk_txt", extrude=0.004, maxw=None, maxh=None):
    bpy.ops.object.text_add(location=loc, rotation=rot); t = bpy.context.object; t.data.body = body; t.data.size = size; t.data.extrude = extrude
    t.data.align_x = "CENTER"; t.data.align_y = "CENTER"
    f = os.environ.get("SIGNFONT", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    if os.path.exists(f): t.data.font = bpy.data.fonts.load(f, check_existing=True)
    m = bpy.data.materials.new(name); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*rgb, 1); t.data.materials.append(m)
    import signs3d; return signs3d.fit_text(t, maxw, maxh)


def postbox(loc, rz=0.0, kind="pillar", rgb=(.55, .025, .02), word="BRÉF"):
    """S96 Icelandic-style red letter box (script S11 'snowy street with red postboxes'). kind 'pillar' = kerbside box on a
    post (box body, domed lid, slot hood, white word plate); 'wall' = same box without the post, for a facade at z=loc.z.
    Painted-metal scan (rusty_painted_metal at the red, low rust), snow cap on the lid. Own word plate (no postal logo)."""
    import detailpass as DP
    red = DP.colour_pbr("rusty_painted_metal", rgb, tile=0.25, keep_hue=0.2)
    dark = DP.colour_pbr("metal_plate", (.02, .02, .022), tile=0.3)
    snow = bpy.data.materials.get("rk_snow") or DP.colour_pbr("beige_wall_001", (.80, .84, .92), tile=0.5, keep_hue=0.0)
    host = bpy.data.objects.new("postbox_root", None); bpy.context.scene.collection.objects.link(host)
    parts = []; z0 = 0.0
    if kind == "pillar":
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.045, depth=0.9, location=(0, 0, 0.45)); parts.append(bpy.context.object); bpy.context.object.data.materials.append(dark)
        z0 = 0.9
    parts.append(_box("pb_body", (0, 0, z0 + 0.3), (0.42, 0.3, 0.6), red, bevel=0.025))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.21, depth=0.3, location=(0, 0, z0 + 0.6), rotation=(math.radians(90), 0, 0)); lid = bpy.context.object
    lid.scale = (1.0, 0.55, 1.0); lid.data.materials.append(red); parts.append(lid)
    parts.append(_box("pb_hood", (0, -0.16, z0 + 0.46), (0.3, 0.05, 0.05), red, bevel=0.01))
    parts.append(_box("pb_slot", (0, -0.152, z0 + 0.43), (0.24, 0.01, 0.022), dark))
    parts.append(_box("pb_plate", (0, -0.152, z0 + 0.24), (0.26, 0.008, 0.11), DP.colour_pbr("white_planks_clean", (.78, .76, .70), tile=0.2, keep_hue=0.0), bevel=0.004))
    t = _text(word, (0, -0.158, z0 + 0.24), (math.radians(90), 0, 0), 0.07, (.50, .02, .02), "rk_pbtext"); parts.append(t)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(0, 0, z0 + 0.72)); sc_ = bpy.context.object; sc_.scale = (1.05, 0.75, 0.25); sc_.data.materials.append(snow); parts.append(sc_)
    for p in parts: p.parent = host   # host at the origin with identity: no inverse needed, then move the host
    host.location = loc; host.rotation_euler = (0, 0, math.radians(rz)); return host


def shopfront(x_face, y0, width=4.2, side=-1, sign="BÓKABÚÐ", sign_rgb=(.06, .12, .28), frame_rgb=(.06, .16, .12), toys=2, lit=0.6, seed=3):
    """S96 bookshop exterior (script S02/S03, 'bare toy window'): painted timber shopfront set on a house facade at x=x_face
    (side -1 = left side of the street, facing +x). Big display window with an almost empty stepped display (only `toys`
    wooden toys + price tags = 'bare'), glazed door, fascia board with own carved-style lettering, stall riser, awning-less
    (Reykjavik), snow on the sill. The interior behind the glass is a shallow lit box (shelves) so the window reads deep."""
    import detailpass as DP, random
    rr = random.Random(seed); f = -side   # +x facing on the left side
    paint = DP.colour_pbr("white_planks_clean", frame_rgb, tile=0.5, keep_hue=0.6)
    signm = DP.colour_pbr("white_planks_clean", sign_rgb, tile=0.6, keep_hue=0.6)
    wood = DP.colour_pbr("wood_table_001", (.12, .055, .02), tile=0.5)
    glass = bpy.data.materials.new("rk_shopglass"); glass.use_nodes = True; N = glass.node_tree.nodes; out = N["Material Output"]; N.remove(N["Principled BSDF"])
    tr = N.new("ShaderNodeBsdfTransparent"); gl = N.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = 0.05; fr = N.new("ShaderNodeFresnel"); fr.inputs["IOR"].default_value = float(os.environ.get("SHOPIOR", "1.45"))
    mx = N.new("ShaderNodeMixShader"); L = glass.node_tree.links; L.new(fr.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    wall_in = DP.colour_pbr("painted_plaster_wall", (.45, .36, .24), tile=1.0)
    parts = []; xf = x_face + f * 0.12; ww = width * 0.62; wy = y0 + ww / 2 + 0.2; dy = y0 + ww + 0.75
    # riser + window frame + glass + mullions
    parts.append(_box("sf_riser", (xf, wy, 0.35), (0.14, ww + 0.2, 0.7), paint, bevel=0.01))
    for (oy, oz, sy, sz) in ((0, 2.55, ww + 0.2, 0.14), (-ww / 2 - 0.05, 1.6, 0.12, 1.9), (ww / 2 + 0.05, 1.6, 0.12, 1.9), (0, 1.6, 0.06, 1.8), (0, 2.15, ww, 0.05)):
        parts.append(_box("sf_frame", (xf + f * 0.02, wy + oy, oz), (0.12, sy, sz), paint, bevel=0.008))
    parts.append(_box("sf_glass", (xf, wy, 1.6), (0.02, ww, 1.8), glass))
    parts.append(_box("sf_sill", (xf + f * 0.12, wy, 0.72), (0.22, ww + 0.25, 0.05), paint, bevel=0.01))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(xf + f * 0.14, wy, 0.77)); s_ = bpy.context.object; s_.scale = (0.2, ww + 0.2, 0.05); s_.data.materials.append(bpy.data.materials.get("rk_snow") or paint); parts.append(s_)
    # shallow interior: back wall, two display steps (bare), a shelf, warm light
    bx = xf - f * 0.9
    parts.append(_box("sf_back", (bx, wy, 1.5), (0.05, ww + 0.2, 3.0), wall_in))
    for k, (dz, dd) in enumerate(((0.78, 0.75), (1.0, 0.45))):
        parts.append(_box("sf_step", (xf - f * (0.1 + dd / 2), wy, dz), (dd, ww - 0.1, 0.05), wood, bevel=0.005))
    parts.append(_box("sf_shelf", (bx + f * 0.15, wy, 1.75), (0.3, ww - 0.2, 0.04), wood, bevel=0.004))
    parts.append(_box("sf_ceil", (xf - f * 0.45, wy, 2.75), (0.95, ww + 0.2, 0.05), wall_in))
    for sy in (-1, 1): parts.append(_box("sf_side", (xf - f * 0.45, wy + sy * (ww / 2 + 0.1), 1.5), (0.95, 0.05, 3.0), wall_in))
    # the bare display: a few wooden toys (own-built: train engine, spinning top), price tags
    tm = [DP.colour_pbr("wood_table_001", c, tile=0.2, keep_hue=0.7) for c in ((.45, .05, .03), (.05, .12, .35), (.60, .42, .06))]
    spots = [(-0.5, 0.8), (0.45, 1.025), (0.1, 0.8)][:toys]
    for i, (oy, z) in enumerate(spots):
        cx = xf - f * 0.35; cy = wy + oy
        if i % 2 == 0:   # toy engine: body, cab, chimney, 4 wheels
            parts.append(_box("toy", (cx, cy, z + 0.07), (0.1, 0.26, 0.08), tm[0], bevel=0.008)); parts.append(_box("toy", (cx, cy + 0.08, z + 0.14), (0.1, 0.09, 0.1), tm[1], bevel=0.008))
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.018, depth=0.07, location=(cx, cy - 0.08, z + 0.14)); bpy.context.object.data.materials.append(tm[2]); parts.append(bpy.context.object)
            for wy_ in (-0.08, 0.08):
                for wx_ in (-0.055, 0.055):
                    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.03, depth=0.015, location=(cx + wx_, cy + wy_, z + 0.03), rotation=(0, math.radians(90), 0)); bpy.context.object.data.materials.append(tm[2]); parts.append(bpy.context.object)
        else:   # spinning top
            bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=0.07, depth=0.1, location=(cx, cy, z + 0.08), rotation=(math.pi, 0, 0)); bpy.context.object.data.materials.append(tm[1]); parts.append(bpy.context.object)
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.008, depth=0.06, location=(cx, cy, z + 0.15)); bpy.context.object.data.materials.append(tm[0]); parts.append(bpy.context.object)
        parts.append(_box("tag", (cx + f * 0.06, cy + 0.12, z + 0.04), (0.005, 0.05, 0.035), DP.colour_pbr("white_planks_clean", (.75, .72, .62), tile=0.1, keep_hue=0.0), rot=(0, 0, 0.3)))
    ld = bpy.data.lights.new("sf_light", "AREA"); ld.energy = 60 * lit; ld.color = (1.0, .78, .5); ld.size = ww * 0.8
    lo = bpy.data.objects.new("sf_light", ld); lo.location = (xf - f * 0.4, wy, 2.6); bpy.context.scene.collection.objects.link(lo); parts.append(lo)
    # door with glazing + step, fascia board with own lettering, two hanging lanterns either side
    parts.append(_box("sf_door", (xf, dy, 1.1), (0.08, 0.95, 2.2), paint, bevel=0.008))
    parts.append(_box("sf_doorglass", (xf + f * 0.045, dy, 1.5), (0.01, 0.6, 0.9), glass))
    parts.append(_box("sf_doorframe", (xf + f * 0.03, dy, 1.15), (0.08, 1.15, 2.4), paint, bevel=0.008))
    parts.append(_box("sf_step", (xf + f * 0.3, dy, 0.08), (0.55, 1.3, 0.16), DP.colour_pbr("concrete_wall_008", (.40, .40, .42), tile=0.6, keep_hue=0.0), bevel=0.01))
    fw = width + 0.4; fy = y0 + fw / 2 - 0.1
    parts.append(_box("sf_fascia", (xf + f * 0.06, fy, 2.95), (0.12, fw, 0.5), signm, bevel=0.012))
    parts.append(_box("sf_cornice", (xf + f * 0.1, fy, 3.24), (0.22, fw + 0.15, 0.08), paint, bevel=0.01))
    t = _text(sign, (xf + f * 0.125, fy, 2.95), (math.radians(90), 0, math.radians(90 * f)), 0.3, (.80, .62, .22), "rk_sftext", extrude=0.01, maxw=width * 0.85, maxh=0.4); parts.append(t)
    gm = t.data.materials[0].node_tree.nodes["Principled BSDF"]; gm.inputs["Metallic"].default_value = 0.8; gm.inputs["Roughness"].default_value = 0.3
    return parts
