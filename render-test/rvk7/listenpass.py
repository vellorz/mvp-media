# listenpass (motion thread, Dec 10): Rick's LISTENERS swap faces every 6-10 f and react +3..+5 f after the speaker's/narrator's key
# noun, body frozen (G94 PS9). Pilot S12 listeners held one face 20-26 f (faceswap probe: mum 21-26 f, grandma 19-29 f). This pass gives
# every non-lead character in the listed shots a 10 f reaction face +4 f after each key word, chosen from faces that character ALREADY
# has in the shot (approved keys only, no new drawings), then returns to its planned face. Lead = character nearest the camera at mid-shot
# (same rule as eyeline). Run BEFORE eyeline (eyeline twins copy the drawings' hide keys).
#   blender -b X.blend -P listenpass.py -- OUT.blend     env LISTEN=0 off, LWORDS="S12:795,814,835,847,868" (key-word frames), HOLD (10), LAG (4)
import bpy, sys, os, re, json
from collections import defaultdict
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
LEADS = dict(x.split(':') for x in os.environ.get('LEADS', 'S04:customs,S06:bookseller,S07:fisherman,S08:bookseller,S09:printer,S11:postman,S12:dad').split(','))   # Dec 11: narration-named speaker (same as pairturn); nearest-camera picked guestW/teen
# Dec 11 talking pairs: listeners react in every pilot dialogue shot. Words (narrator 690, frame = t*30): S06 stack 335 books 347; S07 (fisherman speaks) book? 401
# Christmas? 423 homework 452; S08 budge 517; S11 home 710 free 746; S12 books 847 Christmas 868.
LW = os.environ.get('LWORDS', 'S06:335,347;S07:401,423,452;S08:517;S11:710,746;S12:847,868')   # "books" "Christmas" (narrator 690); NOT on "read"/"page": there the listeners are reading (look_down is the action)
HOLD = int(os.environ.get('HOLD', 10)); LAG = int(os.environ.get('LAG', 4))
PREF = ['happy', 'smile', 'open_smile', 'content', 'proud', 'grin', 'surprise', 'look_down', 'smug', 'wink']
def _key(fc, f, v):   # insert() returns None in 4.2 on some hide_render curves (locked/discrete): fall back to editing/adding the point
    kp = _kins(fc, f, v, options={'REPLACE'})
    if kp is None:
        kp = next((k for k in fc.keyframe_points if int(round(k.co[0])) == int(f)), None)
        if kp is None:
            fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = kp.handle_right = (f, v)
    kp.interpolation = 'CONSTANT'; return kp

GROUPS = [['happy', 'smile', 'open_smile', 'grin', 'content', 'proud', 'beam_open'], ['skeptical', 'side_eye', 'smug', 'hmm_curly', 'deadpan', 'stern', 'annoyed'],
          ['shock', 'surprise', 'oh', 'startle', 'stunned'], ['laugh', 'laugh_squeeze', 'smug_laugh', 'cry_laugh', 'grin'], ['worried', 'nervous', 'dot_sweat', 'wince']]
REACT = {k: [x for x in g if x != k] for g in GROUPS for k in g}
def _tex(o):
    m = o.material_slots[0].material if o.material_slots else None
    return m, (next((n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None) if m else None)

def newface(ch, curk, ang, fcs, a, b, group_only=False):
    """Copy the current face drawing (+ _SHW twin) with the first PREF face that exists as an approved face2card at the same angle."""
    src = O.get(ch + '_d_' + curk)
    if not src: return None
    m, nd = _tex(src)
    if not nd: return None
    p = bpy.path.abspath(nd.image.filepath) if nd.image.filepath else ''
    stem = os.path.splitext(os.path.basename(p or nd.image.name))[0].split('@')[0]; base = curk.split('@')[0]
    if not stem.endswith(base): return None
    pre = stem[:-len(base)]
    D = next((d for d in (os.environ.get('FACEDIR'), os.path.dirname(p), '/home/user/r31/render-test/rvk3/face2cards') if d and os.path.isdir(d)), '')
    for k in REACT.get(base, []) + ([] if group_only else PREF):   # same feeling first: a listener's reaction intensifies its planned face (G94), never flips the story
        if k == base or k == 'look_down': continue
        f = next((os.path.join(D, pre + k + x + '.png') for x in (('@' + ang,) if ang else ('', '@F')) if os.path.exists(os.path.join(D, pre + k + x + '.png'))), None)
        if not f: continue
        im = bpy.data.images.load(f, check_existing=True); im.pack()
        nk = k + ('@' + ang if ang else '')
        for tw in ('', '_SHW'):
            so = O.get(src.name + tw)
            if not so: continue
            no = so.copy(); no.name = ch + '_d_' + nk + tw; no.animation_data_clear()
            for c in so.users_collection: c.objects.link(no)
            mm, _ = _tex(no); mc = mm.copy(); no.material_slots[0].link = 'OBJECT'; no.material_slots[0].material = mc; _tex(no)[1].image = im
            no.animation_data_create(); no.animation_data.action = bpy.data.actions.new(no.name + 'Action') if tw == '' else O[ch + '_d_' + nk].animation_data.action
            if tw == '':
                fc = no.animation_data.action.fcurves.new('hide_render'); _key(fc, a - 1, 1.0); _key(fc, b + 1, 1.0)
        fcs[nk] = O[ch + '_d_' + nk].animation_data.action.fcurves.find('hide_render')
        print('LISTEN new face', ch, nk, os.path.basename(f)); return nk
    return None

if os.environ.get('LISTEN', '1') != '0':
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    for spec in LW.split(';'):
        S, fr = spec.split(':'); words = [int(x) for x in fr.split(',')]; a, b = shots[S]
        cam = O['cam_' + S]; sc.frame_set((a + b) // 2)
        chars = [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and (o.name + '_hp') in O]
        lead = S + '_' + LEADS[S] if S in LEADS and S + '_' + LEADS[S] in chars else min(chars, key=lambda c: (O[c].matrix_world.translation - cam.matrix_world.translation).length)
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
                cb = cur[0].split('@')[0]; cand.sort(key=lambda k: (k.split('@')[0] not in REACT.get(cb, []), PREF.index(k.split('@')[0])))
                if cand and cand[0].split('@')[0] not in REACT.get(cb, []) and os.environ.get('LNEW', '1') != '0':   # only cross-feeling faces in the shot -> try a same-feeling approved card first
                    nk = newface(ch, cur[0], ang, fcs, a, b, group_only=True)
                    if nk: cand = [nk] + cand
                if not cand and os.environ.get('LNEW', '1') != '0':   # Dec 11: no other approved face in the shot -> add one from FACEDIR (face2cards, all approved)
                    nk = newface(ch, cur[0], ang, fcs, a, b)
                    if nk: cand = [nk]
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
