# posebeat (motion thread, Dec 15; Codex T113 sec.2 'poses/acting' 48 %, P0): Rick builds the whole silhouette around the beat; ours
# stood upright with neutral bodies (v8 t02-t16). Every STANDING, non-walking character gets a held torso roll per beat (beats = narration
# sentence/clause ends, or every BEAT 60 f), alternating side, 3-6 deg (T113 'neutral conversational'), 7-13 deg on ACTS point/push/pull
# spans ('pointing/explaining'). The lean eases to the new roll in EASE 5 f at each beat change, then holds (Rick holds, T104 hold 27 f).
# Gate rule (T113): no 3 beats in a row with roll < 3 deg -> this pass guarantees it. Runs BEFORE gestphrase/reactpass (their accents
# add on top of these keys) and after posepass/actpass. Seated (sit cards) and walkers are skipped (seatlegs / walkcad own them).
#   blender -b X.blend -P posebeat.py -- OUT.blend    env POSEBEAT=0 off, LO (3), HI (6), PLO (7), PHI (13), BEAT (60), EASE (5), SHOTS, ACTS, WORDS
import bpy, sys, os, re, json, math, zlib
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
E = os.environ.get; HERE = os.path.dirname(os.path.abspath(__file__))
LO, HI, PLO, PHI = (float(E(k, d)) for k, d in (('LO', 3), ('HI', 6), ('PLO', 7), ('PHI', 13)))
BEAT = int(E('BEAT', 60)); EASE = int(E('EASE', 5)); ONLY = set(filter(None, E('SHOTS', '').split(',')))
WORDS = E('WORDS', os.path.join(HERE, 'sound', 'vo_v2_narrator690.words.json')); FPS = 30.0
def shown(o, a, b):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    if not fc: return set() if o.hide_render else set(range(a, b + 1))
    return {f for f in range(a, b + 1) if fc.evaluate(f) < .5}
if E('POSEBEAT', '1') != '0':
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    ends = []
    if os.path.exists(WORDS):
        for w, t0, t1 in json.load(open(WORDS)):
            if re.search(r'[.,;:!?]$', w): ends.append(int(round(t1 * FPS)))
    acts = [x.split(':') for x in E('ACTS', '').split(',') if x.count(':') >= 2]
    n = 0
    for S, (a, b) in sorted(SH.items()):
        if ONLY and S not in ONLY: continue
        cuts = [a] + [e for e in ends if a + 20 <= e <= b - 20]
        bnd = []
        for i, c in enumerate(cuts):   # long stretches get a beat change every BEAT f
            nxt = cuts[i + 1] if i + 1 < len(cuts) else b + 1
            bnd += list(range(c, nxt, BEAT))
        bnd = sorted(set(bnd)); beats = [(bnd[i], (bnd[i + 1] - 1) if i + 1 < len(bnd) else b) for i in range(len(bnd))]
        for ch in [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp') and O.get(o.name + '_lean')]:
            objs = [o for o in O if o.name.startswith(ch + '_') and not o.name.endswith('_SHW')]
            if any(re.search(r'(sit|blegsS)', o.name) and shown(o, a, b) for o in objs): continue
            walk = set().union(*[shown(o, a, b) for o in objs if 'blegswk' in o.name]) if any('blegswk' in o.name for o in objs) else set()
            if len(walk) > .4 * (b - a + 1): continue
            pt = set()
            for q in acts:
                if q[0] == ch and q[1] in ('point', 'push', 'pull') and '-' in q[2]:
                    a0, a1 = (int(v) for v in q[2].split('-')[:2]); pt |= set(range(a0, a1 + 1))
            ln = O[ch + '_lean']
            ad = ln.animation_data or ln.animation_data_create()
            if not ad.action: ad.action = bpy.data.actions.new(ln.name + 'Action')
            fc = ad.action.fcurves.find('rotation_euler', index=1) or ad.action.fcurves.new('rotation_euler', index=1)
            h = zlib.crc32(ch.encode()); sgn = 1 if h & 1 else -1; prev = 0.0; desc = []; seg = []
            for i, (f0, f1) in enumerate(beats):
                if any(f in walk for f in range(f0, f1 + 1)): seg.append((f0, f1, prev, 0.0)); prev = 0.0; continue
                u = ((h >> (3 * i)) % 997) / 996.0
                big = any(f in pt for f in range(f0, f1 + 1))
                deg = (PLO + (PHI - PLO) * u) if big else (LO + (HI - LO) * u)
                th = math.radians(deg) * sgn; sgn = -sgn
                seg.append((f0, f1, prev, th)); prev = th; desc.append('%d:%+.0f' % (f0, math.degrees(th)))
            seg.append((b + 1, b + 1 + EASE, prev, 0.0))   # back to the pose the next shot expects
            def off(x):
                for f0, f1, p0, p1 in seg:
                    if f0 <= x <= f1 or (f0 == b + 1 and x >= f0):
                        t = min(1.0, max(0.0, (x - f0) / EASE)); t = t * t * (3 - 2 * t); return p0 + (p1 - p0) * t
                return 0.0
            marks = sorted({x for f0, f1, p0, p1 in seg for x in (f0, f0 + EASE, f1) if a <= x <= b + 1 + EASE})
            base = {x: fc.evaluate(x) for x in marks}
            for k in fc.keyframe_points:   # existing keys (camkick/actpass/posepass leans) keep their shape on top of the beat roll
                x = k.co[0]
                if a <= x <= b + EASE:
                    d = off(x); k.co[1] += d; k.handle_left[1] += d; k.handle_right[1] += d
            for x in marks:
                kp = fc.keyframe_points.insert(x, base[x] + off(x), options={'REPLACE'}); kp.interpolation = 'BEZIER'
            fc.update()
            if desc: n += 1; print('POSEBEAT', ch, ' '.join(desc))
    print('POSEBEAT characters', n)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('POSEBEAT_OK', OUT)
