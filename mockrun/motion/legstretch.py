"""legstretch.py (track M, Dec 20; owner 21:53Z "our limbs don't fit Rick's style"). Track C measured every production body card:
legs 1.09 HW against rule 336's Rick band 1.20-1.30 (on-screen median >= 1.15); torso, head and arms on target. So the shortfall is the
legs only (total height 2.98 vs 3.2-3.35 HW). This rig pass lengthens the legs to LEG HW without redrawing anything:
  * hip height now = torso hem (lowest opaque row of _btop) above the soles (_whole origin);
  * _lean (torso, head, arms, hand targets, everything above the hips) is raised by dL = LEG*HW - hip (static offset or every key);
  * every leg card under _whole (_body_blegs*, incl. walk-card variants and _SHW twins) is stretched in z about the sole: scale.z and its
    height above the sole x k = LEG*HW / hip, so the drawn hip meets the raised hem and the feet stay on the ground.
  * walkrig's noodle legs follow the hem height by themselves (L = max(LEGL, hem)), set LEGL to the same LEG.
Seated cards (_bodysit*) and the full _body card are left alone. Run right after assembly, before walkrig and every motion pass
(gripfix later re-locks hands that touch props).
  blender -b X.blend -P legstretch.py -- OUT.blend     env LEG (1.25), SHOTS, CHARS
"""
import bpy, sys, os, re, json
import numpy as np
from mathutils import Vector
OUT = sys.argv[sys.argv.index('--') + 1]; E = os.environ.get
LEG = float(E('LEG', 1.25)); ONLY = set(filter(None, E('SHOTS', '').split(','))); CHS = set(filter(None, E('CHARS', '').split(',')))
O = bpy.data.objects; sc = bpy.context.scene
def img(o):
    for m in [sl.material for sl in o.material_slots]:
        if m and m.node_tree:
            for nd in m.node_tree.nodes:
                if nd.type == 'TEX_IMAGE' and nd.image: return nd.image
def hem_local(card):
    im = img(card)
    if not im or not im.size[0]: return None
    w, h = im.size; a = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 3] > .3
    rows = np.where(a.any(1))[0]
    if not len(rows): return None
    bb = card.bound_box; z0 = min(v[2] for v in bb); z1 = max(v[2] for v in bb)
    return z0 + (z1 - z0) * (rows.min() / h)
def offset_loc_z(o, dz):
    """add dz (parent space) to the object's z location, keyed or static"""
    fc = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('location', index=2)
    if fc and len(fc.keyframe_points):
        for k in fc.keyframe_points:
            k.co[1] += dz; k.handle_left[1] += dz; k.handle_right[1] += dz
        fc.update()
    else: o.location.z += dz
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean') and O.get(o.name + '_btop')]
log = []
for c in chars:
    if (ONLY and c.name.split('_')[0] not in ONLY) or (CHS and c.name not in CHS) or c.get('legstretch'): continue
    W = O[c.name + '_whole']; ln = O[c.name + '_lean']; bt = O[c.name + '_btop']
    face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
    HW = face.dimensions.x * 810 / 1024 if face else .43
    sc.frame_set(sc.frame_start)
    hz = hem_local(bt)
    if hz is None: log.append('%s: no torso hem, skipped' % c.name); continue
    hem_w = bt.matrix_world @ Vector((0, 0, hz)); sole_w = W.matrix_world.translation
    sw = W.matrix_world.to_scale().z or 1.0
    hip = (hem_w.z - sole_w.z)                                   # world units
    if hip <= 1e-4: log.append('%s: hip height %.3f, skipped' % (c.name, hip)); continue
    tgt = LEG * HW; k = tgt / hip; dL = tgt - hip
    if abs(k - 1) < .01: log.append('%s: legs already %.2f HW' % (c.name, hip / HW)); continue
    # raise everything above the hips: _lean's parent is _whole (scaled by sw), so the local offset is dL / sw
    offset_loc_z(ln, dL / sw)
    # stretch leg cards about the sole (whole-local z = 0)
    legs = [o for o in O if o.parent in (W, O.get(c.name + '_whole_SHW')) and re.search(r'_body_blegs', o.name)]
    for o in legs:
        o.location.z *= k; o.scale.z *= k
        fz = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('location', index=2)
        if fz:
            for kp in fz.keyframe_points: kp.co[1] *= k; kp.handle_left[1] *= k; kp.handle_right[1] *= k
            fz.update()
    # shadow twin lean, if any
    ls = O.get(c.name + '_lean_SHW')
    if ls: offset_loc_z(ls, dL / sw)
    c['legstretch'] = json.dumps(dict(leg_hw=LEG, before_hw=round(hip / HW, 3), k=round(k, 4), dL=round(dL, 4)))
    log.append('%s: legs %.2f -> %.2f HW (x%.3f), upper body +%.3f m, %d leg cards' % (c.name, hip / HW, LEG, k, dL, len(legs)))
for l in log: print('LEGSTRETCH', l)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('LEGSTRETCH_OK', OUT)
