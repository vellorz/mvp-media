"""foliage_pass.py: swap plain foliage for rick_tree.py foliage inside a finished set or journey blend, in place.

  blender -b IN.blend -P foliage_pass.py -- OUT.blend        (or: python(bpy) foliage_pass.py IN.blend OUT.blend)
  from a set builder, after everything stands: import foliage_pass; foliage_pass.apply()

Objects keep their name, collections, light links and visibility; only their mesh changes, plus new children for loose leaves
and one new mesh of grass blades per lawn. Never touches cards, characters, cameras or lights. A second run does nothing.
"""
import bpy, os, sys, re, random
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rick_tree as R

FAR = ('gt_towntree', 'fb_tree')                                 # single balls standing for whole trees
LAWNS = {'RK_verge_L': 70, 'RK_verge_R': 70, 'gt_lawn': 45}      # flat green sheets -> tufts per square metre
MEADOW = ('gt_hill', 'gt_street')                                # big ground meshes: blades only where the lens can get close
PROPS = ('gt_pot', 'crate', 'barrel', 'gt_bench', 'gt_cart', 'gt_planter', 'gt_basket', 'gt_trough', 'sack', 'bench', 'pot', 'gt_stone', 'gt_well')
FLAGS = ('visible_shadow', 'visible_camera', 'visible_diffuse', 'visible_glossy', 'hide_render')


def _root(o): return re.sub(r'\.\d+$', '', o.name)


def _objs(*roots): return sorted((o for o in bpy.data.objects if o.type == 'MESH' and _root(o) in roots), key=lambda o: o.name)


def _bbox(o):
    c = [o.matrix_world @ Vector(v) for v in o.bound_box]
    return Vector([min(p[i] for p in c) for i in range(3)]), Vector([max(p[i] for p in c) for i in range(3)])


def _like(new, old):
    """put new where old lives and give it old's visibility"""
    for c in list(new.users_collection): c.objects.unlink(new)
    for c in old.users_collection: c.objects.link(new)
    for f in FLAGS: setattr(new, f, getattr(old, f))


def _scratch():
    c = bpy.data.collections.new('rk_scratch'); bpy.context.scene.collection.children.link(c); return c


def cypresses(tmp):
    n = 0
    for i, o in enumerate(_objs('gt_cypress')):
        a, b = _bbox(o); r = (b.x - a.x) / 2; new = R.cypress('gt_cypress_', (0, 0, 0), (b.z - a.z), r, seed=20 + i, coll=tmp)
        leaves = new.children[0]; o.modifiers.clear(); o.data = new.data; o['foliage'] = 'clump'
        o.location, o.rotation_euler, o.scale = ((a.x + b.x) / 2, (a.y + b.y) / 2, a.z), (0, 0, 0), (1, 1, 1)
        leaves.parent = o; _like(leaves, o); bpy.data.objects.remove(new); n += 1
    return n


def far_trees():
    n = 0
    for i, o in enumerate(_objs(*FAR)):
        a, b = _bbox(o); w = max(b.x - a.x, b.y - a.y); o.modifiers.clear(); o.data = R.far_tree_mesh(i); o['foliage'] = 'far'
        o.location, o.rotation_euler, o.scale = ((a.x + b.x) / 2, (a.y + b.y) / 2, a.z), (0, 0, i * 2.4), (w * 1.05, w * 1.05, (b.z - a.z) * .85); n += 1
    return n


def leafy(tmp):
    """bushes and potted trees made by the first rick_tree.py: same place and size, new mesh and materials"""
    n = 0
    for co in [o for o in bpy.data.objects if o.type == 'MESH' and _root(o).endswith('clumps') and not o.get('foliage')]:
        root = _root(co)[:-6]; tr = co.parent if co.parent and _root(co.parent) == root + 'trunk' else None
        lv = next((c for c in (tr or co).children if _root(c) == root + 'leaves'), None)
        if lv is None: continue
        if tr:
            new = R.tree(root + '_n', tr.location, crown_z=tr.location.z + 1.845, coll=tmp); tr.data = new.data; tr['foliage'] = 'trunk'
            src = {'clumps': co, 'leaves': lv}
            for c in list(new.children): t = src[_root(c)[-6:]]; t.data = c.data; t['foliage'] = 'clump' if t is co else 'leaf'; bpy.data.objects.remove(c)
            R.sway(lv, .012)
        else:
            w = max(co.dimensions.x / co.scale.x, co.dimensions.y / co.scale.y) / 1.2
            new = R.bush(root + '_n', (0, 0, 0), w, w * .82, leaf=w * .068, seed=sum(map(ord, co.name)), coll=tmp); c = new.children[0]
            co.data, lv.data = new.data, c.data; co['foliage'], lv['foliage'] = 'clump', 'leaf'; bpy.data.objects.remove(c); R.sway(lv, .009)
        bpy.data.objects.remove(new); n += 1
    return n


