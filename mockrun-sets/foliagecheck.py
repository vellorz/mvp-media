"""foliagecheck.py: fails a blend whose plants are plain green balls or cones, or whose near lawn is a flat green sheet.

  python(bpy) foliagecheck.py BLEND [CAMERA ...] [--frames 1,60,120]      exit 1 on FAIL
Looks through each camera with a 36 x 64 grid of rays (every camera in the file when none is named):
  BALL   a green object that is one smooth round lump covers over 0.1 % of the frame (3 rays)
  SHEET  green ground nearer than 9 m covers over 2 % of the frame and under a quarter of it is grass blades
  FAR    a background-only tree (rick_tree.far_tree_mesh) stands nearer than 12 m
Characters are see-through to it. It judges shape, not beauty: still look at one frame beside Rick.
"""
import bpy, bmesh, sys, os, re
from mathutils import Vector


def _green(m, memo={}):
    if m and m.name in memo: return memo[m.name]
    r = _green_(m)
    if m: memo[m.name] = r
    return r


def _green_(m):
    if not m or not m.node_tree: return False
    for n in m.node_tree.nodes:
        cs = [s.default_value for s in n.inputs if s.type == 'RGBA' and not s.is_linked] + ([e.color for e in n.color_ramp.elements] if n.type == 'VALTORGB' else [])
        if any(c[1] > 1.25 * c[0] and c[1] > 1.5 * c[2] and c[1] > .02 for c in cs): return True
    return False


def _ball(o, dg, memo={}):
    """one lump, nearly fills its own convex hull, and has no big flat side (so doors, shutters and boxes pass)"""
    if o.name in memo: return memo[o.name]
    r = False; ev = o.evaluated_get(dg); me = ev.to_mesh()
    if 12 <= len(me.vertices) < 60000:
        bm = bmesh.new(); bm.from_mesh(me); area = sum(f.calc_area() for f in bm.faces) or 1; side = {}
        for f in bm.faces: k = tuple(round(x * 4) for x in f.normal); side[k] = side.get(k, 0) + f.calc_area()
        vol = abs(bm.calc_volume(signed=True)); hull = bmesh.ops.convex_hull(bm, input=bm.verts)['geom']
        hb = bmesh.new(); vm = {}
        for f in (g for g in hull if isinstance(g, bmesh.types.BMFace)):
            hb.faces.new([vm.setdefault(v.index, None) or vm.__setitem__(v.index, hb.verts.new(v.co)) or vm[v.index] for v in f.verts])
        bmesh.ops.recalc_face_normals(hb, faces=hb.faces); hv = abs(hb.calc_volume()) or 1; hb.free(); bm.free()
        r = vol / hv > .85 and max(side.values()) / area < .20
    ev.to_mesh_clear(); memo[o.name] = r; return r


def _skip(o, memo={}):
    if o.name not in memo:
        memo[o.name] = bool(re.search(r'_SHW|card|face|body|arm|leg|hat', o.name, re.I)) or any(re.match(r'(CHR|SHC)_', c.name) for c in o.users_collection)
    return memo[o.name]


def check(cam, dg, nx=36, ny=64):
    sc = bpy.context.scene; mw = cam.matrix_world; org = mw.translation; fr = [mw @ v for v in cam.data.view_frame(scene=sc)]
    tr, br, bl, tl = fr; balls, sheet, blades, near = {}, 0, 0, {}; N = nx * ny
    for j in range(ny):
        for i in range(nx):
            u, v = (i + .5) / nx, (j + .5) / ny; d = ((tl.lerp(tr, u)).lerp(bl.lerp(br, u), v) - org).normalized(); p = org.copy(); dist = 0.0
            for _ in range(12):
                hit, q, nrm, idx, o, _m = sc.ray_cast(dg, p, d)
                if not hit or not _skip(o): break
                dist += (q - p).length + .001; p = q + d * .001
            if not hit or _skip(o): continue
            dist += (q - p).length; kind = o.get('foliage')
            if kind == 'grass': blades += dist < 9; continue
            if kind == 'far' and dist < 12: near[o.name] = near.get(o.name, 0) + 1
            if kind: continue
            ev = o.evaluated_get(dg); ms = ev.material_slots; me = ev.data
            mat = ms[me.polygons[idx].material_index].material if ms and hasattr(me, 'polygons') and idx < len(me.polygons) else None
            if not _green(mat): continue
            if abs(nrm.z) > .8 and dist < 9 and max(o.dimensions) > 1.5: sheet += 1
            elif _ball(o, dg): k = re.sub(r'[\d.]+$', '', o.name); balls[k] = balls.get(k, 0) + 1
    bad = [f'BALL {k} {100 * n / N:.1f} %' for k, n in balls.items() if n / N > .001]
    if sheet / N > .02 and blades < .25 * (sheet + blades): bad.append(f'SHEET flat green {100 * sheet / N:.1f} %, blades {100 * blades / N:.1f} %')
    return bad + [f'FAR {k} too close' for k in near]


if __name__ == '__main__':
    av = sys.argv[1:]; frames = None
    if '--frames' in av: i = av.index('--frames'); frames = [int(x) for x in av[i + 1].split(',')]; del av[i:i + 2]
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(av[0])); sc = bpy.context.scene; fails = 0
    cams = [bpy.data.objects[c] for c in av[1:]] or [o for o in bpy.data.objects if o.type == 'CAMERA']
    for f in frames or [sc.frame_current]:
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        for c in cams: bad = check(c, dg); fails += len(bad); print('FAIL' if bad else 'PASS', c.name, f'f{f}', '; '.join(bad))
    print('FOLIAGECHECK', 'FAIL' if fails else 'PASS', flush=True); os._exit(1 if fails else 0)
