"""bl_headseat.py: no head floats over its body (owner Dec 22 03:39Z on the queue pictures: "The heads are not connected to the bodies").
Every frame, every person: how far the chin edge of the head is above the top of the coat, in head widths, also when the head tilts.
  python bpyrun.py -- X.blend bl_headseat.py OUT.blend          after bl_queue.py / bl_sideface.py / recard.py, before the arm steps and before worn.py
  python bpyrun.py -- X.blend bl_headseat.py x --check          HEADSEAT FAIL on any frame above HS_MAX (seat.py: +.02), or a head sunk deeper than LOW
The fix moves the head drawings inside their own card (nods, bobs and turns stay as they are): one amount per person and view, to seat.HS_TARGET (-.078).
Where a stretch still pulls the head off, the head is held down on those frames."""
import bpy, sys, os, re, collections, statistics
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import seat
a = sys.argv[sys.argv.index('--') + 1:]; OUT, CHECK = a[0], '--check' in a; sc = bpy.context.scene; O = bpy.data.objects
LOW, CENTRE = -.20, 480                       # px from the card's lower edge to the middle of the head disc (all face cards)
KEEP = -.02                                   # a stretch may lift the head up to here


def image(o):
    for m in o.data.materials:
        for n in (m.node_tree.nodes if m and m.use_nodes else ()):
            if n.type == 'TEX_IMAGE' and n.image: return n.image
TOP = {}
def toprow(im):                              # height of the coat's top edge in the card, 0..1 from below
    if im.name not in TOP:
        w, h = im.size; px = np.empty(w * h * im.channels, np.float32); im.pixels.foreach_get(px); al = px.reshape(h, w, -1)[:, int(w * .44):int(w * .56), -1] > .5
        TOP[im.name] = np.where(al.sum(1) > .3 * al.shape[1])[0].max() / h
    return TOP[im.name]
def spot(o, px, scale):                      # point (0..1 up the card, middle) and one card width, local
    v = [x.co for x in o.data.vertices]; lo, hi = min(p.z for p in v), max(p.z for p in v); xs = [p.x for p in v]
    from mathutils import Vector; return Vector(((min(xs) + max(xs)) / 2, sum(p.y for p in v) / len(v), lo + (hi - lo) * px)), max(xs) - min(xs)


P = collections.defaultdict(lambda: ([], []))
for o in O:
    m = re.match(r'^(.+?)_(btop|d)(_.*)?$', o.name) if o.type == 'MESH' and '_SHW' not in o.name and len(o.data.vertices) == 4 else None
    if m and image(o): P[m[1]][m[2] == 'd'].append(o)
P = {c: v for c, v in P.items() if v[0] and v[1]}; INFO = {}
for v in P.values():
    for o in v[0]: INFO[o.name] = spot(o, toprow(image(o)), 1)
    for o in v[1]: INFO[o.name] = spot(o, CENTRE / image(o).size[1], 1)
def shown(o):
    while o:
        if o.hide_render: return False
        o = o.parent if o.parent and o.parent.type == 'MESH' else None
    return True
G = collections.defaultdict(list)             # (person, card) -> (frame, gap in head widths, scale)
for f in range(sc.frame_start, sc.frame_end + 1):
    sc.frame_set(f)
    for c, (tops, faces) in P.items():
        t, h = next((o for o in tops if shown(o)), None), next((o for o in faces if shown(o)), None)
        if not t or not h: continue
        M = h.matrix_world; p, w = INFO[h.name]; HW = (M.to_3x3().col[0].length) * w * seat.DISC_W_PX / 1024
        if HW < 1e-4: continue
        up = t.matrix_world.to_3x3().col[2].normalized(); side = M.to_3x3().col[0].normalized(); d = M @ p - t.matrix_world @ INFO[t.name][0]
        n = side.cross(M.to_3x3().col[2]).normalized(); d = d - n * d.dot(n)                      # only what the camera sees, not the depth
        G[c, h.name].append((f, d.length * (1 if d.dot(up) > 0 else -1) / HW - seat.DISC_RY_PX / seat.DISC_W_PX))
per = collections.defaultdict(list)
for (c, n), r in G.items(): per[c] += r
if CHECK or '-v' in a:
    bad = {c: [x for x in r if x[1] > seat.HS_MAX or x[1] < LOW] for c, r in per.items()}; bad = {c: b for c, b in bad.items() if b}
    print('HEADSEAT', 'FAIL' if bad else 'PASS', len(per), 'people', sum(map(len, per.values())), 'person-frames;', '; '.join(f'{c} {len(b)} frames f{min(b)[0]}-{max(b)[0]} worst {max(b, key=lambda x: abs(x[1] - seat.HS_TARGET))[1]:+.3f}' for c, b in sorted(bad.items())))
    print('HEADSEAT range', {c: (round(min(x[1] for x in r), 3), round(max(x[1] for x in r), 3)) for c, r in sorted(per.items())})
    if CHECK: sys.exit(1 if bad else 0)
view = lambda n: (re.search(r'[~@]([A-Z]+\d?)', n) or [0, 'F'])[1]; group = collections.defaultdict(list); moved = {}
for (c, n), r in G.items(): group[c, view(n)] += [g for _, g in r]
for c, (tops, faces) in P.items():
    mine = {k[1]: statistics.median(g) for k, g in group.items() if k[0] == c}
    if not mine: continue
    for o in faces:
        g = mine.get(view(o.name), statistics.median(mine.values())); d = seat.HS_TARGET - g
        if LOW < g <= seat.HS_MAX: continue                              # a good seat stays: moving one view alone makes the head jump on a turn
        for x in (o, O.get(o.name + '_SHW')):
            if not x or x.type != 'MESH': continue
            w = INFO[o.name][1] * seat.DISC_W_PX / 1024 * abs(x.scale.x / x.scale.z)
            x.data = x.data.copy()
            for v in x.data.vertices: v.co.z += d * w
        moved[c, view(o.name)] = round(d, 3)
lift = {}                                    # stretches and pops that pull the head off for a few frames: the head follows the body down, softly
for c, r in per.items():
    hp = O.get(c + '_hp'); v0 = {n: moved.get((c, view(n)), 0) for (k, n) in G if k == c}
    gap = {f: g + v0[n] for (k, n), q in G.items() if k == c for f, g in q}
    if not hp or max(gap.values()) <= seat.HS_MAX: continue
    h = next(o for o in P[c][1]); w = INFO[h.name][1] * seat.DISC_W_PX / 1024; lift[c] = 0
    for x in (hp, O.get(c + '_hp_SHW')):
        if not x: continue
        for f in range(sc.frame_start, sc.frame_end + 1):
            sc.frame_set(f); HW = h.matrix_world.to_3x3().col[0].length * w; k = x.parent.matrix_world.to_3x3().col[2].length if x.parent else 1
            d = -max(0, gap.get(f, -1) - KEEP) * HW / k; lift[c] = min(lift[c], round(d * k / HW, 3)); x.delta_location.z = d; x.keyframe_insert('delta_location', index=2, frame=f)
print('HEADSEAT_OK moved', len(moved), moved, 'held down', lift); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True)
