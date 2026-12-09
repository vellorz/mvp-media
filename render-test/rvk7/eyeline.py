# eyeline (motion thread, Dec 9; Rick G110: eyes on the lens ~55 %, on the other character ~30 %; ours ~90 % lens).
# In every shot with 2+ characters on screen, the pupils turn toward the partner by swapping each shown face drawing for a look
# variant of the SAME face (face2 look=+-0.035 W, head stays put, G110 rule 1):
#   non-lead characters look at the lead for the whole shot; the lead (nearest the camera) looks at its nearest partner for the first
#   LEADFRAC (0.6) of the shot and back to the lens after (Rick: lens comes back on the punchline/reaction).
# Faces with their own look or no pupils (side_eye, look_up, closed eyes...) are left alone: the card maker writes no variant for them.
#   PLAN : blender -b X.blend -P eyeline.py -- plan OUT.json [S06 S11 S12 ...]     (default: every shot with a CHR_ collection)
#   cards: python3 lookcards.py OUT.json LOOKDIR                                  (face2 cast env; writes <img stem>~lkL/~lkR.png)
#   APPLY: blender -b X.blend -P eyeline.py -- apply OUT.blend LOOKDIR [shots]     (twin drawing per side, hide_render rekeyed per frame)
#   EYELINE=0 skips the pass (debug only).
import bpy, sys, os, json, re
from bpy_extras.object_utils import world_to_camera_view as w2c
a = sys.argv[sys.argv.index('--') + 1:]; MODE = a[0]
sc = bpy.context.scene; O = bpy.data.objects; SH = json.loads(sc['shots'])
LEADFRAC = float(os.environ.get('LEADFRAC', 0.6))
def img_of(o):
    for s in o.material_slots:
        if s.material and s.material.node_tree:
            for n in s.material.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image: return n
def hfc(o):
    ad = o.animation_data
    if ad and ad.action:
        for f in ad.action.fcurves:
            if f.data_path == 'hide_render': return f
def plan(shots):
    P = {}
    for S in shots:
        c = bpy.data.collections.get('CHR_' + S); cam = O.get('cam_' + S)
        if not c or not cam or S not in SH: continue
        f0, f1 = SH[S]; f0 += 6; f1 -= 6          # shot overlaps (handles) stay untouched
        draws = {}
        for o in c.all_objects:
            m = re.match(r'(%s_[^_]+)_d_(.+)$' % S, o.name)
            if m and not o.name.endswith('_SHW') and hfc(o) and img_of(o): draws.setdefault(m.group(1), []).append(o)
        insts = [i for i in draws if O.get(i + '_hp')]
        acc = {}
        for fr in (f0 + (f1 - f0) // 4, (f0 + f1) // 2, f0 + 3 * (f1 - f0) // 4):   # on screen in any of 3 samples = in the shot
            sc.frame_set(fr)
            for i in insts:
                if all(hfc(o).evaluate(fr) > 0.5 for o in draws[i]): continue   # no face shown = not acting in this shot
                p = O[i + '_hp'].matrix_world.translation; v = w2c(sc, cam, p)
                if 0.02 < v.x < 0.98 and 0.02 < v.y < 0.98 and v.z > 0: acc.setdefault(i, []).append((v.x, v.z))
        pos = {i: (sum(x for x, _ in L) / len(L), sum(z for _, z in L) / len(L)) for i, L in acc.items()}
        if len(pos) < 2: print('EYELINE', S, 'single/none on screen, lens kept', list(pos)); continue
        lead = min(pos, key=lambda i: pos[i][1])
        for i in pos:
            if i == lead:
                tgt = min((j for j in pos if j != i), key=lambda j: abs(pos[j][0] - pos[i][0])); fr = (f0, f0 + int(LEADFRAC * (f1 - f0)))
            else: tgt = lead; fr = (f0, f1)
            side = 'R' if pos[tgt][0] > pos[i][0] else 'L'
            for o in draws[i]:
                P.setdefault(S, []).append(dict(obj=o.name, img=img_of(o).image.name, side=side, f0=fr[0], f1=fr[1]))
            print('EYELINE', S, i, '->', tgt, side, fr, 'lead' if i == lead else '')
    return P
def apply(P, D):
    n = 0; sk = 0
    for S, rows in P.items():
        for r in rows:
            o = O.get(r['obj']); stem = os.path.splitext(r['img'])[0]
            f = os.path.join(D, f"{stem}~lk{r['side']}.png")
            if not o or not os.path.exists(f): sk += 1; continue
            fc = hfc(o); f0, f1 = r['f0'], r['f1']
            vals = {fr: fc.evaluate(fr) for fr in range(f0 - 1, f1 + 2)}
            if all(vals[fr] > 0.5 for fr in range(f0, f1 + 1)): continue   # never shown in the window
            t = o.copy(); t.animation_data_clear(); t.name = o.name + '~lk' + r['side']
            for col in o.users_collection: col.objects.link(t)
            nd = img_of(o); m = nd.id_data.copy() if False else None
            mat = o.material_slots[0].material.copy(); mat.name = o.material_slots[0].material.name + '~lk' + r['side']
            im = bpy.data.images.load(f); im.pack()
            for x in mat.node_tree.nodes:
                if x.type == 'TEX_IMAGE' and x.image: x.image = im
            t.material_slots[0].link = 'OBJECT' if o.material_slots[0].link == 'OBJECT' else t.material_slots[0].link
            t.material_slots[0].material = mat
            t.hide_render = True; t.keyframe_insert('hide_render', frame=f0 - 1)
            for fr in range(f0, f1 + 1):
                t.hide_render = vals[fr] > 0.5; t.keyframe_insert('hide_render', frame=fr)
                o.hide_render = True; o.keyframe_insert('hide_render', frame=fr)
            t.hide_render = True; t.keyframe_insert('hide_render', frame=f1 + 1)
            o.hide_render = vals[f1 + 1] > 0.5; o.keyframe_insert('hide_render', frame=f1 + 1)
            for ff in (hfc(o), hfc(t)):
                for k in ff.keyframe_points: k.interpolation = 'CONSTANT'
            n += 1
    print('EYELINE applied', n, 'drawings, skipped (no variant)', sk)
if os.environ.get('EYELINE', '1') == '0': print('EYELINE off'); MODE = 'off'
if MODE == 'plan':
    shots = a[2:] or [k for k in SH if bpy.data.collections.get('CHR_' + k)]
    json.dump(plan(shots), open(a[1], 'w'), indent=0); print('EYELINE_PLAN_OK', a[1])
elif MODE in ('apply', 'off'):
    OUT = a[1]
    if MODE == 'apply':
        D = a[2]; shots = a[3:] or [k for k in SH if bpy.data.collections.get('CHR_' + k)]
        apply(plan(shots), D)
    sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('EYELINE_OK', OUT)
