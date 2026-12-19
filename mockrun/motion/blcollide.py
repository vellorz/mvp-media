"""blcollide.py - Blender port of WinkLore's collisions.ts (rule 708, BUILD_ORDER v8 step 8).
"Does anything go through anything?" checked on EVERY frame without rendering, on the evaluated scene
(after all post-passes), so what it tests is what renders.

  blender -b shot.blend --python blcollide.py -- --list
      prints every mesh object (name, parent, animated?) so you can choose the regexes
  blender -b shot.blend --python blcollide.py -- --movers "REGEX" --solids "REGEX" [--bodies "REGEX"]
                                                  [--start F --end F --step 1] [--ignore "A~B,C~D"] [--out hits.json]
Tests per frame:
  1. every MOVER (held props, hands/mittens, thrown things) against every SOLID set piece (table, shelf, wall, floor props)
  2. every MOVER against every BODY card of another character (a sword through someone, a hand inside a belly)
  3. BODY against BODY (two characters standing inside each other)
A mover is never tested against its own character (same top-level parent) or an object it is parented to/under.
Contact is allowed: overlap means BVH triangle intersection, not touching bounding boxes.
Prints frame ranges per pair and exits 1 if anything hits. --ignore lists pairs that are intended (e.g. "hand~doorknob").
Tags also work instead of regexes: custom property cc_moving / cc_solid / cc_body = 1 on an object.

CONTACT MODE (track M, fix 12, mock run Dec 19 2026; owner: "hands grip, carry and operate props ... contact stays locked, every grab
and release has a visible reach"):
  blender -b shot.blend --python blcollide.py -- --contacts [--start F --end F] [--shots S09,S10] [--hands REGEX] [--out contacts.json]
Per frame, for every VISIBLE hand mesh of every character (default regex _h3?-?1_hand, no _SHW twins), finds the nearest surface of
every visible non-character mesh (props, held props, set pieces) whose bounding box lies within REACH (1.5 HW) of the hand, with
BVH find_nearest, and records distance (m), inside (hand centre behind the nearest face), the target's world matrix and the hand
centre / radius / the character's HW. Output feeds handprop.py, which finds contact episodes and grades SLIP / SLIDE / POP /
THROUGH / SNAPGRAB / SNAPRELEASE / FLOAT, and writes the grab/release/step events for the audio track.
"""
import bpy, re, sys, json
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(k, d=None):
    return argv[argv.index(k) + 1] if k in argv else d
sc = bpy.context.scene
meshes = [o for o in sc.objects if o.type == "MESH" and not o.hide_render]
def top(o):
    while o.parent: o = o.parent
    return o
_anim = {}
def animated(o):
    if o.name in _anim: return _anim[o.name]
    _anim[o.name] = _animated(o); return _anim[o.name]
def _animated(o):
    p = o
    while p:
        if p.animation_data and p.animation_data.action: return True
        p = p.parent
    return False
if "--list" in argv:
    for o in sorted(meshes, key=lambda o: o.name):
        print(f"{o.name:40s} top={top(o).name:28s} parent={(o.parent.name if o.parent else '-'):24s} animated={animated(o)}")
    sys.exit(0)

