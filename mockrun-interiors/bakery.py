"""bakery.py (track S2, mock run 2026-12-19, Lisbon monk custard-tart story): INTERIOR sets SHOP / PAY and VAULT.

  python bakery.py SET OUT.blend      SET = SHOP | PAY | VAULT    (cloud: bpy 4.2 venv; PC: blender -b -P bakery.py -- SET OUT)

SHOP  = 1830s sugar-shop bakery by the river: whitewashed plaster over a blue-white azulejo dado, terracotta floor, beamed
        ceiling, counter + back shelves (sugar cones, jars, tart trays), work table (bowl, eggs, whisk, rolling pin, tins),
        brick dome oven (left wall) with live fire, window (right wall) with a sun beam, one hanging oil lamp.
        Env FX: flour motes in the window beam, steam off the trays and the oven mouth, heat shimmer at the oven mouth,
        fire + lamp flicker. Story props for close-ups: tray of tarts with BLACK SPOTS, tins, eggs, paddle.
        S19 extra: two big new ovens with hinged doors (collection S2_S19_new_ovens, door pivots S2_bigoven{1,2}_door_pv).
PAY   = SHOP in warm late-day light + the framed Lisbon poster (whole poster + border) on the back wall behind the counter.
VAULT = small locked recipe room: stone walls, strapped oak door with lock plate (pivot S2_vault_door_pv), shelf, small
        table, iron recipe box (lid pivot S2_ironbox_lid_pv, hasp), one lantern (warm pool, halo, motes rule 719).

Conventions for the build/light tracks:
  * motivated key lights end with _CHR (lightonchar_pass.py v2 picks the key per character from these), fill lights don't.
  * The camera-side (front) wall is camera-invisible but still bounces and shadows (S2_*_frontwall).
  * Floor top = z 0. Counter top z 0.95. Marks for characters: empties S2_MARK_* (feet position, +Y faces the back wall).
  * Suggested camera stations per shot: cameras S2_CAM_<shot>; the camera track owns the final moves.
  * Everything keyed on scene time (frames 1-3000 at 30 fps): any frame renders on its own.
Poster: POSTER env or default lead/poster/Lisbon, Portugal.png (1024x1536 shop file; the 4x file on the PC for 1440x2560).
"""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for extra in (os.environ.get("S_KIT", ""), os.path.join(HERE, "..", "occ")):
    if extra and os.path.isdir(extra): sys.path.append(extra)   # after ours: the S kit has its own mats.py
import s2mats as M
try:
    import envfx as FX
except Exception as e:      # the shared kit (track S, mockrun-sets/envfx.py) must be on the path
    raise SystemExit(f"envfx not found ({e}); set S_KIT to the mockrun-sets folder")

E = os.environ.get
POSTER = E("POSTER", "/mnt/project-files/mock-run-2026-12-19/lead/poster/Lisbon, Portugal.png")
FPS = 30
rng = random.Random(1834)


# ------------------------------------------------------------------ helpers
def coll(name, parent=None):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in (parent or bpy.context.scene.collection).children: (parent or bpy.context.scene.collection).children.link(c)
    return c

CUR = [None]

def _link(o):
    (CUR[0] or bpy.context.scene.collection).objects.link(o); return o

def box(name, loc, size, mat, bevel=0.01, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts); bm.to_mesh(me); bm.free()
    o = _link(bpy.data.objects.new(name, me)); o.location = loc; o.rotation_euler = rot
    me.materials.append(mat)
    if bevel:
        b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2; b.limit_method = "ANGLE"
    for p in me.polygons: p.use_smooth = False
    return o

def cyl(name, loc, r, d, mat, rot=(0, 0, 0), v=24, r2=None, bevel=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r if r2 is None else r2, depth=d)
    bm.to_mesh(me); bm.free(); o = _link(bpy.data.objects.new(name, me)); o.location = loc; o.rotation_euler = rot
    me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    if bevel:
        b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2; b.limit_method = "ANGLE"
    return o

def sphere(name, loc, r, mat, scale=(1, 1, 1), seg=24):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    bm.to_mesh(me); bm.free(); o = _link(bpy.data.objects.new(name, me)); o.location = loc; o.scale = scale
    me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    return o

def lathe(name, prof, loc, mat, seg=32):
    """surface of revolution around Z from [(r, z), ...] (bowls, jars, lamp glass)."""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); rings = []
    for r, z in prof:
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg): bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    bm.to_mesh(me); bm.free(); o = _link(bpy.data.objects.new(name, me)); o.location = loc; me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    sd = o.modifiers.new("sol", "SOLIDIFY"); sd.thickness = 0.004
    return o

def empty(name, loc, rot=(0, 0, 0), size=0.2, kind="PLAIN_AXES"):
    o = _link(bpy.data.objects.new(name, None)); o.location = loc; o.rotation_euler = rot; o.empty_display_size = size; o.empty_display_type = kind
    return o

def parent(child, par):
    bpy.context.view_layer.update()
    mw = child.matrix_world.copy(); child.parent = par; child.matrix_world = mw

def light(name, kind, loc, energy, rgb, size=0.1, rot=(0, 0, 0), spot=None, shadow_soft=None):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = rgb
    if kind in ("POINT", "SPOT"): ld.shadow_soft_size = size
    if kind == "AREA": ld.size = size
    if kind == "SUN": ld.angle = math.radians(shadow_soft or 2.0)
    if spot: ld.spot_size = math.radians(spot); ld.spot_blend = 0.6
    o = _link(bpy.data.objects.new(name, ld)); o.location = loc; o.rotation_euler = rot
    return o

def aim(o, target):
    d = Vector(target) - o.location; o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

def flicker(o, amount=0.15, speed=1.0, seed=0):
    """deterministic flicker on light energy: driver on scene frame (no keyframes, any frame renders alone)."""
    base = o.data.energy; o.data["base"] = base
    fc = o.data.driver_add("energy"); d = fc.driver; d.type = "SCRIPTED"
    d.expression = (f"base*(1+{amount}*(0.55*sin(frame*{0.37 * speed:.3f}+{seed})+0.3*sin(frame*{1.13 * speed:.3f}+{seed * 2})"
                    f"+0.15*sin(frame*{2.71 * speed:.3f}+{seed * 3})))")
    v = d.variables.new(); v.name = "base"; v.type = "SINGLE_PROP"; v.targets[0].id_type = "LIGHT"; v.targets[0].id = o.data; v.targets[0].data_path = '["base"]'

