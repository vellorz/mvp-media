# posepass (motion thread, Dec 11): DEEP POSES (hunch / crouch) as a default-chain pass instead of single-still tests.
# Rick G134: deep crouch/kneel are PRE-POSED at a cut (held from the first frame of the span, never animated in); Rick #25/#03/G159
# hunch (sneak, shout, tool work) = torso pitched ~20 deg with the legs bent under it. Recipes = tests/posetest.py (AX.3/AX.5).
# Ground sit / prone / sneak tube legs stay test recipes (tests/groundsit.py, prone.py, sneak.py): they rebuild the body, not a pass.
# For each request CH:KIND:FA-FB[:LEAN] (env POSES, comma-separated, or scene['poses'] = same string):
#   - legs card: mkpose.py draws the pose legs from the character's own packed blegs drawing (torso and legs stay joined at the hip);
#     a copy of <CH>_body_blegs (+ its _SHW twin) carries it and shows only on FA..FB, the standing legs hide there.
#   - <CH>_lean rot y keyed to the pose lean, root z dropped by the card's DROP_M, both CONSTANT from FA (pre-posed) and back at FB+1.
#   - hands (h3, both sides) keyed in front of the belly toward the lean; bezier mids b3/b3b on the shoulder->hand line.
#   - the head is NOT touched (faces thread owns _hp).
# NOTE Dec 11: Rick has NO crouch reference: #13 'crouch' is a PRONE PEEK (tests/prone.py, AX.10). crouch here is INFERRED; for 'looks under/low' use the prone recipe.
# STATUS Dec 11 (late): hunch v3b ~85 % (faces thread: v3 78 % + startle face; lean 24 default, POSEFACE=0 off). v3 ~80 % vs Rick #25 17.8 (HUNCHV=3 default; HUNCHV=2 = old). Was: hunch v2 ~70 % (1db924c); crouch default lean 35 + faces headpass posetilt (ygfz4h 47b08d8b, head -0.5 x lean) ~60 % (lean 55 was ~50 %):
#   use it only on a close framing at a cut (AX.3) and check a still; prone/groundsit recipes are better for Rick #10/#13.
# Lean sign: hunch card lean = rig lean; crouch card is mirrored (card -LEAN for rig +LEAN) (AX.3/AX.5). LEAN + = screen right.
#   blender -b X.blend -P posepass.py -- OUT.blend     env POSES="S11_grandma:hunch:740-760:20", POSEPASS=0 off
import bpy, sys, os, math, subprocess, tempfile, re
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
HERE = os.path.dirname(os.path.abspath(__file__)); TMP = tempfile.mkdtemp(prefix='posepass_')
DEF = {'hunch': float(os.environ.get('HUNCHLEAN', 24)), 'crouch': 35.0}   # crouch 55 tipped the torso flat over stub legs (~50 %); 35 + headpass posetilt ~60 % (Dec 11)
HANDS = {'hunch': ((0.02, 0.70), (0.20, 0.68)),   # Rick #25/#03: both forearms up in front of the chest
          'crouch': ((0.18, 0.42), (0.30, 0.46))}   # (forward x along the lean, z above floor) m

def key(o, path, idx, f, v, interp='CONSTANT'):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    fc = o.animation_data.action.fcurves.find(path, index=idx) or o.animation_data.action.fcurves.new(path, index=idx)
    kp = _kins(fc, f, v)
    if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, v)
    kp.interpolation = interp; fc.update(); return fc

def hold(o, path, idx, fa, fb, v):   # CONSTANT v on fa..fb, original curve value restored at fb+1 (and kept up to fa-1)
    fc = o.animation_data.action.fcurves.find(path, index=idx) if o.animation_data and o.animation_data.action else None
    before = fc.evaluate(fa - 1) if fc else getattr(o, path)[idx]; after = fc.evaluate(fb + 1) if fc else getattr(o, path)[idx]
    if fc:
        for k in [k for k in fc.keyframe_points if fa - .5 <= k.co[0] <= fb + .5][::-1]: fc.keyframe_points.remove(k)
    key(o, path, idx, fa - 1, before); key(o, path, idx, fa, v); key(o, path, idx, fb + 1, after)

def lean_screen_sign(ch, f):
    """+1 if a positive _lean rot y moves the head to SCREEN RIGHT for this character at frame f (roots track the camera, so the
    sign differs per character/shot); measured, not assumed."""
    from bpy_extras.object_utils import world_to_camera_view as w2c
    ln = O.get(ch + '_lean'); hp = O.get(ch + '_hp'); cam = O.get('cam_' + ch.split('_')[0])
    if not (ln and hp and cam): return 1
    sc.frame_set(f); x0 = w2c(sc, cam, hp.matrix_world.translation).x
    old = ln.rotation_euler.y; muted = []
    ad = ln.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path == 'rotation_euler' and fc.array_index == 1 and not fc.mute: fc.mute = True; muted.append(fc)
    ln.rotation_euler.y = old + 0.2; bpy.context.view_layer.update(); x1 = w2c(sc, cam, hp.matrix_world.translation).x
    ln.rotation_euler.y = old
    for fc in muted: fc.mute = False
    sc.frame_set(f)
    return 1 if x1 >= x0 else -1