if "--contacts" in argv:
    import math, os
    f0, f1, st = int(arg("--start", sc.frame_start)), int(arg("--end", sc.frame_end)), int(arg("--step", 1))
    from mathutils import Vector
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in dict(sc.get('shots', {})).items()}
    want = set(filter(None, (arg("--shots", "") or "").split(",")))
    HRX = re.compile(arg("--hands", r"_h3?-?1_hand"))
    roots = [o for o in sc.objects if o.type == 'EMPTY' and o.parent is None and sc.objects.get(o.name + '_hp')]
    rootset = set(r.name for r in roots)
    RIG = re.compile(r"_(body|btop|blegs|wleg|arm|noodle|n3|h3?-?1_hand|d_|head|hat|hair|shadow|SHW|eye|brow|mouth|lid|ear|nose|glass)")
    def charof(o):
        t = top(o).name
        return t if t in rootset else None
    def hfc(o):
        ad = o.animation_data
        return ad.action.fcurves.find('hide_render') if ad and ad.action else None
    def vis(o, f):
        p = o
        while p:
            fc = hfc(p)
            if (fc.evaluate(f) >= .5) if fc else p.hide_render: return False
            p = p.parent
        return True
    def HWof(ch):
        d = next((x for x in sc.objects if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None)
        return d.dimensions.x * 810 / 1024 if d else .3
    ranges_ = [(S, a, b) for S, (a, b) in sorted(SH.items()) if (not want or S in want)] or [('ALL', f0, f1)]
    if "--start" in argv: ranges_ = [(S, max(a, f0), min(b, f1)) for S, a, b in ranges_ if b >= f0 and a <= f1]
    out = {'fps': sc.render.fps, 'frames': {}, 'hw': {}, 'targets': {}, 'shots': SH}
    HANDR = float(arg("--handr", .06))   # mitten radius in HW (Rick hand dot ~.07 HW wide; our mitten ~.12 HW)
    static_tree = {}; sbox = {}; _closed = {}
    def closed(o):
        if o.name not in _closed:
            from collections import Counter
            me = o.data if o.type == 'MESH' else None
            cnt = Counter(tuple(sorted(e)) for p in me.polygons for e in p.edge_keys) if me else {}
            _closed[o.name] = bool(cnt) and all(v == 2 for v in cnt.values())
        return _closed[o.name]
    for S, a, b in ranges_:
        chs = [r for r in roots if r.name.startswith(S + '_')] if S != 'ALL' else roots
        hands = [o for r in chs for o in r.children_recursive if o.type == 'MESH' and HRX.search(o.name) and not o.name.endswith('_SHW')]
        for r in chs: out['hw'][r.name] = HWof(r.name)
        # candidate targets: non-rig meshes (set pieces, props) + props parented under a character (held props)
        cands = [o for o in meshes if (charof(o) is None) or not RIG.search(o.name[len(charof(o)):])]
        cands = [o for o in cands if not o.name.startswith(('CS_', 'SA_mote')) and not re.search(r'(_ink|shadow|sky|_shw|mote|dust|steam|rain|leaf|glow|light|haze)', o.name.lower())]
        for f in range(a, b + 1, st):
            sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
            vh = [h for h in hands if vis(h, f)]
            if not vh: continue
            HC = {}
            for h in vh:   # hand centre = the hand target empty (h3 / hr3 / el), not the card's padded bounding box
                c = (h.parent.matrix_world.translation.copy() if h.parent else h.matrix_world.translation.copy())
                rad = HANDR * out['hw'].get(charof(h), .3)
                HC[h.name] = (c, rad, charof(h))
            rec = {}
            live = []
            for o in cands:
                if o.name in sbox: lo, hi = sbox[o.name]
                else:
                    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
                    lo = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb))); hi = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb)))
                    if not (animated(o) or charof(o)): sbox[o.name] = (lo, hi)
                for hn, (c, rad, ch) in HC.items():
                    R = 1.5 * out['hw'].get(ch, .3)
                    if all(lo[i] - R <= c[i] <= hi[i] + R for i in range(3)):
                        live.append(o); break
            for o in live:
                if not vis(o, f): continue
                anim = animated(o) or (charof(o) is not None)
                key = o.name
                if anim or key not in static_tree:
                    ev = o.evaluated_get(dg); me = ev.to_mesh(); me.transform(ev.matrix_world)
                    t = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons]) if len(me.polygons) else None
                    ev.to_mesh_clear()
                    if not anim: static_tree[key] = t
                else: t = static_tree[key]
                if t is None: continue
                for hn, (c, rad, ch) in HC.items():
                    if charof(o) == ch and 'held' not in o.name.lower() and not o.get('held_by'): pass
                    hit = t.find_nearest(c)
                    if hit[0] is None: continue
                    loc, nor, idx, dist = hit
                    if dist > 1.5 * out['hw'].get(ch, .3): continue
                    # inside = odd number of surface crossings along +x (closed meshes); open cards never count as inside
                    n_, o_ = 0, c.copy()
                    for _ in range(16):
                        hh = t.ray_cast(o_, Vector((1, .0013, .0007)))
                        if hh[0] is None: break
                        n_ += 1; o_ = hh[0] + Vector((1e-4, 0, 0))
                    inside = (n_ % 2 == 1) and closed(o)   # parity only means something on a closed mesh
                    cur = rec.setdefault(hn, {'c': [round(x, 5) for x in c], 'r': round(rad, 5), 'ch': ch, 'near': []})
                    cur['near'].append([o.name, round(-dist - rad if inside else dist - rad, 5), int(inside)])
                    if o.name not in out['targets']:
                        mats = [s_.material.name for s_ in o.material_slots if s_.material]
                        out['targets'][o.name] = {'mat': mats[:3], 'char': charof(o), 'anim': bool(anim)}
            for hn, (c, rad, ch) in HC.items():
                cur = rec.setdefault(hn, {'c': [round(x, 5) for x in c], 'r': round(rad, 5), 'ch': ch, 'near': []})
                cur['near'] = sorted(cur['near'], key=lambda x: x[1])[:4]
                for n in cur['near'][:2]:
                    cur.setdefault('M', {})[n[0]] = [round(x, 5) for row in sc.objects[n[0]].matrix_world for x in row]
            out['frames'][f] = rec
        print('CONTACTS', S, a, b, len(hands), 'hands', flush=True)
    if arg("--out"): json.dump(out, open(arg("--out"), "w"))
    print('CONTACTS_OK', len(out['frames']), 'frames')
    sys.exit(0)

