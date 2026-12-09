"""signs3d: Rick-style diegetic 3D signs (sets thread, Dec 7 2026). All text in Rick's newest videos lives ON
3D objects lit by the scene: highway gantry panels, retro bulb marquee arrows, counter boards, carved wooden
mine signs, crate stencils. Builders here make those from primitives + Blender text (font: Blender default or
a bold sans passed in). 0 px ink (rule 592/650)."""
import bpy, math
from mathutils import Vector

def _mat(name, rgb, rough=0.5, metal=0.0, emit=None, estr=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    if emit: p.inputs["Emission Color"].default_value = (*emit, 1); p.inputs["Emission Strength"].default_value = estr
    return m

def _box(loc, size, mat, bevel=0.0, name="b"):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    return o

def fit_text(t, maxw=None, maxh=None):
    """Dec 9 owner (sign lettering is monitored): shrink a text object so it never runs past its board.
    maxw/maxh in metres = board inner size (use ~85 % of the board)."""
    bpy.context.view_layer.update(); w, h = t.dimensions.x, t.dimensions.y
    k = min([1.0] + ([maxw / w] if maxw and w > 0 else []) + ([maxh / h] if maxh and h > 0 else []))
    if k < 1.0: t.data.size *= k
    return t

def _text(body, loc, size, mat, rot=(90, 0, 0), font=None, extrude=0.004, align="CENTER", maxw=None, maxh=None):
    bpy.ops.object.text_add(location=loc); t = bpy.context.object; t.data.body = body; t.data.size = size
    t.data.align_x = align; t.data.align_y = "CENTER"; t.data.extrude = extrude
    if font: t.data.font = bpy.data.fonts.load(font, check_existing=True)
    t.rotation_euler = tuple(math.radians(a) for a in rot); t.data.materials.append(mat); return fit_text(t, maxw, maxh)

def _group(objs, loc, rz):
    piv = Vector(loc); c, s = math.cos(math.radians(rz)), math.sin(math.radians(rz))
    for o in objs:
        d = o.location - piv; o.location = piv + Vector((d.x * c - d.y * s, d.x * s + d.y * c, d.z)); o.rotation_euler[2] += math.radians(rz)
    return objs

def gantry_sign(loc, text="TARGET\nFIXATION", width=3.2, height=1.4, post_h=6.0, span=9.0, rz=0.0, font=None):
    """US highway style: green panel, white border + white letters, on a grey truss gantry spanning the road."""
    g = _mat("rk_signgreen", (0.02, 0.18, 0.06), 0.45); w = _mat("rk_signwhite", (0.85, 0.85, 0.82), 0.4)
    steel = _mat("rk_steel", (0.45, 0.46, 0.47), 0.45, 0.8)
    x, y, z = loc; objs = []
    for px in (x - span / 2, x + span / 2): objs.append(_box((px, y, post_h / 2), (0.22, 0.22, post_h), steel, 0.01))
    for dz in (0.0, 0.7): objs.append(_box((x, y, post_h - 0.35 + dz), (span, 0.1, 0.1), steel))
    pz = post_h - height / 2 - 0.1
    objs.append(_box((x, y - 0.12, pz), (width, 0.05, height), g, 0.03))
    objs.append(_box((x, y - 0.150, pz), (width - 0.08, 0.005, height - 0.08), w))
    objs.append(_box((x, y - 0.153, pz), (width - 0.16, 0.006, height - 0.16), g))
    objs.append(_text(text, (x, y - 0.16, pz), height * 0.26, w, font=font))
    return _group(objs, loc, rz)

def marquee_arrow(loc, text="HIT\nTHIS\nTREE", r=1.1, bulbs=36, rz=0.0, font=None):
    """Retro roadside marquee: red ring + arrow with warm emissive bulbs, cream text panel (Rick #24)."""
    red = _mat("rk_marqred", (0.55, 0.03, 0.02), 0.35, 0.2); cream = _mat("rk_cream", (0.85, 0.78, 0.62), 0.5)
    bulb = _mat("rk_bulb", (1.0, 0.9, 0.7), 0.3, emit=(1.0, 0.78, 0.45), estr=float(__import__("os").environ.get("BULB", "12")))
    ink = _mat("rk_marqink", (0.5, 0.02, 0.02), 0.5)
    x, y, z = loc; objs = []
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.16, location=(x, y, z), rotation=(math.radians(90), 0, 0))
    t = bpy.context.object; t.scale = (1, 1, 0.55); t.data.materials.append(red); objs.append(t)
    bpy.ops.mesh.primitive_cylinder_add(radius=r * 0.78, depth=0.06, location=(x, y + 0.02, z), rotation=(math.radians(90), 0, 0))
    c = bpy.context.object; c.data.materials.append(cream); objs.append(c)
    # arrow shaft + head pointing down-right toward the target
    objs.append(_box((x + r * 0.55, y, z - r * 1.05), (0.28, 0.14, r * 0.9), red, 0.03))
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.42, depth=0.16, location=(x + r * 0.55, y, z - r * 1.6), rotation=(math.radians(90), math.radians(180), 0))
    a = bpy.context.object; a.data.materials.append(red); objs.append(a)
    for i in range(bulbs):
        ang = 2 * math.pi * i / bulbs
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045, segments=10, ring_count=6, location=(x + math.cos(ang) * r, y - 0.17, z + math.sin(ang) * r))
        b = bpy.context.object; b.data.materials.append(bulb); objs.append(b)
    objs.append(_text(text, (x, y - 0.03, z), r * 0.48, ink, font=font, extrude=0.01))
    ld = bpy.data.lights.new("marq_glow", "POINT"); ld.energy = 60; ld.color = (1.0, 0.75, 0.45); ld.shadow_soft_size = r
    lo = bpy.data.objects.new("marq_glow", ld); bpy.context.scene.collection.objects.link(lo); lo.location = (x, y - 0.6, z); objs.append(lo)
    # pole
    objs.append(_box((x + r * 0.2, y + 0.2, (z - r * 1.6) / 2), (0.12, 0.12, z - r * 0.4), _mat("rk_steel", (0.45, 0.46, 0.47), 0.45, 0.8)))
    return _group(objs, loc, rz)

