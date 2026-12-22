"""street.py: Lisbon river street with the sugar shop front (track S, mock run 2026-12-19, fix 8).
One set, four variants (lead OUTLINE.md):
  RIVER       1834 mid-morning, sun high from screen-left, cool river fill, gulls, water glints, drifting dust
  QUEUE_DAY   1834 late afternoon gold sun (day 1-2), pigeons, breeze dust
  QUEUE_DUSK  1834 dusk (day 3), 3 street lanterns + shop window glow lit, warm pools + shadows, motes in lantern light
  NOW         today: same shop front with tiles + blue awning, tram rails, modern queue dressing, bright midday sun
Generic Lisbon look (lime-washed pastel facades, limestone surrounds, iron balconies, canal-tile roofs, setts); not a copy
of any real facade. Semi-real Rick tier: painted surfaces, no ink, warm key / cool fill, painterly sky, foreground props.

Layout (metres, Z up): the street runs along +X. Facades stand at y = FY (2.6) facing -Y. Pavement y 1.6..FY, street
y -3.5..1.6, quay coping at y -3.5..-4.1, river beyond (water at z = -1.0). Shop door centre x = 0 (the knock).
Camera looking +Y sees facades; looking -Y sees quay, moored boats and the far bank.
Marks (empties): MARK_shopdoor, MARK_walk_start (-8,1.0), MARK_walk_end (-0.9,1.0), MARK_queue_0..11 (queue line),
MARK_cart, MARK_table. Suggested cams: CAM_wide_front, CAM_truck_S08, CAM_door_close, CAM_reverse_river.
Lights: ST_sun (+ ST_sun_CHR for characters, rule 723 light linking like rvk7), ST_fill, lantern lights ST_lantern<i>
(+ _CHR), ST_shopglow (+ _CHR). LL_chr_only / LL_chr_cards collections are created empty for the assembly to fill.

usage: blender -b -P street.py -- VARIANT OUT.blend [--still OUT.png CAM PCT SPP]
   or: python3.11 street.py VARIANT OUT.blend ...  (bpy module)
"""
import bpy, bmesh, math, random, sys, os
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'kit'))
import mats as M, envfx as FX, rick_paving

FY = 2.6
VARIANTS = {
    'RIVER':      dict(sun_pos=(-0.88, -0.30, 0.40), sun_E=4.6, sun_rgb=(1.0, 0.93, 0.80), sky_zen=(0.05, 0.16, 0.50), sky_hor=(0.55, 0.70, 0.85),
                       sky_S=1.0, fill_E=60, fill_rgb=(0.75, 0.85, 1.0), lanterns=0.0, shopglow=40, era='old', fx=('gulls', 'dust', 'sparkle')),
    'QUEUE_DAY':  dict(sun_pos=(-0.92, -0.45, 0.30), sun_E=4.2, sun_rgb=(1.0, 0.68, 0.38), sky_zen=(0.12, 0.20, 0.45), sky_hor=(1.0, 0.64, 0.34),
                       sky_S=0.9, fill_E=38, fill_rgb=(0.70, 0.78, 1.0), lanterns=0.0, shopglow=60, era='old', fx=('pigeons', 'dust', 'sparkle')),
    # blue hour (Rick night band #22/24/35, setmatch Dec 21: ours was half as bright and one orange): cool key + sky + fill, warm ONLY from lamps/windows
    'QUEUE_DUSK': dict(sun_pos=(-0.80, -0.45, 0.45), sun_E=0.7, sun_rgb=(0.42, 0.55, 1.0), sky_zen=(0.05, 0.10, 0.38), sky_hor=(0.30, 0.38, 0.80),
                       sky_S=0.85, fill_E=60, fill_rgb=(0.40, 0.52, 1.0), lanterns=60.0, shopglow=120, era='old', fx=('motes_lantern', 'pigeons', 'rays_window')),
    'NOW':        dict(sun_pos=(0.85, -0.30, 0.48), sun_E=5.2, sun_rgb=(1.0, 0.96, 0.88), sky_zen=(0.04, 0.17, 0.55), sky_hor=(0.60, 0.75, 0.90),
                       sky_S=1.05, fill_E=60, fill_rgb=(0.78, 0.87, 1.0), lanterns=0.0, shopglow=50, era='now', fx=('pigeons', 'steam_boxes', 'dust', 'rays_sun')),
}

def coll(name, parent=None):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in [x.name for x in (parent or bpy.context.scene.collection).children]:
        (parent or bpy.context.scene.collection).children.link(c)
    return c

SET = None
def link(o, c=None):
    for u in list(o.users_collection): u.objects.unlink(o)
    (c or SET).objects.link(o); return o

def box(name, loc, size, mat, bevel=0.0, rot=(0, 0, 0), c=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))   # real size in the mesh: object-space textures keep their scale
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); o.location = loc; o.rotation_euler = rot
    me.materials.append(mat); link(o, c)
    if bevel:
        b = o.modifiers.new('bv', 'BEVEL'); b.width = bevel; b.segments = 2; b.limit_method = 'ANGLE'
    return o

def cyl(name, loc, r, h, mat, verts=24, rot=(0, 0, 0), c=None, r2=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=h); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); o.location = loc; o.rotation_euler = rot; me.materials.append(mat); link(o, c)
    for p in me.polygons: p.use_smooth = True
    return o

def lathe(name, prof, loc, mat, segs=28, c=None):
    """surface of revolution around Z from [(r,z),...]"""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); rings = []
    for (r, z) in prof:
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * k / segs), r * math.sin(2 * math.pi * k / segs), z)) for k in range(segs)])
    for a, b in zip(rings[:-1], rings[1:]):
        for k in range(segs): bm.faces.new((a[k], a[(k + 1) % segs], b[(k + 1) % segs], b[k]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1]); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); o.location = loc; me.materials.append(mat); link(o, c); return o

def text(body, loc, size, mat, rot=(math.radians(90), 0, 0), name='st_txt', extrude=0.01, font=None):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = extrude
    f = font or '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
    if os.path.exists(f): cu.font = bpy.data.fonts.load(f, check_existing=True)
    o = bpy.data.objects.new(name, cu); o.location = loc; o.rotation_euler = rot; cu.materials.append(mat); link(o); return o

def adopt(parent, *kids):
    """multi-part props move as one (setcheck.collisions / floating treat the root + children as one prop)"""
    bpy.context.view_layer.update()
    for k in kids: k.parent = parent; k.matrix_parent_inverse = parent.matrix_world.inverted()
    return parent

def ico(name, loc, r, mat, sub=1, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r, location=loc)
    o = bpy.context.active_object; o.name = name; o.scale = scale; o.data.materials.append(mat)
    for c_ in list(o.users_collection): c_.objects.unlink(o)
    link(o)
    if sub: o.modifiers.new('sub', 'SUBSURF').levels = sub
    for p in o.data.polygons: p.use_smooth = True
    return o

def shrub(name, loc, r, seed=0):
    """potted shrub: 5 leaf clumps in two greens on a short stem (a single smooth blob read as a mushroom, API review)"""
    import rick_tree   # leafy bush measured from Rick #24 (set-look thread); replaces the ball clumps
    b = rick_tree.bush(name, loc, w=1.7 * r, h=1.4 * r, leaf=0.11 * r, seed=seed, coll=SET); b['prop'] = 1
    return b

def blossoms(name, loc, col, r=0.085, seed=0):
    """a real flower clump: leaf mound + 3 five-petal blooms with yellow centres tilted to the street (API review Dec 21:
    window boxes held bare coloured cylinders). One shared mesh per colour."""
    key = f'st_bloom_{col}'; me = bpy.data.meshes.get(key)
    if me is None:
        from mathutils import Matrix
        me = bpy.data.meshes.new(key); bm = bmesh.new(); rr = random.Random(3 + col)
        def blob(c, rad, sc, mi, rotx=0.0):
            g = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=rad, matrix=Matrix.Translation(c) @ Matrix.Rotation(rotx, 4, 'X') @ Matrix.Diagonal((*sc, 1)))
            for f in {f for v in g['verts'] for f in v.link_faces}: f.material_index = mi; f.smooth = True
        for k in range(6):
            a = k * 1.05; blob((0.055 * math.cos(a), 0.045 * math.sin(a), 0.02 + 0.02 * (k % 2)), 0.045, (1, 0.8, 0.9), 2)
        tilt = math.radians(55)   # bloom faces the street (-Y) and a little up
        for (bx, by, bz) in ((-0.045, -0.035, 0.075), (0.05, -0.045, 0.065), (0.005, -0.01, 0.125)):
            blob((bx, by + 0.012, bz - 0.035), 0.012, (0.6, 0.6, 3.5), 2)
            for k in range(5):
                a = k * 2 * math.pi / 5 + bx * 9; u, v = 0.028 * math.cos(a), 0.028 * math.sin(a)
                blob((bx + u, by - v * math.cos(tilt), bz + v * math.sin(tilt)), 0.022, (1, 1, 0.35), 0, tilt)
            blob((bx, by - 0.012, bz + 0.008), 0.014, (1, 1, 0.6), 1, tilt)
        bm.to_mesh(me); bm.free()
        me.materials.append(M.flat(f'st_petal{col}', ((0.72, 0.03, 0.05), (0.90, 0.30, 0.42), (0.92, 0.88, 0.80))[col], 0.7))
        me.materials.append(M.flat('st_petalcentre', (0.92, 0.60, 0.05), 0.7)); me.materials.append(M.cloth('st_leafB', (0.14, 0.34, 0.05)))
    o = bpy.data.objects.new(name, me); o.location = loc; o.scale = (r / 0.085,) * 3; link(o); return o

def loaf(name, loc, h, r):
    """sugar loaf: rounded white cone, blue paper round the lower half with a loose collar, twine (a sharp cone read as an abstract primitive)"""
    sug = M.flat('st_sugar', (0.85, 0.84, 0.80), 0.7); bpap = M.cloth('st_bluepaper2', (0.05, 0.14, 0.42)); tw = M.cloth('st_rope', (0.50, 0.38, 0.22))
    o = lathe(name, [(r * 0.96, 0), (r * 0.80, h * 0.35), (r * 0.62, h * 0.65), (r * 0.50, h * 0.84), (r * 0.36, h * 0.94), (r * 0.18, h * 0.985), (0.002, h)], loc, sug, 20)
    pap = lathe(name + '_paper', [(r * 1.04, 0.001), (r * 0.88, h * 0.36), (r * 0.80, h * 0.42), (r * 0.98, h * 0.52), (r * 0.93, h * 0.52), (r * 0.74, h * 0.42)], loc, bpap, 20)
    twn = lathe(name + '_twine', [(r * 0.80, h * 0.40), (r * 0.90, h * 0.41), (r * 0.90, h * 0.435), (r * 0.80, h * 0.445)], loc, tw, 20)
    return adopt(o, pap, twn)

def sugarbowl(name, loc, r=0.1):
    """wooden bowl heaped with sugar lumps: tells you what the loaves are"""
    b = lathe(name, [(r * 0.5, 0), (r * 0.85, r * 0.3), (r, r * 0.75), (r * 0.9, r * 0.75), (r * 0.7, r * 0.4), (0.002, r * 0.35)], loc, M.planks('st_bowl', (0.36, 0.19, 0.08), axis='X'), 24)
    from mathutils import Matrix, Euler
    me = bpy.data.meshes.new(name + '_lumps'); bm = bmesh.new(); rr = random.Random(int(loc[0] * 100))
    for lay, (n, rad) in enumerate(((9, 0.68), (6, 0.40), (1, 0.0))):
        for k in range(n):
            a = 6.283 * k / n + lay * 0.4
            bmesh.ops.create_cube(bm, size=r * 0.30, matrix=Matrix.Translation((r * rad * math.cos(a), r * rad * math.sin(a), r * (0.72 + 0.20 * lay))) @ Euler((rr.uniform(-.4, .4), rr.uniform(-.4, .4), a)).to_matrix().to_4x4())
    bm.to_mesh(me); bm.free(); me.materials.append(M.flat('st_sugar', (0.85, 0.84, 0.80), 0.7)); L_ = bpy.data.objects.new(name + '_lumps', me); L_.location = loc; link(L_)
    mound = lathe(name + '_sugar', [(r * 0.84, r * 0.58), (r * 0.70, r * 0.74), (r * 0.40, r * 0.90), (0.002, r * 0.97)], loc, M.flat('st_sugar', (0.85, 0.84, 0.80), 0.7), 24)
    return adopt(b, L_, mound)

