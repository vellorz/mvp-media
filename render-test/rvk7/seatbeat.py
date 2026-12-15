# seatbeat (motion thread, Dec 15 2026): Rick's SEATED acting beats (BODY_SPEC.md sec.2 'Sitting', MEASURED P09/P11/P13/P15):
# sitters are upright and fully held for long runs (13-44 f), then a SNAP: torso + head lean ~25-30 deg sideways in <= 2 f, hold ~6 f,
# return upright in 2-3 f (P09 #13 f195-204); laughs lean back 10-15 deg (P10/P16). Our S12 family sat frozen (T113 sec.2: no seated
# pose variety). For every seated character (sit/blegsS cards shown) this adds additive _lean roll beats on the strongest narration
# anchors (punctuation ends / long content words) at most one per MINGAP f per sitter, staggered between sitters so they don't move in
# unison. Angle, side, hold and return are sampled per beat (no fixed pattern; owner Dec 15). ACTS spans of the sitter are skipped.
#   blender -b X.blend -P seatbeat.py -- OUT.blend   env SEATBEAT=0 off, SHOTS, ACTS, WORDS, MINGAP 45, DEG 10-22
# Slot: after posebeat (it skips seated characters), before snaphold.
import bpy, sys, os, re, json, math, random, zlib
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
E = os.environ.get; HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30.0
WORDS = E('WORDS', os.path.join(HERE, 'sound', 'vo_v2_narrator690.words.json'))
MINGAP = int(E('MINGAP', 45)); DLO, DHI = (float(x) for x in E('DEG', '10-22').split('-'))
SHOTS = [s for s in E('SHOTS', '').split(',') if s]

def shown(o, a, b):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    if not fc: return set() if o.hide_render else set(range(a, b + 1))
    return {f for f in range(a, b + 1) if fc.evaluate(f) < .5}

def ins(fc, f, v, interp='LINEAR'):
    kp = _kins(fc, f, v, options={'REPLACE'})
    if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, v)
    kp.interpolation = interp

def hem_local(card):   # lowest opaque row of a card's image as a local z (seatlegs cuts sit cards at the hem)
    try:
        nd = next(n for n in card.active_material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image)
        import numpy as np
        im = nd.image; w, h = im.size
        a = np.array(im.pixels[:]).reshape(h, w, 4)[:, :, 3] > .3; rows = np.where(a.any(1))[0]
        bb = card.bound_box; z0 = min(v[2] for v in bb); z1 = max(v[2] for v in bb)
        return z0 + (z1 - z0) * (rows.min() / h)
    except Exception:
        bb = card.bound_box; z0 = min(v[2] for v in bb); z1 = max(v[2] for v in bb); return z0 + .3 * (z1 - z0)

def make_lean(ch):   # old seat() rigs (S12 family) have no _lean: build a hip pivot under the root and hang the upper body on it
    r = O[ch]; sit = next((o for o in r.children if re.search(r'_bodysit$', o.name)), None)
    if not sit: return None
    sc.frame_set(sc.frame_start)
    piv = (r.matrix_world.inverted() @ sit.matrix_world) @ __import__('mathutils').Vector((0, 0, hem_local(sit)))
    ln = bpy.data.objects.new(ch + '_lean', None); ln.empty_display_size = .05
    for c in r.users_collection: c.objects.link(ln)
    ln.parent = r; ln.location = piv
    bpy.context.view_layer.update()
    n = 0
    for o in list(r.children):
        if o is ln or re.search(r'(shadow|^CS_|leg|tube|shin|thigh|foot)', o.name, re.I): continue
        mw = o.matrix_world.copy(); o.parent = ln; o.matrix_parent_inverse = ln.matrix_basis.inverted(); n += 1
    print('SEATBEAT', ch, 'built _lean pivot at hem', tuple(round(x, 3) for x in piv), 'children', n)
    return ln