def _put(o, new, at):
    """give o the mesh of a freshly built plant, standing at the world point at; the loose leaves become o's child"""
    lv = new.children[0]; o.modifiers.clear(); o.data = new.data; o['foliage'] = 'clump'; o.matrix_world = Matrix.Translation(at)
    lv.parent = o; lv.matrix_parent_inverse = Matrix(); _like(lv, o); bpy.data.objects.remove(new)


def _union(os):
    bb = [_bbox(o) for o in os]
    return Vector([min(a[i] for a, _ in bb) for i in range(3)]), Vector([max(b[i] for _, b in bb) for i in range(3)])


def old_balls(tmp):
    """plants from set versions before rick_tree.py, still inside older journey blends: a ball with ball children, the ball tree,
    egg-shaped shrubs. Any object whose name says plant and that is still untagged green counts."""
    import foliagecheck as FC
    n = 0; green = lambda o: any(FC._green(m) for m in o.data.materials); bpy.context.view_layer.update()
    for tk in _objs('gt_olivetrunk'):                                  # tree: trunk + 35 balls
        balls = [c for c in tk.children if _root(c) == 'gt_olive' and not c.get('foliage')]
        if not balls: continue
        a, b = _union(balls); base = _bbox(tk)[0]; new = R.tree('gt_olive_n', base, crown_z=(a.z + b.z) / 2, crown_w=(b.x - a.x) * .92, coll=tmp)
        for c in balls[1:]: bpy.data.objects.remove(c)
        tk.modifiers.clear(); tk.data = new.data; tk['foliage'] = 'trunk'; tk.matrix_world = Matrix.Translation(base); keep = balls[0]
        for c in list(new.children):
            if _root(c).endswith('clumps'): t = keep; t.modifiers.clear(); t.data = c.data; t['foliage'] = 'clump'; bpy.data.objects.remove(c)
            else: t = c; _like(t, tk)
            t.parent = tk; t.matrix_parent_inverse = Matrix(); t.matrix_basis = Matrix()
        bpy.data.objects.remove(new); n += 1
    for o in [o for o in bpy.data.objects if o.type == 'MESH' and re.search(r'plant|shrub|bush|hedge|topiary', _root(o), re.I)]:
        try: r = _root(o)
        except ReferenceError: continue                                # went away with its parent plant
        if o.get('foliage') or r.endswith(('_leaf', '_stem', 'leaves', 'clumps')) or 'planter' in r or not green(o): continue
        kids = [c for c in o.children if _root(c) in (r + '_leaf', r + '_stem')]; a, b = _union([o] + [c for c in kids if _root(c).endswith('_leaf')])
        stems = [c for c in kids if _root(c).endswith('_stem')]
        if stems: a.z = _union(stems)[0].z      # down to the soil: the stem goes
        for c in kids: bpy.data.objects.remove(c)
        w, h = max(b.x - a.x, b.y - a.y), b.z - a.z; big = w > 1.5
        new = R.bush(r + '_n', (0, 0, 0), w * .86, h * .95, n_clumps=16 if big else 9 if w > .7 else 7, leaves=80 if big else 45, leaf=min(.055, w * .06), seed=n + 3, coll=tmp)
        _put(o, new, ((a.x + b.x) / 2, (a.y + b.y) / 2, a.z)); n += 1
    return n


def _standing():
    """floor boxes of everything that stands in the grass (crates, pots, barrel, bench, cart), so no plant grows through it"""
    out = []; bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o.type != 'MESH' or o.get('foliage') or o.hide_render or not o.name.startswith(PROPS): continue
        a, b = _bbox(o)
        if a.z < .45 and b.z > .08 and max(b.x - a.x, b.y - a.y) < 2.8: out.append((a.x, a.y, b.x, b.y))
    return out


def _clear(boxes, x, y, r): return all(x + r < a or x - r > c or y + r < b or y - r > d for a, b, c, d in boxes)


