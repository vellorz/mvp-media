# bl_turnsync.py (track C, mock run Dec 19 2026; fix 1 + rules 715/716 clarified): THE WHOLE CHARACTER TURNS TOGETHER, IN 2D.
# Replaces rvk7/turnpass.py for any character that has a turn plan. turnpass made the body FOLLOW the face tag with a MINHOLD that could
# leave a 3/4 head on a front body for 1-2 frames; here ONE per-frame yaw drives every part on the same frame:
#   body   : <ch>_btop shows <kind>_btop_y+NNN.png (bodyturn.py: outfit slides round the unwrapped body, door-narrowed card, own ink)
#   face   : the expression drawing visible at f (<ch>_d_<key>[@..]) is replaced by its turned twin <ch>_d_<key>~<VIEW>
#            (<kind>_h_<key>@QR/@QL/@PR/@PL.png from turncards.py) or by <ch>_d_back~B (<kind>_h_back@B.png). Expressions keep
#            changing during the turn (blinks, talk) because the twin follows whichever key is visible.
#   shoulders: <ch>_ap-1/_ap1 (_apL/_apR) x scaled by the torso drawing's door factor on the swap frame (arms stay on the shoulder).
#   arms   : past 30 deg the far arm is pushed behind the torso (camera depth +ARMDEPTH) when arm objects <ch>_arm[_]?(L|R)* exist.
# Nothing is rotated: every part stays a flat camera-facing card (rule 715/716: never yaw a mesh in 3D).
# The yaw comes from (1) the character root custom property "yaw" (keyed fcurve) or (2) TURNPLAN json {ch: {"keys": [[f, yaw], ...],
# "kind": "A|B|C"}} (views.plan grammar). _SHW shadow twins get the same swaps.
#   blender -b X.blend -P bl_turnsync.py -- OUT.blend   env TURNPLAN=plan.json, TURNDIR (turncards), BODYTURNDIR (bodyturn), SHOTS, ARMDEPTH .02
# Run AFTER every pass that keys face drawings (pairturn, listenpass, eyeline, posepass, facealive) and BEFORE headseat/facefront/v4ink.
# Then run checks/turnsync.py on OUT.blend (must print TURNSYNC PASS).
import bpy, sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import views

E = os.environ.get
O = bpy.data.objects; sc = bpy.context.scene
TURNDIR = E('TURNDIR', ''); BODYTURNDIR = E('BODYTURNDIR', '')
ARMDEPTH = float(E('ARMDEPTH', '.02'))


def _kins(fc, f, v):
    kp = fc.keyframe_points.insert(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v)
    kp.interpolation = 'CONSTANT'
    return kp


def hfc(o, make=False):
    ad = o.animation_data
    if make:
        if not ad: ad = o.animation_data_create()
        if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
        return ad.action.fcurves.find('hide_render') or ad.action.fcurves.new('hide_render')
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None


def hid(o, f):
    fc = hfc(o); return fc.evaluate(f) > .5 if fc else o.hide_render


def img_node(o):
    for s in o.material_slots:
        m = s.material
        if m and m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image: return n
    return None


def kind_of(ch):
    bt = O.get(ch + '_btop'); n = img_node(bt) if bt else None
    if n: return os.path.basename(bpy.path.abspath(n.image.filepath) or n.image.name).split('_btop')[0]
    d = next((o for o in O if o.name.startswith(ch + '_d_') and img_node(o)), None)
    if d: return os.path.basename(bpy.path.abspath(img_node(d).image.filepath) or img_node(d).image.name).split('_h_')[0]
    return None


def twin(src, name, path):
    """copy src (and its _SHW twin) as name, image = path, hidden by default; returns the main copy (None if no card)."""
    if name in O: return O[name]
    if not path or not os.path.exists(path): print('TURNSYNC no card', path); return None
    im = bpy.data.images.load(path, check_existing=True)
    made = None
    for tw in ('', '_SHW'):
        so = O.get(src.name + tw)
        if not so: continue
        no = so.copy(); no.name = name + tw; no.animation_data_clear(); no.hide_render = True; no.hide_viewport = False
        for c in so.users_collection: c.objects.link(no)
        for sl in no.material_slots:
            if not sl.material: continue
            mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
            for n in mt.node_tree.nodes:
                if n.type == 'TEX_IMAGE': n.image = im
        if tw == '': made = no
    return made


def setvis(o, f, show):
    for tw in ('', '_SHW'):
        oo = O.get(o.name + tw)
        if oo: _kins(hfc(oo, True), f, 0.0 if show else 1.0)


def yaw_track(ch, a, b, plans):
    r = O[ch]
    fc = r.animation_data.action.fcurves.find('["yaw"]') if r.animation_data and r.animation_data.action else None
    if fc: return {f: views.state(fc.evaluate(f)) for f in range(a, b + 1)}
    if 'yaw' in r.keys(): return {f: views.state(float(r['yaw'])) for f in range(a, b + 1)}
    p = plans.get(ch)
    if p: return views.plan([tuple(k) for k in p['keys']], a, b, p.get('kind', 'C'))   # C-A2: default = Rick median graded turn, like views.plan
    return None


