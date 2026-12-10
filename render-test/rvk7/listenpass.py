# listenpass (motion thread, Dec 10): Rick's LISTENERS swap faces every 6-10 f and react +3..+5 f after the speaker's/narrator's key
# noun, body frozen (G94 PS9). Pilot S12 listeners held one face 20-26 f (faceswap probe: mum 21-26 f, grandma 19-29 f). This pass gives
# every non-lead character in the listed shots a 10 f reaction face +4 f after each key word, chosen from faces that character ALREADY
# has in the shot (approved keys only, no new drawings), then returns to its planned face. Lead = character nearest the camera at mid-shot
# (same rule as eyeline). Run BEFORE eyeline (eyeline twins copy the drawings' hide keys).
#   blender -b X.blend -P listenpass.py -- OUT.blend     env LISTEN=0 off, LWORDS="S12:795,814,835,847,868" (key-word frames), HOLD (10), LAG (4)
import bpy, sys, os, re, json
from collections import defaultdict
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
LW = os.environ.get('LWORDS', 'S12:847,868')   # "books" "Christmas" (narrator 690); NOT on "read"/"page": there the listeners are reading (look_down is the action)
HOLD = int(os.environ.get('HOLD', 10)); LAG = int(os.environ.get('LAG', 4))
PREF = ['happy', 'smile', 'open_smile', 'content', 'proud', 'grin', 'surprise', 'look_down', 'smug', 'wink']
def _key(fc, f, v):   # insert() returns None in 4.2 on some hide_render curves (locked/discrete): fall back to editing/adding the point
    kp = fc.keyframe_points.insert(f, v, options={'REPLACE'})
    if kp is None:
        kp = next((k for k in fc.keyframe_points if int(round(k.co[0])) == int(f)), None)
        if kp is None:
            fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = kp.handle_right = (f, v)
    kp.interpolation = 'CONSTANT'; return kp
if os.environ.get('LISTEN', '1') != '0':
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    for spec in LW.split(';'):
        S, fr = spec.split(':'); words = [int(x) for x in fr.split(',')]; a, b = shots[S]
        cam = O['cam_' + S]; sc.frame_set((a + b) // 2)
        chars = [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O]
        lead = min(chars, key=lambda c: (O[c].matrix_world.translation - cam.matrix_world.translation).length)
        for li, ch in enumerate(c for c in chars if c != lead):   # stagger listeners 3 f apart (G95 groups: 2-5 f)
            dr = {}
            for o in O:
                m = re.match(re.escape(ch) + r'_d_([^~]+)$', o.name)
                if m and o.animation_data and o.animation_data.action:
                    fc = next((f for f in o.animation_data.action.fcurves if f.data_path == 'hide_render'), None)
                    if fc and o.animation_data.action.name not in [x[1] for x in dr.values()]: dr[m.group(1)] = (fc, o.animation_data.action.name)
            fcs = {k: v[0] for k, v in dr.items()}
            for w in words:
                F = w + LAG + 3 * li; E = min(F + HOLD, b)
                if F >= b: continue
                cur = [k for k, fc in fcs.items() if fc.evaluate(F) < 0.5]
                if not cur or any(k.startswith('blink') for k in cur): continue
                ang = cur[0].split('@')[1] if '@' in cur[0] else None
                cand = [k for k in fcs if (k.split('@')[1] if '@' in k else None) == ang and k.split('@')[0] in PREF and k not in cur]
                cand.sort(key=lambda k: PREF.index(k.split('@')[0]))
                if not cand: continue
                new = cand[(words.index(w)) % len(cand)]
                after = {k: fc.evaluate(E) for k, fc in fcs.items()}
                for k, fc in fcs.items():
                    _key(fc, F, 0.0 if k == new else 1.0)
                    for f in range(F + 1, E):   # clear planned switches inside the reaction window
                        for kp in [kp for kp in fc.keyframe_points if int(round(kp.co[0])) == f]: fc.keyframe_points.remove(kp)
                    _key(fc, E, after[k])
                for fc in fcs.values(): fc.keyframe_points.sort(); fc.update()
                print('LISTEN', S, ch.split('_', 1)[1], 'word', w, 'react', F, '->', E, cur[0], '->', new, '(lead %s)' % lead.split('_', 1)[1])
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('LISTEN_OK', OUT)
