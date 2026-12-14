# reactpass (motion thread, Dec 14; v7 audit gap #3 'no look/react to events', 16 pts: S04 notice bursts and lands, nobody turns;
# S11 grandma does not follow the letter). Rick #22 f276-292 / f282-300, #12 f176-190: an on-screen event (a prop pops in, a thrown
# prop lands) makes the other characters turn their head 3/4 toward it +LAG f later and hold ~HOLD f, then back.
# Events = top-level prop meshes whose keyed hide_render shows them mid-shot (bigger than .08 m; snowflakes/joins/faces ignored);
# event frame = pop-in frame, or the landing frame if the prop flies (> .5 m). Year calendars (A_cal*) are set dressing. The prop's thrower (hand within HANDR .35 m at pop-in) and
# walkers do not react. The reaction swaps each shown face drawing for the APPROVED face2 angle card of the same key (@L2/@R2 toward
# the event, as pairturn) on a twin drawing named <drawing>~rx@<ang> (turnpass then turns the torso; eyeline skips it, no look card).
# Characters already on an angle card at the event are left alone. No new drawings.
# Run AFTER pairturn/listenpass, BEFORE eyeline and turnpass.
#   blender -b X.blend -P reactpass.py -- OUT.blend    env REACT=0 off, LAG (3), HOLD (18), ANG (2), FACEDIR, SHOTS
import bpy, sys, os, re, json
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
LAG = int(os.environ.get('LAG', 3)); HOLD = int(os.environ.get('HOLD', 18)); ANG = os.environ.get('ANG', '2'); HANDR = float(os.environ.get('HANDR', .35))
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
            evs.append((fe, p.name, v.x, thrower)); print('REACT event', S, p.name, 'pop', fa, 'event', fe, 'thrower', sorted(thrower))
        done = set()
        for fe, pn, ex, thrower in sorted(evs):
            w0 = fe + LAG; w1 = min(b - 2, w0 + HOLD)
            if w1 - w0 < 6: continue
            nev += 1; sc.frame_set(w0)
            for ch in chars:
                if ch in thrower or ch in done: continue
                if any(o.name.startswith(ch + '_') and 'blegswk' in o.name and hfc(o) and hfc(o).evaluate(w0) < .5 for o in O): continue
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
                if n: done.add(ch); nre += 1; print('REACT', S, ch, '->', ang, 'toward', pn, 'f', w0, '-', w1, '(%d drawings)' % n)
    print('REACT events', nev, 'reactions', nre)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('REACT_OK', OUT)
