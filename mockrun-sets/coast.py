"""coast.py: a second closed monastery by the sea, one shot only (S02 f215-261, "had closed every monastery").

As far from the first one as a single glance can tell: whitewashed walls with a blue band instead of dark ashlar, a small blue door, a
bell gable, sea and a headland on the left. All objects hang under the empty COAST_root in collection SET_COAST, so a journey can put
the place anywhere far from its own set; it uses the journey's own sun and sky.
  build:    python coast.py OUT.blend [--still OUT.png PCT SPP]      (own sun and sky, for looking at it)
  journey:  import coast; coast.install('coast_COAST.blend', at=(0, -400, 0), frames=(215, 261))   -> cameras, marks, props in place,
            hidden outside those frames
Local layout: wall face y = 0 looking to -Y, street z 0, door centre x 0 (1.36 m wide, 2.45 m high).
  COAST_board   plank nailed across the door, origin = its middle; it is a loose object, its rest place is on the door at z 1.18
  COAST_nail_0..3  nails in the board (children)            COAST_hammer   origin = grip, head up +Z, striking face to +Y
  COAST_MARK_soldier  where he stands   COAST_MARK_nail  the nail to hit   COAST_CAM  medium-full camera, 9:16
"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'kit'))
W, H = 1.36, 2.45

def build():
    import mats as M, street as S, rick_paving, rick_tree
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.render.fps = 30; sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'; sc.cycles.use_light_tree = False
    sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 48
    S.SET = SET = S.coll('SET_COAST'); S.coll('LIGHTS'); S.coll('MARKS')
    white = M.plaster('co_white', (0.60, 0.58, 0.52)); blue = M.plaster('co_blueband', (0.05, 0.16, 0.44)); lime = M.stone('co_lime', (0.70, 0.60, 0.42))
    door = M.planks('co_door', (0.03, 0.17, 0.42), board=0.17); iron = M.flat('co_iron', (0.07, 0.075, 0.08), 0.45, 0.7); dark = M.flat('co_dark', (0.02, 0.018, 0.02), 0.9)
    roof = M.tiles_roof('co_roof', (0.50, 0.17, 0.06)); grass = M.flat('co_grass', (0.20, 0.36, 0.08), 0.9); rock = M.stone('co_rock', (0.46, 0.37, 0.27))
    r = W / 2; sp = H - r
    def slab(name, pts, y0, y1, mat, bev=0.0):
        bm = bmesh.new(); f = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
        bm.faces.new(f); bm.faces.new(list(reversed(b)))
        for i in range(n): bm.faces.new((f[i], f[(i + 1) % n], b[(i + 1) % n], b[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
        o = bpy.data.objects.new(name, me); S.link(o)
        if bev: m = o.modifiers.new('bv', 'BEVEL'); m.width = bev; m.segments = 2
        return o
    arch = lambda rr, base=0.0: [(-rr, base)] + [(-rr * math.cos(math.pi * k / 24), sp + rr * math.sin(math.pi * k / 24)) for k in range(25)] + [(rr, base)]
    # church front: gable wall with the doorway left open, one round window, a bell gable on top
    hw = 2.15; top = 4.3; peak = 5.5
    A = arch(r)
    slab('co_front', [(-hw, 0)] + A + [(hw, 0), (hw, top), (0, peak), (-hw, top)], 0.0, 0.5, white)
    slab('co_copingL', [(-hw - .12, top - .06), (0, peak - .0), (0, peak + .15), (-hw - .12, top + .09)], -0.07, 0.55, lime, .01)
    slab('co_copingR', [(hw + .12, top - .06), (hw + .12, top + .09), (0, peak + .15), (0, peak)], -0.07, 0.55, lime, .01)
    for sx in (-1, 1): S.box('co_quoin', (sx * (hw - .15), -0.025, top / 2 - .1), (0.34, 0.06, top - .2), blue, 0.004)
    for sx in (-1, 1): S.box('co_dado', (sx * (r + .25 + (hw - .32 - r - .25) / 2), -0.018, 0.27), (hw - .32 - r - .25, 0.04, 0.54), blue, 0.004)
    # door surround in warm limestone, the door set back in its shadow
    ring = slab('co_surround', arch(r + .25) + list(reversed(arch(r))), -0.10, 0.10, lime, .012)
    slab('co_backing', arch(r + .02), 0.30, 0.34, door)
    slab('co_doorleaf', arch(r - .004, 0.125), 0.16, 0.24, door, .004)
    S.box('co_doorgap', (0, 0.156, 1.27), (0.014, 0.010, 2.27), dark)['crevice'] = True
    for z in (0.50, 1.80):
        for sx in (-1, 1):
            S.box('co_strap', (sx * .34, 0.150, z), (0.56, 0.020, 0.075), iron, 0.004)
            for k in range(3): S.cyl('co_stud', (sx * (.14 + k * .2), 0.137, z), 0.017, 0.014, iron, 10, rot=(math.radians(90), 0, 0), r2=.010)
    bpy.ops.mesh.primitive_torus_add(major_radius=.065, minor_radius=.011, location=(.13, .128, 1.42), rotation=(math.radians(82), 0, 0)); o = bpy.context.active_object; o.name = 'co_doorring'; o.data.materials.append(iron)
    for c in list(o.users_collection): c.objects.unlink(o)
    S.link(o)
    S.box('co_step', (0, -0.16, 0.06), (W + .9, 0.62, 0.12), lime, 0.015)
    # round window with a cross of iron over dark glass
    S.cyl('co_oculus', (0, -0.04, 3.55), 0.42, 0.12, lime, 40, rot=(math.radians(90), 0, 0)); S.cyl('co_oculusglass', (0, -0.103, 3.55), 0.30, 0.012, M.flat('co_glass', (0.05, 0.10, 0.20), 0.2), 40, rot=(math.radians(90), 0, 0))
    for a in (0, 90): S.box('co_oculusbar', (0, -0.116, 3.55), (0.60, 0.014, 0.03), iron, rot=(0, math.radians(a), 0))
    # bell gable
    bw, bz = .52, peak + .02
    ba = [(-.24, bz + .30)] + [(-.24 * math.cos(math.pi * k / 16), bz + .72 + .24 * math.sin(math.pi * k / 16)) for k in range(17)] + [(.24, bz + .30)]
    slab('co_bellgableL', [(-bw, bz - .30), (0, bz + .06), (0, bz + .30)] + ba[:9] + [(0, bz + 1.28), (-bw, bz + 1.05)], 0.04, 0.46, white)
    slab('co_bellgableR', [(bw, bz - .30), (bw, bz + 1.05), (0, bz + 1.28)] + ba[8:] + [(0, bz + .30), (0, bz + .06)], 0.04, 0.46, white)
    S.lathe('co_bell', [(.002, .30), (.05, .29), (.075, .20), (.09, .08), (.135, 0), (.12, 0), (.002, .05)], (0, .25, bz + .50), M.flat('co_brass', (.55, .36, .10), .35, 1.0), 24)
    S.box('co_bellbeam', (0, .25, bz + .83), (.46, .05, .05), iron)
    # low convent wing to the right with small blue-framed windows, garden wall and the sea side open on the left
    S.box('co_wing', (6.2, 0.75, 1.45), (8.1, 0.7, 2.9), white); S.box('co_wingroof', (6.2, 0.62, 3.0), (8.3, 1.25, 0.14), roof, rot=(math.radians(14), 0, 0))
    S.box('co_wingband', (6.2, 0.385, 0.27), (8.1, 0.03, 0.54), blue)
    for x in (3.3, 5.1): S.box('co_winframe', (x, 0.385, 1.75), (0.78, 0.04, 0.98), blue, .004); S.box('co_winshut', (x, 0.36, 1.75), (0.58, 0.02, 0.78), door)
    # ground: warm slabs, grass, cliff edge
    S.box('co_paving', (2.4, -4.0, -0.05), (10.4, 9.4, 0.1), rick_paving.slabs(bpy.data.materials.new('co_flags')), 0.0)       # x -2.8..7.6
    S.box('co_lawn', (0.5, -1.5, -0.66), (14.0, 16.0, 1.2), grass, 0.05)
    S.box('co_cliff', (0.5, -1.5, -7.2), (13.4, 15.6, 11.9), rock, 0.2)
    S.box('co_parapet', (-3.1, -1.8, 0.13), (0.34, 9.0, 0.28), white); S.box('co_parapetcap', (-3.1, -1.8, 0.315), (0.46, 9.1, 0.09), lime, .012)
    rd = random.Random(4)
    for k in range(5): rick_tree.bush('co_bush', (-3.75 - rd.uniform(0, .5), -3.2 + k * 1.5, -0.06), rd.uniform(.4, .6), rd.uniform(.25, .38), seed=k + 2, coll=SET)
    rick_tree.grass('co_tufts', [(-6.2, -7.5, -3.35, 5.5)], -0.06, per_m2=60, seed=6, coll=SET)
    sea = S.box('co_sea', (-300, 300, -12), (1700, 1500, 0.1), M.water('co_water', deep=(0.02, 0.13, 0.30), shallow=(0.05, 0.32, 0.44)))
    # headland across the bay with a pale village
    vs, fs = [], []; nx, ny = 60, 18
    for j in range(ny + 1):
        for i in range(nx + 1):
            u, v = i / nx, j / ny; h = (math.sin(math.pi * u) ** .7) * math.sin(math.pi * v) ** .6 * (30 + 9 * math.sin(u * 9) + 5 * math.sin(u * 23 + v * 4)) * (1 - .55 * u)
            vs.append((-330 + 185 * u, 330 + 70 * v + 25 * u, -13 + h))
    for j in range(ny):
        for i in range(nx): a = j * (nx + 1) + i; fs.append((a, a + 1, a + nx + 2, a + nx + 1))
    me = bpy.data.meshes.new('co_head'); me.from_pydata(vs, [], fs); me.materials.append(M.flat('co_hill', (0.19, 0.31, 0.13), 0.95)); o = bpy.data.objects.new('co_head', me); S.link(o)
    for p in me.polygons: p.use_smooth = True
    hm = [M.plaster('co_house%d' % k, c) for k, c in enumerate(((.82, .78, .70), (.78, .62, .40), (.80, .52, .40)))]
    zat = lambda x, y: max((v[2] for v in vs if abs(v[0] - x) < 2.6 and abs(v[1] - y) < 4.5), default=-13)
    for k in range(34):
        x, y = rd.uniform(-300, -190), rd.uniform(340, 362); z = zat(x, y); w = rd.uniform(4, 6.5); h = rd.uniform(3.5, 6)
        S.box('co_house', (x, y, z + h / 2 - 2), (w, 5, h + 2), hm[k % 3]); S.box('co_houseroof', (x, y, z + h - .75), (w + .5, 5.5, .6), roof)
    # board, nails, hammer
    bmat = M.planks('co_board', (0.46, 0.27, 0.11), board=0.6, axis='X')
    bd = S.box('COAST_board', (0, 0, 0), (1.62, 0.04, 0.20), bmat, 0.006); bd.location = (0, -0.125, 1.18); bd.rotation_euler = (0, math.radians(-7), 0)
    for k, (x, z) in enumerate(((-.73, .05), (-.73, -.05), (.73, .05), (.73, -.05))):
        n = S.lathe('COAST_nail_%d' % k, [(.002, 0), (.016, 0), (.016, .006), (.005, .008), (.005, .05), (.001, .056)], (0, 0, 0), M.flat('co_steel', (.42, .43, .46), .35, .8), 14); n.parent = bd; n.location = (x, -0.029, z); n.rotation_euler = (math.radians(-90), 0, 0)
    hd = S.lathe('COAST_hammer', [(.002, -.10), (.017, -.10), (.020, -.06), (.015, .04), (.013, .20), (.002, .20)], (0, 0, 0), M.planks('co_handle', (.42, .22, .08), board=.5), 18)
    k1 = S.box('COAST_hammer_head', (0, 0, .205), (.050, .15, .054), iron, .008); k1.parent = hd
    k2 = S.cyl('COAST_hammer_face', (0, .084, .205), .031, .026, iron, 18, rot=(math.radians(90), 0, 0)); k2.parent = hd; hd.location = (.55, -.62, .04); hd.rotation_euler = (math.radians(90), 0, math.radians(30))
    # marks and camera
    S.empty('COAST_MARK_soldier', (-.42, -.95, 0)); m = S.empty('COAST_MARK_nail', (0, 0, 0)); m = bpy.data.objects['COAST_MARK_nail']; m.parent = bd; m.location = (-.73, -.03, .05)
    cd = bpy.data.cameras.new('COAST_CAM'); cd.lens = 30; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.clip_end = 3000; co = bpy.data.objects.new('COAST_CAM', cd); S.link(co, S.coll('MARKS'))
    co.location = (1.15, -5.3, 1.45); co.rotation_euler = (Vector((-1.12, 0, 1.40)) - co.location).to_track_quat('-Z', 'Y').to_euler(); sc.camera = co
    root = bpy.data.objects.new('COAST_root', None); S.link(root)
    for o in list(SET.objects) + list(S.coll('MARKS').objects):
        if o.parent is None and o is not root: o.parent = root
    for o in list(S.coll('MARKS').objects): SET.objects.link(o)
    # own light, only for looking at the place: journeys keep theirs (GT_sun, same angle)
    sd = Vector((0.85, -0.32, 0.42)).normalized(); M.rick_sky(sd); M.ambient_cut(0.6)
    l = bpy.data.lights.new('GT_sun', 'SUN'); l.energy = 4.2; l.color = (1, .80, .58); l.angle = math.radians(1); s = bpy.data.objects.new('GT_sun', l); s.rotation_euler = sd.to_track_quat('Z', 'Y').to_euler(); S.link(s, S.coll('LIGHTS'))
    return sc

def install(path, at=(0, -400, 0), frames=None):
    """append SET_COAST into the open file, move it to `at`, hide it outside frames (first, last)."""
    with bpy.data.libraries.load(path, link=False) as (src, dst): dst.collections = ['SET_COAST']
    c = dst.collections[0]; bpy.context.scene.collection.children.link(c); root = next(o for o in c.objects if o.name.startswith('COAST_root')); root.location = at
    if frames:
        for o in c.objects:
            if o.type not in ('MESH', 'CURVE'): continue
            for f, h in ((frames[0] - 1, True), (frames[0], False), (frames[1] + 1, True)): o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
    return root

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--']; sc = build()
    import setcheck; setcheck.all_sets('SET_COAST')
    import foliage_pass; print('FOLIAGE', foliage_pass.apply())   # Rick-like bushes, trees and grass (owner Dec 22), after the gates: they judge the props
    try: bpy.ops.file.pack_all()
    except Exception as e: print('PACK_WARN', e)
    bpy.ops.wm.save_as_mainfile(filepath=a[0], compress=True); print('COAST_OK', a[0]); sys.stdout.flush()
    if '--still' in a:
        i = a.index('--still'); sc.render.resolution_percentage = int(a[i + 2]); sc.cycles.samples = int(a[i + 3]); sc.cycles.device = 'CPU'; sc.render.filepath = a[i + 1]; bpy.ops.render.render(write_still=True); sys.stdout.flush()
