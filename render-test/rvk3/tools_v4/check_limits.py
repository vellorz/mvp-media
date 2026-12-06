# Arm reach audit on a blend (CPU, no render).  blender -b rvk3d.blend --python check_limits.py -- K
# For every arm key: reach = |hand - shoulder| in metres (upper-local space), drop = shoulder z - hand z.
# Rick limits (RICK_LIMB_LIMITS.md, from T009): reach <= 1.2 head widths (0.52 m); at rest the hand ends at the hem (drop <= 0.45 m).
import bpy, sys, json, math
from mathutils import Vector
K = float(sys.argv[sys.argv.index('--') + 1]) if '--' in sys.argv else 1.0
sc = bpy.context.scene; SHn = json.loads(sc['shots'])
if 'patched' in sys.argv:   # audit the blend as the v4 patch leaves it
    import os; _here = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index('--python') + 1])) if '--python' in sys.argv else r'D:\AI\MVP-render\rvk3\wt\render-test\rvk3\tools_v4'
    exec(open(os.path.join(_here, 'apply_plan.py')).read()); shorten_arms(0.68)
HW = 0.43; MAXR = 1.2 * HW; MAXDROP = 0.45
tot = over = lowh = 0; worst = []
for sn, (f0, f1) in SHn.items():
    sc.frame_set((f0 + f1) // 2)
    for o in list(bpy.data.objects):
        if o.type != 'EMPTY' or not o.name.startswith(sn + '_') or not o.name.endswith(('_ap1', '_ap-1')): continue
        pre = o.name[:-4] if o.name.endswith('_ap1') else o.name[:-5]; sd = '1' if o.name.endswith('_ap1') else '-1'
        up = bpy.data.objects.get(pre + '_upper'); h = bpy.data.objects.get(pre + '_h3' + sd)
        if not up or not h or not (h.animation_data and h.animation_data.action): continue
        S0 = up.matrix_world.inverted() @ o.matrix_world.translation
        fcs = {fc.array_index: fc for fc in h.animation_data.action.fcurves if fc.data_path == 'location'}
        if 0 not in fcs or 2 not in fcs: continue
        mx = 0.0; md = 0.0
        for kx, kz in zip(fcs[0].keyframe_points, fcs[2].keyframe_points):
            x = S0.x + (kx.co[1] - S0.x) * K; z = S0.z + (kz.co[1] - S0.z) * K
            r = math.hypot(x - S0.x, z - S0.z); d = S0.z - z
            tot += 1; over += r > MAXR; lowh += d > MAXDROP; mx = max(mx, r); md = max(md, d)
        worst.append((round(mx, 2), round(md, 2), pre))
worst.sort(reverse=True)
print('LIMITS K', K, 'keys', tot, 'reach>0.52m', over, round(100.0 * over / max(1, tot), 1), '%', 'hand below hem', lowh, round(100.0 * lowh / max(1, tot), 1), '%')
print('LIMITS worst', worst[:6])
