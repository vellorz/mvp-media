# actpass (motion thread, Dec 11): Rick action recipes the library lacked or rated low, as one post-pass a script can call.
# Rick references (new-analysis-5/inventory, frames at 30 fps; strips handoff/2026-12-09_motion/actions_vs_rick_*.jpg):
#   point   #04 f343-344 chef / f405 C2: the arm SNAPS in 1 f (no in-between) to ONE STRAIGHT LINE from the shoulder (elbow 180), mitten
#           at the end, held to the end of the beat; head/body hold. DIR up (default) or toward a target object (TGT).
#   push    #12 f217-222 B (door): arm draws back 2 f, then extends STRAIGHT to the target in 2 f and holds on it (door swings after).
#   pull    #10 f218-250 C (bell string): arm straight to the thing, the HAND JERKS back toward the body every ~8 f (2 f out of 8), the
#           body stays rigid; #12 f1620 Boss: one snap pull, the arm swings out with the door. JERK m (.07), EVERY f (8).
#   run     library legs/run (MEASURED, #startle_dash): stride drawings every 4 f with the torso leaned 25-30 deg INTO the travel
#           direction; #14 f1119-1167 inventor runs toward the lens (no leg read). Here: lean keyed into the screen travel direction
#           over the span (eased in/out 3 f); the stride drawings come from walkcad (foot-locked) at the walker's speed. RUNLEAN deg (26).
#   climb   (v2 Dec 11 ~80 %: chest at the edge mid-climb, lean grows to CLIMBTOP 55; needs the object BETWEEN climber and lens so it hides the legs) #22 f939-958 C1 (over the cart): ~18 f tween, the body rises straight up the side, leans ~30 deg forward over the top
#           edge with both hands on it, then lies/stands on top. arg = object; the root ends on its top at the near side + CLIMBIN m.
#   carry   #22 f377-389 C1: a big object held in FRONT of the torso with both hands (it hides most of the body), walk unchanged.
#           arg = object (moved with the character each frame; hands on its left/right sides). CARRYZ (.62 m, chest height like Rick #22).
#   show    #12 f385-391 (show phone): one straight arm snaps the prop up to face height toward the lens in 2 f, held; arg = prop
#   read    #03 f938-1009: prop held upright toward the lens, top edge just under the eyes, mittens on its sides, 5 f up/down; arg = prop
#   stumble #12 f179-197 C (pulled/shoved): torso tilts 30-35 deg toward DIR over ~6 f, head jerks with it, one leg kicked back
#           (stride drawing), recovers upright in ~3 f at the end.
# Requests: ACTS="CH:kind:F1-F2[:arg]" comma-separated, or scene['acts'] (same string). arg: point -> 'up' | object name; push -> object
# name; stumble -> 'L' | 'R' (screen side the body tips to). Side of the arm: SIDE env (-1/1) or the hand nearest the target.
# Hand targets are keyed in WORLD space per frame (roots LOCKED_TRACK the camera), so run it AFTER the camera passes, before handsmooth.
#   blender -b X.blend -P actpass.py -- OUT.blend     env ACTPASS=0 off
import bpy, sys, os, math, re, json
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene

def key_world(o, f, wp, interp='LINEAR'):
    sc.frame_set(f)
    pm = o.parent.matrix_world @ o.matrix_parent_inverse if o.parent else None
    loc = pm.inverted() @ wp if pm else wp
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    for i in range(3):
        fc = o.animation_data.action.fcurves.find('location', index=i) or o.animation_data.action.fcurves.new('location', index=i)
        kp = _kins(fc, f, loc[i])
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, loc[i])
        kp.interpolation = interp; fc.update()

def clear(o, a, b):
    if o and o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            if fc.data_path == 'location':
                for k in [k for k in fc.keyframe_points if a - .5 <= k.co[0] <= b + .5][::-1]: fc.keyframe_points.remove(k)
                fc.update()

