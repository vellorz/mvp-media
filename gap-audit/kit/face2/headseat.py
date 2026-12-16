"""headseat (faces thread, Dec 16 2026): head-on-body check + fix for built rvk blends. Blocking gate for chain_rvk7r.

  blender -b X.blend -P headseat.py -- [OUT.blend] [FIX]      env HS_SHOTS=S02,S03 (default all shots in scene['shots'])

Per shot (middle frame) and per visible character with a head card (<inst>_d_*) and a standing torso card (<inst>_*btop*):
  gap = head-disc bottom (card centre - 810/1024 card height / 2) minus the torso card's top OPAQUE row, in head widths (HW).
  Approved pilot characters sit at about -.08 HW (chin tucked into the bean top). FAIL when gap > HS_MAX (default +.02 HW).
FIX (arg) lowers <inst>_hp (+ _SHW twin, shared actions once) so gap = HS_TARGET (-.078): shifts every z key of a keyed hp
(keeps head bob), or location.z when unkeyed, in the hp parent's space. Only touches characters with gap > HS_FIXFROM (-.05).
Prints HEADSEAT lines; exit 3 if any FAIL remains (after FIX, re-measured), else saves OUT (when given) and exits 0.
Cause found Dec 16: bean16.kidpost stretches the kid body cards about their bottom and lets hp ride the stretch, so a head
that sat above the torso top rises by .31 x its height above the card bottom -> +.06..+.13 HW gap on girl/kidS/girlF/boyF kids."""
import bpy, sys, os, re, json
import numpy as np
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
FIX = 'FIX' in argv; OUT = next((a for a in argv if a.endswith('.blend')), None)
HS_MAX, HS_TARGET, HS_FIXFROM = (float(os.environ.get(k, d)) for k, d in (('HS_MAX', .02), ('HS_TARGET', -.078), ('HS_FIXFROM', -.05)))
sc = bpy.context.scene; O = bpy.data.objects
sh = json.loads(sc['shots']) if isinstance(sc['shots'], str) else {k: list(v) for k, v in sc['shots'].items()}
want = [s for s in os.environ.get('HS_SHOTS', '').split(',') if s] or sorted(sh)
_top = {}
def top_frac(img):
    """fraction of the image height (from the bottom) of the highest opaque row"""
    if img.name not in _top:
        W, H = img.size; a = np.array(img.pixels[:], np.float32).reshape(H, W, 4)[..., 3]
        rows = np.where(a.max(1) > .5)[0]; _top[img.name] = (rows.max() + 1) / H if len(rows) else 1.0
    return _top[img.name]
def img_of(o):
    for s in o.material_slots:
        for nd in (s.material.node_tree.nodes if s.material and s.material.node_tree else []):
            if nd.type == 'TEX_IMAGE' and nd.image: return nd.image
def visible(o):
    while o:
        if o.hide_render: return False
        o = o.parent
    return True
def measure(n):
    head = next((c for c in O if c.name.startswith(n + '_d_') and c.type == 'MESH' and visible(c)), None)
    tors = [c for c in O if c.name.startswith(n + '_') and c.type == 'MESH' and re.search(r'_(btop\w*|body|bodyw\d|bodysit)$', c.name) and visible(c)]
    if head is None or not tors: return None
    hz = [(head.matrix_world @ Vector(v)).z for v in head.bound_box]; hh = max(hz) - min(hz); hw = hh * 810 / 1024
    disc_bot = (max(hz) + min(hz)) / 2 - hw / 2
    tops = []
    for t in tors:
        bz = [(t.matrix_world @ Vector(v)).z for v in t.bound_box]; im = img_of(t)
        tops.append(min(bz) + (max(bz) - min(bz)) * (top_frac(im) if im else 1.0))
    return (disc_bot - max(tops)) / hw, hw
def lower(n, dz_world, seen):
    for tw in ('', '_SHW'):
        hp = O.get(n + '_hp' + tw)
        if hp is None: continue
        ps = hp.parent.matrix_world.to_scale().z if hp.parent else 1.0
        d = dz_world / max(1e-6, ps)
        ad = hp.animation_data; act = ad.action if ad and ad.action else None
        fz = act.fcurves.find('location', index=2) if act else None
        if fz is not None:
            if act.name in seen: continue
            seen.add(act.name)
            for k in fz.keyframe_points:
                k.co.y += d; k.handle_left.y += d; k.handle_right.y += d
            fz.update()
        else:
            hp.location.z += d
def run():
    rows = []
    for S in want:
        if S not in sh: continue
        f = (sh[S][0] + sh[S][1]) // 2; sc.frame_set(f)
        for n in sorted(k for k in O.keys() if re.match(re.escape(S) + r'_[^_]+$', k) and (k + '_hp') in O):
            if not visible(O[n]): continue
            m = measure(n)
            if m: rows.append((S, f, n, m[0], m[1]))
    return rows
rows = run()
if FIX:
    seen = set(); fixed = []
    for S, f, n, g, hw in rows:
        if g > HS_FIXFROM:
            sc.frame_set(f); lower(n, (HS_TARGET - g) * hw, seen); fixed.append(n)
    print('HEADSEAT fixed', fixed)
    if fixed: rows = run()
bad = 0
for S, f, n, g, hw in rows:
    ok = g <= HS_MAX; bad += not ok
    print('HEADSEAT %s %s f%d gap %+.3f HW %s' % ('PASS' if ok else 'FAIL', n, f, g, ''))
print('HEADSEAT SUMMARY chars %d fail %d' % (len(rows), bad))
if OUT and not bad: bpy.ops.wm.save_as_mainfile(filepath=OUT)
sys.exit(3 if bad else 0)