def spoked_wheel(name, loc, R, rot, wood, iron, spokes=8):
    """cart wheel: iron tyre ring, wooden felloe ring, spokes, hub (a solid disc read as a blank wooden disc, API review)"""
    import mathutils
    hub = cyl(name, loc, R * 0.16, 0.12, wood, 16, rot=rot)
    q = mathutils.Euler(rot).to_matrix()
    kids = [cyl(name + '_cap', loc, R * 0.09, 0.14, iron, 12, rot=rot)]
    for nm, rad, mr, m in ((name + '_felloe', R - 0.035, 0.035, wood), (name + '_tyre', R - 0.004, 0.012, iron)):
        bpy.ops.mesh.primitive_torus_add(major_radius=rad, minor_radius=mr, major_segments=40, minor_segments=8, location=loc, rotation=rot)
        t = bpy.context.active_object; t.name = nm; t.data.materials.append(m)
        for c_ in list(t.users_collection): c_.objects.unlink(t)
        link(t); kids.append(t)
    for k in range(spokes):
        a = 2 * math.pi * k / spokes
        d = q @ mathutils.Vector((math.cos(a), math.sin(a), 0)); c = mathutils.Vector(loc) + d * (R * 0.52)
        sp = cyl(name + '_spoke', tuple(c), 0.016, R * 0.72, wood, 6)
        sp.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); kids.append(sp)
    hub['prop'] = 1
    return adopt(hub, *kids)

def puddle(name, loc, r, seed=0):
    """wet accent (Rick spec v1.1): an irregular glossy puddle a few mm above the setts; reflects sky and facades."""
    rr = random.Random(seed); x, y, z = loc; me = bpy.data.meshes.new(name); bm = bmesh.new(); NS = 28
    vs = [bm.verts.new((r * (1 + 0.28 * math.sin(3 * a + seed) + 0.12 * math.sin(7 * a)) * math.cos(a) * 1.4,
                        r * (1 + 0.28 * math.sin(3 * a + seed) + 0.12 * math.sin(7 * a)) * math.sin(a), 0)) for a in [2 * math.pi * k / NS for k in range(NS)]]
    bm.faces.new(vs); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); o.location = (x, y, z); o.rotation_euler.z = rr.uniform(0, 3); link(o)
    m, nt = M._new('st_puddle')
    if nt is not None:
        p = nt.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (0.16, 0.18, 0.20, 1); p.inputs['Roughness'].default_value = 0.02
        p.inputs['Specular IOR Level'].default_value = 1.0
    me.materials.append(m); return o

def empty(name, loc):
    o = bpy.data.objects.new(name, None); o.location = loc; o.empty_display_size = 0.3; link(o, coll('MARKS')); return o

# ---------------------------------------------------------------- building blocks
def window(x, z, w, h, wall_y, frame_m, shutter_m, glass_m, balcony=False, iron_m=None, rnd=None, lit=None):
    d = 0.18
    # upper-floor walls are solid boxes (no boolean holes), so every window part sits IN FRONT of the wall face:
    # parts behind it were inside the wall volume and rendered pitch black (seamcheck, owner Dec 20 'black glitches')
    box('win_hole', (x, wall_y - 0.006, z), (w, 0.008, h), lit or glass_m)
    # Rick dark contacts (setmatch set_ink): a recessed near-black reveal round the pane and a crevice under the sill
    ink = M.flat('st_crevice', (0.016, 0.014, 0.012), 0.9)
    for sx in (-1, 1): box('win_reveal', (x + sx * (w / 2 - 0.012), wall_y - 0.013, z), (0.024, 0.004, h), ink)['crevice'] = True
    for sz in (-1, 1): box('win_reveal', (x, wall_y - 0.013, z + sz * (h / 2 - 0.012)), (w - 0.05, 0.004, 0.024), ink)['crevice'] = True
    box('win_sillgap', (x, wall_y - 0.008, z - h / 2 - 0.1095), (w + 0.26, 0.012, 0.015), ink)['crevice'] = True
    for sx in (-1, 1): box('win_jamb', (x + sx * (w / 2 + 0.07), wall_y - 0.03, z), (0.14, 0.10, h + 0.28), frame_m, 0.01)
    box('win_lintel', (x, wall_y - 0.04, z + h / 2 + 0.10), (w + 0.34, 0.12, 0.2), frame_m, 0.01)
    box('win_sill', (x, wall_y - 0.07, z - h / 2 - 0.06), (w + 0.30, 0.18, 0.08), frame_m, 0.01)
    # lace curtain / blind behind the glass on most windows (Rick windows show interiors/curtains, not black holes)
    if rnd and rnd.random() < 0.75:
        cm = M.cloth('st_lace', (0.70, 0.66, 0.58)) if rnd.random() < 0.6 else M.cloth('st_curtain_red', (0.35, 0.06, 0.05))
        for sx in (-1, 1): box('win_curtain', (x + sx * w * 0.3, wall_y - 0.014, z + 0.05), (w * 0.32, 0.004, h * 0.9), cm)
    if rnd and balcony is False and rnd.random() < 0.35:   # flower box on the sill
        box('flowerbox', (x, wall_y - 0.2, z - h / 2 + 0.06), (w * 0.9, 0.18, 0.16), M.planks('st_flowerbox', (0.25, 0.10, 0.05), axis='X'), 0.006)
        for k in range(5):
            blossoms('flower', (x - w * 0.36 + k * w * 0.18, wall_y - 0.2, z - h / 2 + 0.135), k % 3)
    # sash bars
    box('win_bar', (x, wall_y - 0.032, z), (0.03, 0.03, h), shutter_m); box('win_bar', (x, wall_y - 0.032, z + h * 0.18), (w, 0.03, 0.03), shutter_m)
    # half-open shutters on some windows
    if rnd and rnd.random() < 0.55:
        for sx in (-1, 1):
            o = box('win_shutter', (x + sx * (w / 2 + 0.17 + w / 4), wall_y - 0.12, z), (w / 2, 0.035, h), shutter_m, 0.006)
            o.rotation_euler[2] = sx * math.radians(rnd.uniform(-20, 20))
    if balcony:
        if rnd and rnd.random() < 0.5:   # pots on the balcony
            for k in range(2):
                cyl('balpot', (x - 0.3 + k * 0.6, wall_y - 0.3, z - h / 2 + 0.15), 0.1, 0.18, M.flat('st_terracotta', (0.45, 0.16, 0.06), 0.85), 12, r2=0.13)
                blossoms('balflower', (x - 0.3 + k * 0.6, wall_y - 0.3, z - h / 2 + 0.23), k % 3, r=0.13)
        bw = w + 0.6; by = wall_y - 0.42; bz = z - h / 2 - 0.02
        box('bal_slab', (x, wall_y - 0.22, bz), (bw, 0.46, 0.07), frame_m, 0.01)
        box('bal_rail', (x, by, bz + 0.95), (bw, 0.035, 0.035), iron_m)
        box('bal_rail', (x, by, bz + 0.10), (bw, 0.03, 0.03), iron_m)
        for k in range(int(bw / 0.11) + 1):
            box('bal_bar', (x - bw / 2 + k * bw / int(bw / 0.11), by, bz + 0.52), (0.016, 0.016, 0.84), iron_m)
        for sx in (-1, 1):   # open side rails (owner Dec 20: solid side plates rendered as black slabs)
            for zz, t in ((bz + 0.95, 0.035), (bz + 0.10, 0.03)):
                box('bal_siderail', (x + sx * bw / 2, wall_y - 0.22, zz), (t, 0.40, t), iron_m)
            for k in range(3):
                box('bal_sidebar', (x + sx * bw / 2, wall_y - 0.06 - k * 0.12, bz + 0.52), (0.016, 0.016, 0.84), iron_m)

def building(x0, w, floors, wall_m, frame_m, shutter_m, roof_m, iron_m, rnd, ground='plain', fh=3.1, name='bld'):
    h = floors * fh + 0.6; x = x0 + w / 2
    box(f'{name}_wall', (x, FY + 3.0, h / 2), (w, 6.0, h), wall_m)
    # pilasters + base band + cornice in stone
    for sx in (-1, 1): box(f'{name}_pil', (x + sx * (w / 2 - 0.146), FY - 0.05, h / 2), (0.308, 0.12, h), frame_m, 0.01)
    box(f'{name}_base', (x, FY - 0.04, 0.3), (w, 0.10, 0.6), M.stone('st_basestone', (0.40, 0.37, 0.32)), 0.01)
    # band runs between the pilasters and sits 1 cm behind their face: a shared face plane left a black strip where they met (owner Dec 20)
    box(f'{name}_band', (x, FY - 0.045, fh + 0.05), (w - 0.58, 0.11, 0.14), frame_m, 0.01)
    # dark wall-to-pavement contact, broken like Rick's irregular stone joints (set-detail Dec 21): segments of random
    # length/height with small gaps, not one ruled line
    cr = M.flat('st_crevice', (0.016, 0.014, 0.012), 0.9); xx = x0 + 0.01; cr_r = random.Random(int(x0 * 100) + 7)   # own RNG: keeps the window/balcony layout
    while xx < x0 + w - 0.12:
        L_ = min(cr_r.uniform(0.25, 0.9), x0 + w - 0.01 - xx); hh = cr_r.uniform(0.006, 0.013)   # thin line (a 3 cm one read as an open black gap, SR5)
        box(f'{name}_contact', (xx + L_ / 2, FY - 0.1015, 0.081 + hh / 2), (L_, 0.02, hh), cr)['crevice'] = True
        xx += L_ + cr_r.uniform(0.03, 0.12)
    box(f'{name}_corn', (x, FY - 0.18, h - 0.05), (w + 0.1, 0.4, 0.22), frame_m, 0.02)
    # roof: canal-tile slope back from the cornice + eaves board
    rd = 3.4; rise = 1.5
    me = bpy.data.meshes.new(f'{name}_roof')
    vs = [(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, rd, rise), (-w / 2, rd, rise)]
    me.from_pydata(vs, [], [(0, 1, 2, 3)]); o = bpy.data.objects.new(f'{name}_roof', me); o.location = (x, FY - 0.35, h + 0.05)
    me.materials.append(roof_m); link(o); sol = o.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = 0.06
    # chimney
    if rnd.random() < 0.6: box(f'{name}_chim', (x + rnd.uniform(-w / 3, w / 3), FY + 2.2, h + 1.4), (0.5, 0.5, 1.4), wall_m, 0.02)
    # upper floor windows
    n = max(1, int(w / 2.0))
    for f in range(1, floors):
        z = f * fh + 1.35
        for k in range(n):
            wx = x0 + (k + 0.5) * w / n
            window(wx, z, 0.95, 1.65, FY, frame_m, shutter_m, M.glass_dark(), balcony=(f == 1 and rnd.random() < 0.7), iron_m=iron_m, rnd=rnd)
    return h