def arm_line(ch, sd, a, b, target_fn, ramp=0, reach_min=0.0, exact=False):
    """Straight arm (Rick one-line arm): hand = shoulder + dir * reach, b3/b3b ON the line. ramp>0 eases in over ramp frames."""
    h = O.get(ch + '_h3' + sd); ap = O.get(ch + '_ap' + sd)
    if not h or not ap: return False
    sc.frame_set(a - 1); rest = h.matrix_world.translation.copy(); reach = max((rest - ap.matrix_world.translation).length * 1.05, .25, reach_min)
    mids = [(O.get(ch + '_b3' + sd), .35), (O.get(ch + '_b3b' + sd), .7)]
    pre = {o: None for o in [h] + [m for m, _ in mids] if o}
    RET = int(os.environ.get('RET', 4))   # ease back to the planned track over RET f after the beat (a 1-f return read as a JUMP)
    post = {}
    for o in pre:
        sc.frame_set(a - 1); pre[o] = o.matrix_world.translation.copy()
        for i in range(1, RET + 1): sc.frame_set(b + i); post[(o, i)] = o.matrix_world.translation.copy()
    for o in pre: clear(o, a, b + RET)
    for o in pre: key_world(o, a - 1, pre[o])
    for f in range(a, b + 1):
        sc.frame_set(f); s0 = ap.matrix_world.translation.copy(); d = target_fn(f, s0); kr = 1.0
        if isinstance(d, tuple): d, kr = d   # (direction, reach factor) e.g. the pull jerk
        w = 1.0 if ramp == 0 else min(1.0, (f - a + 1) / float(ramp))
        hp = (s0 + d) if exact else (s0 + d.normalized() * reach * kr)   # exact: the hand ON the target (held props: gate GRIP)
        key_world(h, f, pre[h].lerp(hp, w) if w < 1 else hp, 'CONSTANT' if ramp == 0 else 'LINEAR')
        for m, k in mids:
            if m: key_world(m, f, s0.lerp(hp, k) if w >= 1 else pre[m].lerp(s0.lerp(hp, k), w), 'CONSTANT' if ramp == 0 else 'LINEAR')
    for o in pre:
        sc.frame_set(b); end = o.matrix_world.translation.copy()
        for i in range(1, RET + 1): key_world(o, b + i, end.lerp(post[(o, i)], i / float(RET)))
    sc.frame_set(b + 1)
    return True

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

