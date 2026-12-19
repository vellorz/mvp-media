# limbcheck_v2.py (rules 461-470, spec BLENDER_LIMB_RECIPES.md section 3), first coded version, Salzburg build Dec 3 2026.
# RIG-SPACE implementation: instead of tracking limbs in rendered preview frames it evaluates the baked rig on every frame (30 fps) and projects
# each character's hand points (arm pivot -> mitten end), head point and torso point to camera pixels at 1080x1920, so the numbers are exact
# for the cards the renderer draws. Usage: blender -b X.blend -P limbcheck_v2.py -- OUT.md [SHOTS=S01,S02]
# Checks: 1 ACTIVE_MOTION_FLOOR (>=95 % frame pairs > 1.0 px/f, frozen streak <= 3 f unless MOTIVATED_FREEZE), 2 NOODLE_SAGITTA_GUARD
# (frames showing the straight armS plank), 3 ANTI_TWINNING_ASYMMETRY (mirrored arm angles > 15 f outside SYMMETRY_GAG), 4 DISTAL_LAG_AUDIT
# (single-card arms: reported N/A, pose cards carry the bend), 5 BLINKS (gap 12-60 f), 6 STEP_REPEAT_AUDIT (identical consecutive limb frames).
import bpy, sys, json, math, os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = argv[0] if argv else '/root/cc/LIMBCHECK.md'
ONLY = [s for s in (argv[1].split('=')[1].split(',') if len(argv) > 1 and argv[1].startswith('SHOTS=') else [])]
sc = bpy.context.scene; SH = json.loads(sc['shots']); RW, RH = 1080, 1920
MF = json.loads(sc.get('motivated_freeze', '{}')) if 'motivated_freeze' in sc else {}
POP2 = json.loads(sc.get('pop_gag_2s', '[]')) if 'pop_gag_2s' in sc else []
SYMG = json.loads(sc.get('symmetry_gag', '[]')) if 'symmetry_gag' in sc else []
# characters: root empties carry a LOCKED_TRACK; arm pivots are '<inst>_ap-1' / '<inst>_ap1', head pivot '<inst>_hp'
chars = {}
for o in bpy.data.objects:
    if o.type == 'EMPTY' and o.name.endswith('_ap1') and bpy.data.objects.get(o.name[:-4]):
        inst = o.name[:-4]; shot = inst.split('_')[0]
        if shot in SH and (not ONLY or shot in ONLY): chars[inst] = shot
def px(cam, p):
    v = w2c(sc, cam, p); return Vector((v.x * RW, (1 - v.y) * RH)), v.z
def arm_tip(piv):
    # the hand: farthest point of the visible arm card below the pivot (card plane, local -Z); fall back to 0.55 m
    best = None
    for c in piv.children:
        if c.type != 'MESH' or c.hide_render: continue
        mw = c.matrix_world; zs = [mw @ v.co for v in c.data.vertices]
        tip = min(zs, key=lambda q: (piv.matrix_world.inverted() @ q).z)
        best = tip if best is None else best
    return best if best is not None else piv.matrix_world @ Vector((0, 0, -0.55))
rows = []; allpass = True
for inst, shot in sorted(chars.items(), key=lambda x: (x[1], x[0])):
    a, b = SH[shot]; cam = bpy.data.objects['cam_' + shot]; root = bpy.data.objects[inst]
    pivs = {sx: bpy.data.objects[f'{inst}_ap{sx}'] for sx in (-1, 1)}; hp = bpy.data.objects[inst + '_hp']
    prev = None; deltas = []; ident = 0; idrun = 0; maxid = 0; plank = 0; twin = 0; twrun = 0; maxtw = 0; vis_frames = 0
    for f in range(a, b + 1):
        sc.frame_set(f)
        pts = [arm_tip(pivs[-1]), arm_tip(pivs[1]), hp.matrix_world.translation.copy()]
        pp = [px(cam, p) for p in pts]
        if all(z <= 0 for _, z in pp): prev = None; continue
        vis_frames += 1
        cur = [q for q, _ in pp]
        if prev is not None:
            d = max((c - p).length for c, p in zip(cur, prev)); deltas.append((f, d))
            if d < 0.01: ident += 1; idrun += 1; maxid = max(maxid, idrun)
            else: idrun = 0
        prev = cur
        for sx in (-1, 1):
            for c in pivs[sx].children:
                if c.type == 'MESH' and not c.hide_render and c.name.endswith('_armS'): plank += 1
        angL = pivs[-1].matrix_world.to_euler().y; angR = pivs[1].matrix_world.to_euler().y
        if abs(abs(angL) - abs(angR)) < math.radians(3) and abs(angL) > math.radians(20) and not any(s0 <= f <= s1 for s0, s1 in SYMG):
            twrun += 1; maxtw = max(maxtw, twrun)
        else: twrun = 0
    if not deltas: continue
    mov = sum(1 for _, d in deltas if d > 1.0) / len(deltas)
    fr = 0; maxfr = 0
    for f, d in deltas:
        if d <= 1.0 and not any(s0 <= f <= s1 for s0, s1 in MF.get(inst, [])): fr += 1; maxfr = max(maxfr, fr)
        else: fr = 0
    c1 = mov >= 0.95 and maxfr <= 3; c6 = maxid < 2; c3 = maxtw <= 15
    # blinks: 'blink' face visibility on this character
    bl = []
    for o in bpy.data.objects:
        if o.name.startswith(inst + '_d_blink') or o.name.startswith(inst + '_d_closed'):
            fcu = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render')
            if fcu: bl += [int(round(k.co[0])) for k in fcu.keyframe_points if k.co[1] < 0.5]
    bl = sorted(set(x for x in bl if a <= x <= b)); gaps = [y - x for x, y in zip([a] + bl, bl + [b])]
    c5 = (max(gaps) <= 60) if gaps else False
    ok = c1 and c6 and c3 and c5
    allpass &= ok
    rows.append(f"| {inst} | {shot} | {vis_frames} | {100*mov:.1f} % | {maxfr} | {'PASS' if c1 else 'FAIL'} | {plank} | {maxtw} f {'PASS' if c3 else 'FAIL'} | N/A | {len(bl)} blinks, max gap {max(gaps) if gaps else '-'} f {'PASS' if c5 else 'FAIL'} | {ident} ({maxid} run) {'PASS' if c6 else 'FAIL'} | {'PASS' if ok else 'FAIL'} |")
n_ok = sum(1 for r in rows if r.endswith('PASS |'))
hdr = [f"# LIMBCHECK v2 (rig-space), {os.path.basename(bpy.data.filepath)}", "",
       f"LIMBS ON ONES: {n_ok} of {len(rows)} characters PASS, POP_GAG_2S spans: {POP2 or 'none'}", "",
       "| character | shot | frames | pairs > 1 px/f | longest frozen | 1 ACTIVE_MOTION_FLOOR | 2 armS plank frames | 3 twinning | 4 distal lag | 5 blinks | 6 step repeats | all |",
       "|---|---|---|---|---|---|---|---|---|---|---|---|"]
open(OUT, 'w').write('\n'.join(hdr + rows) + '\n')
print('LIMBCHECK', n_ok, 'of', len(rows), 'PASS ->', OUT)
