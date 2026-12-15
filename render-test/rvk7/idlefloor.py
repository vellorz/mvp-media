# idlefloor (motion thread, Dec 10): RULE 461 always-moving floor. Rick: 73 % of 185 camera-compensated ROIs move > 1 px/f (at 1080)
# on 100 % of frames; rule = every on-screen, awake character keeps >= 95 % of frame pairs above 1.0 px/f with frozen streaks <= 3 f;
# parts = torso sway 0.35-0.7 Hz at 1-3 deg + one idle-arm oscillator + blinks. Pilot probe (tests/idleprobe.py): 13 of 25 characters
# FAIL (S12 family ~5 % moving, max frozen 109-114 f; S04 customs 85 f, S11 boy/grandma 36-52 f, S09 printer 18 f).
# This pass ADDS (fcurve FNGENERATOR modifiers, additive, restricted to the shot, 6 f blend in/out) on top of every existing key, so it
# survives later key edits and never moves a planted foot:
#   standing (has _lean): _lean rot y sine (in-plane torso sway, 1-3 deg) + one hand target (h3) loc z sine at 1.3x freq (idle arm).
#   seated   (no _lean):  both hand targets circle together (<= SEATHAND 3.5 cm, clasped lap hands; with headpass 21aacca1 S12 = 3/3 PASS).  Hands circle (x sine + z cosine).
#   HEAD: owned by the faces thread's headpass.py (ygfz4h b9642cde, run it BEFORE idlefloor; it tags _hp actions headbob=1). Only an
#   untagged _hp gets the FM1 idle drift here (NOISE on loc x/z + roll, ~0.015/0.009 HW, ~2 deg, 30 f scale; never a periodic bob).
# Amplitude per character from its on-screen scale (px per metre at the head, camera at mid-shot) to reach TGT px/f, clamped to Rick's
# 1-3 deg. Freq 0.35-0.7 Hz seeded by name. Walkers get it too (Rick walkers sway; seated families walk in first). _SHW twins share actions:
# one modifier per action fcurve. Run AFTER gestsnap (last motion pass), before rkfin.
#   blender -b X.blend -P idlefloor.py -- OUT.blend    env IDLEFLOOR=0 off, SHOTS=S04,S12 (default all), TGT 1.8, SKIP="S07_sailor,..."
import bpy, sys, os, re, json, math, zlib
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
TGT = float(os.environ.get('TGT', 2.4)); FPS = sc.render.fps / sc.render.fps_base; W = 1080
SKIP = set(x for x in os.environ.get('SKIP', '').split(',') if x)
done = set()

def fcurve(o, path, idx, f1):
    if not o.animation_data or not o.animation_data.action or not o.animation_data.action.fcurves.find(path, index=idx):
        o.keyframe_insert(path, index=idx, frame=f1)
    return o.animation_data.action, o.animation_data.action.fcurves.find(path, index=idx)

def sine(o, path, idx, amp, hz, ph, f1, f2):
    act, fc = fcurve(o, path, idx, f1)
    k = (act.name, path, idx, f1)
    if k in done: return
    done.add(k)
    m = fc.modifiers.new('FNGENERATOR'); m.function_type = 'SIN'; m.use_additive = True
    m.amplitude = amp; m.phase_multiplier = 2 * math.pi * hz / FPS; m.phase_offset = ph - m.phase_multiplier * f1
    m.use_restricted_range = True; m.frame_start = f1; m.frame_end = f2; m.blend_in = m.blend_out = 6

def noise(o, path, idx, amp, period, seed, f1, f2):   # smooth NON-periodic drift (FModifier NOISE, additive)
    act, fc = fcurve(o, path, idx, f1)
    k = (act.name, path, idx, f1, 'n')
    if k in done: return
    done.add(k)
    m = fc.modifiers.new('NOISE'); m.blend_type = 'ADD'; m.scale = period; m.strength = 2 * amp; m.phase = seed; m.depth = 1
    m.offset = 0; m.use_restricted_range = True; m.frame_start = f1; m.frame_end = f2; m.blend_in = m.blend_out = 6

def headdrift(n, hp, f1, f2, h):   # faces thread FM1 idle head (facemotion R1/R8): random walk ~0.005-0.02 HW, roll ~2 deg, never a bob
    hc = O.get(n + '_head'); HWm = (hc.dimensions.x if hc else 0.3) * 754 / 1024
    noise(hp, 'location', 0, 0.015 * HWm, 30, (h % 97) + 1, f1, f2)
    noise(hp, 'location', 2, 0.009 * HWm, 30, (h % 89) + 7, f1, f2)
    noise(hp, 'rotation_euler', 1, math.radians(2.0), 30, (h % 83) + 13, f1, f2)

def owned(hp):   # faces thread headpass.py (ygfz4h b9642cde) owns _hp and tags its action headbob=1 -> leave the head alone
    a = hp.animation_data.action if hp.animation_data else None
    return bool(a and a.get('headbob'))

def hcircle(o, amp, hz, ph, f1, f2):   # idle hand: tiny circle in the card plane (x sine + z cosine) = constant speed, never a dead stop
    sine(o, 'location', 0, amp, hz, ph, f1, f2); sine(o, 'location', 2, amp, hz, ph + math.pi / 2, f1, f2)

PROPS = [o for o in O if o.type == 'MESH' and not re.match(r'S\d\d_', o.name) and o.animation_data and o.animation_data.action and
         any(fc.data_path == 'location' for fc in o.animation_data.action.fcurves)]