def cam(name, loc, target, lens=35.0, dof=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_width = 36.0; cd.sensor_fit = "AUTO"
    o = _link(bpy.data.objects.new(name, cd)); o.location = loc; aim(o, target)
    if dof:
        cd.dof.use_dof = True; cd.dof.focus_distance = (Vector(target) - Vector(loc)).length; cd.dof.aperture_fstop = dof
    return o

def cam_invisible(o):
    o.visible_camera = False


# ------------------------------------------------------------------ materials
def palette():
    return dict(
        plaster=M.plaster("S2_plaster", (.70, .62, .48), 0.22),
        plaster_warm=M.plaster("S2_plaster_warm", (.70, .56, .38), 0.16),
        azul=M.azulejo("S2_azulejo"),
        floor=M.tiles("S2_terracotta"),
        beam=M.wood("S2_beam", (.07, .035, .015), 0.25, "X", 0.75),
        oak=M.wood("S2_oak", (.13, .06, .025), 0.12, "X", 0.55),
        oak_y=M.wood("S2_oak_y", (.13, .06, .025), 0.12, "Y", 0.55),
        darkw=M.wood("S2_darkwood", (.06, .028, .012), 0.16, "X", 0.6),
        brick=M.brick("S2_brick", (.11, .03, .012), (.075, .022, .01), (.05, .042, .034), 0.0, 0.16),
        brick_soot=M.brick("S2_brick_soot", (.11, .03, .012), (.075, .022, .01), (.05, .042, .034), 0.7, 0.16),
        iron=M.metal("S2_iron", (.025, .024, .024), 0.55, 1.0, 0.25),
        brass=M.metal("S2_brass", (.55, .36, .10), 0.3, 1.0),
        tin=M.metal("S2_tin", (.30, .30, .31), 0.45, 1.0),
        copper=M.metal("S2_copper", (.55, .22, .10), 0.35, 1.0),
        burlap=M.cloth("S2_burlap", (.33, .24, .13)),
        linen=M.cloth("S2_linen", (.70, .66, .56), 200.0),
        sugar=M.simple("S2_sugarloaf", (.82, .80, .76), 0.8, var=0.04),
        bluepaper=M.simple("S2_bluepaper", (.03, .07, .25), 0.85),
        clay=M.simple("S2_clay", (.42, .16, .06), 0.7),
        glaze=M.simple("S2_glaze_jar", (.55, .40, .12), 0.25, coat=0.6),
        egg=M.simple("S2_egg", (.70, .52, .34), 0.55, var=0.05),
        dough=M.simple("S2_dough", (.86, .70, .45), 0.7),
        pastry=M.simple("S2_pastry", (.62, .33, .08), 0.6, var=0.18),
        flour=M.simple("S2_flour", (.58, .56, .52), 0.95, var=0.12),
        tart=M.tart_top("S2_tart_top", 0.35),
        fire=M.flame("S2_fire", (1.0, .40, .05), float(E("FIREEM", "1.4"))),
        lampflame=M.flame("S2_lampflame", (1.0, .62, .25), 2.5),
        ember=M.simple("S2_embers", (.05, .01, .0), 0.9, emit=6.0, emit_rgb=(1.0, .22, .02)),
        glass=M.glass("S2_glass"),
        windowglass=M.glass("S2_windowglass", (.92, .96, .95), 0.08),
        sky=M.simple("S2_window_sky", (.55, .70, .90), 1.0, emit=3.0, emit_rgb=(.75, .85, 1.0), var=0.02),
        cream=M.simple("S2_cream_bowl", (.80, .58, .14), 0.3),
        paper=M.simple("S2_recipe_paper", (.72, .64, .46), 0.9),
    )


# ------------------------------------------------------------------ props
def sugar_cone(loc, h=0.34, r=0.09, wrapped=True, P=None):
    o = cyl("S2_sugarcone", loc, r, h, P["sugar"], r2=0.012, v=20)
    o.location.z += h / 2
    if wrapped:
        w = cyl("S2_sugarcone_wrap", (loc[0], loc[1], loc[2] + h * 0.22), r * 1.04, h * 0.44, P["bluepaper"], r2=r * 0.6, v=20)
    return o

def jar(loc, h=0.24, r=0.08, P=None, mat=None):
    prof = [(0.001, 0), (r * .8, 0.002), (r, h * .15), (r * 1.02, h * .6), (r * .7, h * .85), (r * .55, h * .9), (r * .62, h)]
    o = lathe("S2_jar", prof, loc, mat or P["glaze"])
    cyl("S2_jar_cork", (loc[0], loc[1], loc[2] + h + 0.015), r * 0.55, 0.035, P["darkw"])
    return o

def tart(loc, P, burnt=True, name="S2_tart"):
    """one pastel: fluted crispy cup (pastry) + custard top with black spots."""
    cup = cyl(name + "_cup", (loc[0], loc[1], loc[2] + 0.015), 0.037, 0.03, P["pastry"], r2=0.028, v=16, bevel=0.004)
    top = cyl(name + "_top", (loc[0], loc[1], loc[2] + 0.031), 0.031, 0.004, P["tart"] if burnt else P["cream"], v=16)
    sd = top.modifiers.new("sub", "SUBSURF"); sd.levels = 1
    parent(top, cup); return cup

def tray(name, loc, P, n=(4, 3), burnt=True, rot=0.0, steam=True, cam=None):
    t = box(name, loc, (0.46, 0.34, 0.02), P["tin"], 0.004, rot=(0, 0, rot))
    for i in range(4):   # rim
        a = i * math.pi / 2; dx, dy = (0.23, 0) if i % 2 == 0 else (0, 0.17)
        r_ = box(name + "_rim", (loc[0] + (dx if i < 2 else -dx), loc[1] + (dy if i < 2 else -dy), loc[2] + 0.015),
                 (0.004, 0.34, 0.03) if i % 2 == 0 else (0.46, 0.004, 0.03), P["tin"], 0)
        parent(r_, t)
    for ix in range(n[0]):
        for iy in range(n[1]):
            x = loc[0] + (ix - (n[0] - 1) / 2) * 0.10; y = loc[1] + (iy - (n[1] - 1) / 2) * 0.10
            parent(tart((x, y, loc[2] + 0.01), P, burnt, name=f"{name}_tart"), t)
    t.rotation_euler.z = rot
    if steam:
        FX.steam(name + "_steam", (loc[0], loc[1], loc[2] + 0.06), height=0.5, rate=0.45, count=10, spread=0.12, r0=0.04, r1=0.18,
                 drift=(0.02, 0.01), seed=hash(name) % 97, coll=CUR[0], alpha=0.30, cam=cam)
    return t

def tins(loc, P, n=(4, 2), filled=False):
    for ix in range(n[0]):
        for iy in range(n[1]):
            x = loc[0] + ix * 0.085; y = loc[1] + iy * 0.085
            lathe("S2_tin_cup", [(0.028, 0), (0.038, 0.032), (0.040, 0.034)], (x, y, loc[2]), P["tin"], 20)
            if filled:   # dough pressed up to the rim with a thumb dimple, reads as filled from above and the side
                cyl("S2_tin_dough", (x, y, loc[2] + 0.018), 0.036, 0.034, P["dough"], r2=0.026, v=16)
                sphere("S2_tin_dough_top", (x, y, loc[2] + 0.034), 0.034, P["dough"], (1, 1, 0.22), 16)

def bowl(loc, P, r=0.15, mat=None, fill=None):
    lathe("S2_bowl", [(0.06, 0), (r * .8, r * .25), (r, r * .65), (r * 1.03, r * .68)], loc, mat or P["clay"], 32)
    if fill: cyl("S2_bowl_fill", (loc[0], loc[1], loc[2] + r * .5), r * .92, 0.01, fill, v=32)

def egg(loc, P, rz=0.0):
    return sphere("S2_egg", loc, 0.026, P["egg"], (1, 1, 1.28), 16)

def whisk(loc, P, rot=(0, 1.2, 0.4)):
    h = cyl("S2_whisk_handle", loc, 0.012, 0.13, P["oak"], rot=rot)
    for i in range(8):
        a = i * math.pi / 8
        w = lathe("S2_whisk_wire", [(0.002, 0), (0.025, 0.05), (0.03, 0.09), (0.015, 0.13), (0.001, 0.14)], (0, 0, 0), P["tin"], 8)
        w.scale = (1, 0.06, 1); w.rotation_euler = (0, 0, a); parent(w, h); w.location = (0, 0, 0.06)
    return h

def sack(loc, P, h=0.55, r=0.24, rz=0.0, flour=True):
    s = sphere("S2_sack", (loc[0], loc[1], loc[2] + h * 0.45), r, P["burlap"], (1.0, 0.8, h / (2 * r) * 1.05), 20)
    s.rotation_euler.z = rz
    d = s.modifiers.new("disp", "DISPLACE"); tx = bpy.data.textures.get("S2_sack_tex") or bpy.data.textures.new("S2_sack_tex", "CLOUDS")
    tx.noise_scale = 0.18; d.texture = tx; d.strength = 0.05
    cyl("S2_sack_neck", (loc[0], loc[1], loc[2] + h * 0.92), r * 0.35, 0.1, P["burlap"], r2=r * 0.5, v=12)
    if flour: cyl("S2_sack_flour", (loc[0], loc[1], loc[2] + h * 0.98), r * 0.32, 0.02, P["flour"], v=12)
    return s

def barrel(loc, P, h=0.75, r=0.27):
    """Poly Haven Barrel_01 (CC0) when the cache has it, else an own lathe barrel."""
    g = os.path.join(M.PH, "model", "Barrel_01_1k", "Barrel_01_1k.gltf") if M.PH else ""
    if g and os.path.exists(g) and M.SCAN and E("S2_PHBARREL") == "1":   # off: Barrel_01 is a modern red oil drum (owner-visible, wrong for 1830s)
        before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g); new = [o for o in bpy.data.objects if o not in before]
        root = empty("S2_ph_barrel", loc, size=0.2); top = [o for o in new if o.parent is None]
        for o in new:
            for c in o.users_collection: c.objects.unlink(o)
            CUR[0].objects.link(o)
        bpy.context.view_layer.update()
        zs = [(o.matrix_world @ Vector(c)).z for o in new if o.type == "MESH" for c in o.bound_box]
        s = h / max(max(zs) - min(zs), 1e-3)
        for o in top: o.parent = root
        root.scale = (s, s, s); root.rotation_euler.z = rng.uniform(0, 6.28)
        return root
    return _barrel_own(loc, P, h, r)

