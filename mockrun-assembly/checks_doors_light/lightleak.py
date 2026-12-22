"""lightleak.py: light gate. Rays through a grid of picture points; for each local light (point, spot, area) the light it puts on that point is worked out
with a shadow ray. Fails when
  LEAK   a light brightens a patch in the picture (HOT x the median of the frame, and most of the light on that patch) with no lamp, fire, window or open door near it
         to explain it, or a light named after a door still shines while that door is shut
  Frames: every STEP.  bpyrun.py -- X.blend lightleak.py [STEP HOT]     last line: LIGHTLEAK PASS|FAIL
Limits: light-linked lights that only reach characters are skipped; sun and sky are not tested; the source test goes by object names."""
import bpy, sys, re, math, statistics as st
from mathutils import Vector
from collections import defaultdict
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; ST = int(a[0]) if a else 12; HOT = float(a[1]) if len(a) > 1 else 4.0
sc = bpy.context.scene; bad = defaultdict(list); SRC = re.compile(r'lamp|lantern|fire|oven|candle|window|torch|ember|glass|lum|bulb|headl|glow', re.I)
char = re.compile(r'^(S\d\d_(?!.*(door|tray|table|wall))|CHR)|_SHW$|shadow|dust|fx_|steam|smoke|beam|haze|halo|shimmer|volume|glow_card', re.I)
def cast(dg, o, d, dist=1e4):
    """first hit on something the render shows and that is not a character, haze or dust"""
    for _ in range(12):
        h, p, n, _i, ob, _m = sc.ray_cast(dg, o, d, distance=dist)
        if not h: return None
        if not ob.hide_render and not char.search(ob.name): return p, n, ob
        dist -= (p - o).length + .003; o = p + d * .003
        if dist <= 0: return None
for f in range(sc.frame_start, sc.frame_end + 1, ST):
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); c = sc.camera; M = c.matrix_world; O = M.translation
    fr = c.data.view_frame(scene=sc); x0, x1 = min(v.x for v in fr), max(v.x for v in fr); y0, y1 = min(v.y for v in fr), max(v.y for v in fr); z = fr[0].z
    L = []
    for o in sc.objects:
        if o.type != 'LIGHT' or o.hide_render or o.data.type == 'SUN': continue
        if o.data.energy < .05: continue
        rc = o.light_linking.receiver_collection
        if rc and any(x.light_linking.link_state == 'INCLUDE' for x in rc.collection_objects): continue
        L.append(o)
    srcs = [o for o in sc.objects if o.type in ('MESH', 'CURVE') and not o.hide_render and SRC.search(o.name)]
    near = {l.name: any((o.matrix_world.translation - l.matrix_world.translation).length < .9 for o in srcs) for l in L}
    pts = []
    for i in range(18):
        for j in range(32):
            D = (M.to_3x3() @ Vector((x0 + (i + .5) / 18 * (x1 - x0), y0 + (j + .5) / 32 * (y1 - y0), z))).normalized(); H = cast(dg, O, D)
            if H: p, n, ob = H; pts.append((i, j, p, n if n.dot(D) < 0 else -n, ob.name))
    E = {}
    for l in L:
        lp = l.matrix_world.translation; ax = -(l.matrix_world.to_3x3() @ Vector((0, 0, 1))); W = l.data.energy * sum(l.data.color) / 3; e = []
        for i, j, p, n, nm in pts:
            v = lp - p; d = v.length; u = v / d; cs = n.dot(u)
            if cs <= 0: e.append(0.); continue
            k = W / (4 * math.pi ** 2 * d * d) * cs
            if l.data.type == 'AREA': k *= max(0., 4 * -u.dot(ax)) ; k = min(k, W / max(.02, l.data.size ** 2) / math.pi)
            if l.data.type == 'SPOT' and -u.dot(ax) < math.cos(l.data.spot_size / 2): k = 0.
            if k > 1e-4 and l.data.use_shadow:
                H = cast(dg, p + n * .004, u, max(.001, d - .06))
                if H and not SRC.search(H[2].name): k = 0.
            e.append(k)
        E[l.name] = e
    tot = [sum(E[n][k] for n in E) for k in range(len(pts))]
    if not tot: continue
    med = max(st.median(tot), .02)
    for n, e in E.items():
        ix = [k for k in range(len(pts)) if e[k] > HOT * med and e[k] > .6 * tot[k]]
        doorl = 'door' in n.lower()
        if len(ix) >= 3 and (doorl or not near[n]):
            bad[n].append((f, len(ix), round(max(e[k] for k in ix) / med, 1), pts[max(ix, key=lambda k: e[k])][4]))
    # an opened door explains the light behind it: doors turned more than 20 deg from their shut pose
    for n in list(bad):
        if 'door' in n.lower() and bad[n] and bad[n][-1][0] == f:
            pv = [o for o in sc.objects if 'door' in o.name.lower() and o.type == 'EMPTY' and o.animation_data]
            if any(abs(math.degrees(p.rotation_euler.z)) > 20 for p in pv): bad[n].pop()
bad = {k: v for k, v in bad.items() if v}
for n, v in bad.items(): print('LEAK', n, len(v), 'sampled frames f%d-%d' % (v[0][0], v[-1][0]), 'cells', max(x[1] for x in v), 'x median', max(x[2] for x in v), 'on', sorted({x[3] for x in v})[:4])
print('LIGHTLEAK', 'FAIL' if bad else 'PASS', 'lights', len(bad), 'step', ST)