def shopfront(x, era, rnd, glow_E):
    """the sugar shop (old) / pastry shop (now): double wooden door at x (knock), display window to the right, sign board."""
    frame_m = M.stone('st_lime'); door_m = M.planks('st_door_green' if era == 'old' else 'st_door_blue',
                                                       (0.05, 0.12, 0.07) if era == 'old' else (0.02, 0.05, 0.16), board=0.12)
    dw, dh = 1.5, 2.6
    # (door opening is a boolean hole into the lit shop interior; S10 door swings open onto it)
    for sx in (-1, 1):
        o = box(f'shop_door{"L" if sx < 0 else "R"}', (x + sx * dw / 4, FY + 0.02, dh / 2), (dw / 2 - 0.004, 0.07, dh - 0.02), door_m, 0.008)   # leaves meet (a 4 cm slit read as a black line)
        o['door_hinge_x'] = x + sx * dw / 2   # hinge on the outer edge (S10 door opens)
        lc = x + sx * dw / 4; pw = dw / 2 - 0.30; kids = []   # narrower panels leave room for the ring pull
        for k in range(3):   # moulded panels (field + 4 moulding strips), children of the leaf; identical on both leaves
            zc = 0.45 + k * 0.8; ph = 0.6
            kids.append(box('door_panel', (lc, FY - 0.0215, zc), (pw, 0.012, ph), door_m, 0.003))
            for sz in (-1, 1): kids.append(box('door_mould', (lc, FY - 0.028, zc + sz * ph / 2), (pw + 0.045, 0.024, 0.035), door_m, 0.004))
            for sx2 in (-1, 1): kids.append(box('door_mould', (lc + sx2 * pw / 2, FY - 0.028, zc), (0.035, 0.024, ph - 0.035), door_m, 0.004))
        # brass ring pull on each leaf near the meeting edge (a flat yellow box read as a blank primitive, API review)
        px_ = lc - sx * 0.31; br = M.flat('st_brass', (0.55, 0.38, 0.12), 0.35, 1.0)
        bp = cyl('shop_knocker' if sx > 0 else 'shop_pullL', (px_, FY - 0.0205, 1.3), 0.035, 0.01, br, 16, rot=(math.radians(90), 0, 0))
        bpy.ops.mesh.primitive_torus_add(major_radius=0.042, minor_radius=0.007, location=(px_, FY - 0.031, 1.3 - 0.04), rotation=(math.radians(90), 0, 0))
        ring = bpy.context.active_object; ring.name = 'shop_ring'; ring.data.materials.append(br)
        for c_ in list(ring.users_collection): c_.objects.unlink(ring)
        link(ring); kids += [bp, ring]
        bpy.context.view_layer.update()
        for kd in kids: kd.parent = o; kd.matrix_parent_inverse = o.matrix_world.inverted()
    # stone surround with an arch-like lintel
    for sx in (-1, 1): box('shop_jamb', (x + sx * (dw / 2 + 0.12), FY - 0.06, dh / 2 + 0.1), (0.24, 0.14, dh + 0.2), frame_m, 0.015)
    box('shop_lintel', (x, FY - 0.07, dh + 0.25), (dw + 0.6, 0.16, 0.3), frame_m, 0.015)
    box('shop_step', (x, FY - 0.25, 0.06), (dw + 0.7, 0.5, 0.12), frame_m, 0.01)
    # display window right of the door with goods + warm interior glow
    wx = x + 2.15; ww, wh = 1.7, 1.6
    glow = M.emit('st_shopglow', (1.0, 0.72, 0.42), 0.0) if False else M.flat('st_shopin', (0.25, 0.14, 0.06), 0.8)
    box('shop_win_back', (wx, FY + 0.9, 1.6), (ww, 0.05, 2.2), M.plaster('st_shopwall', (0.40, 0.28, 0.16)))
    for k in range(3):
        box('shop_win_shelf', (wx, FY + 0.6, 1.0 + k * 0.5), (ww, 0.4, 0.03), M.planks('st_shelf', (0.22, 0.11, 0.04), axis='X'))
        for j in range(6):   # goods: sugar cones in blue paper (old) / tart boxes (now)
            gx = wx - ww / 2 + 0.15 + j * (ww - 0.3) / 5
            if era == 'old':
                zs = 1.0 + k * 0.5 + 0.015; kind = (j + 2 * k) % 4   # mixed goods: tall and short loaves, bowls of lumps (identical rows read as bullets, SR6)
                if kind == 1: sugarbowl('sugarcone_bowl', (gx, FY + 0.58, zs), 0.105)
                else: loaf('sugarcone', (gx, FY + 0.6, zs), (0.33, 0, 0.23, 0.29)[kind], (0.082, 0, 0.07, 0.075)[kind])
            else:
                # pasteis de nata on a tray (API review SR6: plain grey boxes didn't read as pastries): golden shell,
                # custard top, dark caramel spot
                tz = 1.0 + k * 0.5 + 0.015
                tr = box('tart_tray', (gx, FY + 0.6, tz + 0.005), (0.24, 0.26, 0.01), M.flat('st_tray', (0.55, 0.55, 0.56), 0.3, 1.0))
                for (ox, oy) in ((-0.06, -0.065), (0.06, -0.065), (0.0, 0.065)):
                    sh = cyl('tart_shell', (gx + ox, FY + 0.6 + oy, tz + 0.03), 0.05, 0.04, M.flat('st_tartshell', (0.62, 0.34, 0.09), 0.7), 16, r2=0.06)
                    cu = cyl('tart_custard', (gx + ox, FY + 0.6 + oy, tz + 0.051), 0.05, 0.004, M.flat('st_custard', (0.98, 0.76, 0.22), 0.5), 16)
                    sp_ = cyl('tart_spot', (gx + ox + 0.012, FY + 0.6 + oy - 0.01, tz + 0.054), 0.017, 0.003, M.flat('st_caramel', (0.22, 0.10, 0.03), 0.6), 10)
                    adopt(tr, sh, cu, sp_)
    box('shop_glass', (wx, FY - 0.0, 1.55), (ww, 0.015, wh), M.glass_clear())
    for sx in (-1, 1): box('shop_wjamb', (wx + sx * (ww / 2 + 0.08), FY - 0.05, 1.55), (0.16, 0.12, wh + 0.2), frame_m, 0.01)
    import windowfix; windowfix.cheeks(SET)   # side boards: the bare cut went black from a camera moving along the queue (draft fault 9)
    box('shop_wsill', (wx, FY - 0.1, 0.70), (ww + 0.35, 0.22, 0.08), frame_m, 0.01)
    box('shop_wlintel', (wx, FY - 0.06, 2.415), (ww + 0.35, 0.14, 0.27), frame_m, 0.01)   # hangs 7 cm into the opening: hides the unlit cut head (seamcheck)
    box('shop_riser', (wx, FY - 0.03, 0.36), (ww + 0.2, 0.08, 0.68), door_m, 0.006)
    # shop name exactly once (owner Dec 21: the word ran across the sign AND the door frame, looked off):
    # old era = a sign board that sits wholly ABOVE the stone lintel (lintel top z 3.0); now era = on the awning valance only
    word = 'AÇÚCAR' if era == 'old' else 'PASTELARIA'
    if era == 'old':
        sign_m = M.planks('st_sign', (0.30, 0.22, 0.10), board=0.2, axis='X')
        box('shop_sign', (x + 1.1, FY - 0.14, 3.23), (4.4, 0.06, 0.44), sign_m, 0.01)
        text(word, (x + 1.1, FY - 0.178, 3.23), 0.30, M.flat('st_signink', (0.85, 0.70, 0.25), 0.4, 0.3), name='shop_word', extrude=0.008)
    # warm interior light behind the window (lit in the dusk variant / visible glow)
    ld = bpy.data.lights.new('ST_shopglow', 'AREA'); ld.energy = glow_E; ld.color = (1.0, 0.72, 0.42); ld.size = 1.4
    lo = bpy.data.objects.new('ST_shopglow', ld); lo.location = (wx, FY + 0.5, 2.2); lo.rotation_euler = (math.radians(90), 0, 0); link(lo, coll('LIGHTS'))
    fd_ = bpy.data.lights.new('ST_shopfill', 'POINT'); fd_.energy = max(10.0, glow_E * 0.15); fd_.color = (1.0, 0.75, 0.48); fd_.shadow_soft_size = 0.4
    fo_ = bpy.data.objects.new('ST_shopfill', fd_); fo_.location = (wx, FY + 0.25, 0.85); link(fo_, coll('LIGHTS'))   # lower shelves read warm, not black
    if era == 'now':   # blue awning
        aw = M.cloth('st_awning', (0.02, 0.08, 0.30))
        me = bpy.data.meshes.new('awning'); vs = [(-2.6, 0, 0), (2.6, 0, 0), (2.6, -1.3, -0.55), (-2.6, -1.3, -0.55)]
        me.from_pydata(vs, [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('awning', me); o.location = (x + 1.1, FY - 0.15, 3.45)
        me.materials.append(aw); link(o); o.modifiers.new('sol', 'SOLIDIFY').thickness = 0.02
        box('awning_valance', (x + 1.1, FY - 1.45, 2.69), (5.2, 0.02, 0.42), aw)
        text(word, (x + 1.1, FY - 1.468, 2.69), 0.28, M.flat('st_signink_now', (0.90, 0.90, 0.86), 0.4), name='shop_word', extrude=0.006)
    return frame_m

def shop_room(era):
    """the room behind the double door, dressed for a camera that looks in when the door opens (draft fault D13: the door
    had to stay shut because nothing was modelled behind it). Room: x -1.4..3.6, y FY+0.5..FY+3.4, seen through x +-0.75."""
    wd = M.planks('st_counter', (0.20, 0.10, 0.04), axis='X'); tr_ = M.planks('st_roomtrim', (0.30, 0.16, 0.06), axis='X')
    br = M.flat('st_brass', (0.55, 0.38, 0.12), 0.35, 1.0); BY = FY + 3.375   # face of the back wall
    # entrance: floor and side cheeks from the door to the room, so no gap shows round the opening
    fl = M.planks('st_shopfloor', (0.22, 0.12, 0.05), axis='Y')
    box('room_entry', (0.0, FY + 0.36, 0.0), (1.62, 0.26, 0.05), fl)
    # wainscot and tile band on the back wall, shelf uprights
    box('room_wainscot', (1.1, BY - 0.02, 0.45), (4.9, 0.04, 0.90), M.planks('st_wainscot', (0.10, 0.17, 0.12), board=0.14), 0.0)
    box('room_rail', (1.1, BY - 0.035, 0.93), (4.9, 0.07, 0.06), tr_, 0.006)
    for ux in (-0.95, 0.15, 1.25, 2.35): box('room_upright', (ux, FY + 3.19, 1.62), (0.05, 0.33, 1.30), tr_, 0.004)
    # goods on the three shelves: the shelf tops are at 0.82 / 1.42 / 2.02
    r = random.Random(5); jars = [M.flat(f'st_jar{q}', c, 0.35) for q, c in enumerate(((0.10, 0.26, 0.46), (0.62, 0.24, 0.10), (0.78, 0.70, 0.52)))]
    for si, zs in enumerate((1.4215, 2.0215)):
        for q in range(9):
            gx = -0.78 + q * 0.30
            if min(abs(gx - ux) for ux in (-0.95, 0.15, 1.25, 2.35)) < 0.11: continue
            if (q + si) % 3 == 2:
                h_ = r.uniform(0.20, 0.27); j = lathe('room_jar', [(0.07, 0), (0.095, 0.04), (0.10, h_ * .6), (0.06, h_ * .85), (0.065, h_), (0.002, h_ + 0.02)], (gx, FY + 3.18, zs), jars[q % 3], 20)
            elif era == 'old': loaf('room_loaf', (gx, FY + 3.18, zs), r.uniform(0.24, 0.34), r.uniform(0.075, 0.09))
            else:
                bx = box('room_box', (gx, FY + 3.18, zs + 0.09), (0.21, 0.20, 0.18), M.flat('st_pastrybox', (0.80, 0.72, 0.58), 0.8), 0.006)
                adopt(bx, box('room_boxband', (gx, FY + 3.18, zs + 0.09), (0.216, 0.206, 0.045), M.flat('st_boxband', (0.05, 0.16, 0.42), 0.6)))
    # counter (already there, front at FY+1.70, top z 1.0): panels, top board and goods in line with the door
    CF = FY + 1.70
    box('room_ctop', (1.4, FY + 2.0, 1.021), (2.74, 0.70, 0.04), tr_, 0.008)
    for q in range(4): box('room_cpanel', (0.45 + q * 0.63, CF - 0.011, 0.50), (0.50, 0.022, 0.66), M.planks('st_cpanel', (0.28, 0.15, 0.06)), 0.006)
    zt = 1.042
    # brass balance scale
    sb = lathe('room_scale', [(0.11, 0), (0.11, 0.02), (0.03, 0.04), (0.018, 0.10), (0.018, 0.34), (0.03, 0.36), (0.002, 0.40)], (0.62, FY + 1.92, zt), br, 24)
    ks = [box('room_scale_beam', (0.62, FY + 1.92, zt + 0.35), (0.46, 0.016, 0.022), br, 0.004)]
    for sx in (-1, 1):
        ks.append(lathe('room_scale_pan', [(0.002, 0.0), (0.06, 0.008), (0.092, 0.035), (0.086, 0.035), (0.05, 0.014), (0.002, 0.010)], (0.62 + sx * 0.21, FY + 1.92, zt + 0.10), br, 24))
        for a in (0, 2.094, 4.189):
            p0 = Vector((0.62 + sx * 0.21, FY + 1.92, zt + 0.345)); p1 = Vector((0.62 + sx * 0.21 + 0.085 * math.cos(a), FY + 1.92 + 0.085 * math.sin(a), zt + 0.135)); d = p1 - p0
            w = cyl('room_scale_wire', (p0 + p1) / 2, 0.003, d.length, br, 6); w.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); ks.append(w)
    adopt(sb, *ks)
    if era == 'old':
        loaf('room_counterloaf', (0.24, FY + 1.95, zt), 0.36, 0.10); sugarbowl('room_bowl', (1.12, FY + 1.90, zt), 0.13)
        sm = M.cloth('st_sacking', (0.30, 0.22, 0.12)); rs = random.Random(8)
        sack((-0.86, FY + 1.35, 0.025), rs, sm); sack((-0.92, FY + 1.95, 0.025), rs, sm)
    else:   # tray of tarts on the counter
        t = box('room_tray', (1.15, FY + 1.92, zt + 0.006), (0.46, 0.34, 0.012), M.flat('st_tray', (0.55, 0.55, 0.56), 0.3, 1.0), 0.003); kk = []
        for ix in range(3):
            for iy in range(2):
                tx, ty = 1.15 - 0.14 + ix * 0.14, FY + 1.92 - 0.075 + iy * 0.15
                kk.append(cyl('room_tart', (tx, ty, zt + 0.036), 0.05, 0.045, M.flat('st_tartshell', (0.62, 0.34, 0.09), 0.7), 16, r2=0.063))
                kk.append(cyl('room_custard', (tx, ty, zt + 0.0605), 0.053, 0.005, M.flat('st_custard', (0.98, 0.76, 0.22), 0.5), 16))
        adopt(t, *kk)
    # framed picture on the left wall and a hanging oil lamp that is the room's visible light source
    # oil lamp: glass chimney over a small flame, brass font below (a bare bulb would be wrong for 1834)
    P = (0.10, FY + 1.45, 1.98)
    lb = lathe('room_lamp', [(0.008, 0.0), (0.020, 0.025), (0.016, 0.055), (0.002, 0.10)], (P[0], P[1], P[2] + 0.035), M.emit('st_roomlamp', (1.0, 0.62, 0.22), 9.0), 20); lb.visible_shadow = False
    gl = lathe('room_lampglass', [(0.045, 0.0), (0.068, 0.05), (0.050, 0.12), (0.034, 0.20)], P, M.glass_clear(), 28); gl.visible_shadow = False
    ft = lathe('room_lampfont', [(0.02, -0.12), (0.075, -0.09), (0.085, -0.05), (0.05, -0.01), (0.05, 0.004)], P, br, 28)
    sh_ = lathe('room_lampshade', [(0.24, 0.20), (0.22, 0.225), (0.07, 0.31), (0.02, 0.33)], P, br, 32)
    arms = [box('room_lamparm', (P[0] + sx * 0.10, P[1], P[2] + 0.09), (0.010, 0.010, 0.29), br) for sx in (-1, 1)]
    arms.append(box('room_lamparm', (P[0], P[1], P[2] - 0.06), (0.21, 0.010, 0.012), br))
    adopt(lb, gl, ft, sh_, *arms, cyl('room_lamprod', (P[0], P[1], 2.64), 0.008, 0.68, br, 8))
    ld = bpy.data.lights.new('ST_roomlamp', 'POINT'); ld.energy = 70; ld.color = (1.0, 0.76, 0.46); ld.shadow_soft_size = 0.12
    lo = bpy.data.objects.new('ST_roomlamp', ld); lo.location = (0.10, FY + 1.45, 2.09); link(lo, coll('LIGHTS'))


def sack(loc, rnd, m):
    """tied burlap sack: sagging belly, folds gathered into a roped neck, open ruffle above it (the old cast cylinder read as an egg, SR6)"""
    ky = rnd.uniform(0.85, 1.0); rz = rnd.uniform(0, 3); SEG = 48
    prof = [(0.0, 0.001, 0), (0.20, 0.001, 0), (0.255, 0.05, .02), (0.275, 0.14, .02), (0.262, 0.24, .035), (0.215, 0.34, .07), (0.135, 0.42, .14), (0.066, 0.47, .16), (0.058, 0.495, .16), (0.085, 0.53, .20), (0.125, 0.575, .24), (0.110, 0.572, .24), (0.05, 0.50, .10)]
    me = bpy.data.meshes.new('sack'); bm = bmesh.new(); rings = []
    for (r0, z0, f) in prof[1:]:
        rings.append([bm.verts.new((r0 * (1 + f * math.sin(11 * a + 1.3 * math.sin(3 * a + rz))) * math.cos(a), r0 * (1 + f * math.sin(11 * a + 1.3 * math.sin(3 * a + rz))) * math.sin(a), z0 + 0.012 * f * 10 * math.sin(5 * a + rz) * (z0 > 0.52))) for a in [2 * math.pi * k / SEG for k in range(SEG)]])
    for A_, B_ in zip(rings[:-1], rings[1:]):
        for k in range(SEG): bm.faces.new((A_[k], A_[(k + 1) % SEG], B_[(k + 1) % SEG], B_[k]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for q in me.polygons: q.use_smooth = True
    o = bpy.data.objects.new('sack', me); me.materials.append(m); o.location = loc; o.scale = (1, ky, 1); o.rotation_euler[2] = rz; link(o)
    tie = lathe('sack_tie', [(0.05, -0.02), (0.074, -0.018), (0.080, 0.0), (0.074, 0.018), (0.05, 0.02)], (loc[0], loc[1], loc[2] + 0.483), M.cloth('st_rope', (0.50, 0.38, 0.22)), 20)
    return adopt(o, tie)

def barrel(loc, m, hoop_m, h=0.9, r=0.30):
    prof = [(r * 0.86, 0), (r * 0.95, h * 0.2), (r, h * 0.5), (r * 0.95, h * 0.8), (r * 0.86, h)]
    o = lathe('barrel', prof, loc, m)
    for z in (0.1, 0.3, 0.7, 0.9):
        rr = r * (0.88 + 0.12 * (1 - abs(z - 0.5) * 2) ** 0.7) + 0.006
        hp = cyl('hoop', (loc[0], loc[1], loc[2] + z * h), rr, 0.04, hoop_m, 28)
        bpy.context.view_layer.update(); hp.parent = o; hp.matrix_parent_inverse = o.matrix_world.inverted()   # hoops ride with the barrel
    return o

def boat(loc, length=7.0, beam=2.2, rgb=(0.35, 0.06, 0.04), rz=0.0, seed=0, sail=True):
    """own-built Tagus-style cargo boat: lofted hull, gunwale, mast with furled sail. origin = waterline amidships."""
    rnd = random.Random(seed); hull_m = M.hull_band(M.planks(f'st_hull{seed}', rgb, board=0.16, axis='Y'), 0.45, 0.62, ((0.92, 0.80, 0.25), (0.90, 0.90, 0.85), (0.20, 0.45, 0.25))[seed % 3]); trim = M.planks('st_hulltrim', (0.55, 0.45, 0.25), board=0.2, axis='Y')
    me = bpy.data.meshes.new('boat'); bm = bmesh.new(); rings = []; NS, NR = 12, 10
    for i in range(NS):
        t = i / (NS - 1); y = (t - 0.5) * length
        w = beam / 2 * math.sin(math.pi * (0.08 + 0.84 * t)) ** 0.7
        sheer = 0.7 + 0.5 * (abs(t - 0.5) * 2) ** 2; keel = -0.5
        ring = []
        for j in range(NR + 1):
            a = math.pi * j / NR; sx = -math.cos(a); sz = math.sin(a)
            ring.append(bm.verts.new((sx * w, y, sheer - sz * (sheer - keel))))
        rings.append(ring)
    for a, b in zip(rings[:-1], rings[1:]):
        for j in range(NR): bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new('boat_hull', me); me.materials.append(hull_m); link(o)
    sol = o.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = 0.06
    parts = [o]
    parts.append(box('boat_deck', (0, 0, 0.62), (beam * 0.8, length * 0.75, 0.04), trim))
    if sail:
        parts.append(cyl('boat_mast', (0, length * 0.12, 3.3), 0.07, 5.6, trim, 12))
        parts.append(cyl('boat_yard', (0, length * 0.12, 4.6), 0.045, 4.4, trim, 10, rot=(0, math.radians(90), math.radians(rnd.uniform(-25, 25)))))
        # SET square sail hanging from the yard with a wind belly + painted band (API review SR6 x3: the furled tube with
        # gaskets read as "blank cylinders/eggs"; an open sail reads instantly). Mesh in local coords, origin on the yard.
        yr = parts[-1].rotation_euler[2]; import mathutils
        off = mathutils.Vector((-math.sin(yr), math.cos(yr), 0)) * 0.14   # yard + sail hang in FRONT of the mast (it cut through the cloth, SR1)
        parts[-1].location += off
        sm_ = bpy.data.meshes.new('boat_sail'); sb_ = bmesh.new(); nu, nv = 12, 10; grid = []
        for iv in range(nv + 1):
            v_ = iv / nv; row = []
            for iu in range(nu + 1):
                u_ = iu / nu; half = 1.95 - 0.35 * v_   # a little narrower at the foot
                row.append(sb_.verts.new(((u_ * 2 - 1) * half, 0.45 * math.sin(math.pi * u_) * math.sin(math.pi * min(1.0, v_ * 1.15)), -0.08 - 2.75 * v_)))
            grid.append(row)
        for iv in range(nv):
            for iu in range(nu): sb_.faces.new((grid[iv][iu], grid[iv][iu + 1], grid[iv + 1][iu + 1], grid[iv + 1][iu]))
        sb_.to_mesh(sm_); sb_.free()
        for f_ in sm_.polygons: f_.use_smooth = True
        sl_ = M.cloth('st_sailcloth', (0.86, 0.80, 0.66)); M.hull_band(sl_, -1.75, -1.35, (0.62, 0.10, 0.06)); sm_.materials.append(sl_)
        s = bpy.data.objects.new('boat_sail', sm_); s.location = mathutils.Vector((0, length * 0.12, 4.6)) + off; s.rotation_euler = (0, 0, yr); link(s)
        sd_ = s.modifiers.new('solid', 'SOLIDIFY'); sd_.thickness = 0.015; parts.append(s)
        # rigging so the sail hangs from the masthead; sheets from the clews to the gunwale
        mt = mathutils.Vector((0, length * 0.12, 6.05))
        rope = M.cloth('st_rope', (0.50, 0.38, 0.22))
        def line(nm, a_, b_):
            d = b_ - a_; c_ = cyl(nm, tuple((a_ + b_) / 2), 0.012, d.length, rope, 6); c_.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); parts.append(c_)
        for sgn in (-1, 1):
            end = mathutils.Vector((sgn * 2.0 * math.cos(yr), length * 0.12 + sgn * 2.0 * math.sin(yr), 4.6))
            line('boat_lift', mt, end + off)
            clew = mathutils.Vector((sgn * 1.6 * math.cos(yr), length * 0.12 + sgn * 1.6 * math.sin(yr), 4.6 - 2.83))
            yg = length * 0.12 + sgn * 1.8; tg = yg / length + 0.5   # sheets end ON the gunwale (same loft formula as the hull)
            line('boat_sheet', clew + off, mathutils.Vector((sgn * beam / 2 * math.sin(math.pi * (0.08 + 0.84 * tg)) ** 0.7 * 0.98, yg, 0.7 + 0.5 * (abs(tg - 0.5) * 2) ** 2)))
        line('boat_stayF', mt, mathutils.Vector((0, length * 0.47, 1.1))); line('boat_stayA', mt, mathutils.Vector((0, -length * 0.45, 1.0)))
        bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.025, location=(0, length * 0.12, 4.6))
        pr_ = bpy.context.active_object; pr_.name = 'boat_parrel'; pr_.data.materials.append(trim)
        for c_ in list(pr_.users_collection): c_.objects.unlink(pr_)
        link(pr_); parts.append(pr_)
    # deck cargo (an empty deck read unfinished): two barrels, a crate pair, a coiled rope
    cw_ = M.planks('st_boatcargo', (0.40, 0.25, 0.11), board=0.1)
    for bx_, by_ in ((-0.35, -length * 0.22), (0.3, -length * 0.26)):
        parts.append(cyl('boat_barrel', (bx_, by_, 0.64 + 0.3), 0.24, 0.6, cw_, 16, r2=0.21))
    parts.append(box('boat_crate', (0.25, length * 0.30, 0.64 + 0.2), (0.5, 0.45, 0.4), cw_, 0.01))
    parts.append(box('boat_crate', (-0.3, length * 0.28, 0.64 + 0.15), (0.45, 0.4, 0.3), cw_, 0.01))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.05, location=(0.0, -length * 0.02, 0.64 + 0.05))
    cl_ = bpy.context.active_object; cl_.name = 'boat_coil'; cl_.data.materials.append(M.cloth('st_rope', (0.50, 0.38, 0.22)))
    for cc in list(cl_.users_collection): cc.objects.unlink(cl_)
    link(cl_); parts.append(cl_)
    host = bpy.data.objects.new('boat', None); link(host)
    for p in parts: p.parent = host
    host.location = loc; host.rotation_euler[2] = rz
    return host