def counter_board(loc, top="DAYS SINCE\nLAST CRASH", number="7", w=0.9, h=1.2, rz=0.0, font=None):
    """White board with red header text and a big black flip number (Rick #24 'DAYS SINCE LAST CRASH 7', #21 desk counters)."""
    white = _mat("rk_boardw", (0.86, 0.86, 0.84), 0.45); red = _mat("rk_boardred", (0.6, 0.03, 0.02), 0.45)
    black = _mat("rk_boardblk", (0.02, 0.02, 0.02), 0.4); steel = _mat("rk_steel", (0.45, 0.46, 0.47), 0.45, 0.8)
    x, y, z = loc; objs = []
    objs.append(_box((x, y, z + h / 2), (w, 0.05, h), white, 0.015))
    objs.append(_box((x, y - 0.03, z + h * 0.82), (w * 0.94, 0.01, h * 0.28), red))
    objs.append(_text(top, (x, y - 0.04, z + h * 0.82), h * 0.085, white, font=font))
    objs.append(_box((x, y - 0.03, z + h * 0.36), (w * 0.6, 0.012, h * 0.5), black, 0.01))
    objs.append(_text(number, (x, y - 0.045, z + h * 0.36), h * 0.42, white, font=font))
    for px in (x - w * 0.35, x + w * 0.35): objs.append(_box((px, y + 0.05, z / 2), (0.06, 0.06, z), steel))
    return _group(objs, loc, rz)

