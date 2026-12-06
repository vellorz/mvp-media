"""Diegetic signs (Rick puts numbers, dates and ideas INTO the 3D world: 'DAYS SINCE LAST CRASH 0', 'YOUR SPEED 15',
a 'TARGET FIXATION' highway sign, a marquee arrow with bulbs, a death certificate). Real geometry: bevelled board,
extruded text, optional bulbs and posts, so the camera can move past it and it catches the sun.
Fonts: OFL (Anton, Archivo Black) from Google Fonts; no credit needed in video."""
import bpy, math, os, bmesh
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
def _mat(name, rgb, emit=0.0, rough=0.5, metal=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    if emit: p.inputs["Emission Color"].default_value = (*rgb, 1); p.inputs["Emission Strength"].default_value = emit
    return m
def _box(name, size, mat, bevel=0.02):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    if bevel: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=3, affect="EDGES")
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(mat); [setattr(f, "use_smooth", True) for f in me.polygons]; return o
def _text(name, s, size, mat, font="a.ttf", depth=0.015):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = s; cu.size = size; cu.extrude = depth; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    cu.font = bpy.data.fonts.load(os.path.join(FONTS, font), check_existing=True)
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); o.data.materials.append(mat)
    o.rotation_euler = (math.radians(90), 0, 0); return o
def board(name, lines, loc, w=2.4, h=1.2, bg=(0.05, 0.28, 0.12), fg=(0.95, 0.95, 0.92), frame=(0.92, 0.92, 0.9), posts=True,
          post_h=2.0, bulbs=False, font="a.ttf", rotz=0.0):
    """lines: list of (text, rel_size). Board faces -Y (toward a camera at -Y). Returns the parent empty."""
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    z0 = post_h if posts else 0.0
    b = _box(name + "_bd", (w, 0.08, h), _mat(name + "_bg", bg, rough=0.45), 0.03); b.location = (0, 0, z0 + h / 2); b.parent = root
    f = _box(name + "_fr", (w + 0.08, 0.06, h + 0.08), _mat(name + "_fr", frame, rough=0.35), 0.02); f.location = (0, 0.02, z0 + h / 2); f.parent = root
    tot = sum(r for _, r in lines); y = z0 + h / 2 + h * 0.36 * (1 - lines[0][1] / tot)
    zc = z0 + h * 0.92
    for i, (s, r) in enumerate(lines):
        sz = h * 0.78 * r / tot
        t = _text(f"{name}_t{i}", s, sz, _mat(name + "_fg", fg, emit=0.6 if bulbs else 0.0, rough=0.4), font); t.parent = root
        zc -= sz * 0.95; t.location = (0, -0.06, zc + sz * 0.5); zc -= sz * 0.12
    if posts:
        for sx in (-1, 1):
            p = _box(f"{name}_p{sx}", (0.09, 0.09, post_h + h * 0.6), _mat("signpost", (0.55, 0.57, 0.6), rough=0.35, metal=0.8), 0.01)
            p.location = (sx * w * 0.38, 0.08, (post_h + h * 0.6) / 2); p.parent = root
    if bulbs:
        bm = _mat("bulb_warm", (1.0, 0.82, 0.45), emit=12.0)
        n = int((w + h) * 2 / 0.16)
        for k in range(n):
            u = k / n * 2 * (w + h)
            if u < w: x, z = -w / 2 + u, h / 2
            elif u < w + h: x, z = w / 2, h / 2 - (u - w)
            elif u < 2 * w + h: x, z = w / 2 - (u - w - h), -h / 2
            else: x, z = -w / 2, -h / 2 + (u - 2 * w - h)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, segments=10, ring_count=6, location=(x * 1.04, -0.07, z0 + h / 2 + z * 1.08))
            s_ = bpy.context.object; s_.data.materials.append(bm); s_.parent = root
    root.location = loc; root.rotation_euler[2] = math.radians(rotz)
    return root
