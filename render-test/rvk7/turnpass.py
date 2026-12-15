# turnpass (motion thread, Dec 14 2026): the BODY turns with the head, by drawing swap (Rick turn recipe, swarm Dec 14, 24 turns checked on
# frames: always a new drawing, never a card rotation; head and body swap on the SAME frame in 55 % of turns, head-only turns are the small
# angles (23 %); the body pivots in place; holds >= 6 f before / >= 10 f after). Our pilot turned only the head (face2 @L1-3/@R1-3 cards
# keyed by pairturn/listenpass/eyeline/headpass) while the torso stayed a front card, so a 3/4 head sat on a front body.
# Faces thread cards (ygfz4h f088cfa0 bodycards16b, bean v3): <kind>_btopqL / _btopqR / _btopback (torso), face2 h_back@ (back of head).
# For every standing character with a split body (<ch>_btop shown): per frame read the visible face drawing's angle tag:
#   none/@F/@L1/@R1 -> front btop, @L2/@L3 -> btop_qL, @R2/@R3 -> btop_qR, h_back -> btop_back
# (WIDE=1 also maps @L1/@R1 to 3/4). The view must hold >= MINHOLD f (shorter flickers keep the previous body view). hide_render is keyed
# CONSTANT only where the view changes; _SHW twins follow. Missing view objects are made from the btop object (+ twin) with the image
# <kind>_btop<qL|qR|back>.png from BODYDIR (else the btop image's own folder). Walk spans (blegswk shown) and seated cards are left alone.
#   blender -b X.blend -P turnpass.py -- OUT.blend   env TURNPASS=0 off, SHOTS, BODYDIR, MINHOLD 3 (was 6; Codex T105), WIDE 0.
# Run AFTER every pass that keys face drawings (pairturn, listenpass, eyeline, posepass) and BEFORE headpass (it reads the face-angle runs).
import bpy, sys, os, re, json
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
E = os.environ.get
MINHOLD = int(E('MINHOLD', 3)); WIDE = E('WIDE', '0') == '1'   # MINHOLD: Codex T105 (Dec 14) Rick facing holds as short as 3 f (#12 f690-692); head+torso change on the same frame
SHOTS = [s for s in E('SHOTS', '').split(',') if s]
VIEW = {'L2': 'qL', 'L3': 'qL', 'R2': 'qR', 'R3': 'qR'}
if WIDE: VIEW.update({'L1': 'qL', 'R1': 'qR'})

def hfc(o, make=False):
    ad = o.animation_data
    if make:
        if not ad: ad = o.animation_data_create()
        if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
        return ad.action.fcurves.find('hide_render') or ad.action.fcurves.new('hide_render')
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None

def hid(o, f):
    fc = hfc(o); return fc.evaluate(f) > .5 if fc else o.hide_render