def lantern(name, loc, E, wall_y=None):
    """wall bracket oil lantern: iron arm, glass box, candle emitter + point light (+ _CHR twin). rule 719 halo via bloom."""
    iron = M.flat('st_iron', (0.07, 0.08, 0.075), 0.45, 0.6)
    x, y, z = loc
    if wall_y is not None: (  # bracket reads from the front too (API review SR4: the lantern hovered): back plate, arm above the hood, hook, brace
        box(f'{name}_plate', (x, wall_y - 0.012, z + 0.37), (0.13, 0.024, 0.28), iron, 0.004), box(f'{name}_arm', (x, (wall_y + y) / 2, z + 0.49), (0.035, abs(wall_y - y) + 0.04, 0.035), iron),
        cyl(f'{name}_hook', (x, y, z + 0.449), 0.012, 0.07, iron, 8), box(f'{name}_brace', (x, wall_y - 0.13, z + 0.375), (0.025, 0.33, 0.025), iron, rot=(math.radians(-45), 0, 0)))
    box(f'{name}_cap', (x, y, z + 0.27), (0.24, 0.24, 0.05), iron)
    cyl(f'{name}_roof', (x, y, z + 0.3355), 0.15, 0.08, iron, 4, rot=(0, 0, math.radians(45)), r2=0.02)   # pyramid hood
    cyl(f'{name}_finial', (x, y, z + 0.4015), 0.018, 0.05, iron, 8)
    box(f'{name}_base', (x, y, z - 0.17), (0.22, 0.22, 0.04), iron)
    cyl(f'{name}_drop', (x, y, z - 0.2155), 0.05, 0.05, iron, 8, r2=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1): box(f'{name}_post', (x + sx * 0.1, y + sy * 0.1, z + 0.05), (0.02, 0.02, 0.42), iron)
    on = E > 0
    gm = M.emit('st_flame_on' if on else 'st_flame_off', (1.0, 0.62, 0.25), 12.0 if on else 0.0)
    cyl(f'{name}_flame', (x, y, z + 0.02), 0.03, 0.10, gm, 10)
    # glass panes (owner Dec 21: a bare post frame threw a spidery shadow that did not read as a lantern). Panes sit
    # 4 mm inside the posts; warm amber glass, a little emissive when lit, so the lantern and its shadow read solid
    pane = M.emit('st_lanternglass_on' if on else 'st_lanternglass', (1.0, 0.60, 0.20) if on else (0.95, 0.80, 0.50), 1.6 if on else 0.0)
    pb = pane.node_tree.nodes.get('Principled BSDF') if pane.node_tree else None
    if pb is not None: pb.inputs['Base Color'].default_value = (0.85, 0.72, 0.45, 1); pb.inputs['Roughness'].default_value = 0.15
    for sx in (-1, 1): box(f'{name}_pane', (x + sx * 0.094, y, z + 0.05), (0.004, 0.17, 0.36), pane)
    for sy in (-1, 1): box(f'{name}_pane', (x, y + sy * 0.094, z + 0.05), (0.17, 0.004, 0.36), pane)
    if on:   # the glazed panes enclosed the point light: lit lanterns threw NO light on street or characters (Dec 21). Housing casts no shadow when lit
        for o in SET.objects:
            if o.name.startswith(name + '_'): o.visible_shadow = False
    ld = bpy.data.lights.new(name, 'POINT'); ld.energy = E; ld.color = (1.0, 0.62, 0.30); ld.shadow_soft_size = 0.05
    lo = bpy.data.objects.new(name, ld); lo.location = (x, y, z + 0.03); link(lo, coll('LIGHTS'))
    return lo

