"""pushpose.py (track M, draft fault 14, Dec 22): both hands of a pushing character reach out and stay ON the thing he pushes.
The gate guards' hand touched the leaf only beside the hip, so on screen nobody pushed. Per contact of kind "push" both mittens go to a
spot on the pushed object's surface ahead of the body: just past the front outline (AHEAD head widths), the camera-side hand lower than the other.
The spot is held in the object's OWN space, so the hands ride on it; it may glide between the first and the last frame, because the body walks.
Hands ease in over 6 f before the grab and out over 8 f after the release. Run BEFORE armpose, which roots and straightens the arms.
Writes the contacts with the second hand added, for armpose and gripfix. AHEAD is by eye from Rick 22's cart, not a measured band.
  python bpyrun.py -- X.blend pushpose.py CONTACTS.json OUT.blend OUT_CONTACTS.json [--ahead .4] [--both]
"""
import bpy, sys, re, json, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index('--') + 1:]; CJ, OUT, OUTC = a[:3]; BOTH = '--both' in a; AHEAD = float(a[a.index('--ahead') + 1]) if '--ahead' in a else .4
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beancard, numpy as np
O = bpy.data.objects; sc = bpy.context.scene; TORSO = re.compile(r'_btop(_y([+-]\d+))?$')
ev = json.load(open(CJ)); L = ev.get('events', ev) if isinstance(ev, dict) else ev
def ease(q): q = max(0., min(1., q)); return q * q * (3 - 2 * q)
def painted(o):
    im = beancard.image_of(o); vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
    ys, xs = np.nonzero(beancard.raw(im)[:, :, 3] > .5); w, h = im.size; X = lambda i: x0 + (x1 - x0) * i / w; Z = lambda i: z0 + (z1 - z0) * i / h
    return X(xs.min()), X(xs.max()), Z(ys.min()), Z(ys.max())
new, D, n = [], {}, 0
for e in list(L):
    if e.get('kind') != 'push' or e.get('handle') or e.get('hand') not in ('h31', 'h3-1'): continue
    c = O[e['char']]; tgt = O[e['prop']]; g, r = e['grab'], e['release']; kids = list(c.children_recursive); cam = O.get('cam_' + e['shot']) or sc.camera
    parts = [m for m in [tgt] + list(tgt.children_recursive) if m.type == 'MESH' and not m.hide_render]
    face = next((o for o in kids if '_d_' in o.name and o.type == 'MESH' and '_SHW' not in o.name), None); HW = face.dimensions.x * 810 / 1024 if face else .43
    def view(f):
        sc.frame_set(f); tv = [o for o in kids if o.type == 'MESH' and '_SHW' not in o.name and TORSO.search(o.name) and not o.hide_render]
        if not tv: return None
        y = TORSO.search(tv[0].name).group(2); return tv[0], int(y or 0)
    v = view(g); yaw = v[1] if v else 0
    if abs(yaw) < 22: print('PUSHPOSE SKIP', c.name, 'faces the camera, no pushing side'); continue
    F = 1 if yaw > 0 else -1; hits = {}
    for f in range(g, r + 1):
        v = view(f)
        if not v or v[1] * F < 22: continue
        o = v[0]; x0, x1, z0, z1 = painted(o); M = o.matrix_world; dg = bpy.context.evaluated_depsgraph_get(); cm = cam.matrix_world; R, U = cm.to_3x3().col[0].normalized(), cm.to_3x3().col[1].normalized()
        edge = max((M @ Vector((x, 0, z0 + .7 * (z1 - z0))) for x in (x0, x1)), key=lambda p: p.dot(R) * F); top = M @ Vector(((x0 + x1) / 2, 0, z1))
        bv = []
        for m in parts:
            t = BVHTree.FromObject(m, dg)
            if t: bv.append((m, t))
        for sd in ('1', '-1'):
            far = sd == ('1' if F > 0 else '-1'); P = edge + R * F * AHEAD * HW; P = P + U * ((top - P).dot(U) - (.30 if far else .48) * HW)
            cp = cm.translation; best = None
            for m, t in bv:
                inv = m.matrix_world.inverted(); q0, q1 = inv @ cp, inv @ (cp + (P - cp) * 4); d = (q1 - q0).normalized(); h = t.ray_cast(q0, d)
                if h[0]:
                    w = m.matrix_world @ h[0]
                    if best is None or (w - cp).length < (best - cp).length: best = w
            if best: hits.setdefault(sd, {})[f] = tgt.matrix_world.inverted() @ (best + (cp - best).normalized() * .03)
    if any(len(hits.get(sd, {})) < 4 for sd in ('1', '-1')): print('PUSHPOSE SKIP', c.name, 'the object is not in reach ahead', {k: len(v_) for k, v_ in hits.items()}); continue
    for sd in ('1', '-1'):
        if not BOTH and sd == ('1' if F > 0 else '-1'): continue          # the far arm stays hidden behind the body (owner Dec 22)
        fs = sorted(hits[sd]); A = sum((hits[sd][f] for f in fs[:4]), Vector()) / 4; B = sum((hits[sd][f] for f in fs[-4:]), Vector()) / 4
        h3 = O['%s_h3%s' % (c.name, sd)]; hm = [m for m in h3.children_recursive if m.type == 'MESH' and '_SHW' not in m.name]
        for f in range(g - 6, r + 9):
            w = ease((f - g + 6) / 6) if f < g else 1 - ease((f - r) / 8); sc.frame_set(f)
            P = tgt.matrix_world @ A.lerp(B, ease((f - g) / max(1, r - g)))
            mv = [m for m in hm if not m.hide_render]
            if mv:
                x0, x1, z0, z1 = painted(mv[0]); P = P - (mv[0].matrix_world @ Vector(((x0 + x1) / 2, 0, (z0 + z1) / 2)) - h3.matrix_world.translation)
            pm = (h3.parent.matrix_world @ h3.matrix_parent_inverse) if h3.parent else None; l = (pm.inverted() @ P if pm else P) - h3.location
            for i in range(3): D.setdefault((h3.name, i), {})[f] = l[i] * w
        if 'h3' + sd != e['hand']: new.append(dict(e, hand='h3' + sd))
    if not BOTH and e['hand'] == 'h3' + ('1' if F > 0 else '-1'): L.remove(e)
    n += 1; print('PUSHPOSE', c.name, 'on', tgt.name, 'f%d-%d' % (g, r), 'both hands' if BOTH else 'near hand')
for (nm, i), d in D.items():
    o = O[nm]; ad = o.animation_data or o.animation_data_create(); A_ = ad.action
    if not A_: A_ = ad.action = bpy.data.actions.new(nm + 'Action')
    fc = A_.fcurves.find('location', index=i); st = o.location[i]; fr = range(min(d) - 1, max(d) + 2)
    base = {f: fc.evaluate(f) if fc and len(fc.keyframe_points) else st for f in fr}; fc = fc or A_.fcurves.new('location', index=i)
    for f, b in base.items(): kp = fc.keyframe_points.insert(f, b + d.get(f, 0.), options={'FAST'}); kp.interpolation = 'LINEAR'
    fc.update()
L += new; json.dump(ev, open(OUTC, 'w'), indent=1); print('PUSHPOSE done', n, 'pushes')
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT)
