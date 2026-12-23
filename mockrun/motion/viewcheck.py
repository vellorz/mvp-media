"""viewcheck.py -- OUT.json : what the camera sees between the people (owner Dec 23 21:05Z, rules 6 and 7: "terrain and setting must never visibly end"; "walls, coins, clothing and props all need visible grain").
A grid of rays through the picture on LOOKS frames of every shot; people are left out.
  END     where the ground meets nothing but sky: on more than BARE of the picture's width no house, hill, tree, haze or sea stands between the end of the ground and the sky, or the camera looks past the ground into empty space under the horizon (a sea or plain that goes on for more than 300 m is a horizon, a dune's crest is no end)
  PLAIN   one thing of the set covers more than AREA of the picture and its material has neither picture nor pattern: one smooth colour (coins and other props: PROP, when it covers more than PAREA)
END knows a horizon that is meant (a sea, a desert) only from scene property view_ok = [{"kind","what","why","crop"}]. PLAIN proves that a pattern is there, not that it can be seen or looks like Rick's: that stays with setmatch.py, setscan and eyes.
Limits set by eye on the Lisbon queue (f1265-1290) and coins (f1240). Result line: VIEWCHECK OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene; NX, NY, LOOKS, BARE, AREA, PAREA, FAR = 54, 96, 8, .03, .03, .004, 300.
GROUND = re.compile(r'(^|_)(Grid|land|ground|terrain|floor|paving|street|road|pavement|kerb|quay|lawn|grass|field|yard|deck|plaza|path|calcada|tram_track|track|slab|cobble)', re.I); SKY = re.compile(r'(sky|cloud|sun(?!beam)|moon|star(?!t)|horizon_glow|bird|gull)', re.I); SOFT = re.compile(r'(_SHW|SHWL|contact\d|smoke|puff|shadow|glow|halo|spark|steam|dust|flame|beam|smear|fx_|FX_)', re.I)
OKS = [w for w in json.loads(sc.get('view_ok', '[]')) if w.get('kind') and w.get('what') and w.get('why')]
def top(o):
    while o.parent: o = o.parent
    return o
def moves(o):
    while o:
        if o.animation_data and (o.animation_data.action or o.animation_data.drivers) or o.constraints: return True
        o = o.parent
    return False
class Tree:
    """all the things in one search tree, in world space: 100 times faster than asking the scene"""
    def __init__(s, L):
        V, P, s.own, s.mi, n = [], [], [], [], 0; dg = bpy.context.evaluated_depsgraph_get()
        for o in L:
            e = o.evaluated_get(dg); me = e.to_mesh()
            if me is None or not len(me.polygons): continue
            v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); M = np.array(o.matrix_world); V.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); P += [[i + n for i in p.vertices] for p in me.polygons]; s.own += [o] * len(me.polygons); s.mi += [p.material_index for p in me.polygons]; n += len(me.vertices); e.to_mesh_clear()
        s.t = BVHTree.FromPolygons(np.concatenate(V).tolist(), P) if P else None
    def ray(s, a, d):
        h = s.t.ray_cast(a, d) if s.t else (None,)
        return None if h[0] is None else (h[3], h[0], s.own[h[2]], s.mi[h[2]])
_M = {}
def grain(o, i):
    """has the material a picture or a pattern?"""
    m = o.material_slots[i].material if o.material_slots and i < len(o.material_slots) else None
    if m is None: return bool(re.search('poster|pic_|note|text', o.name))
    if m.name not in _M:
        def deep(t): return any(n.type in ('TEX_IMAGE', 'TEX_NOISE', 'TEX_WAVE', 'TEX_VORONOI', 'TEX_BRICK', 'TEX_MUSGRAVE', 'TEX_CHECKER', 'TEX_WHITE_NOISE', 'ATTRIBUTE', 'VERTEX_COLOR', 'TEX_COORD', 'UVMAP') and any(x.is_linked for x in n.outputs) or n.type == 'GROUP' and n.node_tree and deep(n.node_tree) for n in t.nodes)
        _M[m.name] = bool(m.use_nodes and m.node_tree and deep(m.node_tree)) or bool(re.search('ink|dark|gap|joint|glow|glass|lens|metal_black|sky|back|poster|pic|text', m.name, re.I)) or any(n.type == 'EMISSION' for n in (m.node_tree.nodes if m.use_nodes else []))
    return _M[m.name]
F, tested, END, PL, WHAT = [], 0, {}, {}, {}; DBG = os.environ.get('DBG')
for S, (f0, f1) in (R.shots() or {'S': (sc.frame_start, sc.frame_end + 1)}).items():
    a, b = max(f0, sc.frame_start), min(f1, sc.frame_end + 1)
    if b <= a: continue
    NM = tuple(c.name for c in R.chars(S)) or ('\0',); sc.frame_set(a); L = [o for o in sc.objects if o.type in ('MESH', 'CURVE') and R.ever(o) and o.visible_camera and not o.name.startswith(NM) and not top(o).name.startswith(NM) and not (SOFT.search(o.name) and not SKY.search(o.name))]; ST = Tree([o for o in L if not moves(o)]); MV = [o for o in L if moves(o)]
    for f in sorted({int(x) for x in np.linspace(a, b - 1, LOOKS)}):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera; M = cam.matrix_world.normalized(); C = M.translation; fr = [v[:] for v in cam.data.view_frame(scene=sc)]; x0, x1, y0, y1 = min(v[0] for v in fr), max(v[0] for v in fr), min(v[1] for v in fr), max(v[1] for v in fr); W = np.full((NY, NX), '', object); K = {}; tested += 1; DZ = np.zeros((NY, NX)); TR = [ST, Tree([o for o in MV if R.shown(o)])]
        for iy in range(NY):
            for ix in range(NX):
                d = (M.to_3x3() @ Vector((x0 + (x1 - x0) * (ix + .5) / NX, y1 - (y1 - y0) * (iy + .5) / NY, fr[0][2]))).normalized(); s = C; DZ[iy, ix] = d.z; t = 'sky'
                for _ in range(20):
                    h = min((x for x in (T.ray(s, d) for T in TR) if x), key=lambda x: x[0], default=None)
                    if not h: break
                    _, p, o, mi = h
                    if not R.shown(o): s = p + d * 2e-3; continue
                    if SKY.search(o.name) or SKY.search(top(o).name): break
                    t = 'ground' if GROUND.search(o.name) else 'thing'; k = K.setdefault((re.sub(r'\.\d+$', '', o.name), o.material_slots[mi].material.name if mi < len(o.material_slots) and o.material_slots[mi].material else '-'), [0, grain(o, mi), o.name]); k[0] += 1; break
                W[iy, ix] = t
        def rim(ix, iy):
            """the skyline of a dune is no end: only where the ground's own mesh stops"""
            lo, hi, last = iy - 1., float(iy), None
            for _ in range(9):
                m = (lo + hi) / 2; d = (M.to_3x3() @ Vector((x0 + (x1 - x0) * (ix + .5) / NX, y1 - (y1 - y0) * (m + .5) / NY, fr[0][2]))).normalized(); h = min((x for x in (T.ray(C, d) for T in TR) if x), key=lambda x: x[0], default=None)
                if h and not SKY.search(h[2].name): hi, last = m, h
                else: lo = m
            if last is None or not GROUND.search(last[2].name) or last[0] > FAR: return False
            o, p = last[2], last[1]; w = np.array([o.matrix_world @ Vector(c) for c in o.bound_box]); a_, b_ = w.min(0)[:2], w.max(0)[:2]; q = np.array(p)[:2]; WHAT[o.name] = round(last[0]); DBG and print('   DBG', f, ix, o.name, q.round(1), a_.round(1), b_.round(1), round(last[0], 1)); return bool((np.minimum(q - a_, b_ - q) < np.maximum(.03 * (b_ - a_), .02 * last[0])).any())
        bare = 0; under = int(((W == 'sky') & (DZ < -.03)).sum())
        for ix in range(NX):
            c = W[:, ix]; g = [i for i in range(1, NY) if c[i] == 'ground' and c[i - 1] == 'sky']; bare += any(rim(ix, i) for i in g[:1])
        if bare / NX > BARE or under > .015 * NX * NY: END[f] = (bare / NX, under / (NX * NY))
        for (n, m), (c, ok, full) in K.items():
            s = c / (NX * NY); big = max(bpy.data.objects[full].dimensions) > 1.
            if not ok and s > (AREA if big else PAREA): PL.setdefault((n, m), []).append((s, f, big))
def waived(k, w): return any(o['kind'] == k and w.startswith(o['what']) for o in OKS)
if END and not waived('END', 'set'): f = max(END, key=lambda f: sum(END[f])); F.append(dict(kind='END', what='set', frames=sorted(END), v='the ground ends at bare sky on %.0f %% of the width%s' % (100 * END[f][0], ', and %.0f %% of the picture looks past it' % (100 * END[f][1]) if END[f][1] > .015 else '') + ' (%s)' % ', '.join('%s, %d m away' % x for x in list(WHAT.items())[:3])))
for (n, m), L in sorted(PL.items(), key=lambda x: -max(x[1])[0]):
    if not waived('PLAIN', n): x = max(L); F.append(dict(kind='PLAIN' if x[2] else 'PROP', what=n, frames=sorted({f for _, f, _ in L}), v='%.1f %% of the picture in one smooth colour (%s)' % (100 * x[0], m)))
R.finish('VIEWCHECK', F, tested, '%d looks, %d faults' % (tested, len(F)))
for x in F: print('  ', x['kind'], x['what'], 'f%d-%d' % (x['frames'][0], x['frames'][-1]), x['v'])
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
