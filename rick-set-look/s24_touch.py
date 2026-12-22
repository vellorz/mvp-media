"""s24_touch.py BLEND: every frame of S24, do two separate props, or a prop and the table, oven or shelves, touch?  Exits 1 on any hit.
Pairs that belong together (a tart in its cup, a cork in its jar, a pan on its hook) are listed in SAME."""
import bpy, sys, re, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
G = [('spooncase', 'SPOON'), ('tray', 'S24_tray|S2_oven_tray|tartspots_S2_oven_tray|S24_cloth'), ('cooltray', 'S2_cool_tray|tartspots_S2_cool'), ('stand', 'S2_cool_stand'), ('table', 'S2_table_(top|leg)'), ('pin', 'S2_rollingpin'),
     ('eggbowl', r'S2_bowl\.005'), ('mixbowl', r'S2_bowl\.004|S2_bowl_fill|S24_whisk'), ('pans', 'S2_pan_rail'), ('counter', 'S2_counter_body|S2_counter_top'), ('oven', 'S2_oven_(base|face|sill|dome|archring|hearth)$'), ('dough', 'S2_table_flour'), ('paddle', 'S2_paddle')]
def group(n):
    for g, p in G:
        if re.match(p, n): return g
    m = re.match(r'(S2_sack|S2_sugarcone|S2_jar)(_neck|_flour|_wrap|_cork)?(\.\d+)?$', n)
    if m: return m[1] + (m[3] or '')
    m = re.match(r'S2_(copperpan|pan_hook)(\.\d+)?$', n)
    if m: return 'pan' + (m[2] or '')
    m = re.match(r'S2_tin_(cup|dough|dough_top)(\.\d+)?$', n)
    if m: return 'tin' + (m[2] or '')
    if re.match(r'S2_(egg|bowl)(\.\d+)?$|S2_(centre_)?shelf(\.\d+)?$', n): return n
SAME = {('oven', 'tray0')}
REST = lambda a, b: ('pans' in (a, b) and 'pan' in (a[:3], b[:3]))          # hooks hang on the rail
def main():
    s = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get(); ob = [(o, group(o.name)) for o in s.objects if o.type == 'MESH']; ob = [(o, g) for o, g in ob if g]; hits = {}; stat = {}
    def tree(o):
        e = o.evaluated_get(dg); m = e.to_mesh(); W = [o.matrix_world @ v.co for v in m.vertices]; t = None if not W else (BVHTree.FromPolygons(W, [p.vertices[:] for p in m.polygons]), [min(w[i] for w in W) for i in range(3)], [max(w[i] for w in W) for i in range(3)]); e.to_mesh_clear(); return t
    last = {}
    for f in range(1799, 1876):
        s.frame_set(f); moved = set()
        for o, g in ob:
            if o.hide_render: continue
            k = tuple(round(v, 5) for r in o.matrix_world for v in r)
            if last.get(o.name) != k: last[o.name] = k; stat[o.name] = tree(o); moved.add(o.name)
        V = [(o, g) for o, g in ob if not o.hide_render]
        for i, (a, ga) in enumerate(V):
            for b, gb in V[i + 1:]:
                if ga == gb or REST(ga, gb) or (a.name not in moved and b.name not in moved): continue
                x, y = stat[a.name], stat[b.name]
                if x and y and all(x[1][k] < y[2][k] and y[1][k] < x[2][k] for k in range(3)) and x[0].overlap(y[0]): hits.setdefault((ga, gb), []).append(f)
    for k, v in sorted(hits.items()): print('TOUCH', k, 'frames', v[0], '-', v[-1], len(set(v)))
    print('S24_TOUCH', 'PASS' if not hits else 'FAIL %d pairs' % len(hits)); sys.stdout.flush(); os._exit(1 if hits else 0)
if __name__ == '__main__':
    bpy.ops.wm.open_mainfile(filepath=[x for x in sys.argv[1:] if x.endswith('.blend')][0]); main()