def run():
    plans = json.load(open(E('TURNPLAN'))) if E('TURNPLAN') else {}
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc.get('shots', {'ALL': [sc.frame_start, sc.frame_end]}))
    only = set(filter(None, E('SHOTS', '').split(',')))
    log = {}
    for S, (a, b) in sorted(shots.items()):
        if only and S not in only: continue
        roots = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_btop') and (S == 'ALL' or o.name.startswith(S + '_'))]
        for r in roots:
            ch = r.name
            st = yaw_track(ch, a, b, plans)
            if not st or all(s['view'] == 'F' and s['body_yaw'] == 0 for s in st.values()): continue
            kind = kind_of(ch); bt = O[ch + '_btop']
            faces = [o for o in O if re.match(re.escape(ch) + r'_d_[^~]+$', o.name) and o.type == 'MESH' and not o.name.endswith('_SHW')]
            bodies = {0: bt}
            twins = {}
            missing = set()
            n_sw = 0
            prev = None
            # snapshot what the earlier passes show BEFORE keying anything (keys are CONSTANT and would leak forward)
            bt_on = {f: not hid(bt, f) for f in range(a, b + 2)}
            face_on = {f: next((o for o in faces if not hid(o, f)), None) for f in range(a, b + 2)}
            dec = {}
            for f in range(a, b + 1):
                s = st[f]
                by = s['body_yaw']
                if by not in bodies:
                    bodies[by] = twin(bt, '%s_btop_y%+04d' % (ch, by), os.path.join(BODYTURNDIR, '%s_btop_y%+04d.png' % (kind, by))) or bt
                    if bodies[by] is bt and by != 0: missing.add(by); print('TURNSYNC WARNING missing torso card', kind, by)
                body_show = bodies[by] if bt_on[f] else None
                vis = face_on[f]
                v = s['view']
                tw = None
                if vis is not None and v != 'F':
                    if v == 'B':
                        nm = ch + '_d_back~B'; path = os.path.join(TURNDIR, '%s_h_back@B.png' % kind)
                    else:
                        ek = vis.name[len(ch) + 3:].split('@')[0]
                        nm = '%s_d_%s~%s' % (ch, ek, v); path = os.path.join(TURNDIR, '%s_h_%s@%s.png' % (kind, ek, v))
                    if nm not in twins: twins[nm] = twin(vis, nm, path)
                    tw = twins[nm]
                dec[f] = (body_show, tw if tw else vis)
                key = (by, v)
                if prev is not None and prev != key: n_sw += 1
                prev = key
            allb = set(bodies.values()); allf = set(faces) | {t for t in twins.values() if t}
            for f in range(a, b + 1):
                bs, fs = dec[f]
                for o in allb: setvis(o, f, o is bs)
                for o in allf: setvis(o, f, o is fs)
            # the frame after the shot and the frame before go back to the earlier passes' state
            for o in faces: setvis(o, b + 1, face_on[b + 1] is o)
            for o in allf - set(faces): setvis(o, b + 1, False); setvis(o, a - 1, False)
            for o in allb - {bt}: setvis(o, b + 1, False); setvis(o, a - 1, False)
            setvis(bt, b + 1, bt_on[b + 1])
            # far arm behind the torso
            for f in range(a, b + 1):
                fa, behind = st[f]['far_arm'], st[f]['far_arm_behind']
                for side in ('L', 'R'):
                    for o in [o for o in O if re.match(re.escape(ch) + r'_arm_?' + side, o.name) and not o.name.endswith('_SHW')]:
                        if 'turnsync_y0' not in o: o['turnsync_y0'] = o.location.y
                        o.location.y = o['turnsync_y0'] + (ARMDEPTH if (behind and fa == side) else 0.0)
                        o.keyframe_insert('location', index=1, frame=f)
            # shoulder roots ride the torso card: when the turn swaps in a narrower torso drawing, each arm pivot
            # <ch>_ap-1 / <ch>_ap1 (and _apL/_apR) moves toward the body axis by the same door factor ON THE SAME FRAME,
            # so the arm stays attached to the drawn shoulder (owner 23:29 "arms always attached"; track M shouldergap.py)
            aps = [o for o in O if re.match(re.escape(ch) + r'_ap(-?1|L|R)$', o.name)]
            for o in aps:
                # C-A2: sample the pivot's own (possibly animated) x per frame BEFORE keying; door only where the turned card exists
                if o.parent is not bt.parent:
                    print('TURNSYNC WARNING', o.name, 'parent differs from the torso card parent; shoulder door skipped'); continue
                ofc = o.animation_data.action.fcurves.find('location', index=0) if o.animation_data and o.animation_data.action else None
                x0 = {f: (ofc.evaluate(f) if ofc else o.location.x) for f in range(a, b + 1)}
                ax = bt.location.x
                for f in range(a, b + 1):
                    by = st[f]['body_yaw']
                    d = views.door(by) if by not in missing else 1.0
                    o.location.x = ax + (x0[f] - ax) * d
                    o.keyframe_insert('location', index=0, frame=f)
                fc = next((c for c in o.animation_data.action.fcurves if c.data_path == 'location' and c.array_index == 0), None)
                if fc:
                    for k in fc.keyframe_points:
                        if a <= k.co[0] <= b: k.interpolation = 'CONSTANT'
            r['turnsync'] = json.dumps({str(f): st[f]['view'] for f in range(a, b + 1)})
            log[ch] = n_sw
            print('TURNSYNC %s %s view changes %d' % (S, ch, n_sw))
    print('TURNSYNC done', log)


if __name__ == '__main__' or True:
    OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else None
    run()
    if OUT:
        sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('TURNSYNC_OK', OUT)
