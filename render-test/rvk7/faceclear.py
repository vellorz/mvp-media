# faceclear (lead, Dec 16): an arm of one character drawn ACROSS another character's face (QA S02 f30: bookseller arm over the
# girl's face). Rick never crosses a face with another character's limb. Probe (FIX=0) or fix: the crossing arm's mids + hand slide
# sideways in camera space away from the face until every sample clears R*CLR, eased EASE f each side.
#   blender -b X.blend -P faceclear.py -- [OUT.blend]   env SHOTS=S02,S03 (all), FIX=1, CLR 1.15, EASE 3, STEP 1
import bpy, os, sys, json, re
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
E = os.environ.get; O = bpy.data.objects; sc = bpy.context.scene
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = args[0] if args else None; FIX = E('FIX', '1') == '1' and OUT; CLR = float(E('CLR', 1.15)); EASE = int(E('EASE', 3))
PX = (sc.render.resolution_x, sc.render.resolution_y)
SH = sc.get('shots'); SH = json.loads(SH) if isinstance(SH, str) else dict(SH)
want = [s for s in E('SHOTS', '').split(',') if s] or sorted(SH)
def bez(p0, p1, p2, p3, t): u = 1 - t; return p0*u*u*u + p1*3*u*u*t + p2*3*u*t*t + p3*t*t*t
def px(cam, p): v = w2c(sc, cam, p); return Vector((v.x * PX[0], v.y * PX[1])), v.z
tot = 0
for S in want:
    cam = O.get('cam_' + S); rng = SH[S]; a, b = (rng[0], rng[1]) if isinstance(rng, (list, tuple)) else rng
    if not cam: continue
    chs = sorted({m.group(1) for o in O for m in [re.match(r'(%s_[A-Za-z0-9]+?)_hp$' % S, o.name)] if m})
    hits = {}
    for f in range(a, b + 1):
        sc.frame_set(f)
        heads = {}
        for c in chs:
            ds = [x for x in O if x.name.startswith(c + '_d_') and x.type == 'MESH' and not x.name.endswith('_SHW')]
            d = next((x for x in ds if not x.hide_render), ds[0] if ds else None)
            if not d: continue
            HW = d.dimensions.x * 810 / 1024; hp = O[c + '_hp'].matrix_world.translation
            R = cam.matrix_world.to_3x3(); cr = R @ Vector((1, 0, 0))
            p0, z0 = px(cam, hp); p1, _ = px(cam, hp + cr * HW / 2); heads[c] = (p0, (p1 - p0).length, z0)
        for A in chs:
            for sd in ('1', '-1'):
                pts = [O.get(A + n + sd) for n in ('_ap', '_b3', '_b3b', '_h3')]
                if not all(pts): continue
                W = [p.matrix_world.translation.copy() for p in pts]
                for B, (hc, r, hz) in heads.items():
                    if B == A or r < 3: continue
                    worst = 0
                    for i in range(1, 10):
                        q2, qz = px(cam, bez(*W, i / 9))
                        if qz < hz and (q2 - hc).length < r * CLR: worst = max(worst, r * CLR - (q2 - hc).length)
                    if worst > 0: hits.setdefault((A, sd, B), []).append((f, worst / r))
    for (A, sd, B), fl in hits.items():
        tot += 1
        print('FACECROSS %s %s arm %s over %s face f%d-%d n%d worst %.2f R' % (S, A, sd, B, fl[0][0], fl[-1][0], len(fl), max(w for _, w in fl)))
    if not FIX: continue
    from mathutils import Matrix
    for (A, sd, B), fl in hits.items():
        runs = []; 
        for f, w in fl:
            if runs and f - runs[-1][1] <= 2 * EASE: runs[-1][1] = f; runs[-1][2] = max(runs[-1][2], w)
            else: runs.append([f, f, w])
        objs = [O[A + n + sd] for n in ('_b3', '_b3b', '_h3')]
        for f0, f1, w in runs:
            sc.frame_set((f0 + f1) // 2)
            R = cam.matrix_world.to_3x3(); cr = R @ Vector((1, 0, 0))
            hc = O[B + '_hp'].matrix_world.translation; hd = O[A + '_ap' + sd].matrix_world.translation
            ds = [x for x in O if x.name.startswith(B + '_d_') and x.type == 'MESH' and not x.name.endswith('_SHW')]
            HWB = ds[0].dimensions.x * 810 / 1024
            sgn = 1.0 if (hd - hc).dot(cr) >= 0 else -1.0
            off = cr * sgn * (w + .15) * HWB / 2
            fr = list(range(max(a, f0 - EASE), min(b, f1 + EASE) + 1)); wp = {}
            for f in fr:
                sc.frame_set(f); k = 1.0 if f0 <= f <= f1 else (1 - (f0 - f) / (EASE + 1) if f < f0 else 1 - (f - f1) / (EASE + 1))
                for o in objs: wp[(o.name, f)] = (o.matrix_world.translation + off * k * (0.55 if o.name.endswith('_b3' + sd) else 1.0)).copy()
            for f in fr:
                for o in objs:
                    sc.frame_set(f); pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else Matrix()
                    loc = pm.inverted() @ wp[(o.name, f)]
                    if not o.animation_data: o.animation_data_create()
                    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + '_act')
                    for i in range(3):
                        fc = o.animation_data.action.fcurves.find('location', index=i) or o.animation_data.action.fcurves.new('location', index=i)
                        for m in list(fc.modifiers): fc.modifiers.remove(m)
                        fc.keyframe_points.insert(f, loc[i], options={'FAST'}).interpolation = 'LINEAR'
            for o in objs:
                for fc in o.animation_data.action.fcurves: fc.update()
            print('FACECLEAR_FIX %s %s arm %s f%d-%d push %.2f HW' % (S, A, sd, f0, f1, (w + .15) / 2))
print('FACECLEAR_TOTAL', tot)
if FIX: bpy.ops.wm.save_as_mainfile(filepath=OUT); print('FACECLEAR_OK', OUT)