def img(o):
    return next((n.image for s in o.material_slots if s.material for n in s.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)

def view_obj(ch, v):
    """<ch>_btop_<v> (+_SHW), made from <ch>_btop if missing."""
    name = ch + '_btop_' + v
    if name in O: return O[name]
    base = O.get(ch + '_btop'); im0 = img(base) if base else None
    if not im0: return None
    kind = im0.name.split('_btop')[0]; fn = '%s_btop%s.png' % (kind, v)
    d0 = os.path.dirname(bpy.path.abspath(im0.filepath)) if im0.filepath else ''
    path = next((os.path.join(d, fn) for d in (E('BODYDIR'), d0, '/home/user/r31/render-test/rvk3/bodycards16b', '/tmp/bc16t')
                 if d and os.path.exists(os.path.join(d, fn))), None)
    if not path: print('TURNPASS no card', fn); return None
    im = bpy.data.images.load(path, check_existing=True); im.pack()
    made = None
    for tw in ('', '_SHW'):
        bo = O.get(base.name + tw)
        if not bo: continue
        no = bo.copy(); no.name = name + tw; no.animation_data_clear(); no.hide_render = True
        for c in bo.users_collection: c.objects.link(no)
        for sl in no.material_slots:
            if not sl.material: continue
            mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
            for n in mt.node_tree.nodes:
                if n.type == 'TEX_IMAGE': n.image = im
        if tw == '': made = no
    return made

def run():
    if E('TURNPASS', '1') == '0': print('TURNPASS off'); return
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    nsw = 0
    for S, (a, b) in sorted(shots.items()):
        if SHOTS and S not in SHOTS: continue
        for r in [o for o in O if re.match(S + r'_[^_]+$', o.name) and o.type == 'EMPTY']:
            ch = r.name; bt = O.get(ch + '_btop')
            if not bt: continue
            faces = [o for o in O if o.name.startswith(ch + '_d_') and o.type == 'MESH' and not o.name.endswith('_SHW')] + \
                    [o for o in O if o.name.startswith(ch + '_h_back') and o.type == 'MESH' and not o.name.endswith('_SHW')]
            walks = [o for o in O if o.name.startswith(ch + '_body_blegswk') and not o.name.endswith('_SHW')]
            want = {}
            wspan = json.loads(r.get('walkspans', '[]'))   # walkrig: body 3/4 toward travel over the whole walk, whatever the head does
            for f in range(a, b + 1):
                wv = next((v for f0, f1, v in wspan if f0 <= f <= f1), None)
                if wv: want[f] = wv; continue
                if hid(bt, f) and not any(not hid(O[ch + '_btop_' + v], f) for v in ('qL', 'qR', 'back') if ch + '_btop_' + v in O): continue
                if any(not hid(w, f) for w in walks): continue
                vis = next((o for o in faces if not hid(o, f)), None)
                if vis is None: continue
                if '_h_back' in vis.name: want[f] = 'back'; continue
                m = re.search(r'@([LR]\d|F)$', vis.name); want[f] = VIEW.get(m.group(1), 'front') if m else 'front'
            if not want or all(v == 'front' for v in want.values()): continue
            # min hold: a view shown < MINHOLD f keeps the previous one
            fr = sorted(want); runs = []
            for f in fr:
                if runs and runs[-1][2] == want[f] and runs[-1][1] == f - 1: runs[-1][1] = f
                else: runs.append([f, f, want[f]])
            for i in range(1, len(runs)):
                if runs[i][1] - runs[i][0] + 1 < MINHOLD: runs[i][2] = runs[i - 1][2]
            objs = {'front': bt}
            for v in {r_[2] for r_ in runs} - {'front'}:
                o = view_obj(ch, v)
                if o: objs[v] = o
            ORIG = {(oo.name, f): float(hid(oo, f)) for o in objs.values() for tw in ('', '_SHW') for oo in [O.get(o.name + tw)] if oo
                    for f in range(a, b + 2)}
            prev = None; changes = 0
            for f0, f1, v in runs:
                v = v if v in objs else 'front'
                for f in range(f0, f1 + 1):
                    if v == prev: continue
                    for vv, o in objs.items():
                        for tw in ('', '_SHW'):
                            oo = O.get(o.name + tw)
                            if oo: k = _kins(hfc(oo, True), f, 0.0 if vv == v else 1.0); k.interpolation = 'CONSTANT'
                    if prev is not None: changes += 1
                    prev = v
                # restore the planned state right after the run (the next run, or the original keys outside our frames)
                for vv, o in objs.items():
                    for tw in ('', '_SHW'):
                        oo = O.get(o.name + tw)
                        if oo and (f1 + 1) not in want:
                            k = _kins(hfc(oo, True), f1 + 1, ORIG.get((oo.name, f1 + 1), 1.0)); k.interpolation = 'CONSTANT'
                if (f1 + 1) not in want: prev = None
            nsw += changes
            print('TURNPASS %s %s' % (ch, ' '.join('%d-%d:%s' % tuple(r_) for r_ in runs)))
    print('TURNPASS body view swaps', nsw)

run()
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('TURNPASS_OK', OUT)
