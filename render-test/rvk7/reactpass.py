# reactpass (motion thread, Dec 14; v7 audit gap #3 'no look/react to events', 16 pts: S04 notice bursts and lands, nobody turns;
# S11 grandma does not follow the letter). Rick #22 f276-292 / f282-300, #12 f176-190: an on-screen event (a prop pops in, a thrown
# prop lands) makes the other characters turn their head 3/4 toward it +LAG f later and hold ~HOLD f, then back.
# Events = top-level prop meshes whose keyed hide_render shows them mid-shot (bigger than .08 m; snowflakes/joins/faces ignored);
# event frame = pop-in frame, or the landing frame if the prop flies (> .5 m). Year calendars (A_cal*) are set dressing. The prop's thrower (hand within HANDR .35 m at pop-in) and
# walkers do not react. The reaction swaps each shown face drawing for the APPROVED face2 angle card of the same key (@L2/@R2 toward
# the event, as pairturn) on a twin drawing named <drawing>~rx@<ang> (turnpass then turns the torso; eyeline skips it, no look card).
# The whole body joins in: one quick lean accent RLEAN (8) deg toward the event (gestphrase G132 shape: 4 f in, 3 f hold, 5 f out;
# Rick #03 f420-470 whole-body lean, v7 audit gap #1 'rigid bodies').
# Characters already on an angle card at the event are left alone. No new drawings.
# Run AFTER pairturn/listenpass, BEFORE eyeline and turnpass.
#   blender -b X.blend -P reactpass.py -- OUT.blend    env REACT=0 off, LAG (3), HOLD (18), ANG (2), FACEDIR, SHOTS
import bpy, sys, os, re, json
from bpy_extras.object_utils import world_to_camera_view as w2c
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
LAG = int(os.environ.get('LAG', 3)); HOLD = int(os.environ.get('HOLD', 18)); ANG = os.environ.get('ANG', '2'); RLEAN = float(os.environ.get('RLEAN', 8)); HANDR = float(os.environ.get('HANDR', .35))
ONLY = set(filter(None, os.environ.get('SHOTS', '').split(',')))
def hfc(o):
    ad = o.animation_data
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None
def tex(o):
    for s in o.material_slots:
        m = s.material
        for n in (m.node_tree.nodes if m and m.use_nodes else []):
            if n.type == 'TEX_IMAGE' and n.image: return m, n
    return None, None
def pos(o, f):
    ad = o.animation_data
    if ad and ad.action:
        v = [ad.action.fcurves.find('location', index=i) for i in range(3)]
        if all(v) and not o.parent: return __import__('mathutils').Vector([c.evaluate(f) for c in v])
    sc.frame_set(f); return o.matrix_world.translation.copy()
import math
def lean_accent(ch, f, deg, sidevec):
    """G132: quick in-shot lean accent toward the gesture: 4 f in, peak on the word (+1), 3 f hold, 5 f out (BEZIER)."""
    ln = O.get(ch + '_lean'); hp = O.get(ch + '_hp')
    if not ln or not hp: return False
    if not ln.animation_data: ln.animation_data_create()
    if not ln.animation_data.action: ln.animation_data.action = bpy.data.actions.new(ln.name + 'Action')
    fr = ln.animation_data.action.fcurves.find('rotation_euler', index=1) or ln.animation_data.action.fcurves.new('rotation_euler', index=1)
    sc.frame_set(f); p0 = hp.matrix_world.translation.copy(); fr.mute = True; old = ln.rotation_euler.y
    ln.rotation_euler.y = old + .2; bpy.context.view_layer.update(); p1 = hp.matrix_world.translation.copy()
    ln.rotation_euler.y = old; fr.mute = False
    sg = 1 if (p1 - p0).dot(sidevec) >= 0 else -1
    a, apex, h, z = f - 3, f + 1, f + 4, f + 9
    base = {g: fr.evaluate(g) for g in (a, apex, h, z)}
    th = math.radians(deg) * sg
    for g in [k.co[0] for k in fr.keyframe_points if a < k.co[0] < z]: pass
    for g, v in ((a, base[a]), (apex, base[apex] + th), (h, base[h] + th), (z, base[z])):
        kp = _kins(fr, g, v); kp.interpolation = 'BEZIER'
    fr.update(); return True