def lawns(tmp):
    """verge mounds (plain green lumps in a row) -> a few low leafy bushes; flat sheets -> blades"""
    n = 0; boxes = _standing()
    for v in ('RK_verge_L', 'RK_verge_R'):
        for o in [o for o in bpy.data.objects if re.match(v + r'_clump\d+(\.\d+)?$', o.name)]:
            k = int(re.match(v + r'_clump(\d+)', o.name).group(1)); a, b = _bbox(o)
            w = .42 + .05 * (k % 5)
            if k % 6 != 2 or not _clear(boxes, (a.x + b.x) / 2, (a.y + b.y) / 2, w * .72): bpy.data.objects.remove(o); continue
            new = R.bush(v + '_low', (0, 0, 0), w, w * .75, leaf=.034, seed=k, coll=tmp); lv = new.children[0]
            o.modifiers.clear(); o.data = new.data; o['foliage'] = 'clump'; o.location, o.rotation_euler, o.scale = ((a.x + b.x) / 2, (a.y + b.y) / 2, .02), (0, 0, k), (1, 1, 1)
            lv.parent = o; _like(lv, o); bpy.data.objects.remove(new); n += 1
    for i, o in enumerate(_objs('RK_verge_L_clumptuft', 'RK_verge_R_clumptuft', 'gt_lawn_clumptuft')):
        p = o.matrix_world.translation
        if not _clear(boxes, p.x, p.y, .20): bpy.data.objects.remove(o); continue
        o.data = R.tuft_mesh(i); o['foliage'] = 'grass'
    for i, o in enumerate(_objs(*LAWNS)):
        a, b = _bbox(o); g = R.grass(_root(o) + '_clumpblades', [(a.x, a.y, b.x, b.y)], b.z, LAWNS[_root(o)], seed=i + 1, avoid=boxes); _like(g, o); n += 1
    return n


def meadow(area=(-26, -12, 26, 24), count=16000):
    """scattered tufts on open ground, only where the ground is what you would see from above"""
    import numpy as np
    ground = _objs(*MEADOW)
    if not ground: return 0
    sc = bpy.context.scene; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); rnd = random.Random(8); pts = []
    for _ in range(count):
        x, y = rnd.uniform(area[0], area[2]), rnd.uniform(area[1], area[3])
        if R.noise.noise(Vector((x * .8, y * .8, 3))) < rnd.uniform(-.45, .45): continue
        hit, p, nrm, _, ob, _ = sc.ray_cast(dg, Vector((x, y, 60)), Vector((0, 0, -1)))
        if hit and _root(ob) in MEADOW and nrm.z > .6: pts.append(p)
    if not pts: return 0
    P, G = R._blades(np.random.default_rng(5), len(pts) * 8, .09, .10, .27, .009)
    P += np.repeat(np.array(pts), 8, 0)[:, None, :]; o = bpy.data.objects.new('gt_meadow_clumpblades', R._blade_mesh('gt_meadow_clumpblades', P, G))
    o['foliage'] = 'grass'; R.sway(o, .035, True); _like(o, ground[0]); return len(pts)


def flowers():
    """window-box flowers: the round green blobs under the blooms become leaves (one shared mesh per colour)"""
    import bmesh
    n = 0
    for me in [m for m in bpy.data.meshes if re.match(r'st_bloom_\d', m.name) and not m.get('foliage')]:
        k = next((i for i, m in enumerate(me.materials) if m and m.name.startswith('st_leafB')), None)
        if k is None: continue
        rnd = random.Random(n); bm = bmesh.new(); bm.from_mesh(me); low = [v for v in bm.verts if v.co.z < .06 and any(f.material_index == k for f in v.link_faces)]
        c = sum((v.co for v in low), Vector()) / max(1, len(low)); V, F = [], []
        for _ in range(46):
            d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(.3, .7))).normalized()
            R._leaf(V, F, rnd, c + Vector((d.x * .088, d.y * .07, d.z * .045)), (d + Vector([rnd.gauss(0, .35) for _ in range(3)])).normalized(), rnd.uniform(.017, .027))
        vs = [bm.verts.new(v) for v in V]
        for f in F: bm.faces.new([vs[i] for i in f]).material_index = len(me.materials)
        bm.to_mesh(me); bm.free(); me.materials[k] = R._mat('rk_bush_clump_28', R._clump_mat(R.GREEN, 28, .012)); me.materials.append(R._mat('rk_bush_leaf', R._leaf_mat(R.LEAF)))
        me['foliage'] = 1; n += 1
    return n


def apply():
    sc = bpy.context.scene
    if sc.get('foliage_pass'): print('FOLIAGE already done'); return
    tmp = _scratch(); r = dict(cypress=cypresses(tmp), far_trees=far_trees(), leafy=leafy(tmp), old_balls=old_balls(tmp), lawns=lawns(tmp), flowers=flowers(), meadow_tufts=meadow())
    for o in list(tmp.objects): bpy.data.objects.remove(o)
    bpy.data.collections.remove(tmp); sc['foliage_pass'] = 1; print('FOLIAGE', r); return r


if __name__ == '__main__':
    av = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if len(av) == 2: bpy.ops.wm.open_mainfile(filepath=os.path.abspath(av[0]))
    apply(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(av[-1]), compress=True); print('SAVED', av[-1], flush=True); os._exit(0)
