# posebeat (motion thread, Dec 15; Codex T113 sec.2 'poses/acting' 48 %, P0): Rick builds the whole silhouette around the beat; ours
# stood upright with neutral bodies (v8 t02-t16). Every STANDING, non-walking character gets a held torso roll per beat (beats = narration
# sentence/clause ends, or every BEAT 60 f), alternating side, 3-6 deg (T113 'neutral conversational'), 7-13 deg on ACTS point/push/pull
# spans ('pointing/explaining'). The lean eases to the new roll in EASE 5 f at each beat change, then holds (Rick holds, T104 hold 27 f).
# Legs (Dec 15, faces thread legs16 ygfz4h e6a51077): each beat also picks a stance card: neutral beats cycle normal/W1/K1, point beats
# W2/K2 (T113 foot spacing .30-.75 D, knee bend .02-.30 D); swap 2 f into the roll ease, twins <blegs>~<v> with keyed hide_render. LEGS=0 off.
# Gate rule (T113): no 3 beats in a row with roll < 3 deg -> this pass guarantees it. Runs BEFORE gestphrase/reactpass (their accents
# add on top of these keys) and after posepass/actpass. Seated (sit cards) and walkers are skipped (seatlegs / walkcad own them).
#   blender -b X.blend -P posebeat.py -- OUT.blend    env POSEBEAT=0 off, LO (3), HI (6), PLO (7), PHI (13), BEAT (60), EASE (5), SHOTS, ACTS, WORDS
import bpy, sys, os, re, json, math, zlib
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
E = os.environ.get; HERE = os.path.dirname(os.path.abspath(__file__))
LO, HI, PLO, PHI = (float(E(k, d)) for k, d in (('LO', 3), ('HI', 6), ('PLO', 7), ('PHI', 13)))
SNAP = E('SNAP', '1') != '0'   # Dec 15 BODY_SPEC: Rick pose changes 1.53/s, 2-6 f front-loaded snap, exact hold; listeners hold 20-44 f
BEAT = int(E('BEAT', 30 if SNAP else 60)); EASE = int(E('EASE', 4 if SNAP else 5)); ONLY = set(filter(None, E('SHOTS', '').split(',')))
LEGS = E('LEGS', '1') != '0'
LEGDIRS = [d for d in (E('LEGDIR'), E('BODYDIR'), '/home/user/r31/render-test/rvk3/bodycards16b', '/tmp/legv') if d and os.path.isdir(d)]
def hfc(o):
    ad = o.animation_data; return ad.action.fcurves.find('hide_render') if ad and ad.action else None