def hand_card(ch, sd, a, b, card='hand_open'):
    """Show <ch>_h3<sd>_<card> (+_SHW) instead of the planned hand drawing over a..b (Rick: flat palm on a push, open hand on a point)."""
    on = O.get(ch + '_h3' + sd + '_' + card)
    if not on and card != 'hand_open':   # Dec 11: faces thread hand_point cards (ygfz4h ba2121c5 bodycards16b): build from the hand_open card + its twin
        base = O.get(ch + '_h3' + sd + '_hand_open')
        im0 = next((n.image for s in base.material_slots for n in s.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None) if base else None
        if im0:
            fn = im0.name.replace('hand_open', card)
            d0 = os.path.dirname(bpy.path.abspath(im0.filepath)) if im0.filepath else ''
            path = next((os.path.join(d, fn) for d in (os.environ.get('BODYDIR'), d0, '/home/user/r31/render-test/rvk3/bodycards16b', '/root/bc16b_pt') if d and os.path.exists(os.path.join(d, fn))), None)
            if path:
                im = bpy.data.images.load(path, check_existing=True); im.pack()
                for tw in ('', '_SHW'):
                    bo = O.get(base.name + tw)
                    if not bo: continue
                    no = bo.copy(); no.name = ch + '_h3' + sd + '_' + card + tw; no.animation_data_clear(); no.hide_render = True
                    for c in bo.users_collection: c.objects.link(no)
                    for sl in no.material_slots:
                        mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
                        for n in mt.node_tree.nodes:
                            if n.type == 'TEX_IMAGE': n.image = im
                on = O.get(ch + '_h3' + sd + '_' + card)
            else: print('ACTPASS no', fn, '-> hand_open'); card = 'hand_open'; on = base
    if not on: return
    if card == 'hand_point' and on.parent and os.environ.get('POINTAIM', '1') != '0':
        # the finger runs card-DOWN; turn the card about its normal (local Y) so it runs along shoulder->hand, pivoting on the mitten
        im = next((n.image for s_ in on.material_slots for n in s_.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)
        ap, h = O.get(ch + '_ap' + sd), O.get(ch + '_h3' + sd)
        if im and ap and h:
            import numpy as np
            w_, h_ = im.size; al = np.array(im.pixels[:]).reshape(h_, w_, 4)[::-1, :, 3] > .4   # rows top-down
            rows = np.nonzero(al.any(1))[0]; cols = np.nonzero(al.any(0))[0]
            r_top = rows[0] + (cols[-1] - cols[0]) / 2.0                                     # mitten centre row (finger hangs below it)
            zs = [v.co.z for v in on.data.vertices]; z0, z1 = min(zs), max(zs); pz = z1 - r_top / h_ * (z1 - z0)
            sc.frame_set(min(a + 3, b)); dw = h.matrix_world.translation - ap.matrix_world.translation
            dl = on.parent.matrix_world.to_3x3().inverted() @ dw; th = math.atan2(-dl.x, -dl.z)
            base_loc = on.location.copy(); nl = base_loc + Vector((0, 0, pz)) - Vector((pz * math.sin(th), 0, pz * math.cos(th)))
            for tw in ('', '_SHW'):
                oo = O.get(on.name + tw)
                if not oo: continue
                oo.rotation_euler.y = th; oo.location = nl
            print('ACTPASS point card aim %.0f deg' % math.degrees(th))
    others = [o for o in O if o.name.startswith(ch + '_h3' + sd + '_hand') and not o.name.endswith('_SHW') and o != on]
    for o, vis in [(on, True)] + [(x, False) for x in others]:
        for tw in ('', '_SHW'):
            oo = O.get(o.name + tw)
            if not oo: continue
            if not oo.animation_data: oo.animation_data_create()
            if not oo.animation_data.action: oo.animation_data.action = bpy.data.actions.new(oo.name + 'Action')
            hf = oo.animation_data.action.fcurves.find('hide_render') or oo.animation_data.action.fcurves.new('hide_render')
            before, after = hf.evaluate(a - 1) if hf.keyframe_points else float(oo.hide_render), hf.evaluate(b + 1) if hf.keyframe_points else float(oo.hide_render)
            for k in [k for k in hf.keyframe_points if a - .5 <= k.co[0] <= b + 1.5][::-1]: hf.keyframe_points.remove(k)
            for t, v in ((a - 1, before), (a, 0.0 if vis else 1.0), (b + 1, after)):
                kp = _kins(hf, t, v); kp.interpolation = 'CONSTANT'
            hf.update()

def lean_into(ch, a, b, deg, toward, ramp=3):
    """Body leans deg into a world point (Rick #12 push: ~10 deg into the door)."""
    ln = O.get(ch + '_lean'); cam = O.get('cam_' + ch.split('_')[0])
    if not ln or not cam: return
    sc.frame_set(a); right = cam.matrix_world.to_quaternion() @ Vector((1, 0, 0))
    sg = (1 if (toward - O[ch].matrix_world.translation).dot(right) >= 0 else -1) * lean_screen_sign(ch, a)
    if not ln.animation_data: ln.animation_data_create()
    if not ln.animation_data.action: ln.animation_data.action = bpy.data.actions.new(ln.name + 'Action')
    fr = ln.animation_data.action.fcurves.find('rotation_euler', index=1) or ln.animation_data.action.fcurves.new('rotation_euler', index=1)
    b0, b1 = fr.evaluate(a - 1), fr.evaluate(b + 1); th = math.radians(deg) * sg
    for k in [k for k in fr.keyframe_points if a - .5 <= k.co[0] <= b + .5][::-1]: fr.keyframe_points.remove(k)
    for f, v in ((a - 1, b0), (a + ramp, b0 + th), (b, b0 + th), (b + 4, b1)):
        kp = _kins(fr, f, v); kp.interpolation = 'BEZIER'
    fr.update()

def nearest_side(ch, tp):
    best = None
    for sd in ('-1', '1'):
        ap = O.get(ch + '_ap' + sd)
        if ap:
            d = (ap.matrix_world.translation - tp).length
            if best is None or d < best[0]: best = (d, sd)
    return best[1] if best else '1'

def act(ch, kind, a, b, arg):
    cam = O.get('cam_' + ch.split('_')[0])
    if kind == 'point':
        tgt = O.get(arg) if arg and arg != 'up' else None
        sc.frame_set(a)
        sd = os.environ.get('SIDE') or (nearest_side(ch, tgt.matrix_world.translation) if tgt else '1')
        if tgt: fn = lambda f, s0: tgt.matrix_world.translation - s0
        else:
            def fn(f, s0):   # straight up, a touch outward on the arm's own side (Rick #04: vertical line, mitten up)
                r = O[ch].matrix_world.translation; out = s0 - r; out.z = 0
                return Vector((0, 0, 1)) + (out.normalized() * float(os.environ.get('OUTW', .06)) if out.length > 1e-4 else Vector())
        hd = O.get(ch + '_head'); sc.frame_set(a)
        rm = 0.0
        if hd and not tgt:   # body thread: Rick's pointing arm ends ABOVE the head (a long one-line arm), not at its crown
            top = max((hd.matrix_world @ Vector(c)).z for c in hd.bound_box); rm = top + float(os.environ.get('ABOVE', .12)) - O[ch + '_ap' + sd].matrix_world.translation.z
        ok = arm_line(ch, sd, a, b, fn, ramp=0, reach_min=rm)
        hand_card(ch, sd, a, b + 4, os.environ.get('POINTCARD', 'hand_point'))
    elif kind == 'push':
        tgt = O.get(arg)
        if not tgt: print('ACTPASS push: no target', arg); return
        sc.frame_set(a); sd = os.environ.get('SIDE') or nearest_side(ch, tgt.matrix_world.translation)
        # 2 f draw-back (hand toward the chest), then the straight arm in 2 f, held
        h = O.get(ch + '_h3' + sd); r = O[ch]
        if h:
            sc.frame_set(a); back = h.matrix_world.translation.lerp(r.matrix_world.translation + Vector((0, 0, .45)), .5)
            clear(h, a, a + 1); key_world(h, a, back); key_world(h, a + 1, back)
        def aim(f, s0):   # Rick #12: the push lands at CHEST height on the object's near face (not at its origin)
            bb = [tgt.matrix_world @ Vector(c) for c in tgt.bound_box]; z0, z1 = min(v.z for v in bb), max(v.z for v in bb)
            c = sum(bb, Vector()) / 8; return Vector((c.x, c.y, min(max(s0.z, z0), z1))) - s0
        sc.frame_set(a + 2); s0 = O[ch + '_ap' + sd].matrix_world.translation.copy(); dd = aim(a + 2, s0).length
        ok = arm_line(ch, sd, a + 2, b, aim, ramp=3, reach_min=min(dd, .9))   # palm reaches the surface (Rick: almost full arm length)
        hand_card(ch, sd, a + 2, b + 4, 'hand_open')
        lean_into(ch, a + 2, b, float(os.environ.get('PUSHLEAN', 10)), tgt.matrix_world.translation)
    elif kind == 'pull':
        tgt = O.get(arg)
        if not tgt: print('ACTPASS pull: no target', arg); return
        sc.frame_set(a); sd = os.environ.get('SIDE') or nearest_side(ch, tgt.matrix_world.translation)
        J = float(os.environ.get('JERK', .07)); EV = int(os.environ.get('EVERY', 8))
        def aimj(f, s0):
            bb = [tgt.matrix_world @ Vector(c) for c in tgt.bound_box]; z0, z1 = min(v.z for v in bb), max(v.z for v in bb)
            c = sum(bb, Vector()) / 8; d = Vector((c.x, c.y, min(max(s0.z, z0), z1))) - s0
            ph = (f - a) % EV
            return d, 1 - (J / .45) * (1.0 if ph in (2, 3) else .5 if ph in (1, 4) else 0.0)   # 2-f jerk back toward the body, eased edges
        ok = arm_line(ch, sd, a, b, aimj, ramp=3)
    elif kind == 'run':
        ln = O.get(ch + '_lean'); r = O[ch]
        if not ln or not cam: print('ACTPASS run: no _lean/camera', ch); return
        sc.frame_set(a); p0 = r.matrix_world.translation.copy(); sc.frame_set(b); p1 = r.matrix_world.translation.copy()
        right = cam.matrix_world.to_quaternion() @ Vector((1, 0, 0)); sgn = (1 if (p1 - p0).dot(right) >= 0 else -1) * lean_screen_sign(ch, a)   # head leads INTO the travel
        if not ln.animation_data: ln.animation_data_create()
        if not ln.animation_data.action: ln.animation_data.action = bpy.data.actions.new(ln.name + 'Action')
        fc = ln.animation_data.action.fcurves.find('rotation_euler', index=1) or ln.animation_data.action.fcurves.new('rotation_euler', index=1)
        base0, base1 = fc.evaluate(a - 1), fc.evaluate(b + 1); th = math.radians(float(os.environ.get('RUNLEAN', 26))) * sgn
        for k in [k for k in fc.keyframe_points if a - .5 <= k.co[0] <= b + .5][::-1]: fc.keyframe_points.remove(k)
        for f, v in ((a - 1, base0), (a + 3, base0 + th), (b - 3, base0 + th), (b + 1, base1)):
            kp = _kins(fc, f, v); kp.interpolation = 'BEZIER'
        fc.update(); ok = True
    elif kind == 'climb':
        tgt = O.get(arg); r = O[ch]
        if not tgt: print('ACTPASS climb: no target', arg); return
        sc.frame_set(a); bb = [tgt.matrix_world @ Vector(c) for c in tgt.bound_box]; top = max(v.z for v in bb); c = sum(bb, Vector()) / 8
        p0 = r.matrix_world.translation.copy(); dxy = Vector((c.x - p0.x, c.y - p0.y, 0))
        edge = p0 + dxy * max(0.0, 1 - (float(os.environ.get('EDGE', .35)) / max(dxy.length, .01)))   # near edge, where the hands go
        p1 = edge + dxy.normalized() * float(os.environ.get('CLIMBIN', .15)); p1.z = top
        ad = r.animation_data.action if r.animation_data and r.animation_data.action else None
        fcs = [ad.fcurves.find('location', index=i) if ad else None for i in range(3)]
        pm = r.parent.matrix_world if r.parent else None
        l0 = r.location.copy() if not all(fcs) else Vector([fc.evaluate(a) for fc in fcs]); l1 = (pm.inverted() @ p1) if pm else p1.copy()
        if not all(fcs):
            for i in range(3): r.keyframe_insert('location', index=i, frame=a)
            ad = r.animation_data.action; fcs = [ad.fcurves.find('location', index=i) for i in range(3)]
        for i, fc in enumerate(fcs):
            for k in [k for k in fc.keyframe_points if a - .5 <= k.co[0] <= b + 30.5][::-1]: fc.keyframe_points.remove(k)
            rise = l1[2] - l0[2]; mid = l0[i] if i < 2 else l0[2] + max(rise - float(os.environ.get('CLIMBCHEST', .55)), rise * .35)
            # Rick #22 f939-950: hauls up the near side with the CHEST at the top edge (legs hidden behind the object), then over the top;
            # the feet never stand on air (Dec 11: mid key at the full top height stood her on nothing behind the crate)
            for f, v in ((a, l0[i]), (a + int((b - a) * .6), mid if i == 2 else l0[i] + (l1[i] - l0[i]) * .25), (b, l1[i])):
                kp = _kins(fc, f, v); kp.interpolation = 'BEZIER'
            fc.update()
        ln = O.get(ch + '_lean')
        if ln:
            sc.frame_set(a); right = cam.matrix_world.to_quaternion() @ Vector((1, 0, 0)) if cam else Vector((1, 0, 0))
            sg = (1 if dxy.dot(right) >= 0 else -1) * lean_screen_sign(ch, a)
            if not ln.animation_data: ln.animation_data_create()
            if not ln.animation_data.action: ln.animation_data.action = bpy.data.actions.new(ln.name + 'Action')
            fr = ln.animation_data.action.fcurves.find('rotation_euler', index=1) or ln.animation_data.action.fcurves.new('rotation_euler', index=1)
            b0 = fr.evaluate(a - 1); th = math.radians(float(os.environ.get('CLIMBLEAN', 30))) * sg
            for k in [k for k in fr.keyframe_points if a - .5 <= k.co[0] <= b + .5][::-1]: fr.keyframe_points.remove(k)
            tt = math.radians(float(os.environ.get('CLIMBTOP', 55))) * sg   # Rick #22 f950-958: the lean keeps GROWING over the top edge (ends lying on it), never eases back
            for f, v in ((a - 1, b0), (a + int((b - a) * .6), b0 + th), (b, b0 + tt)):
                kp = _kins(fr, f, v); kp.interpolation = 'BEZIER'
            fr.update()
        hand_pt = Vector((edge.x, edge.y, top + .02))
        for sd in ('-1', '1'):   # both mittens on the top edge (beside each other) while he hauls himself up
            ok = arm_line(ch, sd, a, b, lambda f, s0, sd=sd: (hand_pt + (s0 - O[ch].matrix_world.translation) * Vector((.5, .5, 0))) - s0, ramp=2)
    elif kind == 'carry':
        prop = O.get(arg); r = O[ch]
        if not prop: print('ACTPASS carry: no prop', arg); return
        CZ = float(os.environ.get('CARRYZ', .62)); ok = True
        for f in range(a, b + 1):
            sc.frame_set(f); g = r.matrix_world.translation.copy()
            toc = ((cam.matrix_world.translation - g) * Vector((1, 1, 0))).normalized() if cam else Vector((0, -1, 0))
            wp = g + toc * float(os.environ.get('CARRYFWD', .14)) + Vector((0, 0, CZ))
            key_world(prop, f, wp)
        bbw = max(prop.dimensions.x, prop.dimensions.y) * .5
        for sd in ('-1', '1'):
            arm_line(ch, sd, a, b, lambda f, s0, sd=sd: (O[ch].matrix_world.translation + Vector((0, 0, CZ)) +
                     ((cam.matrix_world.to_quaternion() @ Vector((1, 0, 0))) if cam else Vector((1, 0, 0))) * (float(sd) * bbw)) - s0, ramp=2)
    elif kind == 'show':   # Rick #12 f385-391 'show phone' (snap, 2 f up): one straight arm lifts the prop to face height toward the lens
        prop = O.get(arg); r = O[ch]
        if not prop: print('ACTPASS show: no prop', arg); return
        sc.frame_set(a); right = (cam.matrix_world.to_quaternion() @ Vector((1, 0, 0))) if cam else Vector((1, 0, 0))
        sd = os.environ.get('SIDE') or '1'
        ap = O.get(ch + '_ap' + sd); sx = (1 if ap and (ap.matrix_world.translation - r.matrix_world.translation).dot(right) > 0 else -1)
        SZ = float(os.environ.get('SHOWZ', .95)); SF = float(os.environ.get('SHOWFWD', .30)); SO = float(os.environ.get('SHOWOUT', .22))
        def spot(f):
            g = O[ch].matrix_world.translation; toc = ((cam.matrix_world.translation - g) * Vector((1, 1, 0))).normalized() if cam else Vector((0, -1, 0))
            return g + toc * SF + right * (sx * SO) + Vector((0, 0, SZ))
        ok = arm_line(ch, sd, a, b, lambda f, s0: spot(f) - s0, ramp=2)
        hp = O.get(ch + '_h3' + sd)
        for f in range(a, b + 1):
            sc.frame_set(f); key_world(prop, f, (hp.matrix_world.translation if hp else spot(f)) + Vector((0, 0, prop.dimensions.z * .45)))
    elif kind == 'read':   # Rick #03 f938-1009: newspaper held UPRIGHT facing the lens, top edge just under the eyes (eyes read over it),
        # mittens on its side edges, body still; lowered in a 5 f tween (slides down + tilts ~15 deg). Owner v6 0:21: 'Rick would have them
        # hold the paper up to their face and read it'. arg = prop (a flat card: local x = width, y = height, +z = printed face).
        prop = O.get(arg); r = O[ch]; hd = O.get(ch + '_head')
        if not prop or not hd: print('ACTPASS read: no prop/head', arg); return
        from mathutils import Matrix, Quaternion
        ss = lambda u: 0.0 if u <= 0 else 1.0 if u >= 1 else u * u * (3 - 2 * u)
        RT = int(os.environ.get('READRAMP', 5)); TILT = math.radians(float(os.environ.get('READTILT', 8)))
        vs = [v.co for v in prop.data.vertices]; ph = (max(v.y for v in vs) - min(v.y for v in vs)) * prop.scale.y
        pw = (max(v.x for v in vs) - min(v.x for v in vs)) * prop.scale.x
        sc.frame_set(a - 1); M0 = prop.matrix_world.copy(); sc.frame_set(b + 1); M1 = prop.matrix_world.copy()
        def held(f):
            sc.frame_set(f); g = O[ch].matrix_world.translation
            fcd = next((o for o in O if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW') and not o.hide_render and o.type == 'MESH'), None)
            src_ = fcd or hd; hb = [src_.matrix_world @ Vector(c) for c in src_.bound_box]
            wd = max((v - hb[0]).length for v in hb if abs(v.z - hb[0].z) < 1e-4) if fcd else 0.4
            E_ = Vector((sum(v.x for v in hb) / 8, sum(v.y for v in hb) / 8, min(v.z for v in hb) + wd * float(os.environ.get('READEYE', .42))))   # eye line on the face card
            Cc = cam.matrix_world.translation
            rt = cam.matrix_world.to_quaternion() @ Vector((1, 0, 0)); rt.z = 0; rt.normalize()
            tc = (cam.matrix_world.translation - g); tc.z = 0; tc.normalize()
            up = (Vector((0, 0, 1)) * math.cos(TILT) - tc * math.sin(TILT)).normalized(); nz = rt.cross(up).normalized()
            pp = Vector((E_.x, E_.y, 0)) + tc * float(os.environ.get('READFWD', .16))          # paper plane point, in front of the face
            k_ = ((pp - Cc) * Vector((1, 1, 0))).length / max(((E_ - Cc) * Vector((1, 1, 0))).length, 1e-6)
            top = Cc + (E_ - Cc) * k_ - Vector((0, 0, float(os.environ.get('READUNDER', .02))))     # top edge ON the camera ray to the eyes
            c = Vector((top.x, top.y, top.z - ph / 2 * math.cos(TILT)))
            R = Matrix((rt, up, nz)).transposed(); return c, R, rt, up, tc
        def setm(f, loc, q, sc_):
            prop.matrix_world = Matrix.LocRotScale(loc, q, sc_)
            prop.keyframe_insert('location', frame=f); prop.keyframe_insert('rotation_euler', frame=f)
        sc0 = M0.to_scale(); setm(a - 1, M0.translation, M0.to_quaternion(), sc0)   # hold the table pose up to the span (no pre-drift)
        # Dec 11 (gate GRIP): a seated reader cannot reach a prop ~1 m away on a table, so when the span starts on the shot's first frame
        # the paper is PRE-POSED in the hands (Rick G134: held from the cut), and READEND=lap lowers it to the lap (Rick #03 f1005-1009:
        # slides down + tilts ~15 deg in 5 f) and keeps it there, in hand, to the shot end; READWITH objects (FX over the prop) follow it.
        shots_ = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots']); s0, s1 = shots_.get(ch.split('_')[0], (a, b))
        pre = a <= s0; lap = os.environ.get('READEND', 'lap') == 'lap'; e = s1 if lap else b
        def lapm(f):
            c, R, rt, up, tc = held(f); q = (Quaternion(rt, math.radians(float(os.environ.get('LAPTILT', 45)))) @ R.to_quaternion())
            return c - Vector((0, 0, float(os.environ.get('LAPDROP', .15)))) + tc * .04, q
        # smooth the held centre (a sit snap / face-card swap moved the paper 1 f; handsmooth then smoothed the hands off it: gate GRIP)
        raw = {f: held(f)[0] for f in range(a, e + 1)}; SG = int(os.environ.get('READSMOOTH', 3))
        sm_ = {f: sum((raw[g] for g in range(max(a, f - SG), min(e, f + SG) + 1)), Vector()) / (min(e, f + SG) - max(a, f - SG) + 1) for f in raw}
        held0 = held
        def held(f):
            c, R, rt, up, tc = held0(f); return (sm_.get(f, c), R, rt, up, tc)
        for f in range(a, e + 1):
            c, R, rt, up, tc = held(f); q = R.to_quaternion()
            if f < a + RT and not pre: u = ss((f - a + 1) / RT); loc = M0.translation.lerp(c, u); q = M0.to_quaternion().slerp(q, u)
            elif lap and f > b:
                lc, lq = lapm(f); u = ss((f - b) / RT); loc = c.lerp(lc, u); q = q.slerp(lq, u)
            elif not lap and f > b - RT: u = ss((b - f) / RT); loc = M1.translation.lerp(c, u); q = M1.to_quaternion().slerp(q, u)
            else: loc = c
            setm(f, loc, q, sc0)
        if not lap: sc.frame_set(b + 1); setm(b + 1, M1.translation, M1.to_quaternion(), sc0)
        else:
            setm(e + 1, M1.translation, M1.to_quaternion(), sc0)   # back on the table after the shot (off screen)
            for nm in [x for x in os.environ.get('READWITH', '').split(',') if x and O.get(x)]:
                fx = O[nm]; sc.frame_set(b); d0 = fx.matrix_world.translation - M1.translation
                for f in range(b, e + 1):
                    sc.frame_set(f); key_world(fx, f, prop.matrix_world.translation + d0 + Vector((0, 0, .05)))
        b_hand = e
        for sd in ('-1', '1'):   # mittens on the side edges, a touch below the middle (Rick #03 f1000)
            # hands reach the prop where it LIES first (RT f before the lift) and leave it only after it is down again (gate GRIP: the prop
            # moved 5 f before the hands got there)
            ok = arm_line(ch, sd, a if pre else a - RT, b_hand if lap else b + 2, lambda f, s0, sd=sd: (prop.matrix_world @ Vector((float(sd) * (pw / 2 / max(prop.scale.x, 1e-6) + .012), -0.08 / max(prop.scale.y, 1e-6), 0.01))) - s0, ramp=0 if pre else RT, exact=True)
    elif kind == 'stumble':
        ln = O.get(ch + '_lean'); sg = (1 if (arg or 'R').upper().startswith('R') else -1) * lean_screen_sign(ch, a)
        if not ln: print('ACTPASS stumble: no _lean', ch); return
        if not ln.animation_data: ln.animation_data_create()
        if not ln.animation_data.action: ln.animation_data.action = bpy.data.actions.new(ln.name + 'Action')
        fc = ln.animation_data.action.fcurves.find('rotation_euler', index=1) or ln.animation_data.action.fcurves.new('rotation_euler', index=1)
        base = fc.evaluate(a - 1); th = math.radians(float(os.environ.get('TILT', 32))) * sg
        for k in [k for k in fc.keyframe_points if a - .5 <= k.co[0] <= b + .5][::-1]: fc.keyframe_points.remove(k)
        for f, v in ((a - 1, base), (a + 6, base + th), (b - 3, base + th * .85), (b, base)):   # tip in ~6 f, hold, recover in 3 f
            kp = _kins(fc, f, v); kp.interpolation = 'BEZIER'
        fc.update()
        # one leg kicked: show a stride drawing (walk card) over the tilt if the character has one, standing legs hidden
        st = O.get(ch + '_body_blegs'); wk = sorted([o for o in O if o.name.startswith(ch + '_body_blegswk') and not o.name.endswith('_SHW')], key=lambda o: o.name)
        if st and wk:
            stride = next((o for o in wk if o.name.endswith('2')), wk[0])
            for o, on in ((stride, True), (st, False)):
                for tw in ('', '_SHW'):
                    oo = O.get(o.name + tw)
                    if not oo: continue
                    if not oo.animation_data: oo.animation_data_create()
                    if not oo.animation_data.action: oo.animation_data.action = bpy.data.actions.new(oo.name + 'Action')
                    hf = oo.animation_data.action.fcurves.find('hide_render') or oo.animation_data.action.fcurves.new('hide_render')
                    before, after = hf.evaluate(a + 1), hf.evaluate(b - 2)
                    for t, v in ((a + 2, 0.0 if on else 1.0), (b - 2, after if on else before)):
                        kp = _kins(hf, t, v); kp.interpolation = 'CONSTANT'
                    hf.update()
        elif st and os.environ.get('STRIDECARD', '1') != '0':   # no walk cards in this blend: draw a stride legs card (mkpose 'stride') from the own blegs
            import subprocess, tempfile, re as _re
            tmp = tempfile.mkdtemp(prefix='actstride_'); img = next((n.image for sl in st.material_slots for n in sl.material.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)
            if img:
                src = os.path.join(tmp, 'blegs.png'); i2 = img.copy(); i2.filepath_raw = src; i2.file_format = 'PNG'; i2.save()
                dst = os.path.join(tmp, 'stride.png')
                out = subprocess.run([os.environ.get('PY', 'python3'), os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mkpose.py'), src, dst, 'stride',
                                      str(-float(os.environ.get('TILT', 32)) * (1 if sg > 0 else -1) * int(os.environ.get('CARDMIR', -1)))], capture_output=True, text=True).stdout
                im = bpy.data.images.load(dst); im.pack()
                for tw in ('', '_SHW'):
                    Lg = O.get(ch + '_body_blegs' + tw)
                    if not Lg: continue
                    P = Lg.copy(); P.data = Lg.data; P.animation_data_clear(); P.name = ch + '_body_bstride' + tw
                    for c in Lg.users_collection: c.objects.link(P)
                    for sl in P.material_slots:
                        mt = sl.material.copy(); sl.link = 'OBJECT'; sl.material = mt
                        for n in mt.node_tree.nodes:
                            if n.type == 'TEX_IMAGE': n.image = im
                    for o, seq in ((P, ((a - 1, 1.0), (a + 2, 0.0), (b - 2, 1.0))), (Lg, ())):
                        if not o.animation_data: o.animation_data_create()
                        if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
                        hf = o.animation_data.action.fcurves.find('hide_render') or o.animation_data.action.fcurves.new('hide_render')
                        if o is Lg: v0, v1 = hf.evaluate(a + 1), hf.evaluate(b - 2); seq = ((a + 2, 1.0), (b - 2, v1)); _kins(hf, a + 1, v0).interpolation = 'CONSTANT'
                        for t, v in seq: _kins(hf, t, v).interpolation = 'CONSTANT'
                        hf.update()
                    P.hide_render = True
        ok = True
    else:
        print('ACTPASS unknown kind', kind); return
    print('ACTPASS %s %s %d-%d %s %s' % (ch, kind, a, b, arg or '', 'OK' if ok else 'FAILED (rig parts missing)'))

if os.environ.get('ACTPASS', '1') != '0':
    req = os.environ.get('ACTS') or sc.get('acts', '')
    for item in [x for x in req.split(',') if x.strip()]:
        p = item.strip().split(':'); a, b = map(int, p[2].split('-'))
        act(p[0], p[1], a, b, p[3] if len(p) > 3 else None)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ACTPASS_OK', OUT)