def pick(rx, tag):
    r = re.compile(rx) if rx else None
    return [o for o in meshes if o.get(tag) or (r and r.search(o.name))]
movers, solids, bodies = pick(arg("--movers"), "cc_moving"), pick(arg("--solids"), "cc_solid"), pick(arg("--bodies"), "cc_body")
ign = {tuple(sorted(p.split("~"))) for p in (arg("--ignore", "") or "").split(",") if "~" in p}
f0, f1, st = int(arg("--start", sc.frame_start)), int(arg("--end", sc.frame_end)), int(arg("--step", 1))
print(f"movers {len(movers)} solids {len(solids)} bodies {len(bodies)} frames {f0}-{f1} step {st}")
def related(a, b):
    if top(a) == top(b): return True
    p = a.parent
    while p:
        if p == b: return True
        p = p.parent
    p = b.parent
    while p:
        if p == a: return True
        p = p.parent
    return False
pairs = []
for m in movers:
    for s in solids + bodies:
        if s is not m and not related(m, s): pairs.append((m, s))
for i, a in enumerate(bodies):
    for b in bodies[i + 1:]:
        if not related(a, b): pairs.append((a, b))
pairs = [(a, b) for a, b in pairs if tuple(sorted((a.name, b.name))) not in ign]
hits = {}
for f in range(f0, f1 + 1, st):
    sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cache = {}
    def tree(o):
        if o.name not in cache:
            ev = o.evaluated_get(dg); me = ev.to_mesh()
            me.transform(ev.matrix_world)
            cache[o.name] = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons]) if len(me.polygons) else None
            ev.to_mesh_clear()
        return cache[o.name]
    for a, b in pairs:
        ta, tb = tree(a), tree(b)
        if ta and tb and ta.overlap(tb): hits.setdefault(f"{a.name} -> {b.name}", []).append(f)
def ranges(v):
    out, s, p = [], v[0], v[0]
    for x in v[1:] + [None]:
        if x is None or x != p + st: out.append(f"{s}" if s == p else f"{s}-{p}"); s = x
        p = x if x is not None else p
    return ", ".join(out)
for k, v in hits.items(): print(f"HIT  {k}  {len(v)} f  (frames {ranges(v)})")
if arg("--out"): json.dump(hits, open(arg("--out"), "w"), indent=1)
print("NO COLLISIONS" if not hits else f"{len(hits)} colliding pairs")
sys.exit(1 if hits else 0)