if os.environ.get('REACT', '1') != '0':
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    imgs = {}; nev = 0; nre = 0
    props = [o for o in O if o.type == 'MESH' and not o.parent and hfc(o) and not re.match(r'(fl|J\d|cam_|A_cal)', o.name)
             and '_d_' not in o.name and not o.name.endswith('_SHW') and max(o.dimensions) > .08]
    for S, (a, b) in sorted(SH.items()):
        if ONLY and S not in ONLY: continue
        cam = O.get('cam_' + S)
        if not cam: continue
        chars = [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp')]
        evs = []
        for p in props:
            fc = hfc(p); fa = next((f for f in range(a, b + 1) if fc.evaluate(f) < .5), None)
            if fa is None or fa <= a + 1 or fa > b - LAG - 6 or fc.evaluate(fa - 1) < .5: continue
            p0 = pos(p, fa); fe = fa; last = p0
            for f in range(fa + 1, min(b, fa + 40) + 1):
                q = pos(p, f)
                if (q - last).length > .01: fe = f
                last = q
            if (pos(p, fe) - p0).length < .5: fe = fa
            sc.frame_set(fa)
            thrower = {ch for ch in chars for sd in ('-1', '1') if O.get(ch + '_h3' + sd) and (O[ch + '_h3' + sd].matrix_world.translation - p0).length < HANDR}
            sc.frame_set(fe); v = w2c(sc, cam, pos(p, fe))
            if not (0 < v.x < 1 and 0 < v.y < 1 and v.z > 0): continue
            evs.append((fe, p.name, v.x, thrower, pos(p, fe))); print('REACT event', S, p.name, 'pop', fa, 'event', fe, 'thrower', sorted(thrower))
        # Codex T113 sec.7 (Rick #35 f_005): a READ is shared: the nearest other on-screen character turns 3/4 toward the reader and leans in
        for q in [x.split(':') for x in os.environ.get('ACTS', '').split(',') if x.count(':') >= 2]:
            if q[1] == 'read' and q[0].startswith(S + '_') and O.get(q[0] + '_hp') and '-' in q[2]:
                r0 = int(q[2].split('-')[0]); sc.frame_set(r0); rp = O[q[0] + '_hp'].matrix_world.translation.copy()
                others = sorted((c for c in chars if c != q[0]), key=lambda c: (O[c + '_hp'].matrix_world.translation - rp).length)
                if others:
                    evs.append((r0 - LAG, q[0] + ' (read)', w2c(sc, cam, rp).x, {c for c in chars if c not in others[:1]}, rp))
                    print('REACT share-read', S, q[0], '->', others[0], 'f', r0)
        done = set()
        for fe, pn, ex, thrower, ep in sorted(evs, key=lambda e: e[0]):
            w0 = fe + LAG; w1 = min(b - 2, w0 + HOLD)
            if w1 - w0 < 6: continue
            nev += 1; sc.frame_set(w0)
            for ch in chars:
                if ch in thrower or ch in done: continue
                if any(o.name.startswith(ch + '_') and ('blegswk' in o.name or '_wleg' in o.name) and hfc(o) and hfc(o).evaluate(w0) < .5 for o in O): continue
                dr = [o for o in O if re.match(re.escape(ch) + r'_d_[^~]+$', o.name) and o.type == 'MESH' and not o.name.endswith('_SHW') and hfc(o)]
                shown = [o for o in dr if hfc(o).evaluate(w0) < .5]
                if not shown or any(re.search(r'@[LR]\d$', o.name) or '@L' in (tex(o)[1].image.name if tex(o)[1] else '') or '@R' in (tex(o)[1].image.name if tex(o)[1] else '') for o in shown): continue
                cx = w2c(sc, cam, O[ch + '_hp'].matrix_world.translation).x
                if not (0 < cx < 1): continue
                ang = ('L' if ex < cx else 'R') + ANG; n = 0
                for o in dr:
                    vals = {f: hfc(o).evaluate(f) for f in range(w0 - 1, w1 + 2)}
                    if all(vals[f] > .5 for f in range(w0, w1 + 1)): continue
                    m, nd = tex(o)
                    if not nd: continue
                    pth = bpy.path.abspath(nd.image.filepath) if nd.image.filepath else ''
                    stem = os.path.splitext(os.path.basename(pth or nd.image.name))[0].split('@')[0]
                    D = next((d for d in (os.environ.get('FACEDIR'), os.path.dirname(pth), '/home/user/r31/render-test/rvk3/face2cards') if d and os.path.isdir(d)), '')
                    fp = os.path.join(D, stem + '@' + ang + '.png')
                    if not os.path.exists(fp): continue
                    if fp not in imgs: imgs[fp] = bpy.data.images.load(fp, check_existing=True); imgs[fp].pack()
                    t = o.copy(); t.animation_data_clear(); t.name = o.name + '~rx@' + ang
                    for col in o.users_collection: col.objects.link(t)
                    mat = m.copy(); mat.name = m.name + '~rx@' + ang; t.material_slots[0].link = o.material_slots[0].link; t.material_slots[0].material = mat
                    tex(t)[1].image = imgs[fp]
                    t.hide_render = True; t.keyframe_insert('hide_render', frame=w0 - 1)
                    for f in range(w0, w1 + 1):
                        t.hide_render = vals[f] > .5; t.keyframe_insert('hide_render', frame=f)
                        o.hide_render = True; o.keyframe_insert('hide_render', frame=f)
                    t.hide_render = True; t.keyframe_insert('hide_render', frame=w1 + 1)
                    o.hide_render = vals[w1 + 1] > .5; o.keyframe_insert('hide_render', frame=w1 + 1)
                    for ff in (hfc(o), hfc(t)):
                        for k in ff.keyframe_points: k.interpolation = 'CONSTANT'
                    n += 1
                if n:
                    done.add(ch); nre += 1; ln = ''
                    sv = (cam.matrix_world.to_3x3() @ __import__('mathutils').Vector((1, 0, 0))) * (1 if ex > cx else -1)   # screen side of the event
                    seated = any(re.search(r'(sit|blegsS)', o.name) and hfc(o) and hfc(o).evaluate(w0) < .5 for o in O if o.name.startswith(ch + '_'))
                    if RLEAN > 0 and not seated and sv.length > 1e-3 and lean_accent(ch, w0 + 1, RLEAN, sv.normalized()): ln = ' + lean %d deg' % RLEAN
                    print('REACT', S, ch, '->', ang, 'toward', pn, 'f', w0, '-', w1, '(%d drawings)%s' % (n, ln))
    print('REACT events', nev, 'reactions', nre)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('REACT_OK', OUT)
