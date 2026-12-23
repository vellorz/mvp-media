"""inkcheck.py -- OUT.json : somebody who writes really writes (owner Dec 23 21:05Z, balloon 0:58: "he should write from the top to the bottom, with ink appearing as the feather moves").
Finds the pen (quill, pen, pencil, feather, chalk, brush) and the ink near its tip (things called line, ink, writing, scribble, stroke, letter), and follows both on every frame.
  STILL   the tip moves over the page for a third of a second or more and no ink grows        DRY   there is a pen at a page and no ink that ever changes
  AWAY    ink grows more than NEAR (4 % of the picture's height) from the tip                 UP    a new line starts higher on the page than the line before, or the tip climbs the page while it writes
The tip is the lowest point of the part called nib or tip, else the pen's lowest point. A pen that lies still or is only held up is not judged. Waiver: ink_ok = [{"kind","why","crop"}]. Result line: INKCHECK OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene; O = bpy.data.objects; NEAR, RUN = .04, 10
PEN = re.compile(r'(^|_)(quill|pen|pencil|feather|chalk|paintbrush)(\b|_|\.|$)', re.I); INK = re.compile(r'(^|_)(line|ink(?!well|pot|bottle)\d*|writ\w*|scribble|stroke|letter)(\b|_|\.|\d|$)', re.I); PAGE = re.compile(r'(page|sheet|paper|parchment|note|letter|canvas|board|desk)', re.I)
OKS = [w for w in json.loads(sc.get('ink_ok', '[]')) if w.get('kind') and w.get('why')]; F, tested = [], 0
def top(o):
    while o.parent: o = o.parent
    return o
def edge(o):
    """ink drawn by its material (hands/use.py, Ink): visible only left of a keyed number; None = all of it"""
    for m in o.material_slots:
        t = m.material and m.material.use_nodes and m.material.node_tree
        if t and t.animation_data and t.animation_data.action:
            v = [n for n in t.nodes if n.type == 'VALUE' and n.outputs[0].is_linked]
            if len(v) == 1: return v[0].outputs[0].default_value
def pts(o, dg, ink=False):
    e = o.evaluated_get(dg); me = e.to_mesh()
    if me is None or not len(me.vertices): return None
    V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); e.to_mesh_clear(); M = np.array(o.matrix_world); V = V.reshape(-1, 3); k = edge(o) if ink else None; V = V if k is None else V[V[:, 0] <= k]
    if not len(V): return None
    return V @ M[:3, :3].T + M[:3, 3]
pens = {}
for o in sc.objects:
    if o.type in ('MESH', 'CURVE') and R.ever(o) and (PEN.search(o.name) or PEN.search(top(o).name)): pens.setdefault(top(o).name if PEN.search(top(o).name) else o.name, []).append(o)
for S, (f0, f1) in (R.shots() or {'S': (sc.frame_start, sc.frame_end + 1)}).items():
    fr = range(max(f0, sc.frame_start), min(f1, sc.frame_end + 1))
    for pen, L in pens.items():
        tip = [o for o in L if re.search('nib|tip', o.name)] or L; inks = [o for o in sc.objects if o.type in ('MESH', 'CURVE') and INK.search(o.name) and max(o.dimensions) < 1.2]; pages = [o for o in sc.objects if o.type == 'MESH' and PAGE.search(o.name)]; T, G = {}, {}
        for f in fr:
            sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); I = np.array(sc.camera.matrix_world.normalized().inverted()); k = sc.camera.data.lens / 36.
            pj = lambda P: (lambda q: q[:, :2] / -q[:, 2:] * k)(P @ I[:3, :3].T + I[:3, 3]); V = [v for v in (pts(o, dg) for o in tip if R.shown(o)) if v is not None]
            if not V: continue
            V = np.concatenate(V); t = V[V[:, 2].argmin()]; d = [((h := R.solid(o).find_nearest(o.matrix_world.inverted() @ Vector(t)))[0] is not None and (o.matrix_world @ h[0] - Vector(t)).length) or 9. for o in pages if R.shown(o) and R.solid(o)]
            if min(d, default=9.) > .06: continue      # the pen is in the air
            T[f] = pj(t[None])[0]; tested += 1
            for o in inks:
                v = pts(o, dg, True) if R.shown(o) else None
                if v is not None and np.linalg.norm(v.mean(0) - t) < .6: q = pj(v); G.setdefault(o.name, {})[f] = (float(np.linalg.norm(np.ptp(v, axis=0))), q)
        if len(T) < RUN or max(np.linalg.norm(T[a] - T[b]) for a in T for b in list(T)[::5]) < .02: continue      # nobody writes
        FR = sorted(T); grow = {}; starts = {}
        for n, g in G.items():
            for a, b in zip(FR, FR[1:]):
                l0, l1 = g.get(a, (0., None))[0], g.get(b, (0., None))[0]
                if l1 > l0 + 1e-3: grow.setdefault(b, []).append(n); starts.setdefault(n, b)
        say = lambda k_, fr_, v: None if any(w['kind'] == k_ for w in OKS) else F.append(dict(kind=k_, who=pen, frames=sorted(fr_), v=v))
        if not grow: say('DRY', FR, 'the pen moves over the page and %s' % ('the %d lines on it are there from the start' % len(G) if G else 'no ink is there'))
        else:
            run = [];
            for a, b in zip(FR, FR[1:]):
                if np.linalg.norm(T[b] - T[a]) > .0015 and not any(b + i in grow for i in (-2, -1, 0, 1, 2)): run.append(b)
                else:
                    if len(run) >= RUN: say('STILL', run, 'the tip moves, no ink')
                    run = []
            if len(run) >= RUN: say('STILL', run, 'the tip moves, no ink')
            far = [b for b, N in grow.items() if min(np.linalg.norm(G[n][b][1] - T[b], axis=1).min() for n in N) > NEAR]
            if len(far) > 3: say('AWAY', far, 'ink appears far from the tip')
            order = sorted(starts, key=starts.get); y = [G[n][max(G[n])][1][:, 1].mean() for n in order]; up = [starts[n] for n, a, b in zip(order[1:], y, y[1:]) if b > a + .002]
            if up: say('UP', up, 'a line starts above the one before it')
        s = np.polyfit(FR, [T[f][1] for f in FR], 1)[0] * (FR[-1] - FR[0]); w_ = max(np.ptp([T[f][0] for f in FR]), 1e-6)
        if s > .006 and not grow: say('UP', FR, 'the tip climbs the page by %.1f %% of the picture while it writes' % (100 * s))
R.finish('INKCHECK', F, tested, '%d pens, %d frames at a page, %d faults' % (len(pens), tested, len(F)))
for x in F: print('  ', x['kind'], x['who'], R.spans(x['frames']), x['v'])
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
