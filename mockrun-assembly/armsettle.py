"""armsettle.py (track B): last arm pass after limbroot --fix / armpose --fix stop agreeing.

  python bpyrun.py -- X.blend armsettle.py OUT.blend [--shots S05,S06] [--extend CH:SIDE:F1,F2,...:K ...]

1. UNBOW: on turned frames (torso card yaw >= 22 deg) any elbow control (_b3 at 1/3, _b3b at 2/3 of the shoulder->hand chord)
   that bows FORWARD (toward the facing side, camera-right * F) is mirrored to bow back by the same amount. Same measure as
   M's armpose.py REVELBOW (elbow points back, hand forward: Rick's arm). Held frames are included: a reaching knock arm
   also bends with the elbow back.
2. EXTEND (optional): listed frames where limbroot still reads the arm short (< 1.0 HW) get hand + elbows pushed out
   from the shoulder by factor K, e.g. --extend S06_monk:-1:479:1.04
All writes are LINEAR location keys in the control's parent space, so camera-tracked roots keep working.
"""
import bpy, sys, re, json
from mathutils import Vector

a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
OUT = next(x for x in a if x.endswith('.blend') and x != bpy.data.filepath) if any(x.endswith('.blend') for x in a) else bpy.data.filepath
SHOTS = set(filter(None, (arg('--shots', '') or '').split(',')))
EXT = [a[i + 1] for i, x in enumerate(a) if x == '--extend']
O = bpy.data.objects; sc = bpy.context.scene
TORSO = re.compile(r'_btop(_y([+-]\d+))?$')
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
shots = {k: tuple(v) for k, v in shots.items()}

def setw(o, f, W):
    pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else None
    loc = pm.inverted() @ W if pm else W
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == 'location':
            k = fc.keyframe_points.insert(f, loc[fc.array_index]); k.interpolation = 'LINEAR'

chars = sorted({o.name.rsplit('_ap', 1)[0] for o in O if re.search(r'_ap-?1$', o.name)})
n = 0
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cam = O.get('cam_' + S) or sc.camera
    for c in [c for c in chars if c.split('_')[0] == S]:
        torsos = [o for o in O if o.name.startswith(c + '_') and o.type == 'MESH' and TORSO.search(o.name) and '_SHW' not in o.name]
        for sd in ('1', '-1'):
            ch = [O.get('%s_%s%s' % (c, k, sd)) for k in ('ap', 'b3', 'b3b', 'h3')]
            if not all(ch) or not all(x.animation_data and x.animation_data.action for x in ch[1:3]): continue
            ap, b3, b3b, h3 = ch; todo = []
            for f in range(f0, f1):
                sc.frame_set(f)
                tv = [o for o in torsos if not o.hide_render and o.visible_get()]
                if not tv: continue
                m = TORSO.search(tv[0].name); yaw = int(m.group(2)) if m.group(2) else 0
                F = (1 if yaw > 0 else -1) if abs(yaw) >= 22 else 0
                if not F: continue
                R = cam.matrix_world.to_3x3().col[0].normalized()
                A = ap.matrix_world.translation.copy(); rel = h3.matrix_world.translation - A
                if rel.length < 1e-6: continue
                nv = rel.normalized(); w1 = b3.matrix_world.translation - (A + rel / 3); w1 = w1 - nv * w1.dot(nv)
                if w1.dot(R) * F <= 0: continue
                out = []
                for o, t in ((b3, 1 / 3), (b3b, 2 / 3)):
                    P = o.matrix_world.translation.copy(); w = P - (A + rel * t); w = w - nv * w.dot(nv); wr = w.dot(R) * F
                    if wr > 0: out.append((o, P - 2 * wr * F * R))
                todo.append((f, out))
            for f, out in todo:
                sc.frame_set(f)
                for o, W in out: setw(o, f, W)
            if todo: n += len(todo); print('ARMSETTLE_UNBOW', c, sd, len(todo), 'frames', todo[0][0], '-', todo[-1][0])

for spec in EXT:
    c, sd, frs, K = spec.split(':'); K = float(K); frs = [int(x) for x in frs.split(',')]
    ap = O['%s_ap%s' % (c, sd)]; ctl = [O['%s_%s%s' % (c, b, sd)] for b in ('h3', 'b3', 'b3b')]
    for f in frs:
        sc.frame_set(f); S0 = ap.matrix_world.translation.copy()
        new = [(o, S0 + (o.matrix_world.translation - S0) * K) for o in ctl]
        for o, W in new: setw(o, f, W)
    print('ARMSETTLE_EXTEND', c, sd, frs, K)

bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ARMSETTLE_OK', n, 'unbowed frames ->', OUT)
