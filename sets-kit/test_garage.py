"""Test GR: Rick #24 36 s auto repair garage: smooth light-grey concrete floor, cream painted block walls (CMU grid) with a
dark green dado band, a red-painted frame around the opening to a second bay, black ceiling with exposed joists,
fluorescent tube fixtures, a pegboard tool wall, red car ramps.
usage: blender -b -P test_garage.py -- OUT.png [W H spp]"""
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__))
import rickenv as R, rickset as S
os.environ.setdefault('PH_CACHE', '/home/user/kit/cache')
argv = sys.argv[sys.argv.index("--") + 1:]; out = argv[0]
W, H, SPP = (int(argv[1]), int(argv[2]), int(argv[3])) if len(argv) > 3 else (540, 960, 32)
E = os.environ.get; f3 = lambda k, d: tuple(map(float, E(k, d).split(",")))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = W, H; R.gpu(); col = sc.collection

def cube(name, loc, size, mat, rot=(0, 0, 0), bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel: b = o.modifiers.new("bv", "BEVEL"); b.width = bevel; b.segments = 2
    o.data.materials.append(mat); return o

def emit(name, rgb, s):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Emission Color"].default_value = (*rgb, 1); p.inputs["Emission Strength"].default_value = s; return m

def cmu(name, rgb, mortar, scale=1.0):
    """painted concrete block wall: Brick Texture on (x+y, z) so it works on walls facing X or Y (S41 lesson)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; L.new(sp.outputs["X"], ad.inputs[0]); L.new(sp.outputs["Y"], ad.inputs[1])
    cb = N.new("ShaderNodeCombineXYZ"); L.new(ad.outputs[0], cb.inputs["X"]); L.new(sp.outputs["Z"], cb.inputs["Y"])
    br = N.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value = 2.5 * scale; br.inputs["Mortar Size"].default_value = 0.012; br.inputs["Brick Width"].default_value = 0.8; br.inputs["Row Height"].default_value = 0.4
    br.inputs["Color1"].default_value = (*rgb, 1); br.inputs["Color2"].default_value = (*(c * 0.96 for c in rgb), 1); br.inputs["Mortar"].default_value = (*mortar, 1)
    L.new(cb.outputs[0], br.inputs["Vector"]); L.new(br.outputs["Color"], p.inputs["Base Color"])
    bm = N.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = 0.25; L.new(br.outputs["Fac"], bm.inputs["Height"]); L.new(bm.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.75; return m

# ---- materials
floor = R.slab("rk_concrete", size=3.0, c1=f3("FL1", ".42,.42,.42"), c2=f3("FL2", ".38,.38,.39"), mortar=(.28, .28, .29), line=0.004, bump=0.05, noise=0.05)
for nd in floor.node_tree.nodes:
    if nd.type == "BSDF_PRINCIPLED": nd.inputs["Roughness"].default_value = float(E("FLR", "0.45"))
wall = cmu("rk_cmu", f3("WALLC", ".62,.58,.50"), f3("MORT", ".42,.40,.34"))
wall2 = cmu("rk_cmu2", f3("WALL2C", ".70,.68,.62"), (.58, .56, .50))
dado = S.flat_mat("rk_dado", f3("DADO", ".03,.10,.07"), 0.6)
red = S.flat_mat("rk_garred", f3("REDC", ".55,.04,.04"), 0.5)
ceil = S.flat_mat("rk_ceil", (.025, .025, .028), 0.8)
joist = S.flat_mat("rk_joist", (.05, .05, .055), 0.7)
peg = S.flat_mat("rk_peg", (.36, .24, .13), 0.7)
# ---- room: 8 m wide (x -4..4), 10 m deep (y 0..10), 4 m high; back wall at y=10 with a 3.6 m opening to a second bay
cube("floor", (0, 6, -0.05), (12, 20, 0.1), floor)
for sx in (-1, 1):
    cube(f"side{sx}", (sx * 4.1, 5, 2), (0.2, 12, 4), wall)
    cube(f"dado{sx}", (sx * 3.99, 5, 0.55), (0.02, 12, 1.1), dado)
for x0, x1 in ((-4.2, -1.9), (1.9, 4.2)):
    cube(f"back{x0}", ((x0 + x1) / 2, 10.1, 2), (x1 - x0, 0.2, 4), wall)
    cube(f"bdado{x0}", ((x0 + x1) / 2, 9.99, 0.55), (x1 - x0, 0.02, 1.1), dado)
cube("lintel", (0, 10.1, 3.6), (3.8, 0.2, 0.8), wall)
for sx in (-1, 1): cube(f"rframe{sx}", (sx * 1.95, 9.96, 1.65), (0.22, 0.12, 3.3), red)   # red painted frame round the opening
cube("rframetop", (0, 9.96, 3.28), (4.12, 0.12, 0.22), red)
# second bay beyond (brighter, lit)
cube("bay2back", (0, 16, 2), (8, 0.2, 4), wall2); [cube(f"bay2side{sx}", (sx * 4.1, 13, 2), (0.2, 6, 4), wall2) for sx in (-1, 1)]
cube("ceiling", (0, 8, 4.05), (8.4, 20, 0.1), ceil)
for i in range(int(E("JOISTS", "26"))): cube(f"joist{i}", (0, 0.2 + i * 0.62, 3.85), (8.2, 0.08, 0.3), joist)
cube("beam", (0, 5, 3.6), (8.2, 0.25, 0.4), joist)
# ---- fluorescent tube fixtures + their lights
tube = emit("rk_tube", (1.0, 0.98, 0.94), float(E("TUBEE", "12")))
for (x, y) in [(-1.6, 3.0), (1.6, 3.0), (-1.6, 7.0), (1.6, 7.0), (0, 13.0)]:
    cube(f"fix{x}{y}", (x, y, 3.68), (0.30, 1.3, 0.06), S.flat_mat("rk_fixture", (.6, .6, .6), 0.4))
    cube(f"tube{x}{y}", (x, y, 3.63), (0.16, 1.2, 0.04), tube)
    lt = bpy.data.lights.new(f"tubeL{x}{y}", "AREA"); lt.shape = "RECTANGLE"; lt.size = 0.2; lt.size_y = 1.2; lt.energy = float(E("TUBEW", "260")); lt.color = (1.0, 0.97, 0.92)
    lo = bpy.data.objects.new(f"tubeL{x}{y}", lt); col.objects.link(lo); lo.location = (x, y, 3.58)
# ---- pegboard tool wall (beyond the opening, right) + a few tool silhouettes
pb = cube("pegboard", (2.6, 15.88, 1.7), (2.4, 0.04, 1.2), peg)
tm = S.flat_mat("rk_tool", (.08, .08, .09), 0.4)
rt = random.Random(3)
for i in range(9):
    cube(f"tool{i}", (1.6 + i * 0.24, 15.84, 1.7 + rt.uniform(-0.3, 0.3)), (0.05, 0.02, rt.uniform(0.25, 0.5)), tm, rot=(0, rt.uniform(-0.3, 0.3), 0))
cube("bench", (2.6, 15.5, 0.45), (2.6, 0.7, 0.9), S.flat_mat("rk_bench", (.30, .32, .34), 0.6))
# ---- red car ramps + a tyre stack + oil drum (Rick's garage dressing)
def tube(a, b, r, mat):   # S74: round bar between two points (open-frame car ramps, Rick #24 36 s)
    from mathutils import Vector as _V
    a, b = _V(a), _V(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.object; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = _V((0, 0, 1)).rotation_difference(d.normalized()); o.data.materials.append(mat)
    bpy.ops.object.shade_smooth(); return o
RAMPS = [tuple(map(float, q.split(","))) for q in E("RAMPS", "0.6,3.0,0;-0.3,3.0,0").split(";")] if E("RAMPFRAME", "0") == "1" else []
for (rx, ry, rr_) in RAMPS:   # open frame: two side rails rising to a flat top, cross rungs, feet
    c_, s_ = math.cos(math.radians(rr_)), math.sin(math.radians(rr_)); P_ = lambda u, v, z: (rx + u * c_ - v * s_, ry + u * s_ + v * c_, z)
    for u in (-0.15, 0.15):
        tube(P_(u, -0.55, 0.02), P_(u, 0.05, 0.38), 0.022, red); tube(P_(u, 0.05, 0.38), P_(u, 0.55, 0.38), 0.022, red)
        tube(P_(u, 0.55, 0.38), P_(u, 0.55, 0.0), 0.022, red); tube(P_(u, 0.05, 0.38), P_(u, 0.05, 0.0), 0.022, red); tube(P_(u, -0.55, 0.02), P_(u, 0.55, 0.02), 0.018, red)
    for v, z in ((-0.35, 0.14), (-0.15, 0.26), (0.05, 0.38), (0.3, 0.38), (0.55, 0.38)):
        tube(P_(-0.15, v, z), P_(0.15, v, z), 0.018, red)
for sx in (-1, 1) if not RAMPS else ():
    bpy.ops.mesh.primitive_cube_add(size=1, location=(sx * 0.9 + 0.6, 3.0, 0.2)); rp = bpy.context.object; rp.scale = (0.32, 1.1, 0.4); bpy.ops.object.transform_apply(scale=True)
    for v in rp.data.vertices:
        if v.co.y < 0 and v.co.z > 0: v.co.z -= 0.35   # wedge: ramp up toward +Y
    rp.data.materials.append(red)
for k in range(3):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.32, minor_radius=0.12, location=(-3.3, 8.5, 0.12 + k * 0.24)); bpy.context.object.data.materials.append(S.flat_mat("rk_tyre", (.03, .03, .03), 0.6))
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.3, depth=0.9, location=(-3.4, 6.8, 0.45)); bpy.context.object.data.materials.append(S.flat_mat("rk_drum", (.06, .20, .45), 0.4))
# ---- soft daylight from the second bay (big area light) + weak world
dl = bpy.data.lights.new("bay2", "AREA"); dl.size = 6; dl.energy = float(E("BAYW", "900")); dl.color = (1.0, 0.97, 0.92)
do = bpy.data.objects.new("bay2", dl); col.objects.link(do); do.location = (0, 15.0, 3.7)
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.5, 0.5, 0.5, 1); w.node_tree.nodes["Background"].inputs["Strength"].default_value = float(E("WORLDS", "0.2"))
if E("PHPROPS", "0") == "1":   # S67: DRESSING_S65 rules with real Poly Haven CC0 props (>=10 props, edge-cut near objects, small clutter, walls >=60 % covered)
    import phfetch as P
    from mathutils import Vector
    def ph(name, loc, rz=0.0, s=1.0, drop=True):
        import alibhook as _AH
        if drop and _AH.place(name, loc, rz, s): return
        # S67 fix: multi-part Poly Haven models import as several root objects; parent them all to one empty so parts keep their offsets, then drop to loc z
        try:
            c_, objs = R.import_gltf(P.model(name, "1k"), name)
            emp = bpy.data.objects.new("ph_" + name, None); col.objects.link(emp)
            for o in objs:
                if o.parent is None: o.parent = emp
            emp.location = Vector(loc); emp.rotation_euler = (0, 0, math.radians(rz)); emp.scale = (s, s, s)
            bpy.context.view_layer.update()
            if drop:
                zs = [(o.matrix_world @ Vector(c)).z for o in objs if o.type == "MESH" for c in o.bound_box]
                if zs: emp.location.z += loc[2] - min(zs)
            return objs
        except Exception as ex: print("skip", name, ex)
    # back wall either side of the opening: shelving + tool chest + bench vice
    for nm, loc, rz in (("steel_frame_shelves_02", (-3.0, 9.6, 0), 180), ("metal_tool_chest", (3.0, 9.55, 0), 180), ("steel_frame_shelves_02", (-3.85, 7.6, 0), 90),
                        ("worn_metal_rack", (3.8, 7.2, 0), -90), ("tool_cart", (2.4, 8.3, 0), 200), ("propane_tank", (-2.2, 9.5, 0), 0),
                        ("portable_generator", (-2.8, 6.6, 0), 30), ("old_tyre", (-3.3, 5.6, 0), 0), ("hand_truck", (3.4, 5.2, 0), -60),
                        ("metal_jerrycan", (-1.9, 8.8, 0), 20), ("metal_jerrycan_green", (-1.6, 9.0, 0), -10), ("plastic_broom", (3.85, 4.2, 0), 0),
                        ("industrial_wall_lamp", (-3.98, 4.5, 2.6), 90), ("industrial_wall_lamp", (3.98, 4.5, 2.6), -90), ("drill_press_01", (3.5, 6.3, 0), -90),
                        ("oil_tin", (2.5, 8.25, 0.95), 0), ("cardboard_box_01", (-3.2, 9.2, 0), 10), ("cardboard_box_01", (-3.2, 9.2, 0.42), 35)):
        ph(nm, loc, rz)
    # small clutter on the floor near the action (R3) + near edge-cut objects (R2)
    for nm, loc, rz in (("adjustable_wrench", (0.2, 2.2, 0.0), 40), ("combination_wrench", (0.5, 2.0, 0.01), -20), ("small_oil_can_01", (-0.4, 2.5, 0), 0),
                        ("screwdriver", (0.9, 2.4, 0.01), 75), ("pliers", (-0.1, 1.8, 0.01), 10), ("rusted_wheel_rim_01", (-0.9, 3.6, 0), 0),
                        ("metal_toolbox", (-1.35, -0.6, 0), 15), ("old_tyre", (2.15, -0.9, 0), 0), ("Barrel_02", (-1.9, 0.2, 0), 0)):
        ph(nm, loc, rz)
if E("CAR", "0") == "1":   # S67: Rick's garage shot is about the hero car (fills ~45 % of frame), set seen around it
    S.stylised_car2(f3("CARL", "0.6,4.2,0"), kind=E("CARK", "suv"), color=f3("CARC", ".78,.76,.70"), rz=float(E("CARRZ", "-90")), lights_on=False)
# ---- camera
cd = bpy.data.cameras.new("cam"); cd.lens = float(E("LENS", "24")); cam = bpy.data.objects.new("cam", cd); col.objects.link(cam); sc.camera = cam
cam.location = f3("CAMLOC", "0.8,-2.5,1.4"); cam.rotation_euler = (math.radians(float(E("PITCH", "92"))), 0, math.radians(float(E("YAW", "4"))))
R.grade_rick(sc, look=E("LOOK", "AgX - Base Contrast"), sat=float(E("SAT", "1.0")), exposure=float(E("EXPO", "0.0")), dark_desat=float(E("DD", "0.3")), dark_lift=0.004)
if E("DIMS", "0") == "1":
    from mathutils import Vector as _V
    for o in bpy.data.objects:
        if o.type == "MESH" and o.parent is None and max(o.dimensions) > 0:
            bb = [o.matrix_world @ _V(c) for c in o.bound_box]; lo_ = [min(v[i] for v in bb) for i in range(3)]; hi_ = [max(v[i] for v in bb) for i in range(3)]
            print("DIM", o.name, [round(a, 2) for a in lo_], [round(a, 2) for a in hi_])
        if o.type == "MESH" and o.parent is not None and max(o.dimensions) > 1.5:
            print("BIG", o.parent.name, o.name, [round(a, 2) for a in o.dimensions], [round(a, 2) for a in o.matrix_world.translation])
    raise SystemExit
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("DONE", out)
