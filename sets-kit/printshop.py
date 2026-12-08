"""S95 print shop dressing (Reykjavik script S09/S10/S23: print shop interior with book stacks).
Built on test_bookshop.py's room (KIT2 + DETAIL + ROOM360): an own-built cast-iron hand press (Albion type: two cheeks,
crown, platen, bed on a long carriage, open tympan + frisket, bar lever, rounce wheel), a type-case cabinet with drawer
grid + brass pulls and a slanted case on top, paper stacks and tied bundles, book stacks on the floor and a table, an ink
slab with brayer, and drying lines with printed sheets (own text, generated here) pegged across the room.
Every part is a scanned material (detailpass.colour_pbr); no plain grey block (owner 21:51Z)."""
import math, os, random
try:
    import bpy
    from mathutils import Vector
    import detailpass as DP
except ImportError: bpy = None
import sys, subprocess

E = os.environ.get


def _cyl(name, loc, r, d, mat, rot=(0, 0, 0), v=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=loc, rotation=rot); o = bpy.context.object; o.name = name
    o.data.materials.append(mat); return o


def _sheet_img(path, seed, w=360, h=480):
    """Own printed sheet: cream paper, a title in red or black, columns of text lines, maybe a rule or ornament."""
    from PIL import Image, ImageDraw, ImageFont
    r = random.Random(seed); im = Image.new("RGB", (w, h), (236, 228, 205)); d = ImageDraw.Draw(im)
    try: ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", r.randint(34, 52))
    except Exception: ft = None
    words = ["JÓL", "TILKYNNING", "BÆKUR", "HÖFNIN", "FRÉTTIR", "SAGA", "REYKJAVÍK", "PRENT"]
    col = r.choice([(150, 30, 25), (25, 22, 20), (30, 50, 95)])
    d.text((w // 2, 50), r.choice(words), fill=col, font=ft, anchor="mm")
    d.line((30, 88, w - 30, 88), fill=(40, 35, 30), width=3)
    ncol = r.choice([1, 2]); cw = (w - 60 - (ncol - 1) * 16) // ncol
    for c in range(ncol):
        x0 = 30 + c * (cw + 16); y = 104
        while y < h - 40:
            ln = cw if r.random() > 0.15 else int(cw * r.uniform(0.4, 0.8))
            d.rectangle((x0, y, x0 + ln, y + 5), fill=(60, 55, 50)); y += 12
            if r.random() < 0.08: y += 10
    if r.random() < 0.5: d.rectangle((w // 2 - 50, h - 34, w // 2 + 50, h - 28), fill=col)
    im.save(path)
    return path


def _img_mat(name, path, rough=0.85):
    m = bpy.data.materials.new(name); m.use_nodes = True; N = m.node_tree.nodes; p = N["Principled BSDF"]
    t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path)
    hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Value"].default_value = float(E("SHEETV", "0.72")); hs.inputs["Saturation"].default_value = 1.1
    m.node_tree.links.new(t.outputs[0], hs.inputs["Color"]); m.node_tree.links.new(hs.outputs[0], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = rough
    try: p.inputs["Subsurface Weight"].default_value = 0.0
    except Exception: pass
    return m


def build(box, rr, ph, bookm, RH=3.2, BY=3.2):
    iron = DP.colour_pbr("rusty_painted_metal", tuple(map(float, E("IRONC", ".025,.024,.024").split(","))), tile=0.4, keep_hue=0.0)   # cast iron is smooth painted, never tread plate
    gold = DP.colour_pbr("metal_plate", (.45, .30, .08), tile=0.3, keep_hue=0.8); gold.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 1.0
    oak = DP.colour_pbr("wood_table_001", (.12, .055, .02), tile=0.6)
    darkw = DP.colour_pbr("dark_wooden_planks", (.07, .03, .012), tile=0.8)
    paper = DP.colour_pbr("beige_wall_001", tuple(map(float, E("PAPERC", ".62,.56,.42").split(","))), tile=0.4, keep_hue=0.0, normal=0.3)
    twine = DP.colour_pbr("denim_fabric", (.30, .20, .10), tile=0.2, keep_hue=0.0)
    ink = DP.colour_pbr("metal_plate", (.01, .01, .012), tile=0.4, keep_hue=0.0); ink.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.15
    PX, PY = map(float, E("PRESSL", "-0.9,1.75").split(","))
    # --- hand press: cheeks (two uprights, flared feet), crown, platen, carriage rails + bed, tympan, lever, rounce ---
    for sx in (-0.33, 0.33):
        box("press_cheek", (PX + sx, PY, 0.95), (0.11, 0.16, 1.5), iron, 0.02)
        box("press_foot", (PX + sx, PY, 0.12), (0.18, 0.62, 0.12), iron, 0.02)
    box("press_crown", (PX, PY, 1.78), (0.86, 0.2, 0.2), iron, 0.03)
    for sx in (-0.33, 0.33): _cyl("press_finial", (PX + sx, PY, 1.93), 0.05, 0.1, gold)
    box("press_platen", (PX, PY, 1.02), (0.56, 0.44, 0.07), iron, 0.01)
    _cyl("press_spindle", (PX, PY, 1.36), 0.05, 0.6, iron)
    box("press_staple", (PX, PY - 0.02, 0.62), (0.8, 0.22, 0.12), iron, 0.02)
    for sy in (-0.18, 0.18): box("press_rail", (PX, PY + sy - 0.55, 0.74), (0.06, 1.7, 0.05), iron, 0.005)
    box("press_bed", (PX, PY - 0.65, 0.79), (0.62, 0.6, 0.06), iron, 0.01)
    box("press_forme", (PX, PY - 0.65, 0.835), (0.46, 0.4, 0.03), ink)
    tf = box("press_tympan", (PX, PY - 1.15, 0.95), (0.62, 0.02, 0.5), oak, 0.004, rot=(math.radians(-35), 0, 0))
    box("press_tympan_sheet", (PX, PY - 1.145, 0.95), (0.52, 0.015, 0.42), paper, rot=(math.radians(-35), 0, 0))
    box("press_leg", (PX, PY - 1.5, 0.37), (0.5, 0.06, 0.74), iron, 0.01)
    lv = _cyl("press_lever", (PX + 0.62, PY - 0.05, 1.3), 0.025, 0.9, iron, rot=(0, math.radians(90), math.radians(-30)))
    _cyl("press_grip", (PX + 1.03, PY - 0.3, 1.3), 0.035, 0.18, darkw, rot=(0, 0, 0))
    rw = _cyl("press_rounce", (PX + 0.42, PY - 0.75, 0.82), 0.16, 0.04, iron, rot=(0, math.radians(90), 0), v=32)
    for k in range(4):   # rounce handles
        a = k * math.pi / 2; _cyl("press_rounce_h", (PX + 0.47, PY - 0.75 + 0.2 * math.cos(a), 0.82 + 0.2 * math.sin(a)), 0.012, 0.1, darkw, rot=(0, math.radians(90), 0), v=8)
    box("press_crest", (PX, PY - 0.105, 1.78), (0.3, 0.01, 0.12), gold, 0.005)
    # --- type case cabinet on the left wall: drawer grid, brass pulls, slanted case of compartments on top ---
    CX, CY = map(float, E("CASEL", "-2.62,0.6").split(","))
    box("case_body", (CX, CY, 0.55), (0.6, 1.0, 1.1), darkw, 0.01)
    for i in range(6):
        for j in range(2):
            z = 0.14 + i * 0.165; y = CY - 0.25 + j * 0.5
            box("case_drawer", (CX + 0.305, y, z), (0.02, 0.46, 0.15), oak, 0.004)
            box("case_pull", (CX + 0.325, y, z + 0.02), (0.015, 0.09, 0.025), gold, 0.003)
    top = box("case_top", (CX + 0.05, CY, 1.16), (0.66, 1.0, 0.05), oak, 0.005, rot=(0, math.radians(-12), 0))
    for k in range(9): box("case_div", (CX + 0.05 - 0.27 + k * 0.068, CY, 1.2), (0.006, 0.96, 0.04), darkw, rot=(0, math.radians(-12), 0))
    for k in range(5): box("case_div", (CX + 0.05, CY - 0.4 + k * 0.2, 1.2), (0.6, 0.006, 0.04), darkw, rot=(0, math.radians(-12), 0))
    # --- work table beside the press: paper stacks, an ink slab with brayer, a stack of books, composing stick ---
    TX, TY = map(float, E("PTABLEL", "0.35,2.35").split(","))
    box("ptable_top", (TX, TY, 0.86), (1.3, 0.7, 0.05), oak, 0.01)
    for dx in (-0.6, 0.6):
        for dy in (-0.3, 0.3): box("ptable_leg", (TX + dx, TY + dy, 0.42), (0.06, 0.06, 0.84), darkw, 0.005)
    box("ptable_shelf", (TX, TY, 0.18), (1.2, 0.62, 0.03), oak, 0.005)

    def stack(name, x, y, z, n, w=0.42, d=0.3, t=0.006, jit=0.012, tie=False):
        for k in range(n):
            box(name, (x + rr.uniform(-jit, jit), y + rr.uniform(-jit, jit), z + t / 2 + k * t), (w, d, t), paper, rot=(0, 0, math.radians(rr.uniform(-2.5, 2.5))))
        if tie:
            h = n * t; box(name + "_twine", (x, y, z + h / 2), (0.012, d + 0.01, h + 0.01), twine); box(name + "_twine", (x, y, z + h / 2), (w + 0.01, 0.012, h + 0.01), twine)
        return z + n * t
    stack("pstack", TX - 0.35, TY + 0.05, 0.885, 18)
    stack("pstack", TX - 0.33, TY + 0.02, 0.885 + 18 * 0.006, 10, jit=0.03)
    box("inkslab", (TX + 0.3, TY + 0.05, 0.895), (0.4, 0.3, 0.02), ink, 0.003)
    _cyl("brayer", (TX + 0.3, TY - 0.02, 0.93), 0.025, 0.16, ink, rot=(0, math.radians(90), 0))
    _cyl("brayer_h", (TX + 0.3, TY - 0.14, 0.95), 0.012, 0.2, darkw, rot=(math.radians(70), 0, 0), v=8)
    z = 0.885
    for k in range(rr.randint(5, 8)):
        bh = rr.uniform(0.03, 0.06); box("pbook", (TX + 0.05, TY + 0.2, z + bh / 2), (rr.uniform(0.18, 0.26), rr.uniform(0.13, 0.18), bh), rr.choice(bookm), rot=(0, 0, math.radians(rr.uniform(-12, 12)))); z += bh
    for k in range(3): stack("pbundle", TX - 0.35 + k * 0.38, TY, 0.2, 12, w=0.32, d=0.24, tie=True)
    # --- floor: tied paper bundles + book stacks (print shop overflow), along the front of the shelving ---
    for (x, y) in ((-1.9, 2.55), (-1.55, 2.6), (1.9, -0.4), (-0.2, 0.9)):
        zz = 0.0
        for k in range(rr.randint(2, 4)): zz = stack("fbundle", x + rr.uniform(-0.03, 0.03), y, zz, 14, w=0.36, d=0.26, tie=True)
    for (x, y) in ((-1.25, 0.6), (-2.2, 2.3), (2.45, 0.2), (0.0, 2.85)):
        z = 0.0
        for k in range(rr.randint(6, 12)):
            bh = rr.uniform(0.03, 0.065); box("fbook", (x + rr.uniform(-0.02, 0.02), y + rr.uniform(-0.02, 0.02), z + bh / 2), (rr.uniform(0.2, 0.3), rr.uniform(0.15, 0.21), bh), rr.choice(bookm), rot=(0, 0, math.radians(rr.uniform(-15, 15)))); z += bh
    # --- drying lines across the room with printed sheets (own text), pegged ---
    os.makedirs("/tmp/printsheets", exist_ok=True)
    if not os.path.exists("/tmp/printsheets/s7.png"):   # Blender's python has no PIL: draw the sheets with the system python
        subprocess.run(["python3", os.path.abspath(__file__), "--sheets"], check=False)
    smats = [_img_mat(f"rk_sheet{i}", f"/tmp/printsheets/s{i}.png") for i in range(8)]
    peg = DP.colour_pbr("wood_table_001", (.30, .20, .10), tile=0.2)
    LINES = [tuple(map(float, q.split(":"))) for q in E("DRYLINES", "1.0:2.88").split(";") if q]
    for li, (y0, z0) in enumerate(LINES):
        _cyl("dryline", (0, y0, z0), 0.004, 5.6, twine, rot=(0, math.radians(90), 0), v=6)
        xs = [-2.3 + k * 0.62 + rr.uniform(-0.08, 0.08) for k in range(8) if rr.random() < float(E("SHEETP", "0.75"))]
        for k, x in enumerate(xs):
            sag = 0.03 * math.sin(math.pi * (x + 2.8) / 5.6)
            bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y0, z0 - sag - 0.17), rotation=(math.radians(90), 0, math.radians(rr.uniform(-6, 6))))
            s = bpy.context.object; s.name = "drysheet"; s.scale = (0.24, 0.32, 1); s.data.materials.append(smats[(k + li * 3) % len(smats)])
            sd = s.modifiers.new("sd", "SUBSURF"); sd.levels = 2; sd.subdivision_type = "SIMPLE"
            bd = s.modifiers.new("bd", "SIMPLE_DEFORM"); bd.deform_method = "BEND"; bd.angle = math.radians(rr.uniform(-18, 18)); bd.deform_axis = "Y"
            box("peg", (x, y0, z0 - sag - 0.01), (0.012, 0.02, 0.06), peg)
    # --- ceiling lamp over the press (green enamel shade, warm) ---
    if ph:
        o_ = ph(E("PRESSLAMP", "hanging_industrial_lamp"), (PX, PY - 0.3, 0), 0)
        if o_:
            bpy.context.view_layer.update(); emp_ = o_[0].parent
            zs_ = [(o.matrix_world @ Vector(c)).z for o in o_ if o.type == "MESH" for c in o.bound_box]
            emp_.location.z += (RH - 0.02) - max(zs_)
        L = bpy.data.lights.new("presslamp", "POINT"); L.energy = float(E("PRESSW", "120")); L.color = (1.0, 0.72, 0.42); L.shadow_soft_size = 0.08
        lo = bpy.data.objects.new("presslamp", L); lo.location = (PX, PY - 0.3, RH - 1.45); bpy.context.collection.objects.link(lo)
    print("PRINTSHOP built")


if __name__ == "__main__" and "--sheets" in sys.argv:
    os.makedirs("/tmp/printsheets", exist_ok=True)
    for i in range(8): _sheet_img(f"/tmp/printsheets/s{i}.png", 40 + i)