def _barrel_own(loc, P, h=0.75, r=0.27):
    prof = [(r * .86, 0), (r * .97, h * .25), (r, h * .5), (r * .97, h * .75), (r * .86, h)]
    b = lathe("S2_barrel", prof, loc, P["oak_y"], 28); b.modifiers["sol"].thickness = 0.02
    cyl("S2_barrel_lid", (loc[0], loc[1], loc[2] + h - 0.02), r * .85, 0.02, P["oak"], v=28)
    for z in (0.12, 0.88):
        lathe("S2_barrel_hoop", [(r * (0.9 if z < .5 or z > .5 else 1) + 0.004, h * z - 0.02), (r * (0.94 if z < .5 else 0.94) + 0.004, h * z + 0.02)],
              loc, P["iron"], 28)
    return b

def oil_lamp(name, loc, P, chain=0.6):
    """hanging brass oil lamp: chain, reservoir, glass chimney, flame + _CHR key light with flicker."""
    root = empty(name, loc, size=0.1)
    ch = cyl(name + "_chain", (loc[0], loc[1], loc[2] + chain / 2), 0.006, chain, P["iron"], v=6); parent(ch, root)
    res = lathe(name + "_body", [(0.01, -0.08), (0.07, -0.06), (0.09, -0.02), (0.06, 0.0), (0.03, 0.01)], loc, P["brass"]); parent(res, root)
    gl = lathe(name + "_chimney", [(0.03, 0.01), (0.05, 0.06), (0.045, 0.12), (0.025, 0.2)], loc, P["glass"]); parent(gl, root)
    fl = sphere(name + "_flame", (loc[0], loc[1], loc[2] + 0.06), 0.012, P["lampflame"], (1, 1, 2.6), 12); parent(fl, root)
    fl.visible_shadow = False
    L = light(name + "_CHR", "POINT", (loc[0], loc[1], loc[2] + 0.06), 60.0, (1.0, .70, .38), size=0.04); parent(L, root)
    flicker(L, 0.12, 1.0, 3)
    return root, L

def lantern(name, loc, P, energy=55.0):
    """small iron + glass lantern with candle; key light _CHR + flicker; the halo comes from the beam volume."""
    root = empty(name, loc, size=0.1)
    for z, rr in ((0.0, 0.07), (0.24, 0.07)):
        parent(cyl(name + "_ring", (loc[0], loc[1], loc[2] + z), rr, 0.02, P["iron"], v=6), root)
    for i in range(6):
        a = i * math.pi / 3
        parent(cyl(name + "_bar", (loc[0] + 0.066 * math.cos(a), loc[1] + 0.066 * math.sin(a), loc[2] + 0.12), 0.005, 0.24, P["iron"], v=6), root)
    parent(cyl(name + "_glass", (loc[0], loc[1], loc[2] + 0.12), 0.062, 0.22, P["glass"], v=6), root)
    parent(cyl(name + "_roof", (loc[0], loc[1], loc[2] + 0.29), 0.085, 0.09, P["iron"], r2=0.01, v=6), root)
    parent(lathe(name + "_hook", [(0.02, 0.33), (0.025, 0.36), (0.02, 0.39)], loc, P["iron"], 8), root)
    parent(cyl(name + "_candle", (loc[0], loc[1], loc[2] + 0.06), 0.018, 0.09, P["sugar"], v=12), root)
    fl = sphere(name + "_flame", (loc[0], loc[1], loc[2] + 0.125), 0.010, P["lampflame"], (1, 1, 2.4), 12); parent(fl, root); fl.visible_shadow = False
    L = light(name + "_CHR", "POINT", (loc[0], loc[1], loc[2] + 0.13), energy, (1.0, .66, .32), size=0.03); parent(L, root)
    flicker(L, 0.14, 1.2, 7)
    return root, L