def run():
    if E('SEATBEAT', '1') == '0': print('SEATBEAT off'); return
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    words = json.load(open(WORDS)) if os.path.exists(WORDS) else []
    acts = [x.split(':') for x in E('ACTS', '').split(',') if x.count(':') >= 2]
    nb = 0
    for S, (a, b) in sorted(shots.items()):
        if SHOTS and S not in SHOTS: continue
        anchors = []
        for w, t0, t1 in words:
            f = int(round(t1 * FPS)) if re.search(r'[.,;:!?]$', w) else int(round(t0 * FPS))
            sco = 3 if re.search(r'[.!?]$', w) else 2 if (re.search(r'[,;:]$', w) or len(re.sub(r'\W', '', w)) >= 6) else 0
            if sco and a + 8 <= f <= b - 12: anchors.append((sco, f))
        anchors.sort(key=lambda x: (-x[0], x[1]))
        sitters = []
        for r in [o for o in O if re.match(S + r'_[^_]+$', o.name) and o.type == 'EMPTY' and (O.get(o.name + '_lean') or any(c.name.endswith('_bodysit') for c in o.children))]:
            objs = [o for o in O if o.name.startswith(r.name + '_') and not o.name.endswith('_SHW')]
            if any(re.search(r'(sit|blegsS)', o.name) and len(shown(o, a, b)) > .5 * (b - a + 1) for o in objs): sitters.append(r.name)
        taken = []
        for k, ch in enumerate(sitters):
            RN = random.Random(zlib.crc32((ch + ':seat').encode()))
            busy = set()
            objs = [o for o in O if o.name.startswith(ch + '_') and not o.name.endswith('_SHW')]
            seated = set().union(*[shown(o, a, b) for o in objs if re.search(r'(_bodysit|blegsS|_sit)', o.name)])   # only frames where a sit card is SHOWN (S12 family stands until ~f839)
            for q in acts:
                if q[0] == ch and '-' in q[2]:
                    a0, a1 = (int(v) for v in q[2].split('-')[:2]); busy |= set(range(a0 - 4, a1 + 5))
            mine = []
            for sco, f in anchors:
                f2 = f + k * RN.randint(2, 5)                    # stagger sitters
                if any(abs(f2 - g) < MINGAP for g in mine) or any(abs(f2 - g) < 8 for g in taken): continue
                if any(x in busy for x in range(f2 - 2, f2 + 14)) or not all(x in seated for x in range(f2 - 2, f2 + 16)): continue
                mine.append(f2)
            if not mine: continue
            ln = O.get(ch + '_lean') or make_lean(ch)
            if not ln: continue
            ad = ln.animation_data or ln.animation_data_create()
            if not ad.action: ad.action = bpy.data.actions.new(ln.name + 'Action')
            fc = ad.action.fcurves.find('rotation_euler', index=1) or ad.action.fcurves.new('rotation_euler', index=1)
            desc = []
            for f in sorted(mine):
                deg = RN.uniform(DLO, DHI) * RN.choice((-1, 1)); tin = RN.choice((1, 2, 2)); hold = RN.randint(4, 9); tout = RN.choice((2, 3, 3))
                frames = list(range(f - 1, f + tin + hold + tout + 2))
                base = {g: fc.evaluate(g) for g in frames}
                for g in frames:
                    if g < f: w = 0.0
                    elif g < f + tin: w = 1 - (1 - (g - f + 1) / tin) ** 3
                    elif g < f + tin + hold: w = 1.0
                    elif g < f + tin + hold + tout: w = (1 - (g - f - tin - hold + 1) / tout) ** 3   # front-loaded return
                    else: w = 0.0
                    ins(fc, g, base[g] + math.radians(deg) * w)
                desc.append('%d:%+.0f(%d/%d/%d)' % (f, deg, tin, hold, tout)); taken.append(f); nb += 1
            fc.update()
            print('SEATBEAT %s %s' % (ch, ' '.join(desc)))
    print('SEATBEAT beats', nb)

run()
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SEATBEAT_OK', OUT)