def marquee_carc(loc, text="HIT\nTHIS\nTREE", r=1.2, bulbs=40, rz=0.0, font=None, a0=55, a1=305):
    """Rick #24 sign as drawn: an OPEN C-shaped arrow (arc a0..a1 deg, ~270 deg) of red flat band with cream inner stripe
    and bulbs, ending in a big arrowhead pointing down-right, plus a rectangular cream text panel inside."""
    red = _mat("rk_carcred", (0.30, 0.008, 0.006), 0.35, 0.1); cream = _mat("rk_cream", (0.85, 0.78, 0.62), 0.5)
    bulb = _mat("rk_bulb", (1.0, 0.9, 0.7), 0.3, emit=(1.0, 0.78, 0.45), estr=float(__import__("os").environ.get("BULB", "12")))
    ink = _mat("rk_marqink", (0.5, 0.02, 0.02), 0.5)
    x, y, z = loc; objs = []
    def arc_band(rad, width, depth, mat, yoff):
        cu = bpy.data.curves.new("arc", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("POLY")
        n = 48; sp.points.add(n - 1)
        for i in range(n):
            a = math.radians(a0 + (a1 - a0) * i / (n - 1)); sp.points[i].co = (x + rad * math.cos(a), y + yoff, z + rad * math.sin(a), 1)
        cu.extrude = depth; cu.bevel_depth = 0.0; ob = bpy.data.objects.new("arc", cu); bpy.context.collection.objects.link(ob)
        # flat band: offset curve -> use solidify on converted mesh
        bpy.context.view_layer.objects.active = ob; ob.select_set(True); bpy.ops.object.convert(target="MESH"); ob = bpy.context.object
        ob.rotation_euler = (math.radians(90), 0, 0); ob.location = (0, 0, 0)
        return ob
    # build band as a thick tube-like flat ring segment using a bevelled curve with rectangular profile
    cu = bpy.data.curves.new("carc", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("POLY"); n = 60; sp.points.add(n - 1)
    pts = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1)); p = (x + r * math.cos(a), y, z + r * math.sin(a)); pts.append(p); sp.points[i].co = (r * math.cos(a), 0, r * math.sin(a), 1)
    cu.bevel_depth = r * 0.17; cu.bevel_resolution = 2; ob = bpy.data.objects.new("carc", cu); bpy.context.collection.objects.link(ob)
    ob.location = (x, y, z); ob.scale = (1, 0.28, 1); ob.data.materials.append(red); objs.append(ob)
    # flatten the band in Y (depth) by scaling about the sign plane
    ob.delta_scale = (1, 1, 1)
    for i in range(0, n, max(1, n // bulbs)):
        px, py, pz = pts[i]; a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        for dr in (-r * 0.11, r * 0.11):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04, segments=8, ring_count=5, location=(px + dr * math.cos(a), py - 0.2, pz + dr * math.sin(a)))
            b = bpy.context.object; b.data.materials.append(bulb); objs.append(b)
    # arrowhead at the end of the arc, pointing along the tangent
    ae = math.radians(a1); ex, ey, ez = pts[-1]; tang = (-math.sin(ae) * -1, 0, math.cos(ae) * -1)
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=r * 0.48, depth=0.18, location=(ex + 0.25 * math.sin(ae), ey, ez - 0.25 * math.cos(ae)),
                                    rotation=(math.radians(90), ae + math.radians(90), 0))
    a = bpy.context.object; a.data.materials.append(red); objs.append(a)
    objs.append(_box((x, y + 0.02, z), (r * 0.95, 0.08, r * 1.15), cream, 0.03))
    objs.append(_box((x, y + 0.0, z), (r * 0.82, 0.09, r * 1.0), _mat("rk_marqpanel", (0.62, 0.05, 0.04), 0.4), 0.02))
    objs.append(_text(text, (x, y - 0.06, z), r * 0.30 * min(1.0, 3.0 / max(3, text.count(chr(10)) + 1)) * min(1.0, 5.0 / max(5, max(len(l) for l in text.split(chr(10))))), cream, font=font, extrude=0.012))
    ld = bpy.data.lights.new("marq_glow", "POINT"); ld.energy = 60; ld.color = (1.0, 0.75, 0.45); ld.shadow_soft_size = r
    lo = bpy.data.objects.new("marq_glow", ld); bpy.context.scene.collection.objects.link(lo); lo.location = (x, y - 0.6, z); objs.append(lo)
    objs.append(_box((x - r * 0.3, y + 0.2, (z - r) / 2), (0.12, 0.12, z - r * 0.2), _mat("rk_steel", (0.45, 0.46, 0.47), 0.45, 0.8)))
    return _group(objs, loc, rz)