def dome_oven(name, loc, P, facing=0.0, r=0.95, fire=True, cam=None):
    """brick dome oven on a plastered base; brick front face with an arched mouth facing +X (turned by `facing`),
    sooty cavity with embers + licking flames, fire key light (_CHR), heat shimmer card and a smoke wisp at the mouth."""
    root = empty(name, loc, size=0.3); root.rotation_euler.z = facing
    def add(o, l):
        parent(o, root); o.location = l; return o
    add(box(name + "_base", (0, 0, 0), (r * 2.1, r * 2.1, 0.9), P["plaster_warm"], 0.03), (0, 0, 0.45))
    add(sphere(name + "_dome", (0, 0, 0), r, P["brick_soot"], (1, 1, 0.75), 32), (-0.1, 0, 0.9))
    face = add(box(name + "_face", (0, 0, 0), (0.22, r * 1.7, 0.95), P["brick_soot"], 0.01), (r * 0.78, 0, 1.36))
    cutters = []
    c1 = add(cyl(name + "_cut_arch", (0, 0, 0), 0.3, 0.6, P["iron"], rot=(0, math.pi / 2, 0), v=32), (r * 0.78, 0, 1.12))
    c2 = add(box(name + "_cut_low", (0, 0, 0), (0.6, 0.6, 0.24), P["iron"], 0), (r * 0.78, 0, 1.0))
    dome = bpy.data.objects[name + "_dome"]
    # the dome is solid to the boolean: its cutters run right through it (a short one would leave a brick cap inside)
    d1 = add(cyl(name + "_cut_arch_long", (0, 0, 0), 0.3, 2.6, P["iron"], rot=(0, math.pi / 2, 0), v=32), (-0.2, 0, 1.12))
    d2 = add(box(name + "_cut_low_long", (0, 0, 0), (2.6, 0.6, 0.24), P["iron"], 0), (-0.2, 0, 1.0))
    for c, tgt in ((c1, face), (c2, face), (d1, dome), (d2, dome)):
        c.hide_render = True; c.display_type = "WIRE"
        bo = tgt.modifiers.new(c.name, "BOOLEAN"); bo.object = c; bo.operation = "DIFFERENCE"
    face.modifiers.move(face.modifiers.find("bv"), len(face.modifiers) - 1)
    # brick arch ring round the mouth (hides the face/dome boolean seam)
    ring = add(cyl(name + "_archring", (0, 0, 0), 0.37, 0.07, P["brick"], rot=(0, math.pi / 2, 0), v=32), (r * 0.9, 0, 1.12))
    rc1 = add(cyl(name + "_ringcut", (0, 0, 0), 0.3, 0.3, P["iron"], rot=(0, math.pi / 2, 0), v=32), (r * 0.9, 0, 1.12))
    rc2 = add(box(name + "_ringcut_low", (0, 0, 0), (0.3, 0.9, 0.4), P["iron"], 0), (r * 0.9, 0, 0.92))
    for c in (rc1, rc2):
        c.hide_render = True; c.display_type = "WIRE"; bo = ring.modifiers.new(c.name, "BOOLEAN"); bo.object = c; bo.operation = "DIFFERENCE"
    soot = M.simple(name + "_soot", (.012, .009, .008), 0.95, var=0.25)
    cav = add(box(name + "_cavity", (0, 0, 0), (0.9, 0.62, 0.5), soot, 0), (r * 0.25, 0, 1.12))
    bm = bmesh.new(); bm.from_mesh(cav.data)   # open the front (+X) so we look INTO the sooty chamber
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.x > 0.9], context="FACES"); bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    bm.to_mesh(cav.data); bm.free()
    add(box(name + "_hearth", (0, 0, 0), (1.0, 0.7, 0.06), M.brick(name + "_hearthbrick", (.10, .04, .02), (.07, .03, .015), (.05, .04, .03), 0.0, 0.18), 0.005), (r * 0.3, 0, 0.9))
    add(box(name + "_sill", (0, 0, 0), (0.35, 0.8, 0.07), P["brick"], 0.01), (r * 0.98, 0, 0.9))
    lights = []
    if fire:
        add(sphere(name + "_embers", (0, 0, 0), 0.28, P["ember"], (1.0, 0.9, 0.18), 16), (r * 0.15, 0, 0.95))
        for i in range(6):
            f = add(sphere(name + "_flame", (0, 0, 0), 0.08 + 0.025 * (i % 2), P["fire"], (1, 1, 2.4), 12),
                    (r * (0.05 + 0.06 * i), (i - 2.5) * 0.08, 1.05))
            f.visible_shadow = False
            fc = f.driver_add("scale", 2); fc.driver.expression = f"{2.0 + 0.4 * (i % 3):.2f}*(1+0.25*sin(frame*{0.5 + 0.13 * i:.2f}+{i}))"
        Lf = add(light(name + "_fire_CHR", "POINT", (0, 0, 0), float(E("FIREW", "260")), (1.0, .38, .08), size=0.15), (r * 1.02, 0, 1.08))
        flicker(Lf, 0.2, 1.6, 11); lights.append(Lf)
        Li = add(light(name + "_fire_in", "POINT", (0, 0, 0), 6.0, (1.0, .35, .06), size=0.2), (r * 0.1, 0, 1.3))
        flicker(Li, 0.25, 1.9, 5)
        # heat shimmer: thin refractive card above the mouth with an animated 4D-noise normal
        sh = add(box(name + "_shimmer", (0, 0, 0), (0.002, 0.55, 0.7), M.glass(name + "_shimmer_glass", (1, 1, 1), 0.0, 1.03), 0), (r * 0.95 + 0.06, 0, 1.6))
        sh.visible_shadow = False
        m = sh.data.materials[0]; N, Lk = m.node_tree.nodes, m.node_tree.links
        nz = N.new("ShaderNodeTexNoise"); nz.noise_dimensions = "4D"; nz.inputs["Scale"].default_value = 9.0
        fc = nz.inputs["W"].driver_add("default_value"); fc.driver.expression = "frame/9.0"
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; Lk.new(nz.outputs["Fac"], bp.inputs["Height"])
        Lk.new(bp.outputs[0], N["Principled BSDF"].inputs["Normal"])
        sm = FX.steam(name + "_smoke", (0, 0, 0), height=0.9, rate=0.30, count=6, spread=0.06, r0=0.04, r1=0.2, drift=(0.0, 0.0),
                      seed=13, coll=CUR[0], rgb=(.50, .48, .46), alpha=0.10, cam=cam)
        add(sm, (r * 0.98, 0, 1.5))
    return root, lights

def attach(child, par, loc):
    """parent with an identity parent-inverse so `loc` (and the parent's rotation) apply in the parent's space."""
    child.parent = par; child.matrix_parent_inverse.identity(); child.location = loc; return child

def big_oven(name, loc, P, rz=0.0):
    """S19 'Big ones. Hot ones.': square brick oven on iron wheels, iron door on a hinge pivot (animate rotation Z of *_door_pv).
    Local +X = front (door). All parts attached in the root's space, so turning the root turns the whole oven."""
    root = empty(name, loc, size=0.3); root.rotation_euler.z = rz
    attach(box(name + "_body", (0, 0, 0), (1.2, 1.0, 1.3), P["brick"], 0.03), root, (0, 0, 0.85))
    attach(box(name + "_top", (0, 0, 0), (1.3, 1.1, 0.08), P["iron"], 0.01), root, (0, 0, 1.54))
    attach(cyl(name + "_flue", (0, 0, 0), 0.09, 1.2, P["iron"], v=16), root, (-0.3, 0.2, 2.15))
    for sx in (-0.5, 0.5):
        for sy in (-0.4, 0.4):
            attach(cyl(name + "_wheel", (0, 0, 0), 0.14, 0.05, P["iron"], rot=(math.pi / 2, 0, 0), v=16), root, (sx, sy, 0.14))
    attach(box(name + "_doorframe", (0, 0, 0), (0.04, 0.62, 0.5), P["iron"], 0.008), root, (0.6, 0, 0.95))
    attach(box(name + "_mouthglow", (0, 0, 0), (0.01, 0.5, 0.4), P["ember"], 0), root, (0.585, 0, 0.95))
    pv = attach(empty(name + "_door_pv", (0, 0, 0), size=0.1), root, (0.63, -0.31, 0.95))
    door = attach(box(name + "_door", (0, 0, 0), (0.035, 0.6, 0.48), P["iron"], 0.006), pv, (0, 0.31, 0))
    attach(cyl(name + "_handle", (0, 0, 0), 0.015, 0.14, P["brass"], v=10), door, (0.03, 0.22, 0))
    # named *_CHR_S19 so lightonchar ignores it while the collection is hidden; the S19 shot renames it to *_fire_CHR
    # fire light only escapes when the door is open: energy follows the door pivot's opening angle (closed = 0,
    # no warm glow painted on a closed iron door); a closed door shows only a thin ember line at its seams.
    Lf = attach(light(name + "_fire_CHR_S19", "POINT", (0, 0, 0), float(E("BIGOVENW", "120")), (1.0, .40, .08), size=0.2), root, (0.75, 0, 0.95))
    flicker(Lf, 0.2, 1.4, 17)
    d = Lf.data.animation_data.drivers[0].driver
    v = d.variables.new(); v.name = "door"; v.type = "TRANSFORMS"; v.targets[0].id = pv
    v.targets[0].transform_type = "ROT_Z"; v.targets[0].transform_space = "LOCAL_SPACE"
    d.expression = "min(1.0, abs(door)/0.6)*(" + d.expression + ")"
    seam = M.simple(name + "_seam", (.05, .01, .0), 0.9, emit=float(E("SEAMEM", "2.0")), emit_rgb=(1.0, .30, .04))
    for dy, dz, sz in ((0, 0.245, (0.006, 0.6, 0.006)), (0, -0.245, (0.006, 0.6, 0.006)), (0.305, 0, (0.006, 0.006, 0.48)), (-0.305, 0, (0.006, 0.006, 0.48))):
        attach(box(name + "_seamglow", (0, 0, 0), sz, seam, 0), root, (0.622, dy, 0.95 + dz))
    return root


# ------------------------------------------------------------------ sets
def fx_face():
    """S2_FX_FACE: empty that copies the shot camera's rotation; steam/smoke cards face it. Per shot: set the
    'follow_cam' constraint target to that shot's camera (one line), cards then always face the lens."""
    o = empty("S2_FX_FACE", (0, 0, 0), size=0.1); c = o.constraints.new("COPY_ROTATION"); c.name = "follow_cam"
    return o


