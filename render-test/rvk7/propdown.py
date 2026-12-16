# propdown (lead, Dec 16; QA full v1: held journal/sheet/books covered mouths S10 22 s, S12 27 s, S17 38 s). Rick holds reading matter at
# chest height with the whole face visible. For each character in SHOTS: any animated prop or held hand/book card IN FRONT of the face whose
# screen top rises above the chin (hc.y - R*CHIN) -> the prop + both hands + arm mids drop along camera-up by the worst overlap
# (+MARGIN R) over that run, eased EASE f. Probe only with FIX=0.   blender -b X.blend -P propdown.py -- [OUT.blend]
import bpy, os, sys, re, json
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view as w2c
E = os.environ.get; O = bpy.data.objects; sc = bpy.context.scene; PX = (sc.render.resolution_x, sc.render.resolution_y)
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; OUT = args[0] if args else None
FIX = E('FIX', '1') == '1' and OUT; CHIN = float(E('CHIN', .80)); MARGIN = float(E('MARGIN', .10)); EASE = int(E('EASE', 3))
SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
def px(cam, p): v = w2c(sc, cam, p); return Vector((v.x * PX[0], v.y * PX[1])), v.z
def key_world(o, f, wp):
    sc.frame_set(f); pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else Matrix(); loc = pm.inverted() @ wp
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + '_act')
    for i in range(3):
        fc = o.animation_data.action.fcurves.find('location', index=i) or o.animation_data.action.fcurves.new('location', index=i)
        for m in list(fc.modifiers): fc.modifiers.remove(m)
        fc.keyframe_points.insert(f, loc[i], options={'FAST'}).interpolation = 'LINEAR'
for S in [s for s in E('SHOTS', '').split(',') if s]:
    cam = O['cam_' + S]; a, b = SH[S]
    chs = sorted({m.group(1) for o in O for m in [re.match(r'(%s_[A-Za-z0-9]+?)_hp$' % S, o.name)] if m})
    ONLY = [x for x in E('ONLY', '').split(',') if x]
    for c in chs:
        if ONLY and c not in ONLY: continue
        ds = [x for x in O if x.name.startswith(c + '_d_') and x.type == 'MESH' and not x.name.endswith('_SHW')]
        if not ds: continue
        HW = ds[0].dimensions.x * 810 / 1024; need = {}; who = set()
        for f in range(a, b + 1):
            sc.frame_set(f)
            if not any(not x.hide_render for x in ds): continue
            hp = O[c + '_hp'].matrix_world.translation; R = cam.matrix_world.to_3x3(); cr = R @ Vector((1, 0, 0))
            hc, hz = px(cam, hp); r = (px(cam, hp + cr * HW / 2)[0] - hc).length
            if r < 4: continue
            chin = hc.y - r * CHIN; worst = 0
            for o in O:
                if o.type != 'MESH' or o.hide_render or o.name.endswith(('_SHW', '_ink')): continue
                held = o.name.startswith(c + '_h') and ('_hand' in o.name)
                prop = (not o.name.startswith(S + '_')) and o.animation_data and o.animation_data.action and not o.parent
                if not (held or prop): continue
                bb = [o.matrix_world @ Vector(v) for v in o.bound_box]
                if (sum(bb, Vector()) / 8 - hp).length > 1.2 * HW + .3: continue
                pts = [px(cam, q) for q in bb]
                if min(z for _, z in pts) >= hz: continue
                xs = [p.x for p, _ in pts]; ys = [p.y for p, _ in pts]
                if not (min(xs) < hc.x + r * .5 and max(xs) > hc.x - r * .5): continue
                if (max(ys) - min(ys)) < r * .35 and held and 'book' not in o.name: continue   # a bare mitten at the chin is a gesture, not a cover
                if max(ys) > chin:
                    worst = max(worst, (max(ys) - chin) / r)
                    if prop: who.add(o.name)
            if worst > 0: need[f] = worst
        if not need: continue
        fs = sorted(need); runs = []
        for f in fs:
            if runs and f - runs[-1][1] <= 2 * EASE + 2: runs[-1][1] = f; runs[-1][2] = max(runs[-1][2], need[f])
            else: runs.append([f, f, need[f]])
        for f0, f1, w in runs:
            print('PROPDOWN %s %s f%d-%d n%d cover %.2f R props %s' % (S, c, f0, f1, sum(1 for f in fs if f0 <= f <= f1), w, sorted(who)))
            if not FIX: continue
            sc.frame_set((f0 + f1) // 2); R = cam.matrix_world.to_3x3(); cu = R @ Vector((0, 1, 0))
            drop = cu * -((w + MARGIN) * HW / 2)
            objs = [(O[n], 1.0) for n in who] + [(O[c + n + sd], k) for sd in ('1', '-1') for n, k in (('_h3', 1.0), ('_b3b', .8), ('_b3', .45)) if O.get(c + n + sd)]
            fr = list(range(max(a, f0 - EASE), min(b, f1 + EASE) + 1)); wp = {}
            for f in fr:
                sc.frame_set(f); k = 1.0 if f0 <= f <= f1 else (1 - (f0 - f) / (EASE + 1) if f < f0 else 1 - (f - f1) / (EASE + 1))
                for o, kk in objs: wp[(o.name, f)] = o.matrix_world.translation + drop * (k * kk)
            for f in fr:
                for o, kk in objs: key_world(o, f, wp[(o.name, f)])
            for o, kk in objs:
                for fc in o.animation_data.action.fcurves: fc.update()
if FIX: bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PROPDOWN_OK', OUT)
