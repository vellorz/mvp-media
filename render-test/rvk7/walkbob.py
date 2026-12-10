# walkbob (motion thread, Dec 10): head bob on walks (Rick G67: the head bobs once per STEP, low on the contact pose, nods into the
# travel ~1.5 f behind the bob; #19 policeman stroll ~0.06 HW p2p, #07 brisk strut 0.22 HW). Our walk cycles (blegswk<gait><i> leg
# cards, 6 poses on twos = 2 steps) left the head pivot almost still (S11 postman 0.017 HW p2p). Adds, on ones and ON TOP of any keys
# already on <ch>_hp (+ _SHW twin): dz = -A/2*HW*cos(2 pi * pose/3) and a +-TILT nod lagging 1.5 f, for every frame a walk card shows.
# A by gait (INFERRED between the two measured walks): br (brisk) 0.15 HW, any other 0.08 HW. HW = face card width * 754/1024.
# OWNER v4 (Dec 10 04:09Z): the postman's bob read EXTREME and hasty and he was the only one bobbing -> A cut to 0.04 brisk / 0.03 other
# (faces thread FM1 walk range 0.02-0.04 HW), TILT 4 -> 2 deg; every non-walker now gets idlefloor sway so walkers don't stand out.
#   blender -b X.blend -P walkbob.py -- OUT.blend      env WALKBOB=0 off, WALKBOB_GAIN (1.0), TILT (deg, 4)
import bpy, sys, os, re, math
from collections import defaultdict
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
G = float(os.environ.get('WALKBOB_GAIN', 1.0)); TILT = float(os.environ.get('TILT', 2.0))
def onframes(o):
    ad = o.animation_data
    if not (ad and ad.action): return []
    fc = next((f for f in ad.action.fcurves if f.data_path == 'hide_render'), None)
    if not fc: return []
    ks = sorted((int(k.co[0]), k.co[1]) for k in fc.keyframe_points)
    out = []
    for (f, v), nx in zip(ks, ks[1:] + [(10 ** 6, 1)]):
        if v < 0.5: out += list(range(max(f, 0), min(nx[0], f + 400)))
    return out
if os.environ.get('WALKBOB', '1') != '0':
    cyc = defaultdict(dict)   # ch -> frame -> (gait, pose)
    for o in O:
        m = re.match(r'(S\d\d_[^_]+)_body_blegswk[LR]([a-z]+)(\d)$', o.name)
        if not m: continue
        for f in onframes(o): cyc[m.group(1)][f] = (m.group(2), int(m.group(3)))
    n = 0
    for ch, fr in cyc.items():
        hp = O.get(ch + '_hp'); d = next((c for c in O[ch].children_recursive if '_d_' in c.name and c.type == 'MESH'), None)
        if not hp or not d: continue
        HW = d.dimensions.x * 754 / 1024
        sc.frame_set(min(fr)); x0 = O[ch].matrix_world.translation.x; sc.frame_set(max(fr)); trav = 1 if O[ch].matrix_world.translation.x >= x0 else -1
        if O[ch].scale.x < 0: trav = -trav
        seen = set()
        for tw in ('', '_SHW'):
            h = O.get(ch + '_hp' + tw)
            if not h: continue
            act = h.animation_data.action if h.animation_data else None
            if act is not None and act.name in seen: continue   # twin shares the action: keying it again doubled the bob
            if act is not None: seen.add(act.name)
            base = {}
            for f in range(min(fr) - 2, max(fr) + 3):
                sc.frame_set(f); base[f] = (h.location.z, h.rotation_euler.y)
            for f in range(min(fr) - 2, max(fr) + 3):
                g, p = fr.get(f, (None, None))
                if g is None: dz = 0.0; tl = 0.0
                else:
                    A = (0.04 if g.startswith('br') else 0.03) * G
                    k = 1 if fr.get(f - 1, (None, None))[1] == p else 0   # poses hold 2 f: second frame of the hold
                    ph = 2 * math.pi * (2 * p + k) / 6.0                   # 6 poses x 2 f = 12 f cycle = 2 steps -> one bob per 6 f
                    dz = -A / 2 * HW * math.cos(ph); tl = TILT * G * trav * -math.cos(ph - 2 * math.pi * 1.5 / 6.0)
                h.location.z = base[f][0] + dz; h.rotation_euler.y = base[f][1] + math.radians(tl)
                h.keyframe_insert('location', index=2, frame=f); h.keyframe_insert('rotation_euler', index=1, frame=f)
        n += 1; print('WALKBOB', ch, 'frames', len(fr), 'HW %.3f' % HW, 'gaits', sorted({g for g, _ in fr.values()}))
    print('WALKBOB characters', n)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('WALKBOB_OK', OUT)