def card_png(ob):
    im = next((n.image for s in ob.material_slots for n in s.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)
    p = os.path.join(TMP, re.sub(r'\W', '_', ob.name) + '.png'); im2 = im.copy(); im2.filepath_raw = p; im2.file_format = 'PNG'; im2.save()
    return p

def apply(ch, kind, fa, fb, lean):
    legs = O.get(ch + '_body_blegs')
    if not legs or kind not in DEF: print('POSEPASS skip', ch, kind, '(no legs card or unknown kind)'); return
    lean = lean * lean_screen_sign(ch, fa)   # Dec 11: + = screen right MEASURED per character (roots track the camera; a fixed sign tipped the run backwards)
    src = card_png(legs); dst = os.path.join(TMP, ch + '_' + kind + '.png')
    cl = -lean if kind == 'crouch' else lean
    out = subprocess.run([os.environ.get('PY', 'python3'), os.path.join(HERE, 'mkpose.py'), src, dst, kind, str(cl)],
                         capture_output=True, text=True).stdout
    m = re.search(r'DROP_M ([\d.]+)', out)
    if not m: print('POSEPASS mkpose failed', ch, out[-300:]); return
    drop = float(m.group(1)); im = bpy.data.images.load(dst); im.pack()
    for tw in ('', '_SHW'):
        L = O.get(ch + '_body_blegs' + tw)
        if not L: continue
        P = L.copy(); P.data = L.data; P.animation_data_clear(); P.name = ch + '_body_bpose' + kind + tw
        for c in L.users_collection: c.objects.link(P)
        for s in P.material_slots:
            mt = s.material.copy(); s.link = 'OBJECT'; s.material = mt
            for n in mt.node_tree.nodes:
                if n.type == 'TEX_IMAGE': n.image = im
        P.hide_render = True; key(P, 'hide_render', 0, fa - 1, 1.0); key(P, 'hide_render', 0, fa, 0.0); key(P, 'hide_render', 0, fb + 1, 1.0)
        hfc = L.animation_data.action.fcurves.find('hide_render') if L.animation_data and L.animation_data.action else None
        st = [hfc.evaluate(f) if hfc else float(L.hide_render) for f in (fa - 1, fb + 1)]
        if hfc:
            for k in [k for k in hfc.keyframe_points if fa - .5 <= k.co[0] <= fb + .5][::-1]: hfc.keyframe_points.remove(k)
        key(L, 'hide_render', 0, fa - 1, st[0]); key(L, 'hide_render', 0, fa, 1.0); key(L, 'hide_render', 0, fb + 1, st[1])
        r = O.get(ch + tw); ln = O.get(ch + '_lean' + tw)
        if r: z0 = (r.animation_data.action.fcurves.find('location', index=2).evaluate(fa) if r.animation_data and r.animation_data.action and r.animation_data.action.fcurves.find('location', index=2) else r.location.z); hold(r, 'location', 2, fa, fb, z0 - drop)
        if ln: hold(ln, 'rotation_euler', 1, fa, fb, math.radians(lean))
    sc.frame_set(fa); gp = O[ch].matrix_world.translation.copy(); sgn = 1 if lean >= 0 else -1
    cam = O.get('cam_' + ch.split('_')[0]) or sc.camera; right = (cam.matrix_world.to_quaternion() @ Vector((1, 0, 0))) if cam else Vector((1, 0, 0))
    toc = (cam.matrix_world.translation - gp).normalized() if cam else Vector((0, -1, 0))
    v3 = kind == 'hunch' and os.environ.get('HUNCHV', '3') == '3'
    for i, s in enumerate(('-1', '1')):
        h = O.get(f'{ch}_h3{s}')
        if not h: continue
        x, z = HANDS[kind][i]
        if v3:   # Rick #25 17.8: near (lead-side) arm long + bent, forearm forward past the outline; far fist tucked behind the torso
            apw = O.get(f'{ch}_ap{s}'); lead = apw and ((apw.matrix_world.translation - gp).dot(right) * sgn > 0)
            x, z = (float(os.environ.get('NEARX', .30)), float(os.environ.get('NEARZ', .80))) if lead else (0.0, 0.62)
        else: lead = True
        t = gp + right * (sgn * x) + toc * ((-0.08 if (v3 and not lead) else 0.10) if kind == 'hunch' else 0.06) + Vector((0, 0, z + drop))   # gp = dropped root; + drop = the floor
        loc = h.parent.matrix_world.inverted() @ t if h.parent else t
        for ax in range(3): hold(h, 'location', ax, fa, fb, loc[ax])
        ap = O.get(f'{ch}_ap{s}')
        for nm, k in ((f'{ch}_b3{s}', 0.35), (f'{ch}_b3b{s}', 0.7)):
            bb = O.get(nm)
            if bb and ap:
                ew = (1 if (ap.matrix_world.translation - gp).dot(right) > 0 else -1) * float(os.environ.get('ELBOW', .07)) * (k / 0.7)   # elbows out (Rick #25 bent forearms read beside the torso)
                w = ap.matrix_world.translation.lerp(t, k) + Vector((0, 0, -0.03)) + right * ew; l2 = bb.parent.matrix_world.inverted() @ w if bb.parent else w
                for ax in range(3): hold(bb, 'location', ax, fa, fb, l2[ax])
    print('POSEPASS %s %s %d-%d lean %.0f drop %.3f m' % (ch, kind, fa, fb, lean, drop))

def pose_face(ch, fa, fb, want, look=None):
    """Key an approved face (face2cards) on fa..fb: Rick #25 sneak = 'startle' (wide eyes + 'o' mouth, faces thread Dec 11).
    Reuses listenpass's newface/_key (same face2card loader, + _SHW twin); restores the planned faces at fb+1."""
    src = open(os.path.join(HERE, 'listenpass.py')).read(); src = src[src.index('def _key'):src.index("if os.environ.get('LISTEN'")]
    ns = dict(bpy=bpy, os=os, O=O, sc=sc, PREF=[want]); exec(src, ns); ns['REACT'] = {}
    fcs = {}
    for o in O:
        m = re.match(re.escape(ch) + r'_d_([^~]+)$', o.name)
        if m and o.animation_data and o.animation_data.action:
            fc = next((f for f in o.animation_data.action.fcurves if f.data_path == 'hide_render'), None)
            if fc and fc not in fcs.values(): fcs[m.group(1)] = fc
    cur = [k for k, fc in fcs.items() if fc.evaluate(fa) < 0.5 and not k.startswith('blink')]
    if not cur: print('POSEPASS face: no visible face', ch); return
    ang = cur[0].split('@')[1] if '@' in cur[0] else None; nk = want + ('@' + ang if ang else '')
    if nk not in fcs:
        nk = ns['newface'](ch, cur[0], ang, fcs, fa, fb)
        if not nk or nk.split('@')[0] != want: print('POSEPASS face: no', want, 'card for', ch); return
        if look and os.environ.get('POSELOOK', '1') != '0':   # faces thread Dec 11: eyes toward the travel side (look/ cards, lookcards.py)
            for tw in ('', '_SHW'):
                o = O.get(ch + '_d_' + nk + tw)
                nd = next((n for n in o.material_slots[0].material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None) if o else None
                if not nd: continue
                stem = os.path.splitext(os.path.basename(bpy.path.abspath(nd.image.filepath) or nd.image.name))[0]
                lp = os.path.join(HERE, 'look', stem + '~lk' + look + '.png')
                if os.path.exists(lp): im = bpy.data.images.load(lp, check_existing=True); im.pack(); nd.image = im; print('POSEPASS look', ch, stem, look)
    after = {k: fc.evaluate(fb + 1) for k, fc in fcs.items()}
    for k, fc in fcs.items():
        for kp in [kp for kp in fc.keyframe_points if fa - .5 <= kp.co[0] <= fb + .5][::-1]: fc.keyframe_points.remove(kp)
        ns['_key'](fc, fa, 0.0 if k == nk else 1.0); ns['_key'](fc, fb + 1, after[k]); fc.update()
    print('POSEPASS face', ch, cur[0], '->', nk, fa, fb)

FACES = {'hunch': 'startle'}
if os.environ.get('POSEPASS', '1') != '0':
    req = os.environ.get('POSES') or sc.get('poses', '')
    for item in [x for x in req.split(',') if x.strip()]:
        p = item.strip().split(':'); fa, fb = map(int, p[2].split('-'))
        apply(p[0], p[1], fa, fb, float(p[3]) if len(p) > 3 else DEF.get(p[1], 20.0))
        if p[1] in FACES and os.environ.get('POSEFACE', '1') != '0':
            ln_ = float(p[3]) if len(p) > 3 else DEF.get(p[1], 20.0)
            pose_face(p[0], fa, fb, FACES[p[1]], look='R' if ln_ * lean_screen_sign(p[0], fa) > 0 else 'L')
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('POSEPASS_OK', OUT)
