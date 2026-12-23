"""graincheck.py - walls, floors, coins and clothes without visible grain. (Q, Dec 23; owner: "walls, coins, clothing, and props all need visible grain and detail")
    python3.11 -I graincheck.py FILE.blend OUT.json [frame,frame]        or through the check kit: python3.11 bpyrun.py -- FILE.blend graincheck.py OUT.json
viewcheck.py asks whether a material HAS a pattern. This one draws the picture (540 wide, people and blur off) and measures whether the pattern can be SEEN.
  BARE   a wall, floor or other big thing (over 4 % of the picture): more than 60 % of its clean squares (20 x 20 pixels, away from edges) have a spread under 1.5 steps of lightness between 3 and 20 pixels.
         The plainest wall of Rick's I measured has 52 %, the middle one 12 % (11 walls, 5 videos). Repair: wallpaint.dress(obj, 'plaster' | 'stone' | ...)
  COIN   a coin at least 14 pixels wide whose face, without its rim, spreads less than 16 steps (Rick's coins 30 to 42, his least 24). Repair: coin.swap(obj)
  CLOTH  clothes whose cloth is one even colour: more than 60 % of the squares inside the drawing have no grain at all (INFERRED: the owner's wish, Rick's own cloth is often even). Repair: tailor cloth('linen' | 'wool' | ...)
Smooth on purpose (glass, water, a painted door): scene property grain_ok = [{"a": beginning of the name, "why": ...}]. Last line GRAINCHECK OK / FAIL n / NOT RUN why."""
import bpy, sys, os, re, json, time, tempfile
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
LIM = dict(area=.04, tile=20, wall=1.5, share=.60, coin_px=14, coin=16., cloth=.35, cloth_share=.60, dark=7.)
SKIP = re.compile(r'sky|cloud|sun|moon|star|haze|veil|smoke|puff|fog|glass|water|sea|river|canal|puddle|mirror|poster|pic_|picture|note|letters|text|glow|light|flame|fire|beam|halo|shadow|caption|_SHW|blob|grass|tuft|leaf|leaves|crown|foliage|bush|hedge', re.I)
COIN = re.compile(r'(^|_)(coins?|gold_?piece|ducat|guinea|doubloon|penny|kreuzer)', re.I)
BODY = re.compile(r'_btop(_y[+-]\d+)?$')


def blur(a, n):
    "box mean over n x n pixels, edges repeated"
    p = n // 2; b = np.pad(a, ((p + 1, n - 1 - p), (p + 1, n - 1 - p)), 'edge').cumsum(0).cumsum(1); return (b[n:, n:] - b[:-n, n:] - b[n:, :-n] + b[:-n, :-n]) / n / n
def light(rgb):
    "L* of display colours 0..1"
    c = np.where(rgb > .04045, ((rgb + .055) / 1.055) ** 2.4, rgb / 12.92); y = c @ np.array([.2126, .7152, .0722]); return np.where(y > .008856, 116 * np.cbrt(y) - 16, 903.3 * y)
def p90(v): a, b = np.percentile(v, [5, 95]); return b - a


def pixels(im): a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); return a.reshape(im.size[1], im.size[0], -1)[::-1]