def world(rgb=(.45, .55, .70), strength=0.25):
    bpy.context.scene.view_settings.exposure = float(E("EXPO", "0.25" if bpy.context.scene.get("s2_late") is None else "-0.25"))
    w = bpy.data.worlds.new("S2_world"); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (*rgb, 1); bg.inputs[1].default_value = strength

def render_settings(pct=100):
    sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = int(E("SPP", "64")); sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = int(E("RW", "1440")), int(E("RH", "2560")); sc.render.resolution_percentage = pct
    sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, 300
    sc.cycles.max_bounces = 6; sc.cycles.transparent_max_bounces = 48; sc.cycles.volume_bounces = 1
    sc.cycles.volume_step_rate = 4.0
    sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5
    sc.view_settings.view_transform = "AgX"
    try: sc.view_settings.look = E("LOOK", "AgX - Punchy")
    except Exception: pass
    sc.cycles.use_animated_seed = False

def grade(sat=None, lift=None):
    """Rick interior band (astra/rick_interiors.json): lifted blacks (luma p10 >= ~15) and saturation <= ~0.66.
    Compositor: saturation, then lift (ColorBalance LGG). Measured with interiorband.py."""
    sc = bpy.context.scene; sc.use_nodes = True; nt = sc.node_tree; N, L = nt.nodes, nt.links
    for n in list(N): N.remove(n)
    rl = N.new("CompositorNodeRLayers"); comp = N.new("CompositorNodeComposite")
    hs = N.new("CompositorNodeHueSat"); hs.inputs["Saturation"].default_value = float(E("S2_SAT", str(sat if sat is not None else 0.78)))
    cb = N.new("CompositorNodeColorBalance"); cb.correction_method = "LIFT_GAMMA_GAIN"
    lv = float(E("S2_LIFT", str(lift if lift is not None else 1.06)))
    cb.lift = (lv - 0.015, lv, lv + 0.04)   # cool lifted shadows vs warm lights (Rick lit-minus-shadow b* median +11)
    L.new(rl.outputs["Image"], hs.inputs["Image"]); L.new(hs.outputs["Image"], cb.inputs["Image"]); L.new(cb.outputs["Image"], comp.inputs["Image"])

def room(tag, W, D, H, P, wall_mat, dado_mat=None, dado_h=1.05, floor_mat=None, ceiling=True, front_y=0.0):
    """walls around x in [-W/2, W/2], y in [front_y, front_y + D]. Front wall (y = front_y) camera-invisible."""
    y0, y1 = front_y, front_y + D; x0, x1 = -W / 2, W / 2; t = 0.2
    box(f"S2_{tag}_floor", (0, (y0 + y1) / 2, -0.05), (W + 0.4, D + 0.4, 0.1), floor_mat or P["floor"], 0)
    walls = {
        "back": ((0, y1 + t / 2, H / 2), (W + 2 * t, t, H)),
        "left": ((x0 - t / 2, (y0 + y1) / 2, H / 2), (t, D, H)),
        "right": ((x1 + t / 2, (y0 + y1) / 2, H / 2), (t, D, H)),
        "front": ((0, y0 - t / 2, H / 2), (W + 2 * t, t, H)),
    }
    out = {}
    for k, (loc, size) in walls.items():
        o = box(f"S2_{tag}_{k}wall", loc, size, wall_mat, 0); out[k] = o
        if k == "front": cam_invisible(o)
        if dado_mat and k != "front":
            inset = 0.012
            if k == "back": d = box(f"S2_{tag}_dado_back", (0, y1 - inset / 2, dado_h / 2), (W, inset, dado_h), dado_mat, 0)
            elif k == "left": d = box(f"S2_{tag}_dado_left", (x0 + inset / 2, (y0 + y1) / 2, dado_h / 2), (inset, D, dado_h), dado_mat, 0)
            else: d = box(f"S2_{tag}_dado_right", (x1 - inset / 2, (y0 + y1) / 2, dado_h / 2), (inset, D, dado_h), dado_mat, 0)
            # wooden cap rail on the dado
            if k == "back": box(f"S2_{tag}_rail", (0, y1 - 0.025, dado_h), (W, 0.05, 0.05), P["darkw"], 0.008)
            elif k == "left": box(f"S2_{tag}_rail", (x0 + 0.025, (y0 + y1) / 2, dado_h), (0.05, D, 0.05), P["darkw"], 0.008)
            else: box(f"S2_{tag}_rail", (x1 - 0.025, (y0 + y1) / 2, dado_h), (0.05, D, 0.05), P["darkw"], 0.008)
    if ceiling:
        c = box(f"S2_{tag}_ceiling", (0, (y0 + y1) / 2, H + 0.05), (W + 0.4, D + 0.4, 0.1), P["oak_y"], 0)
        n = int(W / 0.9)
        for i in range(n + 1):
            box(f"S2_{tag}_beam", (x0 + i * W / n, (y0 + y1) / 2, H - 0.09), (0.16, D, 0.18), P["beam"], 0.015)
    # skirting
    box(f"S2_{tag}_skirt_back", (0, y1 - 0.02, 0.06), (W, 0.04, 0.12), P["darkw"], 0.006)
    return out