def holds(h, f1, f2):   # a hand near an animated prop (nearest bbox point in the prop's frame < 10 cm) at 3 frames = it is carrying it
    for f in (f1, (f1 + f2) // 2, f2):
        sc.frame_set(f); p = h.matrix_world.translation
        for o in PROPS:
            lo = o.matrix_world.inverted() @ p; bb = o.bound_box
            q = Vector([min(max(lo[i], min(v[i] for v in bb)), max(v[i] for v in bb)) for i in range(3)])
            if (o.matrix_world @ q - p).length < .10: return True
    return False

def ppm(cam, p):   # screen px (at 1080 width) per metre at world point p, along the camera's right axis
    r = cam.matrix_world.to_3x3() @ Vector((1, 0, 0))
    return ((w2c(sc, cam, p + r * 0.1).to_2d() - w2c(sc, cam, p).to_2d()) * W).length / 0.1

# Dec 15 BODY_SPEC (swarm, Rick static shots P10/P13/P14/P15): the BODY is fully held between poses (48-80 % of frames), no breathing
# sine, no idle-hand circle; only face, mouth, blinks (+ the faces thread's head drift) move. Rule 461's always-moving floor matched Rick's
# CAMERA, not his bodies -> BODYIDLE=0 by default (rule 604: Rick wins). BODYIDLE=1 restores the old lean sway + hand circles.
BODYIDLE = os.environ.get('BODYIDLE', '0') != '0'
def strip_body_idle():   # a blend that already went through the old idlefloor: drop its additive SIN sway/hand circles on _lean and arm targets
    n = 0
    for o in O:
        if not re.search(r'_(lean|h3-?1)$', o.name) or not (o.animation_data and o.animation_data.action): continue
        for fc in o.animation_data.action.fcurves:
            for m in [m for m in fc.modifiers if m.type == 'FNGENERATOR' and m.function_type == 'SIN' and m.use_additive]:
                fc.modifiers.remove(m); n += 1
    print('IDLEFLOOR stripped old body-idle modifiers', n)
if not BODYIDLE and os.environ.get('IDLEFLOOR', '1') != '0': strip_body_idle()
if os.environ.get('IDLEFLOOR', '1') != '0':
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    want = os.environ.get('SHOTS')
    for S, (f1, f2) in sorted(SH.items()):
        if want and S not in want.split(','): continue
        cam = O.get('cam_' + S)
        if not cam: continue
        roots = [o for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp') and not o.name.endswith('_SHW')]
        if not roots: continue
        sc.frame_set((f1 + f2) // 2)
        for r in roots:
            n = r.name
            if n in SKIP: print('IDLEFLOOR skip', n); continue
            h = zlib.crc32(n.encode()); hz = 0.35 + 0.35 * ((h % 1000) / 999.0); ph = (h >> 10) % 628 / 100.0
            w = 2 * math.pi * hz / FPS; hp = O[n + '_hp']; k = ppm(cam, hp.matrix_world.translation)
            if k < 1: continue
            amp_m = min(max(TGT / (w * k), 0.004), 0.04)      # metres of head travel per axis for ~TGT px/f
            amp_h = min(max(TGT / (1.3 * w * k), 0.012), float(os.environ.get('HANDMAX', .07)))  # idle-arm oscillator carries the floor on small (far) characters
            lean = O.get(n + '_lean')
            if lean:
                rr = max((hp.matrix_world.translation - lean.matrix_world.translation).length, 0.2)
                th = min(max(amp_m / rr, math.radians(1)), math.radians(3))
                if BODYIDLE: sine(lean, 'rotation_euler', 1, th, hz, ph, f1, f2)
                if not owned(hp): headdrift(n, hp, f1, f2, h)
                side = '-1' if h & 1 else '1'
                sides = [] if not BODYIDLE else [x for x in (side, '1' if side == '-1' else '-1') if O.get(n + '_h3' + x) and not holds(O[n + '_h3' + x], f1, f2)]
                sc.frame_set((f1 + f2) // 2)
                hzh = hz * 1.3
                if amp_h >= float(os.environ.get('HANDMAX', .07)) - 1e-6:   # far character (Dec 11, S04 harbourman 77 %): the clamped circle is too slow,
                    hzh = min(max(hzh, 1.5 * TGT * FPS / (2 * math.pi * amp_h * k)), float(os.environ.get('HANDHZMAX', 1.1)))   # so turn it faster (<= 1.1 Hz)
                if sides: hcircle(O[n + '_h3' + sides[0]], amp_h, hzh, ph + 1.0, f1, f2)   # never the hand that carries a prop (S10 page)
                for x in sides[1:]:   # Dec 14 v7 audit gap #8 'dead holds' (books overhead 1.7 s, grandma fist .5 s frozen): a RAISED free hand
                    hx = O[n + '_h3' + x]; ax = O.get(n + '_ap' + x)   # (above shoulder -.1 m at mid-shot) also sways, half size, own phase
                    if ax and hx.matrix_world.translation.z > ax.matrix_world.translation.z - .1 and os.environ.get('HOLDSWAY', '1') != '0':
                        hcircle(hx, .5 * amp_h, hzh * .8, ph + 2.6, f1, f2); print('IDLEFLOOR', n, 'raised-hold sway', x)
                mode = ('stand %.1f deg' % math.degrees(th)) if BODYIDLE else 'stand HELD (head drift only)'
            else:
                if not owned(hp): headdrift(n, hp, f1, f2, h)
                for side in (('-1', '1') if BODYIDLE else ()):
                    if O.get(n + '_h3' + side) and not holds(O[n + '_h3' + side], f1, f2): hcircle(O[n + '_h3' + side], min(amp_h, float(os.environ.get('SEATHAND', .035))), hz * 1.3, ph + 1.0, f1, f2)
                mode = 'seated'
            print('IDLEFLOOR', n, mode, '%.2f Hz' % hz, 'head %.1f cm' % (amp_m * 100), '%d px/m' % k)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('IDLEFLOOR_OK', OUT)