def look(sc, f, W=540):
    "the picture and a map of which thing is where"
    sc.frame_set(f); r = sc.render; d = tempfile.mkdtemp(); H = round(W * r.resolution_y / r.resolution_x)
    r.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 12; sc.cycles.max_bounces = 2; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.use_adaptive_sampling = False; sc.cycles.use_denoising = True; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100; r.use_motion_blur = r.use_border = r.use_compositing = r.use_sequencer = False; r.film_transparent = False; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.color_depth = '8'; r.filepath = d + '/a.png'
    if sc.camera: sc.camera.data.dof.use_dof = False
    for l in sc.view_layers: l.use = l == sc.view_layers[0]
    bpy.ops.render.render(write_still=True); im = bpy.data.images.load(d + '/a.png'); im.colorspace_settings.name = 'Non-Color'; rgb = pixels(im)[:, :, :3].copy(); bpy.data.images.remove(im)
    # who is where: every object its own flat colour, no light
    ob = [o for o in sc.objects if o.type in ('MESH', 'CURVE', 'SURFACE') and not o.hide_render]
    dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera.matrix_world.normalized(); fr = np.array([v[:] for v in sc.camera.data.view_frame(scene=sc)]); lo, hi = fr.min(0), fr.max(0); N = 3; own = np.full((H // N, W // N), -1, int); R3 = cam.to_3x3(); C = cam.translation
    V, P, A, n = [], [], [], 0                                                # all that the camera sees in one search tree: 100 times faster than asking the scene
    for i, o in enumerate(ob):
        if not o.visible_camera: continue
        e = o.evaluated_get(dg); me = e.to_mesh()
        if me is None or not len(me.polygons): continue
        me.calc_loop_triangles(); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', v); t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', t); M = np.array(o.matrix_world); V.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); P.append(t.reshape(-1, 3) + n); A += [i] * len(P[-1]); n += len(V[-1]); e.to_mesh_clear()
    if not V: raise RuntimeError(f'the camera sees nothing on frame {f}')
    tree = BVHTree.FromPolygons(np.vstack(V).tolist(), np.vstack(P).tolist()); ortho = sc.camera.data.type == 'ORTHO'
    for y in range(H // N):
        for x in range(W // N):
            v = Vector((lo[0] + (hi[0] - lo[0]) * (x + .5) / (W // N), hi[1] - (hi[1] - lo[1]) * (y + .5) / (H // N), fr[0][2])); h = tree.ray_cast(C, (R3 @ v).normalized()) if not ortho else tree.ray_cast(C + R3 @ Vector((v.x, v.y, 0)), R3 @ Vector((0, 0, -1)))
            if h[2] is not None: own[y, x] = A[h[2]]
    return rgb, np.kron(own, np.ones((N, N), int)), ob, N


def near(o, *W):
    while o:
        if any(w.search(o.name) for w in W): return True
        o = o.parent
    return False


def run(frames=None):
    sc = bpy.context.scene; OKS = [w for w in json.loads(sc.get('grain_ok', '[]')) if w.get('a') and w.get('why')]; F, S = [], {}; T = LIM['tile']; ok = lambda n: any(n.startswith(w['a']) for w in OKS)
    ppl = [o for o in sc.objects if BODY.search(o.name) or o.name.endswith('_root') and o.type == 'EMPTY']
    def topmost(o):
        while o.parent: o = o.parent
        return o
    who = {topmost(o).name for o in ppl} | {o.name.rsplit('_root', 1)[0] for o in ppl if o.name.endswith('_root')} | {BODY.sub('', o.name) for o in ppl}
    man = [o for o in sc.objects if (topmost(o).name in who or any(o.name.startswith(w + '_') for w in who if w)) and not near(o, COIN)]; mn = {o.name for o in man}
    # the clothes: the drawing itself, at the size it has on a card 500 pixels high
    seen = set()
    for o in sc.objects:
        if not BODY.search(o.name) or o.type != 'MESH' or ok(o.name): continue
        for m in [s.material for s in o.material_slots if s.material and s.material.use_nodes]:
            for n in m.node_tree.nodes:
                if n.type != 'TEX_IMAGE' or not n.image or n.image.name in seen: continue
                seen.add(n.image.name); a = pixels(n.image)
                if a.shape[2] < 4 or a.shape[0] < 60: continue
                k = max(1, a.shape[0] // 500); a = a[:a.shape[0] // k * k, :a.shape[1] // k * k]; a = a.reshape(a.shape[0] // k, k, a.shape[1] // k, k, 4).mean((1, 3)); al = blur(a[:, :, 3], 9) > .995; l = light(np.clip(a[:, :, :3], 0, 1)); d = l - blur(l, 5); q = [p90(d[y:y + 10, x:x + 10]) for y in range(0, d.shape[0] - 9, 10) for x in range(0, d.shape[1] - 9, 10) if al[y:y + 10, x:x + 10].all()]
                if len(q) > 40: e = float((np.array(q) < LIM['cloth']).mean()); S.setdefault('cloth', {})[o.name] = round(e, 2); e > LIM['cloth_share'] and F.append(dict(kind='CLOTH', a=o.name, f=None, v=f'{100 * e:.0f} % of the cloth is one even colour'))
    foggy = {m.name for m in bpy.data.materials if m.use_nodes and any(n.type in ('VOLUME_SCATTER', 'PRINCIPLED_VOLUME', 'VOLUME_ABSORPTION') for n in m.node_tree.nodes)}; away = man + [o for o in sc.objects if any(q.material and q.material.name in foggy for q in o.material_slots)]
    for o in away:                                                           # not hide_render: that one is often animated and comes back
        for q in ('camera', 'diffuse', 'glossy', 'transmission', 'volume_scatter', 'shadow'): setattr(o, 'visible_' + q, False)
    given = bool(frames); a, b = sc.frame_start, sc.frame_end; cuts = sorted({m.frame for m in sc.timeline_markers if a <= m.frame <= b} | {a}); frames = frames or sorted({int(x + (y - x) * .5) for x, y in zip(cuts, cuts[1:] + [b])} | ({a + (b - a) // 8, b - (b - a) // 8} if len(cuts) < 3 else set()))
    # coins are small and pass quickly: the frame on which each kind is biggest is looked at as well
    best = {}; C = [o for o in sc.objects if near(o, COIN) and o.type == 'MESH' and not ok(o.name)]
    for f in range(a, b + 1, max(1, (b - a) // 40)) if C and not given else ():
        sc.frame_set(f); I = sc.camera.matrix_world.normalized().inverted(); k = sc.camera.data.lens / 36 * 960
        for o in C:
            if o.hide_render or not all(o.matrix_world.to_scale()): continue
            p = I @ (o.matrix_world @ (sum((Vector(q) for q in o.bound_box), Vector()) / 8))
            if p.z > -.05 or abs(p.x / p.z * k) > 250 or abs(p.y / p.z * k) > 460: continue
            w = sorted(o.dimensions)[1] / -p.z * k; n = re.sub(r'\.?\d+$', '', o.name)
            if w >= LIM['coin_px'] and w > best.get(n, (0,))[0]: best[n] = (w, f)
    frames = sorted(set(frames) | {f for _, f in sorted(best.values(), reverse=True)[:3]}); W_, CN = {}, {}
    for f in frames:
        rgb, own, ob, N = look(sc, f); H, W = own.shape; l = light(rgb[:H, :W]); mid = blur(l, 3) - blur(l, 20)
        if os.environ.get('GRAIN_PIC'): im = bpy.data.images.new('p', W, H); im.pixels.foreach_set(np.dstack([rgb[:H, :W], np.ones((H, W))])[::-1].astype(np.float32).ravel()); im.filepath_raw = os.environ['GRAIN_PIC'] + f'_{f}.png'; im.file_format = 'PNG'; im.save()
        for i in np.unique(own):
            if i < 0 or ob[i].name in mn or ok(ob[i].name): continue
            o = ob[i]; M = own == i; ar = M.mean()
            if near(o, COIN):
                ys, xs = np.where(M); w = min(np.ptp(ys), np.ptp(xs)) + N
                if w >= LIM['coin_px']: q = blur(M.astype(float), max(3, int(w * .16) | 1)) > .97; v = float(p90(l[q])) if q.sum() > 40 else 99.; k = re.sub(r'\.\d+$', '', o.name); (k not in CN or w > CN[k][0]) and CN.__setitem__(k, (w, v, f))
                continue
            if ar < LIM['area'] or near(o, SKIP): continue
            g = blur(M.astype(float), 13) > .999; q = [(p90(mid[y:y + T, x:x + T]), l[y:y + T, x:x + T].mean()) for y in range(0, H - T + 1, T // 2) for x in range(0, W - T + 1, T // 2) if g[y:y + T, x:x + T].mean() > .97]; q = np.array([v for v, c in q if c > LIM['dark']])
            if len(q) < 12: continue
            e = float((q < LIM['wall']).mean()); k = re.sub(r'\.\d+$', '', o.name)
            if k not in W_ or e > W_[k][0]: W_[k] = (e, float(np.median(q)), f, ar, o.material_slots[0].material.name if o.material_slots and o.material_slots[0].material else '-')
    for k, (e, md, f, ar, m) in sorted(W_.items(), key=lambda q: -q[1][0] * q[1][3]):
        S.setdefault('big', {})[k] = dict(bare=round(e, 2), middle=round(md, 2), f=f, area=round(ar, 3))
        if e > LIM['share']: F.append(dict(kind='BARE', a=k, f=f, v=f'{100 * e:.0f} % of it has no visible grain (at most 60), it fills {100 * ar:.0f} % of the picture; middle square {md:.1f} (Rick 3.0); material {m}'))
    for k, (w, v, f) in CN.items():
        S.setdefault('coins', {})[k] = dict(px=int(w), spread=round(v, 1), f=f)
        if v < LIM['coin']: F.append(dict(kind='COIN', a=k, f=f, v=f'spreads {v:.0f} steps of lightness (at least 16, Rick 30 to 42), {w:.0f} pixels wide'))
    return F, S, frames


if __name__ == '__main__':
    A = [q for q in sys.argv[1:] if q != '--']; blend = next((q for q in A if q.endswith('.blend')), None); out = next((q for q in A if q.endswith('.json')), None); fr = next(([int(x) for x in q.split(',')] for q in A if re.fullmatch(r'\d+(,\d+)*', q)), None); c = 1; t = time.time()
    try:
        if not bpy.data.filepath and blend: bpy.ops.wm.open_mainfile(filepath=os.path.abspath(blend), load_ui=False)
        if not bpy.data.filepath: raise RuntimeError('no scene file')
        if not bpy.context.scene.camera: raise RuntimeError('no camera in the scene')
        F, S, fr = run(fr); out and json.dump(dict(faults=F, seen=S, frames=fr), open(out, 'w'), indent=1)
        for q in F: print('   %s %s%s %s' % (q['kind'], q['a'], ' f%d' % q['f'] if q['f'] is not None else '', q['v']))
        c = bool(F); print('GRAINCHECK ' + (f'FAIL {len(F)}' if F else 'OK') + f'  ({len(S.get("big", {}))} big things, {len(S.get("coins", {}))} kinds of coins, {len(S.get("cloth", {}))} drawings of clothes, frames {fr}, {time.time() - t:.0f} s)')
    except Exception as e: import traceback; traceback.print_exc(); print('GRAINCHECK NOT RUN', type(e).__name__, str(e)[:160])
    sys.stdout.flush(); os._exit(int(c))