def window(tag, x_wall, yc, zc, w, h, P, sun_dir_from, sun_energy, sun_rgb, beam=True, motes=True, side=1):
    """window in a side wall (x = x_wall), cut with a boolean; frame, mullions, sill, sky card outside, sun _CHR + beam + motes."""
    wall = bpy.data.objects[f"S2_{tag}_{'right' if side > 0 else 'left'}wall"]
    cut = box(f"S2_{tag}_wincut", (x_wall + side * 0.1, yc, zc), (0.6, w, h), P["iron"], 0); cut.hide_render = True; cut.display_type = "WIRE"
    bo = wall.modifiers.new("win", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"
    for dado in (f"S2_{tag}_dado_right", f"S2_{tag}_dado_left"):
        if dado in bpy.data.objects and zc - h / 2 < 1.05:
            b2 = bpy.data.objects[dado].modifiers.new("win", "BOOLEAN"); b2.object = cut; b2.operation = "DIFFERENCE"
    fx = x_wall + side * 0.06
    for dz in (-h / 2, h / 2): box(f"S2_{tag}_winframe_h", (fx, yc, zc + dz), (0.12, w + 0.12, 0.06), P["oak"], 0.006)
    for dy in (-w / 2, w / 2): box(f"S2_{tag}_winframe_v", (fx, yc + dy, zc), (0.12, 0.06, h), P["oak"], 0.006)
    box(f"S2_{tag}_mullion_v", (fx, yc, zc), (0.05, 0.04, h), P["oak"], 0.004)
    for k in (1, 2): box(f"S2_{tag}_mullion_h", (fx, yc, zc - h / 2 + k * h / 3), (0.05, w, 0.035), P["oak"], 0.004)
    gl = box(f"S2_{tag}_winglass", (fx, yc, zc), (0.006, w, h), P["windowglass"], 0); gl.visible_shadow = False
    box(f"S2_{tag}_sill", (x_wall - side * 0.06, yc, zc - h / 2 - 0.03), (0.22, w + 0.2, 0.06), P["plaster"], 0.01)
    sky = box(f"S2_{tag}_skycard", (x_wall + side * 2.5, yc, zc + 0.3), (0.02, w * 4, h * 3), P["sky"], 0); sky.visible_shadow = False
    # facade across the street seen through the window (warm plaster, gives depth); casts no shadow so the sun enters
    fa = box(f"S2_{tag}_oppfacade", (x_wall + side * 2.4, yc, zc - 0.6), (0.1, w * 4, h * 1.4), P["plaster_warm"], 0); fa.visible_shadow = False
    # sun: a sun lamp, plus a spot at the window for a controllable beam
    dv = Vector(sun_dir_from).normalized()     # direction the sunlight travels
    sun = light(f"S2_{tag}_window_sun_CHR", "SUN", (x_wall + side * 3, yc, zc + 2), sun_energy, sun_rgb, shadow_soft=1.2)
    sun.rotation_euler = dv.to_track_quat("-Z", "Y").to_euler()
    fill = light(f"S2_{tag}_window_fill", "AREA", (x_wall - side * 0.15, yc, zc), 60.0, (0.80, 0.88, 1.0), size=max(w, h))
    fill.rotation_euler = (0, -side * math.pi / 2, 0)
    if beam:
        src = Vector((x_wall, yc, zc)) - dv * 1.4
        sp = light(f"S2_{tag}_beam_spot", "SPOT", src, float(E("BEAMW", "1800")), sun_rgb, size=0.05, spot=30)
        sp.rotation_euler = dv.to_track_quat("-Z", "Y").to_euler()
        bpy.context.view_layer.update()
        bm_ = FX.light_beam(f"S2_{tag}_sunbeam", sp, length=5.0, radius=1.0, density=float(E("BEAMDEN", "0.25")), coll=CUR[0])
    if motes:
        # motes only along the lit shaft (rule 719: only the lit ones read)
        a = Vector((x_wall, yc, zc)); b = a + dv * 3.2
        lo = Vector((min(a.x, b.x), min(a.y, b.y), min(a.z, b.z))) - Vector((0.3, 0.6, 0.5)); hi = Vector((max(a.x, b.x), max(a.y, b.y), max(a.z, b.z))) + Vector((0.0, 0.6, 0.6))
        FX.motes(f"S2_{tag}_flourmotes", tuple(lo), tuple(hi), count=int(E("MOTES", "700")), size=0.0022,
                 vel=(0.008, 0.0, 0.004), turb=0.05, seed=19, coll=CUR[0], rgb=(1.0, 0.96, 0.88), emit=0.0)
    return sun


def build_shop(variant="SHOP"):
    C = coll(f"S2_SET_{variant}"); CUR[0] = C
    P = palette(); world((.50, .58, .70), 0.12)
    W, D, H = 7.0, 6.0, 3.4
    room(variant, W, D, H, P, P["plaster"], P["azul"])
    late = variant == "PAY"
    if late: bpy.context.scene.view_settings.exposure = float(E("EXPO", "-0.25"))
    sun_rgb = (1.0, .78, .52) if late else (1.0, .92, .80)
    sun_dir = (-1.0, 0.62, -0.22) if late else (-1.0, 0.30, -0.62)   # direction the light travels (from right window inward, down)
    window(variant, W / 2, 3.2, 1.8, 1.3, 1.5, P, sun_dir, float(E("SUNW", "7.0" if late else "9.0")), sun_rgb)
    cam_hint = fx_face()
    # --- back wall: counter + shelves
    cy = 4.6
    box("S2_counter_body", (0, cy, 0.46), (3.6, 0.62, 0.92), P["oak"], 0.012)
    for i in range(6):   # front panels
        box("S2_counter_panel", (-1.5 + i * 0.6, cy - 0.315, 0.46), (0.5, 0.02, 0.7), P["darkw"], 0.006)
    box("S2_counter_top", (0, cy, 0.935), (3.8, 0.72, 0.05), P["darkw"], 0.01)
    for side in (-1, 1):   # shelf runs either side of the poster spot
        xs = side * 2.0
        for z in (1.35, 1.85, 2.35):
            box("S2_shelf", (xs, 5.85, z), (1.5, 0.3, 0.035), P["oak"], 0.006)
            for k in range(5 if z < 2.3 else 4):
                x = xs - 0.6 + k * 0.3 + rng.uniform(-.03, .03)
                if z == 2.35: sugar_cone((x, 5.86, z + 0.02), P=P)
                elif z == 1.85: jar((x, 5.86, z + 0.018), h=rng.uniform(.18, .27), P=P, mat=P["glaze"] if k % 2 else P["clay"])
                else: bowl((x, 5.86, z + 0.02), P, r=0.09) if k % 2 else jar((x, 5.86, z + 0.018), h=.16, r=.06, P=P, mat=P["copper"])
        for z in (1.2, 2.5): box("S2_shelf_bracket", (xs - 0.7, 5.88, z + 0.4), (0.04, 0.26, 1.6), P["darkw"], 0.004)
    # centre: poster (PAY) or a tiled saint-panel-free plain azulejo panel + bread board (SHOP)
    if late:
        poster(P, (0, 5.985, 2.05), 0.82)
    else:
        cyl("S2_pan_rail", (0, 5.9, 2.45), 0.015, 1.0, P["iron"], rot=(0, math.pi / 2, 0), v=8)
        for i, r_ in enumerate((0.13, 0.17, 0.11, 0.15)):
            x = -0.36 + i * 0.24
            cyl("S2_pan_hook", (x, 5.9, 2.38), 0.004, 0.14, P["iron"], v=6)
            pn = lathe("S2_copperpan", [(0.001, 0), (r_ * .9, 0.0), (r_, 0.06)], (x, 5.92, 2.31 - r_), P["copper"], 28)
            pn.rotation_euler = (math.pi / 2, 0, 0)
        for i in range(3): sugar_cone((-0.25 + i * 0.25, 5.86, 1.38), P=P)
        box("S2_centre_shelf", (0, 5.85, 1.35), (0.9, 0.3, 0.035), P["oak"], 0.006)
    # counter-top dressing (S21 monk at the counter lifts a tart to the window light)
    tray("S2_counter_tray", (0.6, cy - 0.05, 0.97), P, (4, 3), True, 0.05, True, cam_hint)
    jar((-1.2, cy + 0.1, 0.96), h=0.3, r=0.1, P=P)
    box("S2_ledger", (-0.6, cy + 0.05, 0.97), (0.32, 0.24, 0.03), P["darkw"], 0.004)
    box("S2_scale_base", (1.45, cy, 0.99), (0.3, 0.2, 0.06), P["brass"], 0.005)
    cyl("S2_scale_post", (1.45, cy, 1.18), 0.015, 0.34, P["brass"])
    for sx in (-0.13, 0.13): lathe("S2_scale_pan", [(0.001, 0), (0.08, 0.03)], (1.45 + sx, cy, 1.2), P["brass"])
    # --- work table (S10: eggs, bowl, whisk, tins, flour)
    tx, ty = -0.9, 2.3
    box("S2_table_top", (tx, ty, 0.88), (1.6, 0.85, 0.06), P["oak"], 0.01)
    for sx in (-0.72, 0.72):
        for sy in (-0.35, 0.35): box("S2_table_leg", (tx + sx, ty + sy, 0.43), (0.08, 0.08, 0.86), P["darkw"], 0.006)
    fl = cyl("S2_table_flour", (tx - 0.25, ty + 0.12, 0.912), 0.12, 0.002, P["flour"], v=20); fl.scale = (1.4, 0.8, 1)
    bowl((tx + 0.05, ty + 0.12, 0.91), P, 0.15, P["clay"], P["cream"])
    for i in range(5): egg((tx + 0.35 + i * 0.06, ty + 0.25 + (i % 2) * 0.03, 0.94), P)
    bowl((tx + 0.45, ty + 0.28, 0.91), P, 0.08, P["linen"])
    whisk((tx + 0.25, ty - 0.05, 0.93), P)
    cyl("S2_rollingpin", (tx - 0.35, ty - 0.22, 0.94), 0.03, 0.42, P["oak"], rot=(0, math.pi / 2, 0.2), v=16)
    tins((tx - 0.62, ty - 0.05, 0.91), P, (4, 2), True)
    tins((tx + 0.2, ty - 0.32, 0.91), P, (3, 1), False)
    empty("S2_MARK_monk_table", (tx, ty - 0.75, 0), size=0.3, kind="SINGLE_ARROW")
    empty("S2_MARK_counter_server", (0.0, cy + 0.6, 0), (0, 0, math.pi), size=0.3, kind="SINGLE_ARROW")
    empty("S2_MARK_counter_customer", (0.3, cy - 0.85, 0), size=0.3, kind="SINGLE_ARROW")
    # --- oven (left wall), paddle, wood pile
    oven, olights = dome_oven("S2_oven", (-W / 2 + 0.95, 3.0, 0), P, 0.0, 0.95, True, cam_hint)
    cyl("S2_paddle_handle", (-2.25, 1.55, 1.0), 0.018, 1.9, P["oak"], rot=(0.0, -0.35, 0.0), v=10)
    box("S2_paddle_blade", (-2.57, 1.55, 0.14), (0.04, 0.32, 0.36), P["oak"], 0.01, rot=(0, -0.35, 0))
    for i in range(9):
        cyl("S2_log", (-3.1 + (i % 3) * 0.02, 1.2 + (i % 3) * 0.13, 0.07 + (i // 3) * 0.12), 0.06, 0.5, P["beam"], rot=(0, math.pi / 2, 0), v=10)
    tray("S2_oven_tray", (-2.25, 3.0, 0.945), P, (4, 3), True, 0.0, False, cam_hint)   # S11: tray inside the oven, pulled out with the paddle
    tray("S2_cool_tray", (-1.55, 1.85, 0.905), P, (4, 3), True, 0.3, True, cam_hint)    # cooling tray beside the oven (steam)
    box("S2_cool_stand", (-1.55, 1.85, 0.44), (0.6, 0.45, 0.88), P["darkw"], 0.008)
    empty("S2_MARK_monk_oven", (-1.55, 2.3, 0), (0, 0, math.pi / 2 + 0.6), size=0.3, kind="SINGLE_ARROW")
    # --- sacks + barrels (right, below the window) and door to the street (front-right)
    for i, (x, y) in enumerate(((2.8, 0.9), (3.05, 1.35), (2.55, 1.4), (3.0, 1.85))): sack((x, y, 0), P, rz=i * 0.7)
    barrel((2.9, 3.9, 0), P); barrel((2.4, 4.05, 0), P, h=0.6, r=0.22)
    oil_lamp("S2_oil_lamp", (0.4, 3.6, 2.55), P, 0.75)
    # --- fills (not _CHR)
    bnc = light("S2_bounce", "AREA", (0, 2.5, 3.1), float(E("BOUNCEW", "80")), (1.0, .9, .78), size=4.0)
    # --- S19 new ovens: SHOP only (never in PAY: the poster wall stays clear). Hidden by default; the S19 shot shows the
    # collection. Positions = END marks on free floor in front of the counter (no contact with any set piece, s2check
    # COLLIDE); the build track wheels the roots in from the street door (front right) to these marks.
    if not late:
        C19 = coll("S2_S19_new_ovens", C); CUR[0] = C19
        big_oven("S2_bigoven1", (0.85, 2.95, 0), P, -math.pi / 2); big_oven("S2_bigoven2", (2.25, 2.95, 0), P, -math.pi / 2)
        C19.hide_render = True; C19.hide_viewport = True; CUR[0] = C
    # --- cameras (stations; track K owns moves)
    tgt_table = (tx, ty, 1.0)
    cams = [cam("S2_CAM_S10_A", (0.9, 0.3, 1.55), tgt_table, 30),
            cam("S2_CAM_S10_B_topdown", (tx - 0.3, ty - 0.05, 1.75), (tx - 0.3, ty + 0.001, 0.9), 50),
            cam("S2_CAM_S11", (-0.5, 1.8, 1.25), (-2.2, 3.0, 1.05), 32, 4.0),
            cam("S2_CAM_S19", (0.9, -0.2, 1.6), (1.55, 3.0, 1.0), 20),
            cam("S2_CAM_S21", (0.9, cy - 1.9, 1.45), (0.4, cy - 0.5, 1.4), 50, 2.8),
            cam("S2_CAM_WIDE", (1.6, 0.2, 1.45), (-0.6, 4.6, 1.15), 22),
            cam("S2_CAM_WINDOW", (0.8, 0.4, 1.5), (2.6, 3.6, 1.1), 24)]   # establishing toward the window: sun shafts + motes read
    if late:
        cams += [cam("S2_CAM_S25_A", (0.0, 2.0, 1.45), (0.0, 4.6, 1.45), 32), cam("S2_CAM_S25_END", (0.0, 3.35, 1.95), (0.0, 5.99, 2.05), 35)]
    sc = bpy.context.scene; sc.camera = cams[-1] if late else cams[0]
    cam_hint.constraints["follow_cam"].target = sc.camera
    # steam cards face the active camera
    for o in bpy.data.objects:
        if o.get("envfx") and "steam" in o.name or o.get("envfx") and "smoke" in o.name: pass
    return C


def poster(P, loc, w):
    """framed poster on the back wall: wood frame + cream mat + poster image (2:3), whole thing + border visible."""
    h = w * 1.5; x, y, z = loc
    fr = 0.06; mat_b = 0.05
    box("S2_poster_frame_back", (x, y + 0.004, z), (w + 2 * (fr + mat_b), 0.025, h + 2 * (fr + mat_b)), P["darkw"], 0.01)
    box("S2_poster_mat", (x, y - 0.012, z), (w + 2 * mat_b, 0.006, h + 2 * mat_b), M.simple("S2_poster_matboard", (.75, .70, .58), 0.9, var=0.02), 0)
    for dz in (-1, 1): box("S2_poster_frame_h", (x, y - 0.02, z + dz * (h / 2 + mat_b + fr / 2)), (w + 2 * (fr + mat_b), 0.035, fr), P["oak"], 0.008)
    for dx in (-1, 1): box("S2_poster_frame_v", (x + dx * (w / 2 + mat_b + fr / 2), y - 0.02, z), (fr, 0.035, h + 2 * mat_b), P["oak"], 0.008)
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(x, y - 0.0165, z), rotation=(math.pi / 2, 0, 0))
    pl = bpy.context.object; pl.name = "S2_POSTER"; pl.scale = (w, h, 1)
    for c in pl.users_collection: c.objects.unlink(pl)
    CUR[0].objects.link(pl)
    pl.data.materials.append(M.image("S2_poster_img", POSTER, 0.55, float(E("POSTER_EMIT", "0.06"))))
    # a soft picture light from the window side keeps it readable even in shadow (warm, not _CHR)
    pll = light("S2_poster_light", "AREA", (x + 0.9, y - 1.2, z + 0.9), 35.0, (1.0, .86, .66), size=0.6); aim(pll, (x, y, z))
    pl["poster_corners"] = [w, h, fr + mat_b]
    return pl


def build_vault():
    C = coll("S2_SET_VAULT"); CUR[0] = C
    P = palette(); world((.05, .05, .07), 0.02)
    W, D, H = 2.6, 2.6, 2.6
    room("VAULT", W, D, H, P, M.stone("S2_vaultstone", (.33, .25, .16), (.22, .17, .11), (.09, .07, .05)), None, floor_mat=M.stone("S2_vaultfloor", (.22, .20, .17), (.16, .15, .13), (.08, .07, .06), 0.45))
    # door in the left wall: strapped oak, iron lock plate + keyhole, hinge pivot
    wall = bpy.data.objects["S2_VAULT_leftwall"]
    cut = box("S2_VAULT_doorcut", (-W / 2 - 0.1, 0.9, 0.95), (0.6, 0.9, 1.9), P["iron"], 0); cut.hide_render = True; cut.display_type = "WIRE"
    bo = wall.modifiers.new("door", "BOOLEAN"); bo.object = cut; bo.operation = "DIFFERENCE"
    pv = empty("S2_vault_door_pv", (-W / 2 - 0.05, 0.45, 0.95), size=0.15)
    door = box("S2_vault_door", (-W / 2 - 0.05, 0.9, 0.95), (0.08, 0.88, 1.88), P["oak_y"], 0.01); parent(door, pv)
    for z in (0.35, 1.0, 1.6): parent(box("S2_vault_door_strap", (-W / 2 - 0.005, 0.9, z), (0.012, 0.86, 0.07), P["iron"], 0.003), door)
    for z in (0.35, 1.0, 1.6):
        for yy in (0.55, 0.9, 1.25): parent(sphere("S2_vault_door_rivet", (-W / 2 + 0.003, yy, z), 0.012, P["iron"]), door)
    lp = box("S2_vault_lockplate", (-W / 2 + 0.005, 1.22, 1.0), (0.015, 0.16, 0.22), P["iron"], 0.004); parent(lp, door)
    kh = box("S2_vault_keyhole", (-W / 2 + 0.014, 1.22, 0.98), (0.004, 0.02, 0.05), M.simple("S2_black", (.005, .005, .005), 0.9), 0); parent(kh, door)
    parent(cyl("S2_vault_ring", (-W / 2 + 0.03, 1.22, 1.12), 0.05, 0.012, P["iron"], rot=(0, math.pi / 2, 0), v=16), door)
    box("S2_vault_doorframe_top", (-W / 2 + 0.01, 0.9, 1.92), (0.12, 1.0, 0.1), P["darkw"], 0.01)
    empty("S2_MARK_vault_keyhole", (-W / 2 + 0.02, 1.22, 0.98), size=0.05)
    # small table + IRON RECIPE BOX (lid pivot) + folded recipe paper
    tx, ty = 0.2, 1.75
    box("S2_vault_table", (tx, ty, 0.74), (0.9, 0.55, 0.05), P["oak"], 0.008)
    for sx in (-0.4, 0.4):
        for sy in (-0.22, 0.22): box("S2_vault_table_leg", (tx + sx, ty + sy, 0.36), (0.06, 0.06, 0.72), P["darkw"], 0.005)
    bx = box("S2_ironbox", (tx, ty, 0.86), (0.36, 0.24, 0.18), P["iron"], 0.008)
    for sx in (-0.14, 0.14): box("S2_ironbox_band", (tx + sx, ty, 0.86), (0.025, 0.25, 0.185), P["iron"], 0.003)
    lpv = empty("S2_ironbox_lid_pv", (tx, ty + 0.12, 0.95), size=0.08)
    lid = box("S2_ironbox_lid", (tx, ty, 0.965), (0.37, 0.25, 0.03), P["iron"], 0.006); parent(lid, lpv)
    hasp = box("S2_ironbox_hasp", (tx, ty - 0.125, 0.92), (0.05, 0.012, 0.08), P["brass"], 0.003); parent(hasp, lid)
    cyl("S2_ironbox_padlock", (tx, ty - 0.14, 0.88), 0.03, 0.02, P["brass"], rot=(math.pi / 2, 0, 0), v=16)
    paper = box("S2_recipe_paper", (tx + 0.3, ty - 0.08, 0.77), (0.14, 0.2, 0.006), P["paper"], 0.002, rot=(0, 0, 0.3))
    # shelf with ledgers + a candle stub; lantern on a wall hook (warm pool)
    box("S2_vault_shelf", (0.2, D - 0.15, 1.45), (1.6, 0.28, 0.04), P["oak"], 0.006)
    for i in range(7): box("S2_vault_ledger", (-0.4 + i * 0.12 + rng.uniform(-.01, .01), D - 0.15, 1.6), (0.07, 0.22, 0.26 + rng.uniform(-.04, .03)),
                           M.simple(f"S2_ledger{i % 3}", [(.20, .05, .03), (.06, .10, .05), (.25, .18, .08)][i % 3], 0.6), 0.004)
    lr, LL = lantern("S2_vault_lantern", (0.5, 1.88, 0.765), P, float(E("LANTERN_W", "90")))
    # halo: small sphere volume around the flame (rule 719 motes in the light)
    halo = sphere("S2_vault_halo", (0.5, 1.88, 0.9), 0.9, bpy.data.materials.new("S2_vault_halo_vol"))
    hm = halo.data.materials[0]; hm.use_nodes = True; N, Lk = hm.node_tree.nodes, hm.node_tree.links; N.remove(N["Principled BSDF"])
    vs = N.new("ShaderNodeVolumeScatter"); vs.inputs["Density"].default_value = float(E("HALODEN", "0.06")); vs.inputs["Anisotropy"].default_value = 0.3
    Lk.new(vs.outputs[0], N["Material Output"].inputs["Volume"]); halo.visible_shadow = False
    FX.motes("S2_VAULT_motes", (-0.3, 1.1, 0.5), (1.2, 2.5, 1.7), count=int(E("VMOTES", "260")), size=0.0024, vel=(0.004, 0.002, 0.004),
             turb=0.04, seed=23, coll=C, rgb=(1.0, .85, .6), emit=0.05)
    light("S2_vault_cold_fill", "AREA", (-0.6, 0.3, 2.3), float(E("VFILL", "18")), (0.55, 0.62, 0.85), size=1.8)
    # warm bounce off the table/floor from the lantern pool, so the room reads past the pool (dim, not black)
    light("S2_vault_warm_bounce", "AREA", (0.4, 1.6, 2.4), float(E("VBOUNCE", "16")), (1.0, .72, .45), size=2.0)
    # cool light leaking under/around the door from the shop (motivation for the door side)
    dl = light("S2_vault_door_leak", "AREA", (-W / 2 + 0.12, 0.9, 0.95), float(E("VLEAK", "18")), (0.75, 0.82, 1.0), size=0.6)
    dl.rotation_euler = (0, math.pi / 2, 0)
    bpy.context.scene.view_settings.exposure = float(E("VEXPO", "0.85"))
    empty("S2_MARK_vault_shopman", (tx - 0.1, ty - 0.75, 0), size=0.3, kind="SINGLE_ARROW")
    empty("S2_MARK_vault_door_in", (-W / 2 + 0.45, 0.9, 0), (0, 0, -math.pi / 2), size=0.3, kind="SINGLE_ARROW")
    cams = [cam("S2_CAM_S20_A", (0.9, 0.25, 1.25), (-W / 2, 1.2, 1.0), 40, 2.8),
            cam("S2_CAM_S20_B", (0.6, 0.2, 1.4), (tx, ty, 0.9), 35),
            cam("S2_CAM_S20_KEY", (-0.85, 1.05, 1.05), (-W / 2, 1.22, 0.98), 60, 2.0)]
    bpy.context.scene.camera = cams[1]
    return C


def main(argv):
    setname, out = argv[0].upper(), argv[1]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    render_settings()
    if setname in ("SHOP", "PAY"): build_shop(setname); grade(0.92 if setname == "SHOP" else 1.12, 1.05)
    elif setname == "VAULT": build_vault(); grade(1.35, 1.07)
    else: raise SystemExit("SET must be SHOP, PAY or VAULT")
    # steam / smoke cards face the scene camera
    sc = bpy.context.scene
    for o in bpy.data.objects:
        if o.get("envfx") and any(k in o.name for k in ("steam", "smoke")):
            for md in o.modifiers:
                if md.type == "NODES":
                    for n in md.node_group.nodes:
                        if n.type == "OBJECT_INFO" and n.inputs["Object"].default_value is None: pass
    sc["s2_set"] = setname
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out), compress=True)
    print("S2 saved", out, len(bpy.data.objects), "objects")


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    main(a)