# ---------------------------------------------------------------- the set
def build(variant):
    global SET
    V = VARIANTS[variant]; rnd = random.Random(7)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.render.fps = 30
    sc.render.resolution_x, sc.render.resolution_y = 1440, 2560
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
    sc.cycles.samples = 64; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 48
    sc['set_name'] = 'STREET'; sc['set_variant'] = variant
    SET = coll('SET_STREET'); coll('LIGHTS'); coll('MARKS'); coll('FX')
    for n in ('LL_chr_only', 'LL_chr_cards', 'LL_twins'): coll(n)   # assembly fills these with the cast (rvk7 convention)
    era = V['era']
    wall_cols = [(0.60, 0.36, 0.17), (0.62, 0.50, 0.30), (0.52, 0.24, 0.20), (0.64, 0.60, 0.50), (0.36, 0.45, 0.40), (0.60, 0.42, 0.26)]   # lime-wash pastels, kept under L~85 so the sunlit facade doesn't clip
    frame_m = M.stone('st_lime'); shutter_m = M.planks('st_shutter', (0.06, 0.16, 0.10), board=0.09)
    roof_m = M.tiles_roof('st_roof'); iron_m = M.flat('st_iron', (0.07, 0.08, 0.075), 0.45, 0.6)
    # street, pavement, curb, quay
    box('street', (0, -1.0, -0.05), (80, 5.2, 0.1), rick_paving.slabs(bpy.data.materials.new('st_setts'), w=0.62, h=0.40))   # warm offset slabs matched to Rick #22 (set-look thread: face contrast 2.5 vs Rick 1.8-2.2, chroma 24 vs 20-29; plain setts read as blank CG tiles)
    box('pavement', (0, (1.6 + FY) / 2, 0.02), (80, FY - 1.6 + 0.01, 0.12),
        M.cobbles('st_calcada', (0.74, 0.66, 0.50), (0.62, 0.54, 0.40), (0.25, 0.22, 0.17), 0.08) if era == 'old' else M.cobbles('st_calcada_now', (0.82, 0.74, 0.58), (0.72, 0.64, 0.48), (0.30, 0.26, 0.20), 0.08))   # warm limestone (setmatch Dec 21: grey setts pulled chroma/warm_share down)   # pale calcada; the azulejo stripes read as piano keys (R, Dec 21)
    box('curb', (0, 1.6, 0.04), (80, 0.18, 0.16), frame_m, 0.02)
    box('quay_coping', (0, -3.8, -0.02), (80, 0.6, 0.2), frame_m, 0.02)
    box('quay_wall', (0, -4.15, -0.75), (80, 0.3, 1.5), M.stone('st_quaystone', (0.42, 0.40, 0.35)), 0.0)
    w = box('river', (0, -115.5, -1.0), (900, 223, 0.02), M.water(deep=(0.02, 0.10, 0.22), shallow=(0.06, 0.24, 0.36)));   # bluer (setmatch chroma)
    FX.water_sparkle(w.data.materials[0]) if 'sparkle' in V['fx'] else None
    # far bank: a Lisbon-coloured house line with red roofs (setmatch: the grey block band read colourless)
    box('farbank', (0, -232, 3), (900, 10, 6), M.plaster('st_farbank', (0.30, 0.38, 0.30)))
    fbc = [(0.70, 0.45, 0.18), (0.66, 0.30, 0.20), (0.78, 0.66, 0.42), (0.70, 0.52, 0.48), (0.80, 0.78, 0.70), (0.48, 0.58, 0.62)]
    fbm = [M.window_grid(M.plaster(f'st_fbhouse{k}', c)) for k, c in enumerate(fbc)]; fbr = M.flat('st_fbroof', (0.55, 0.16, 0.06), 0.8)   # window rows (plain boxes read as placeholders, API review)
    rx = random.Random(77); xx = -320.0
    while xx < 320:
        ww = rx.uniform(7, 14); hh = rx.uniform(7, 15); yy = -226 - rx.uniform(0, 6)
        box('fb_house', (xx + ww / 2, yy, 6 + hh / 2), (ww - 0.3, 6, hh), fbm[rx.randrange(len(fbm))])
        cyl('fb_roof', (xx + ww / 2, yy, 6 + hh + 1.8), 3.7, ww + 0.2, fbr, 3, rot=(0, -math.pi / 2, 0)).scale = (0.6, 1.0, 1.0)   # gable prism
        xx += ww
    # second row stepping up behind + dark-green tree clumps between (API review SR8: "flat low-detail boxes")
    xx = -320.0; tg_ = M.flat('st_fbtree', (0.08, 0.20, 0.07), 0.9)
    while xx < 320:
        ww = rx.uniform(6, 11); hh = rx.uniform(6, 11); yy = -238 - rx.uniform(0, 5); z0_ = 6 + rx.uniform(7, 13)
        box('fb_house2', (xx + ww / 2, yy, z0_ + hh / 2), (ww - 0.3, 6, hh), fbm[rx.randrange(len(fbm))])
        cyl('fb_roof2', (xx + ww / 2, yy, z0_ + hh + 1.6), 3.4, ww + 0.2, fbr, 3, rot=(0, -math.pi / 2, 0)).scale = (0.6, 1.0, 1.0)
        if rx.random() < 0.45: ico('fb_tree', (xx + ww + rx.uniform(-1, 1), yy + 6, z0_ + rx.uniform(1, 4)), rx.uniform(2.6, 4.2), tg_, 1, (1.0, 0.8, 1.3))
        xx += ww + (rx.uniform(2, 6) if rx.random() < 0.3 else 0)
    # town silhouette detail (API review SR8: the far bank read as a flat block strip): church towers with spires and a
    # hazy hill line behind, with houses climbing it
    tow = M.window_grid(M.plaster('st_fbtower', (0.86, 0.84, 0.78)), w=3.0, h=6.0, mortar=1.6)
    for k, tx_ in enumerate((-140.0, -35.0, 95.0, 210.0)):
        th = 26 + 8 * (k % 2)
        box('fb_tower', (tx_, -229.0, 6 + th / 2), (6, 6, th), tow)
        cyl('fb_spire', (tx_, -229.0, 6 + th + 4.5), 4.6, 9.0, fbr, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    import bmesh as _bm
    me = bpy.data.meshes.new('fb_hill'); bm_ = _bm.new(); top = []; bot = []
    for k in range(121):
        x_ = -900 + k * 15.0; z_ = 28 + 18 * math.sin(x_ * 0.008 + 1.0) + 9 * math.sin(x_ * 0.023)
        bot.append(bm_.verts.new((x_, -300.0, -2.0))); top.append(bm_.verts.new((x_, -300.0, z_)))
    for k in range(120): bm_.faces.new((bot[k], bot[k + 1], top[k + 1], top[k]))
    bm_.to_mesh(me); bm_.free(); ho = bpy.data.objects.new('fb_hill', me); link(ho)
    me.materials.append(M.window_grid(M.plaster('st_fbhill', (0.40, 0.48, 0.42)), w=7.0, h=5.0, mortar=4.0, win=(0.78, 0.72, 0.62)))   # pale house specks on a green hill
    for k in range(40):   # far bank houses: tiny pale boxes (read as a town across the river under haze)
        [rnd.uniform(0, 1) for _ in range(4)]   # draws kept for the RNG layout; the blank boxes themselves floated in front of the windowed houses (SR8)
    # facades: run of buildings, the shop at x=0
    # shop building spans x -2.6..4.8 (door at 0, window at 2.15); others fill left and right
    spans = [(-2.6, 7.4)]; x = -2.6
    while x > -30: wb = rnd.choice((5.2, 6.0, 6.8)); spans.insert(0, (x - wb, wb)); x -= wb
    x = 4.8
    while x < 32: wb = rnd.choice((5.2, 6.0, 6.8, 7.4)); spans.append((x, wb)); x += wb
    for i, (xs, wbld) in enumerate(spans):
        floors = 4 if xs == -2.6 else rnd.choice((3, 4, 4, 5))
        wm = M.plaster(f'st_wall{i % len(wall_cols)}', wall_cols[i % len(wall_cols)])
        if era == 'now' and i % 3 == 1 and xs != -2.6: wm = M.azulejo(f'st_tilewall{i}', tile=0.15)
        if era == 'now' and xs == -2.6: wm = M.azulejo('st_shoptiles', tile=0.15)
        building(xs, wbld, floors, wm, frame_m, shutter_m, roof_m, iron_m, rnd, name=f'bld{i}')
        if xs != -2.6:   # other ground floors: plain doors
            nd = max(1, int(wbld / 2.4))
            for k in range(nd):
                gx = xs + (k + 0.5) * wbld / nd
                gm_ = M.planks(f'st_gfdoor{(i + k) % 3}', ((0.06, 0.12, 0.08), (0.25, 0.10, 0.05), (0.03, 0.06, 0.16))[(i + k) % 3], board=0.1)
                gd = box('gf_door', (gx, FY + 0.02, 1.15), (1.0, 0.06, 2.3), gm_, 0.006)
                # two raised panels + iron knob and key plate (API review SR8: flat handle-less doors read as blank slabs)
                gk = [box('gf_panel', (gx, FY - 0.0165, zc), (0.74, 0.013, ph), gm_, 0.004) for zc, ph in ((1.62, 0.86), (0.62, 0.78))]
                gk.append(cyl('gf_knob', (gx + 0.36, FY - 0.03, 1.08), 0.03, 0.03, iron_m, 12, rot=(math.radians(90), 0, 0)))
                gk.append(box('gf_keyplate', (gx + 0.36, FY - 0.0145, 0.98), (0.05, 0.009, 0.12), iron_m, 0.003))
                bpy.context.view_layer.update()
                for kd in gk: kd.parent = gd; kd.matrix_parent_inverse = gd.matrix_world.inverted()
                for sx in (-1, 1): box('gf_jamb', (gx + sx * 0.6, FY - 0.05, 1.2), (0.2, 0.12, 2.5), frame_m, 0.01)
                box('gf_lintel', (gx, FY - 0.06, 2.5), (1.4, 0.14, 0.2), frame_m, 0.01)
    shopfront(0.0, era, rnd, V['shopglow'])
    shopwall = next(o for o in SET.objects if o.name.startswith('bld') and o.name.endswith('_wall') and abs(o.location.x - 1.1) < 0.01)
    for (cx, cz, cw, ch) in ((0.0, 1.3, 1.5, 2.6), (2.15, 1.55, 1.7, 1.6)):
        # wall and base get their own cutters (base 8 mm wider): one shared cutter left the two cut faces in one plane (black seam)
        for tgt, grow in ((shopwall, 0.0), (bpy.data.objects[shopwall.name.replace('_wall', '_base')], 0.008)):
            cut = box('cut', (cx, FY + 0.5, cz), (cw + 2 * grow, 1.4, ch + grow), M.flat('st_cut', (0, 0, 0)))
            cut.hide_render = True; cut.hide_viewport = True
            bm_ = tgt.modifiers.new('hole', 'BOOLEAN'); bm_.object = cut; bm_.operation = 'DIFFERENCE'; bm_.solver = 'EXACT'   # FAST fails here (coplanar faces)
    # the building is a solid block: hollow the room out of it (the furnished room sat inside solid wall, so an open door
    # showed a bare 1.2 m niche, draft faults D13 / L9)
    rcut = box('cut_room', (1.1, FY + 1.855, 1.49), (5.05, 3.15, 3.08), M.flat('st_cut', (0, 0, 0))); rcut.hide_render = True; rcut.hide_viewport = True
    bm_ = shopwall.modifiers.new('room', 'BOOLEAN'); bm_.object = rcut; bm_.operation = 'DIFFERENCE'; bm_.solver = 'EXACT'
    # shop interior box seen through the window/door: floor, side walls, ceiling (warm, lit by ST_shopglow)
    inm = M.plaster('st_shopwall', (0.40, 0.28, 0.16))
    box('shopin_floor', (1.1, FY + 2.0, 0.0), (5.0, 3.0, 0.05), M.planks('st_shopfloor', (0.22, 0.12, 0.05), axis='Y'))
    box('shopin_back', (1.1, FY + 3.4, 1.6), (5.0, 0.05, 3.2), inm)
    box('shopin_ceil', (1.1, FY + 2.0, 3.0), (5.0, 3.0, 0.05), inm)
    for sx in (-1.4, 3.6): box('shopin_side', (sx, FY + 2.0, 1.6), (0.05, 3.0, 3.2), inm)
    for k in range(3): box('shopin_shelf', (1.1, FY + 3.2, 0.8 + k * 0.6), (4.0, 0.35, 0.04), M.planks('st_shelf', (0.22, 0.11, 0.04), axis='X'))
    box('shopin_counter', (1.4, FY + 2.0, 0.5), (2.6, 0.6, 1.0), M.planks('st_counter', (0.20, 0.10, 0.04), axis='X'), 0.01)
    shop_room(era)
    # ---- dressing (Rick: 12 props per frame, foreground occluders)
    sackm = M.cloth('st_sacking', (0.30, 0.22, 0.12)); wood = M.planks('st_barrelwood', (0.28, 0.15, 0.06), board=0.11)
    hoop = M.flat('st_hoop', (0.09, 0.09, 0.085), 0.45, 0.7)   # painted iron, not a black hole
    for (sx, sy) in ((-2.0, 2.15), (-1.55, 2.25), (-1.8, 1.85), (2.6, 2.0), (3.05, 2.15)):
        sack((sx, sy, 0.08), rnd, sackm)
    for (bx, by) in ((4.0, 2.05), (4.7, 2.2), (-3.2, 2.1)): barrel((bx, by, 0.08), wood, hoop)
    if era == 'old':   # trestle table with sugar cones (MARK_table), hand cart, quay bollards + rope, crates
        tm = M.planks('st_table', (0.30, 0.17, 0.07), axis='X')
        TY = 1.9   # 10 cm off the wall: the back legs passed into the door-frame plinth (API review SR1, QUEUE_DAY)
        tt = box('table_top', (-5.0, TY, 0.85), (1.6, 0.7, 0.05), tm, 0.006)
        adopt(tt, *[box('table_leg', (-5.0 + sx * 0.7, TY + sy * 0.28, 0.45), (0.05, 0.05, 0.8), tm) for sx in (-1, 1) for sy in (-1, 1)])
        # red market cloth with a pale stripe over the stall (a bare table read unfinished, SR8)
        rc_ = M.cloth('st_stallcloth', (0.50, 0.05, 0.05)); pc_ = M.cloth('st_stallstripe', (0.84, 0.78, 0.64))
        cl0 = box('table_cloth', (-5.0, TY, 0.878), (1.63, 0.73, 0.006), rc_)
        dm = bpy.data.meshes.new('table_drape'); NX = 128; dv, df = [], []   # hanging front with soft folds, scalloped hem and broad stripes
        for q in range(NX + 1):
            u = q / NX; x_ = -0.815 + 1.63 * u; fold = 0.014 * math.sin(u * 2 * math.pi * 16); hem = 0.655 + 0.035 * abs(math.cos(u * math.pi * 8)) - 0.035
            for v_, z_ in enumerate((0.881, 0.86, 0.76, hem)): dv.append((x_, -0.372 - fold * (0, .3, .8, 1)[v_] - (0, .006, .012, .016)[v_], z_))
        for q in range(NX):
            for v_ in range(3): df.append((q * 4 + v_, q * 4 + v_ + 1, q * 4 + v_ + 5, q * 4 + v_ + 4))
        dm.from_pydata(dv, [], df); dm.materials.append(rc_); dm.materials.append(pc_)
        for fi, f_ in enumerate(dm.polygons): f_.use_smooth = True; f_.material_index = (fi // 3) // 8 % 2
        dro = bpy.data.objects.new('table_drape', dm); dro.location = (-5.0, TY, 0); link(dro); dro.modifiers.new('sol', 'SOLIDIFY').thickness = 0.004
        adopt(tt, cl0, dro)
        # sugar loaves the way they were sold: white sugar cone, blue paper wrapped round the lower half, twine at the
        # paper's top edge (a fully blue cone read as an abstract primitive, API review SR6); 
        sug = M.flat('st_sugar', (0.85, 0.84, 0.80), 0.7); bpap = M.cloth('st_bluepaper', (0.03, 0.08, 0.30)); tw = M.cloth('st_rope', (0.50, 0.38, 0.22))
        for k in range(5):
            cx_ = -5.6 + k * 0.28; tz = 0.875
            if k in (1, 3): sugarbowl('cone_bowl', (cx_, TY - 0.06, tz + 0.006), 0.115); continue
            hh_ = (0.40, 0, 0.30, 0, 0.36)[k]; lf = loaf('cone', (cx_, TY, tz + 0.006), hh_, 0.095); sl_ = math.radians(8)
            lb = box('cone_label', (cx_, TY - 0.0915, tz + 0.006 + hh_ * 0.17), (0.085, 0.004, 0.06), M.flat('st_label', (0.86, 0.80, 0.64), 0.8), rot=(-sl_, 0, 0))
            adopt(lf, lb, text('A', (cx_, TY - 0.0945, tz + 0.006 + hh_ * 0.17), 0.045, M.flat('st_labelink', (0.45, 0.04, 0.04), 0.8), rot=(math.pi / 2 - sl_, 0, 0), name='cone_labeltxt', extrude=0.0))
        # a chalk slate sign leaning on the front loaf row
        sl = box('table_slate', (-4.55, TY - 0.2, tz + 0.13), (0.34, 0.02, 0.24), M.flat('st_slate', (0.13, 0.14, 0.14), 0.8), 0.004, rot=(math.radians(-12), 0, 0))
        adopt(sl, text('AÇÚCAR', (-4.55, TY - 0.214, tz + 0.13), 0.07, M.flat('st_chalk', (0.85, 0.85, 0.80), 0.9), rot=(math.radians(90 - 12), 0, 0), name='slate_txt', extrude=0.0))
        sl['grounded'] = False; sl['hangs'] = True
        empty('MARK_table', (-5.0, TY, 0.875))
        # hand cart on the street edge
        cm = M.planks('st_cart', (0.32, 0.20, 0.09), axis='Y')
        box('cart_bed', (-9.0, 0.6, 0.75), (1.1, 1.8, 0.08), cm, 0.008)
        for sy in (-1, 1): box('cart_side', (-9.0 + sy * 0.55, 0.6, 0.92), (0.05, 1.8, 0.3), cm, 0.006)
        for sx in (-1, 1): spoked_wheel('cart_wheel', (-9.0 + sx * 0.62, 0.9, 0.48), 0.48, (0, math.radians(90), 0), cm, iron_m)
        box('cart_shaft', (-9.0, -0.6, 0.65), (0.6, 1.3, 0.05), cm)
        sack((-9.1, 0.4, 0.8), rnd, sackm); sack((-8.85, 0.95, 0.8), rnd, sackm)
        empty('MARK_cart', (-9.0, 0.6, 0.8))
    else:   # NOW: tram rails, cafe table, bins? (keep it generic), queue posts
        for ry in (-0.8, 0.6):
            for o in (-0.36, 0.36): box('rail', (0, ry + o, 0.005), (80, 0.07, 0.02), M.flat('st_rail', (0.30, 0.30, 0.31), 0.25, 1.0))
        tm = M.flat('st_cafe', (0.05, 0.05, 0.05), 0.4, 0.8)
        for k, cx in enumerate((-5.5, -7.2)):
            cyl('cafe_top', (cx, 2.0, 0.75), 0.35, 0.03, M.flat('st_marble', (0.80, 0.79, 0.76), 0.25), 24); cyl('cafe_leg', (cx, 2.0, 0.37), 0.03, 0.74, tm, 10)
    for k in range(7):   # quay bollards + rope coils (foreground occluders for reverse/low shots)
        bx = -24 + k * 8 + rnd.uniform(-0.8, 0.8)
        lathe('bollard', [(0.16, 0), (0.18, 0.1), (0.14, 0.45), (0.2, 0.55), (0.2, 0.62), (0.0, 0.64)], (bx, -3.65, 0.08), iron_m)
    for k in range(4):
        cx = -12 + k * 6.5
        rope = bpy.data.curves.new('rope', 'CURVE'); rope.dimensions = '3D'; rope.bevel_depth = 0.022; sp = rope.splines.new('POLY')
        pts = []
        for L_ in range(2):
            for j in range(5 * 32):
                t = j / 160; a = t * 5 * 2 * math.pi; r = 0.12 + 0.2 * (t if L_ % 2 == 0 else 1 - t); pts.append((math.cos(a) * r, math.sin(a) * r, 0.025 + L_ * 0.04))
        sp.points.add(len(pts) - 1)
        for p, (x, y, z) in zip(sp.points, pts): p.co = (x, y, z, 1)
        ro = bpy.data.objects.new('ropecoil', rope); ro.location = (cx, -3.2, 0.0); rope.materials.append(M.cloth('st_rope', (0.50, 0.38, 0.22))); link(ro)
    # quay dressing in the reverse_river foreground (API review SR8: bare quay): a fish basket and a net pile with
    # orange cork floats, on the coping (y < -3.5: behind the street-facing cameras, clear of the walk/queue marks)
    wk_ = M.planks('st_wicker', (0.42, 0.29, 0.13), board=0.04, axis='X')
    fb_ = cyl('fishbasket', (-0.9, -3.78, 0.08 + 0.17), 0.24, 0.34, wk_, 20, r2=0.28)
    fk_ = [cyl('fishbasket_rim', (-0.9, -3.78, 0.08 + 0.345), 0.285, 0.03, wk_, 20)]
    fm_ = M.flat('st_fish', (0.62, 0.66, 0.70), 0.3, 0.6)
    for j in range(7):
        a_ = j * 2.4; fk_.append(ico('fishbasket_fish', (-0.9 + 0.13 * math.cos(a_), -3.78 + 0.13 * math.sin(a_), 0.08 + 0.37 + 0.02 * (j % 2)), 0.05, fm_, 2, (2.4, 0.8, 0.6)))
    adopt(fb_, *fk_)
    # open slatted crate of oranges (the net pile read as a brown blob twice, SR6)
    cw2 = M.planks('st_quaycrate', (0.46, 0.30, 0.14), board=0.12, axis='X'); X_, Y_, Z_ = 2.6, -3.8, 0.08
    cr0 = box('orangecrate', (X_, Y_, Z_ + 0.02), (0.66, 0.44, 0.04), cw2, 0.004); ck = []
    for zz in (0.09, 0.20, 0.31):
        for sy in (-1, 1): ck.append(box('orangecrate_slat', (X_, Y_ + sy * 0.21, Z_ + zz), (0.66, 0.018, 0.085), cw2, 0.003))
        for sx in (-1, 1): ck.append(box('orangecrate_slat', (X_ + sx * 0.32, Y_, Z_ + zz), (0.018, 0.40, 0.085), cw2, 0.003))
    for sx in (-1, 1):
        for sy in (-1, 1): ck.append(box('orangecrate_post', (X_ + sx * 0.295, Y_ + sy * 0.185, Z_ + 0.19), (0.032, 0.032, 0.34), cw2))
    om = M.flat('st_orange', (0.90, 0.34, 0.03), 0.5)
    for ix in range(5):
        for iy in range(3): ck.append(ico('orangecrate_orange', (X_ - 0.22 + ix * 0.11, Y_ - 0.11 + iy * 0.11, Z_ + 0.32 + 0.025 * ((ix + iy) % 2)), 0.058, om, 1))
    for (ox, oy) in ((-0.1, 0.0), (0.06, -0.04), (0.14, 0.05)): ck.append(ico('orangecrate_orange', (X_ + ox, Y_ + oy, Z_ + 0.42), 0.058, om, 1))
    adopt(cr0, *ck)
    if era == 'old':
        for k, (bx, by, rz, c) in enumerate(((-10, -8.5, 0.15, (0.35, 0.06, 0.04)), (2.5, -9.5, -0.1, (0.10, 0.16, 0.25)), (15, -8.8, 0.05, (0.30, 0.20, 0.06)))):
            boat((bx, by, -1.0), length=9.5, beam=2.8, rz=math.pi / 2 + rz, rgb=c, seed=k)
    else:
        boat((6, -12, -1.0), rz=math.pi / 2, rgb=(0.85, 0.85, 0.82), seed=9, sail=False)
    # crates on the quay
    cm = M.planks('st_crate', (0.40, 0.26, 0.12), board=0.1)
    for k, (cx, cy) in enumerate(((-6.5, -3.0), (-5.82, -2.95), (7.5, -3.05))):   # 6 cm apart (they passed through each other)
        box('crate', (cx, cy, 0.30), (0.62, 0.5, 0.5), cm, 0.012)
    # more near props toward Rick's ~8 per frame (setmatch): terracotta planters, a wooden bench, a lamp post,
    # stencilled crates by the shop; NOW gets warm accents (cafe chairs in warm wood, terracotta, a yellow bike)
    pot = M.flat('st_terracotta2', (0.55, 0.20, 0.07), 0.85); leafm = M.cloth('st_potleaf', (0.08, 0.26, 0.05))
    for (px, py, pr) in ((5.7, 2.3, 0.26), (-2.6, 2.4, 0.2), (8.2, 2.3, 0.3)):
        pt_ = cyl('pot', (px, py, 0.08 + pr), pr, 2 * pr, pot, 16, r2=pr * 0.8)
        adopt(pt_, shrub('potplant', (px, py, 0.08 + 2 * pr - 0.02), pr * 1.5, seed=int(px * 10)))   # the plant belongs to its own pot
    bm_ = M.planks('st_bench', (0.38, 0.22, 0.09), axis='X')
    bx_ = -7.4 if era == 'old' else -9.8   # NOW: the cafe chairs stand at -7.2 (a chair passed through the bench)
    bn = box('bench', (bx_, 2.25, 0.5), (1.6, 0.42, 0.06), bm_, 0.006)
    adopt(bn, box('bench_back', (bx_, 2.44, 0.8), (1.6, 0.04, 0.36), bm_, 0.006), *[box('bench_leg', (bx_ + sx, 2.25, 0.29), (0.06, 0.38, 0.42), iron_m) for sx in (-0.7, 0.7)])
    lp = lathe('post', [(0.09, 0), (0.07, 0.3), (0.045, 0.4), (0.04, 3.6), (0.0, 3.62)], (-3.7, 1.8, 0.08), iron_m)
    lantern('ST_postlamp', (-3.7, 1.8, 3.62 + 0.12), V['lanterns'] * 0.8)
    sm = M.planks('st_crate2', (0.46, 0.30, 0.13), board=0.1)
    for (cx, cy, cz, sz) in ((6.6, 2.25, 0.08, 0.55), (6.65, 2.25, 0.63, 0.45)):
        box('crate', (cx, cy, cz + sz / 2), (sz, sz * 0.8, sz), sm, 0.012)
        text('ACUCAR' if era == 'old' else 'NATA', (cx, cy - sz * 0.4 - 0.004, cz + sz / 2), sz * 0.22, M.flat('st_stencil', (0.12, 0.08, 0.05), 0.9), name='stencil', extrude=0.0)
    if era == 'now':
        cw = M.planks('st_chairwood', (0.45, 0.24, 0.08), axis='X')
        for cx in (-5.5, -7.2):
            for sx in (-1, 1):
                ch = box('chair', (cx + sx * 0.55, 2.0, 0.45), (0.4, 0.4, 0.04), cw, 0.005)
                adopt(ch, box('chair_back', (cx + sx * 0.72, 2.0, 0.7), (0.04, 0.4, 0.5), cw, 0.005),
                      *[box('chair_leg', (cx + sx * 0.55 + lx, 2.0 + ly, 0.265), (0.03, 0.03, 0.37), cw) for lx in (-0.16, 0.16) for ly in (-0.16, 0.16)])
        yb = M.flat('st_bikeyellow', (0.85, 0.62, 0.04), 0.4)
        tyre = M.flat('st_tyre', (0.08, 0.08, 0.08), 0.8)
        bparts = []
        for wx_ in (9.6, 10.6):   # open tyre rings (a solid black disc fails dark_slabs and reads wrong)
            bpy.ops.mesh.primitive_torus_add(major_radius=0.32, minor_radius=0.03, location=(wx_, 1.95, 0.42), rotation=(math.radians(90), 0, 0))
            tw = bpy.context.active_object; tw.name = 'bike_wheel'; tw.data.materials.append(tyre)
            for c_ in list(tw.users_collection): c_.objects.unlink(tw)
            link(tw); bparts.append(tw)
            bparts += [box('bike_spoke', (wx_, 1.95, 0.42), (0.6, 0.01, 0.01), yb), box('bike_spoke', (wx_, 1.95, 0.42), (0.01, 0.01, 0.6), yb)]
        bf = box('bike_frame', (10.1, 1.95, 0.62), (1.0, 0.05, 0.06), yb); bf['grounded'] = True
        adopt(bf, box('bike_post', (10.3, 1.95, 0.75), (0.05, 0.05, 0.4), yb), *bparts)   # one bike: frame + wheels + spokes
    # cast-iron street drain in the truck-shot foreground (API review SR8: half the frame was bare setts); flat, walkable
    dy_ = -1.75 if era == 'now' else -0.5   # NOW: clear of the tram rails (y -1.16/-0.44 crossed the grate)
    dg_ = M.flat('st_drain', (0.10, 0.10, 0.10), 0.5, 0.8); dr_ = box('drain_frame', (-5.3, dy_, 0.004), (0.62, 0.42, 0.008), dg_)
    adopt(dr_, *[box('drain_bar', (-5.3 - 0.24 + k * 0.06, dy_, 0.010), (0.025, 0.34, 0.006), dg_) for k in range(9)])
    # (puddles tried Dec 21: they mirrored the bright sky and read as blue cut-outs on the setts, so none; helper kept)
    # street lanterns on wall brackets (lit only at dusk)
    lan = []
    for k, lx in enumerate((-6.0, 3.4, 12.0)):
        lan.append(lantern(f'ST_lantern{k}', (lx, FY - 0.55, 3.0), V['lanterns'], wall_y=FY))
    # ---- light: sky world, sun, fill; _CHR twins for the character light linking (rvk7 convention)
    import rickset as RS
    sun_dir = Vector(V['sun_pos']).normalized()   # direction TO the sun
    hdr = os.path.join(M.PH, 'hdri', 'kloofendal_48d_partly_cloudy_puresky_2k.hdr')
    RS.sky_grad(zen=V['sky_zen'], hor=V['sky_hor'], strength=V['sky_S'], sun_glow=(sun_dir, 0.6))
    if os.path.exists(hdr) and variant != 'QUEUE_DUSK':
        w = sc.world; N_, L_ = w.node_tree.nodes, w.node_tree.links; out = next(n for n in N_ if n.type == 'OUTPUT_WORLD')
        bg_grad = out.inputs['Surface'].links[0].from_node
        tc_ = N_.new('ShaderNodeTexCoord'); mp_ = N_.new('ShaderNodeMapping'); mp_.inputs['Rotation'].default_value[2] = math.radians(200)
        env = N_.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(hdr, check_existing=True)
        L_.new(tc_.outputs['Generated'], mp_.inputs['Vector']); L_.new(mp_.outputs['Vector'], env.inputs['Vector'])
        # Rick pop report (Dec 20): saturated blue sky + white clouds. Nishita blue base (sun disc off), HDRI clouds
        # keyed by luminance and mixed to white on top; the old gradient only stays for dusk
        sk_ = N_.new('ShaderNodeTexSky'); sk_.sky_type = 'NISHITA'; sk_.sun_disc = False
        sk_.sun_elevation = max(math.asin(max(min(sun_dir.z, 1.0), -1.0)), math.radians(12))
        sk_.sun_rotation = math.atan2(sun_dir.y, sun_dir.x) - math.pi / 2; sk_.air_density = 1.0; sk_.dust_density = 0.3
        bw_ = N_.new('ShaderNodeRGBToBW'); L_.new(env.outputs['Color'], bw_.inputs['Color'])
        ck_ = N_.new('ShaderNodeMapRange'); ck_.inputs['From Min'].default_value = 0.55; ck_.inputs['From Max'].default_value = 1.0
        L_.new(bw_.outputs['Val'], ck_.inputs['Value'])
        skS = N_.new('ShaderNodeVectorMath'); skS.operation = 'SCALE'; skS.inputs['Scale'].default_value = V.get('nishita_S', 0.40)
        L_.new(sk_.outputs['Color'], skS.inputs[0])
        mx_ = N_.new('ShaderNodeMix'); mx_.data_type = 'RGBA'; mx_.blend_type = 'MIX'
        L_.new(ck_.outputs['Result'], mx_.inputs['Factor']); L_.new(skS.outputs['Vector'], mx_.inputs[6])
        mx_.inputs[7].default_value = (0.95, 0.95, 0.95, 1.0)
        L_.new(mx_.outputs[2], bg_grad.inputs['Color']); bg_grad.inputs['Strength'].default_value = 1.0
    M.ambient_cut(0.6 if variant != 'QUEUE_DUSK' else 0.85)   # sky lights the set at 0.6x, camera still sees the full sky (deeper Rick shade)
    sd = bpy.data.lights.new('ST_sun', 'SUN'); sd.energy = V['sun_E']; sd.color = V['sun_rgb']; sd.angle = math.radians(1.2 if variant != 'QUEUE_DUSK' else 14.0)   # soft moon/sky key: hard shadow left a black wall strip
    so = bpy.data.objects.new('ST_sun', sd); link(so, coll('LIGHTS'))
    so.rotation_euler = sun_dir.to_track_quat('Z', 'Y').to_euler()
    fd = bpy.data.lights.new('ST_fill', 'AREA'); fd.energy = V['fill_E'] * 6;   # x0.3 (setmatch L10 Dec 21: shadows still too lifted)
    fd.color = V['fill_rgb']; fd.size = 30
    fo = bpy.data.objects.new('ST_fill', fd); fo.location = (0, -25, 12); fo.rotation_euler = (math.radians(70), 0, 0); link(fo, coll('LIGHTS'))
    fo.data.cycles.cast_shadow = False if hasattr(fo.data, 'cycles') else None
    # street bounce: sunlit setts/pavement light the undersides of balconies, sills and lintels (they rendered near-black)
    bd = bpy.data.lights.new('ST_bounce', 'AREA'); bd.energy = V['fill_E'] * 1.5; bd.color = (1.0, 0.86, 0.70) if variant != 'QUEUE_DUSK' else (0.55, 0.65, 1.0); bd.shape = 'RECTANGLE'; bd.size = 40; bd.size_y = 4
    bo = bpy.data.objects.new('ST_bounce', bd); bo.location = (0, FY - 2.0, 0.4); bo.rotation_euler = (math.radians(180 - 20), 0, 0); link(bo, coll('LIGHTS'))
    bo.visible_shadow = False; bd.use_shadow = False
    for L in [so] + lan + [bpy.data.objects['ST_shopglow']]:
        if L.data.energy <= 0: continue
        t = L.copy(); t.data = L.data.copy(); t.name = L.name + '_CHR'; link(t, coll('LIGHTS'))
        t.hide_render = True   # enabled by lightlink.apply() once the cast is in the blend
        L['chr_twin'] = t.name
    # ---- FX
    fxc = coll('FX')
    if variant == 'QUEUE_DUSK':   # people are home: warm windows here and across the river (Rick night: warm points over blue shade)
        rw = random.Random(5); wl = M.emit('st_winlit', (1.0, 0.56, 0.20), 0.9); fl_ = M.emit('st_fblit', (1.0, 0.60, 0.22), 2.0)
        for o in [o for o in SET.objects if o.name.startswith('win_hole')]:
            if rw.random() < 0.45: o.data.materials[0] = wl
        for o in [o for o in SET.objects if o.name.startswith('fb_house')]:
            w_, d_, h_ = o.dimensions
            for _ in range(3):
                if rw.random() < 0.6: box('fb_lit', (o.location.x + rw.uniform(-.35, .35) * w_, o.location.y + 3.05, o.location.z + rw.uniform(-.3, .3) * h_), (0.9, 0.06, 1.3), fl_)
    # every light shaft names its source (setcheck.light_sources): a lit window with a light behind it, or the sun.
    # Owner Dec 20: shafts from a closed door with nothing lit behind it are not allowed.
    if 'rays_window' in V['fx']:   # warm display-window glow across the queue at dusk (S17)
        FX.light_rays('fx_rays_window', (2.15, FY - 0.08, 1.7), (0.1, -1.0, -0.5), length=3.5, width=1.5, count=4, coll=fxc, rgb=(1.0, 0.72, 0.40), strength=0.18)
        bpy.data.objects['fx_rays_window']['source'] = 'shop_glass'
    if 'rays_sun' in V['fx']:    # morning sun shafts over the door (S23)
        FX.light_rays('fx_rays_sun', (2.0, FY - 0.6, 4.5), tuple(-sun_dir), length=5.5, width=1.5, count=4, coll=fxc, rgb=(1.0, 0.92, 0.75), strength=0.14)
        bpy.data.objects['fx_rays_sun']['source'] = 'ST_sun'
    if 'gulls' in V['fx']: FX.birds('fx_gulls', (-30, -14, 9), (30, -10, 11), count=4, coll=fxc)
    if 'pigeons' in V['fx']: FX.birds('fx_pigeons', (-25, 0, 6), (25, 2, 7.5), count=3, span=0.55, flap_hz=5.0, rgb=(0.45, 0.47, 0.50), period=3.0, coll=fxc, seed=11)
    if 'dust' in V['fx']: FX.motes('fx_dust', (-14, -3.2, 0.2), (14, FY - 0.2, 3.0), count=500, size=0.005, vel=(0.12, 0.02, 0.01), turb=0.2, coll=fxc, rgb=(1.0, 0.92, 0.78), emit=0.05)
    if 'motes_lantern' in V['fx']:
        for k, L in enumerate(lan):
            x, y, z = L.location; FX.motes(f'fx_lmotes{k}', (x - 1.2, y - 1.4, z - 1.6), (x + 1.2, y + 0.4, z + 0.6), count=160, size=0.006, coll=fxc, rgb=(1.0, 0.8, 0.5), emit=0.4, seed=20 + k)
    sc.cycles.volume_bounces = 0
    # aerial haze: a local volume slab over the river only (a world volume would black out the sky)
    hz = box('fx_haze', (0, -120, 10), (897, 219, 39.9), M.flat('st_hazedummy', (1, 1, 1)), c=fxc)
    hm = bpy.data.materials.new('st_haze'); hm.use_nodes = True; hN = hm.node_tree.nodes; hN.remove(hN['Principled BSDF'])
    hv = hN.new('ShaderNodeVolumeScatter'); hv.inputs['Density'].default_value = 0.006 if variant != 'QUEUE_DUSK' else 0.008
    hv.inputs['Color'].default_value = (0.80, 0.86, 0.95, 1) if variant != 'QUEUE_DUSK' else (0.45, 0.55, 0.90, 1)
    hm.node_tree.links.new(hv.outputs[0], hN['Material Output'].inputs['Volume']); hz.data.materials[0] = hm; hz.visible_shadow = False
    # ---- marks + suggested cameras
    empty('MARK_shopdoor', (0, FY - 0.35, 0.08)); empty('MARK_walk_start', (-8.0, 1.0, 0.08)); empty('MARK_walk_end', (-0.9, 1.0, 0.08))
    for k in range(12): empty(f'MARK_queue_{k}', (0.9 + k * 0.75, 1.2 + (0.25 if k % 2 else 0.0), 0.08))
    cams = {
        'CAM_wide_front': ((0.5, -3.2, 1.5), (86, 0, 0), 20),
        'CAM_truck_S08': ((-5.5, -2.8, 1.35), (88, 0, -8), 24),
        'CAM_door_close': ((0.9, -0.3, 1.45), (86, 0, 18), 35),
        'CAM_reverse_river': ((1.0, 2.0, 1.6), (85, 0, 180), 24),
    }
    for n, (loc, rot, lens) in cams.items():
        cd = bpy.data.cameras.new(n); cd.lens = lens; cd.sensor_width = 36
        co = bpy.data.objects.new(n, cd); co.location = loc; co.rotation_euler = tuple(math.radians(a) for a in rot); link(co, coll('MARKS'))
    sc.camera = bpy.data.objects['CAM_wide_front']
    # light-linking collections hold the receivers; give the set ONE dummy so empty INCLUDE never lights the set
    return sc

def still(out, cam, pct=25, spp=16):
    sc = bpy.context.scene; sc.camera = bpy.data.objects[cam]; sc.render.resolution_percentage = pct; sc.cycles.samples = spp
    sc.render.filepath = out; bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    variant, outb = a[0], a[1]
    build(variant)
    import rickify; rickify.P['SAT'] = 1.3; rickify.P['CREVICE'] = 0.7; rickify.apply()   # Rick surface look + dark AO contacts (setmatch set_ink/chroma)
    import setcheck; setcheck.all_sets('SET_STREET')   # coplanar, floating props, black slabs, light sources (owner Dec 20)
    import foliage_pass; print('FOLIAGE', foliage_pass.apply())   # Rick-like bushes, trees and grass (owner Dec 22), after the gates: they judge the props
    try: bpy.ops.file.pack_all()   # textures travel inside the blend (PC / cloud / assembly)
    except Exception as e: print('PACK_WARN', e)
    bpy.ops.wm.save_as_mainfile(filepath=outb, compress=True)
    if '--still' in a:
        i = a.index('--still'); fr = int(os.environ.get('FRAME', '30')); bpy.context.scene.frame_set(fr)
        for cam in a[i + 2].split(','):
            still(a[i + 1].replace('.png', f'_{cam}.png'), cam, int(a[i + 3]), int(a[i + 4]))
    print('STREET_OK', variant, outb)