def tex(o):
    m = o.material_slots[0].material if o.material_slots else None
    return m, (next((n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None) if m and m.node_tree else None)
IMG = {}
def legswap(ch, spans):   # faces thread legs16 (ygfz4h e6a51077): <kind>_blegsW1/W2 (feet .45/.70 HW) K1/K2 (knees .06/.18 HW) on the beat
    lg = O.get(ch + '_body_blegs')
    if not lg or not LEGDIRS: return 0
    m, nd = tex(lg)
    if not nd: return 0
    kind = re.sub(r'_blegs.*$', '', os.path.splitext(os.path.basename(nd.image.filepath or nd.image.name))[0])
    n = 0
    for v, (f0, f1) in spans:
        fp = next((os.path.join(d, kind + '_blegs' + v + '.png') for d in LEGDIRS if os.path.exists(os.path.join(d, kind + '_blegs' + v + '.png'))), None)
        if not fp: continue
        if fp not in IMG: IMG[fp] = bpy.data.images.load(fp, check_existing=True); IMG[fp].pack()
        for o in [lg] + [x for x in (O.get(lg.name + '_SHW'),) if x]:
            fc0 = hfc(o); vals = {f: (fc0.evaluate(f) if fc0 else float(o.hide_render)) for f in range(f0 - 1, f1 + 2)}
            if all(vals[f] > .5 for f in range(f0, f1 + 1)): continue
            t = o.copy(); t.name = o.name + '~' + v
            if t.animation_data and t.animation_data.action:   # keep any transform keys (feetlock/pairstage), own hide curve
                ac = t.animation_data.action.copy(); t.animation_data.action = ac
                for c in [c for c in ac.fcurves if c.data_path == 'hide_render']: ac.fcurves.remove(c)
            for col in o.users_collection: col.objects.link(t)
            mm, _ = tex(o); mc = mm.copy(); mc.name = mm.name + '~' + v; t.material_slots[0].link = o.material_slots[0].link; t.material_slots[0].material = mc; tex(t)[1].image = IMG[fp]
            t.hide_render = True; t.keyframe_insert('hide_render', frame=f0 - 1)
            if not fc0: o.hide_render = False; o.keyframe_insert('hide_render', frame=f0 - 1)
            for f in range(f0, f1 + 1):
                t.hide_render = vals[f] > .5; t.keyframe_insert('hide_render', frame=f)
                o.hide_render = True; o.keyframe_insert('hide_render', frame=f)
            t.hide_render = True; t.keyframe_insert('hide_render', frame=f1 + 1)
            o.hide_render = vals[f1 + 1] > .5; o.keyframe_insert('hide_render', frame=f1 + 1)
            for ff in (hfc(o), hfc(t)):
                for k in ff.keyframe_points: k.interpolation = 'CONSTANT'
        n += 1
    return n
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
            walk = set().union(*[shown(o, a, b) for o in objs if ('blegswk' in o.name or '_wleg' in o.name)]) if any(('blegswk' in o.name or '_wleg' in o.name) for o in objs) else set()
            if len(walk) > .4 * (b - a + 1): continue
            pt = set()
            for q in acts:
                if q[0] == ch and q[1] in ('point', 'push', 'pull') and '-' in q[2]:
                    a0, a1 = (int(v) for v in q[2].split('-')[:2]); pt |= set(range(a0, a1 + 1))
            gst = json.loads(sc.get('gest_strokes', '{}')).get(ch)
            beats_c = beats
            if gst:   # the lead: torso roll changes on the SAME frame as each gesture stroke (Rick: head+torso+arm together 57-87 %)
                bb = sorted({a} | {x for x in gst if a < x <= b}); beats_c = [(bb[i], (bb[i + 1] - 1) if i + 1 < len(bb) else b) for i in range(len(bb))]
            ln = O[ch + '_lean']
            ad = ln.animation_data or ln.animation_data_create()
            if not ad.action: ad.action = bpy.data.actions.new(ln.name + 'Action')
            fc = ad.action.fcurves.find('rotation_euler', index=1) or ad.action.fcurves.new('rotation_euler', index=1)
            h = zlib.crc32(ch.encode()); sgn = 1 if h & 1 else -1; prev = 0.0; desc = []; seg = []; legs = []
            for i, (f0, f1) in enumerate(beats_c):
                if any(f in walk for f in range(f0, f1 + 1)): seg.append((f0, f1, prev, 0.0)); prev = 0.0; continue
                u = ((h >> (3 * i)) % 997) / 996.0
                big = any(f in pt for f in range(f0, f1 + 1))
                deg = (PLO + (PHI - PLO) * u) if big else (LO + (HI - LO) * u)
                th = math.radians(deg) * sgn; sgn = -sgn
                seg.append((f0, f1, prev, th)); prev = th; desc.append('%d:%+.0f' % (f0, math.degrees(th)))
                lv = (('W2', 'K2')[(h >> i) & 1]) if big else ('', 'W1', 'K1')[(h + i) % 3]   # Rick #34/#35: stance changes with the beat
                if lv: legs.append((lv + '', (f0 + 2, f1 + 2 if i + 1 < len(beats_c) else f1)))
            seg.append((b + 1, b + 1 + EASE, prev, 0.0))   # back to the pose the next shot expects
            def off(x):
                for f0, f1, p0, p1 in seg:
                    if f0 <= x <= f1 or (f0 == b + 1 and x >= f0):
                        t = min(1.0, max(0.0, (x - f0) / EASE)); t = (1 - (1 - t) ** 3) if SNAP else t * t * (3 - 2 * t); return p0 + (p1 - p0) * t
                return 0.0
            marks = sorted({x for f0, f1, p0, p1 in seg for x in ((tuple(range(f0, f0 + EASE + 1)) + (f1,)) if SNAP else (f0, f0 + EASE, f1)) if a <= x <= b + 1 + EASE})
            base = {x: fc.evaluate(x) for x in marks}
            for k in fc.keyframe_points:   # existing keys (camkick/actpass/posepass leans) keep their shape on top of the beat roll
                x = k.co[0]
                if a <= x <= b + EASE:
                    d = off(x); k.co[1] += d; k.handle_left[1] += d; k.handle_right[1] += d
            for x in marks:
                kp = _kins(fc, x, base[x] + off(x), options={'REPLACE'}); kp.interpolation = 'BEZIER'
            fc.update()
            nl = legswap(ch, legs) if LEGS else 0
            if desc: n += 1; print('POSEBEAT', ch, ' '.join(desc), '| legs', ' '.join('%s@%d' % (v, sp[0]) for v, sp in legs), '(%d swapped)' % nl)
    print('POSEBEAT characters', n)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('POSEBEAT_OK', OUT)
