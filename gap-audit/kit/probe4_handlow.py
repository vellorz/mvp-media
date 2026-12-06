# probe4 + HAND_LOW (gap audit G28, Antigravity T012: Rick's talking hands stay at the hip or higher, 40/40).
# hand_low counts sampled hand positions under 0.36 of crown height (rig hip ~0.37-0.38); must be 0; a walking or sitting character may dip lower - check those by eye.
# probe4: owner Dec 6 rejection gates on a built blend (run: blender -b X.blend -P probe4.py -- out.json [step])
#  F1 card yaw: every visible character's torso/head card vs its shot camera (deg; > 35 FAIL)
#  F2 subject size: tallest visible character's on-screen height / frame height per sampled frame (report min over the shot of the max)
#  F3 arms: arm root height vs the head pivot (root above hp - 0.05 = ROOT_HIGH), root-to-hand / rest length (> 1.15 = STRETCH)
import bpy, math, sys, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]; STEP = int(a[1]) if len(a) > 1 else 8
sc = bpy.context.scene; SH = json.loads(sc['shots']); vl = bpy.context.view_layer
res = {}
import os
ONLY = os.environ.get('SHOTS', '').split(',') if os.environ.get('SHOTS') else None
for n, (f0, f1) in SH.items():
    if ONLY and n not in ONLY: continue
    cam = bpy.data.objects['cam_' + n]; sc.camera = cam
    roots = [o for o in bpy.data.objects if o.type == 'EMPTY' and o.name.startswith(n + '_') and any(c.type == 'LOCKED_TRACK' and c.target == cam for c in o.constraints)]
    R = dict(hand_low=0, hand_min=9, root_frac=[], maxang=0, angw=None, size=[], root_high=0, stretch=0, worst_len=0, reach=0, reach_over=0, n=len(roots))
    for f in range(f0, f1 + 1, STEP):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cp = cam.matrix_world.translation; big = 0.0
        for r in roots:
            inst = r.name
            cards = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(inst + '_') and (o.name.endswith(('_body', '_btop', '_head')) or '_d_' in o.name) and not o.name.endswith('_SHW')]
            vis = [o for o in cards if not o.evaluated_get(dg).hide_render]
            if not vis: continue
            for o in vis:
                m = o.evaluated_get(dg).matrix_world; nn = m.to_3x3() @ Vector((0, -1, 0)); nn.z = 0; d = cp - m.translation; d.z = 0
                if nn.length > 1e-6 and d.length > 1e-6:
                    ang = math.degrees(nn.angle(d))
                    if ang > R['maxang']: R['maxang'] = round(ang, 1); R['angw'] = (o.name, f)
            hp = bpy.data.objects.get(inst + '_hp'); base = r.matrix_world.translation
            if hp:
                top = hp.matrix_world.translation + Vector((0, 0, 0.3)); v0 = w2c(sc, cam, base); v1 = w2c(sc, cam, top)
                if v0.z > 0 and v1.z > 0 and -0.2 < v0.x < 1.2: big = max(big, abs(v1.y - v0.y))
                for sx in (-1, 1):
                    ap = bpy.data.objects.get(f'{inst}_ap{sx}'); hd = bpy.data.objects.get(f'{inst}_h3{sx}_hand')
                    if not ap or not hd or hd.evaluated_get(dg).hide_render: continue
                    if ap.matrix_world.translation.z > hp.matrix_world.translation.z - 0.05: R['root_high'] += 1
                    fc_ = [o for o in vis if '_d_' in o.name]
                    if fc_:
                        z0 = base.z; ztop = max((fc_[0].evaluated_get(dg).matrix_world @ Vector(c)).z for c in fc_[0].bound_box) - 0.03 - z0
                        if ztop > 0.3:
                            R['hand_min'] = min(R['hand_min'], round((hd.matrix_world.translation.z - z0) / ztop, 2)); R['hand_low'] += int((hd.matrix_world.translation.z - z0) / ztop < 0.36); R['root_frac'].append(round((ap.matrix_world.translation.z - z0) / ztop, 2))
                    L0 = 0.469 * r.scale.x * (ap.get('L0q', 1.0))
                    ln = (hd.matrix_world.translation - ap.matrix_world.translation).length / max(1e-6, L0)
                    R['worst_len'] = max(R['worst_len'], round(ln, 2))
                    if ln > 1.15: R['stretch'] += 1
                    # rule 583 (Dec 6 reach test): the hand CARD's origin sits ~0.15 m back along the hand's own axis, so hd under-reads
                    # the visible reach by ~0.3 L0 on a straight arm. The visible hand is the hand-rotation empty hr3 (= the hose end).
                    hr_ = bpy.data.objects.get(f'{inst}_hr3{sx}')
                    if hr_:
                        rl = (hr_.matrix_world.translation - ap.matrix_world.translation).length / max(1e-6, L0)
                        R['reach'] = max(R['reach'], round(rl, 2)); R['reach_over'] += int(rl > 1.10)
        R['size'].append(round(big, 2))
    s_ = R['size']; R['size_min'] = min(s_) if s_ else 0; R['size_med'] = sorted(s_)[len(s_) // 2] if s_ else 0
    res[n] = R; rf_ = sorted(R['root_frac']); R['root_med'] = rf_[len(rf_) // 2] if rf_ else None; R.pop('root_frac')
    print('PROBE4', n, 'hand_low', R['hand_low'], 'hand_min', R['hand_min'], 'root_med', R['root_med'], 'chars', R['n'], 'maxang', R['maxang'], R['angw'], 'size min/med', R['size_min'], R['size_med'], 'root_high', R['root_high'], 'stretch', R['stretch'], 'worst_len', R['worst_len'], 'reach', R['reach'], 'reach_over', R['reach_over'], flush=True)
json.dump(res, open(OUT, 'w'), indent=1)
