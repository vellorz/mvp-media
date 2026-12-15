# seatlegs (motion thread, Dec 10): seated legs in 3D like Rick (#02 48.2 bench, #24 19.9 chair, #13 56.8 couch). Rick's sitter: torso
# bottom ON the seat, thin legs from the torso bottom run FORWARD over the seat edge (thighs toward the lens, foreshortened), knees at
# the seat front, shins straight down to the floor, small feet forward. Our sit cards (sit2, mksit2) draw the legs flat hanging down the
# sofa front. This pass (after sitfix) cuts the legs off each S12 sit card (rows below its hem -> transparent, per-character material
# copy) and adds two flat-ink curve tubes parented to the sit card, shown only while the sit card shows (hide_render keys copied).
#   blender -b X.blend -P seatlegs.py -- OUT.blend    env SEATLEGS=0 off, CHARS (S12_grandma,S12_mum,S12_dad), HIPX .06, HIPUP .03,
#   THIGH .18, KNEEX -.03, FEETIN -.06, YAW 0, FOOT .07, LEGR .011 (bean leg tube 22 px), FLOORZ (auto: sofa mesh min z)
#   SITDIR=<bodycards dir> (e.g. bodycards16b): first swap each sit card's image to <kind>_btop.png from there (bean torso; the
#   legs are drawn by this pass, so the sit card only needs the torso). Kind = the character's own body/btop/blegs texture name.
# v1 (Dec 10): Rick #02 = near-frontal camera, thin shins straight down from the seat front, knees together. A 35 deg sideways
# yaw read as legs swinging off the sofa; sit2's knees-bowed-out was a misread.
# v3 (Dec 11, owner 05:33Z 'weird kneecap'): Rick #02 48.2 legs leave near the bottom CENTRE (HIPX .018), bow out into a SOFT knee just
# below the hem (KNEEX .045 out, KNEEDROP .035 down; AUTO bezier = rounded, no joint blob), long shins straight down. v6 yaw 30 = sideways
# hook (the 'kneecap'); v8 = sticks with no knee. Chair seats (Rick #24) spread the knees: KNEEX .08+.
import bpy, sys, os, numpy as np
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene
E = lambda k, d: float(os.environ.get(k, d))
HIPX = E('HIPX', .018); HIPUP = E('HIPUP', .03); THIGH = E('THIGH', .18); FOOT = E('FOOT', .07); LEGR = E('LEGR', .009)
def hem_row(px, w_, h_):
    a = px.reshape(h_, w_, 4)[::-1, :, 3] > 0.16; w = a.sum(1); top = int(np.argmax(w > 0)); mx = w.max()
    return next(r for r in range(top + int(0.2 * (h_ - top)), h_) if w[r] < 0.4 * mx)
if os.environ.get('SEATLEGS', '1') != '0':
    P = []
    for ob in [O['N_sofa']] + list(O['N_sofa'].children_recursive):
        if ob.type == 'MESH': P += [tuple(ob.matrix_world @ v.co) for v in ob.data.vertices]
    P = np.array(P); FLOOR = E('FLOORZ', P[:, 2].min())
    mat = bpy.data.materials.new('seatleg_ink'); mat.use_nodes = True; nt = mat.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (0.004, 0.004, 0.009, 1)
    nt.links.new(em.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs[0])
    for ch in os.environ.get('CHARS', 'S12_grandma,S12_mum,S12_dad').split(','):
        b = O.get(ch + '_bodysit')
        if not b: continue
        fcb = next(f for f in b.animation_data.action.fcurves if f.data_path == 'hide_render')
        f_sit = min(int(k.co[0]) for k in fcb.keyframe_points if k.co[0] > 0 and k.co[1] == 0) + 6
        # 1) torso-only sit card: rows below the hem cleared, on a per-character material copy (the twin shares the mesh/material slot)
        SITDIR = os.environ.get('SITDIR')
        if SITDIR:
            import re
            kind = None
            for o in O:
                if not o.name.startswith(ch + '_') or o.type != 'MESH' or 'bodysit' in o.name: continue
                for s_ in o.material_slots:
                    if not (s_.material and s_.material.use_nodes): continue
                    for n in s_.material.node_tree.nodes:
                        if n.type == 'TEX_IMAGE' and n.image:
                            m_ = re.match(r'(.+?)_(btop|body|blegs)', os.path.basename(n.image.filepath or n.image.name)); kind = kind or (m_ and m_.group(1))
            fp = os.path.join(SITDIR, f'{kind}_btop.png')
            if kind and os.path.exists(fp):
                bim = bpy.data.images.load(fp); bim.pack()
                for tw in ('', '_SHW'):
                    bo = O.get(ch + '_bodysit' + tw)
                    for s_ in (bo.material_slots if bo else []):
                        for n in s_.material.node_tree.nodes:
                            if n.type == 'TEX_IMAGE': n.image = bim
                print('SEATLEGS sit card <-', fp)
        tex = next(nd for s in b.material_slots for nd in s.material.node_tree.nodes if nd.type == 'TEX_IMAGE'); im = tex.image
        w_, h_ = im.size; px = np.array(im.pixels[:]); hr = hem_row(px, w_, h_)
        a = px.reshape(h_, w_, 4).copy(); cut = h_ - 1 - (hr + 4)          # pixel rows are bottom-up
        a[:max(cut, 0), :, 3] = 0.0
        nim = bpy.data.images.new(f'{ch}_bodysit_torso', w_, h_, alpha=True); nim.pixels = a.ravel().tolist(); nim.pack()
        for tw in ('', '_SHW'):
            bo = O.get(ch + '_bodysit' + tw)
            if not bo: continue
            for s in bo.material_slots:
                m = s.material.copy(); s.link = 'OBJECT'; s.material = m
                for nd in m.node_tree.nodes:
                    if nd.type == 'TEX_IMAGE' and nd.image == im: nd.image = nim
        # 2) tube legs at the seated frame, parented to the sit card
        # 2a) SETBACK: Rick #02 sits ON the seat, set back from the front edge (the seat's front face shows below the body). Shift the
        # root's x/y keys from the sit swap on, away from the camera; the move happens on the card-swap frame (CONSTANT before it).
        SETBACK = E('SETBACK', .16)
        if SETBACK:
            sc.frame_set(f_sit); r0 = O[ch]
            cam0 = O['cam_S12'].matrix_world.translation; bk = r0.matrix_world.translation - cam0; bk.z = 0; bk.normalize()
            seen_ = set(); fs = f_sit - 6
            for tw in ('', '_SHW'):
                r = O.get(ch + tw)
                if not r: continue
                ad = r.animation_data; act = ad.action if ad else None
                if act is None or act.name in seen_: continue
                seen_.add(act.name)
                for fc in act.fcurves:
                    if fc.data_path != 'location' or fc.array_index > 1: continue
                    if not any(abs(k.co[0] - fs) < .5 for k in fc.keyframe_points):
                        _kins(fc, fs, fc.evaluate(fs))
                    for k in fc.keyframe_points:
                        if k.co[0] < fs - .5 and k.co[0] >= fs - 1.5: pass
                        if k.co[0] >= fs - .5:
                            dv = bk[fc.array_index] * SETBACK; k.co[1] += dv; k.handle_left[1] += dv; k.handle_right[1] += dv
                    prev = [k for k in fc.keyframe_points if k.co[0] < fs - .5]
                    if prev: max(prev, key=lambda k: k.co[0]).interpolation = 'CONSTANT'
            bpy.context.view_layer.update()
            # lift onto the cushion surface at the set-back spot (cushions rise behind the front edge): ray down onto N_sofa
            sc.frame_set(f_sit); dg = bpy.context.evaluated_depsgraph_get()
            p0 = sum((O[ch + '_bodysit'].matrix_world @ Vector(c) for c in O[ch + '_bodysit'].bound_box), Vector()) / 8
            org = Vector((p0.x, p0.y, 3.0)); zs = None
            # the sofa mesh is hidden in the viewport (scene.ray_cast skips it): cast in each sofa mesh's local space
            # seat = highest prop surface under the body (any N_* mesh, so chairs/armchairs work too, e.g. S12 mum); hidden meshes
            # need a local-space Object.ray_cast. If the set-back spot misses, step back toward the front edge.
            hits_ = []; SEATS = [o for o in O if o.type == 'MESH' and o.name.startswith('N_')]
            for stp in (0.0, .04, .08, .12, .16, .24):
                q = p0 - bk * stp if SETBACK else p0
                for so in SEATS:
                    mi = so.matrix_world.inverted(); lo = mi @ Vector((q.x, q.y, p0.z + .2)); ld = (mi.to_3x3() @ Vector((0, 0, -1))).normalized()
                    ok, loc, nrm, idx = so.ray_cast(lo, ld)
                    if ok:
                        zw = (so.matrix_world @ loc).z
                        if zw > .2 and (zs is None or zw > zs): zs = zw; hits_ = [so.name, stp]
                if zs is not None: break
            if zs is None and O.get('N_sofa'):
                # sitter placed past the sofa end (S12 mum at x 601.20, sofa x 598.65-600.95): slide her along the sofa onto its end seat
                Sb = [so.matrix_world @ Vector(c) for so in [O['N_sofa']] + list(O['N_sofa'].children_recursive) if so.type == 'MESH' for c in so.bound_box]
                lox, hix = min(v.x for v in Sb) + E('ENDPAD', .28), max(v.x for v in Sb) - E('ENDPAD', .28)
                dx = min(max(p0.x, lox), hix) - p0.x
                if abs(dx) > 1e-4:
                    for tw in ('', '_SHW'):
                        r = O.get(ch + tw); act = r.animation_data.action if r and r.animation_data else None
                        if r is None or (act is not None and ('x' + act.name) in seen_): continue
                        if act is not None: seen_.add('x' + act.name)
                        fx = [fc for fc in (act.fcurves if act else []) if fc.data_path == 'location' and fc.array_index == 0]
                        for fc in fx:
                            for k in fc.keyframe_points:   # whole path (owner v4: mum popped 0.53 m sideways at the sit): she walks to the seat
                                if k.co[0] >= fs - .5 or os.environ.get('SLIDEALL', '1') != '0': k.co[1] += dx; k.handle_left[1] += dx; k.handle_right[1] += dx
                        if not fx: r.location.x += dx
                    bpy.context.view_layer.update(); sc.frame_set(f_sit); p0 = p0 + Vector((dx, 0, 0))
                    for so in SEATS:
                        mi = so.matrix_world.inverted(); lo = mi @ Vector((p0.x, p0.y, p0.z + .2)); ld = (mi.to_3x3() @ Vector((0, 0, -1))).normalized()
                        ok, loc, nrm, idx = so.ray_cast(lo, ld)
                        if ok:
                            zw = (so.matrix_world @ loc).z
                            if zw > .2 and (zs is None or zw > zs): zs = zw; hits_ = [so.name, 'slid %.2f' % dx]
            bb0 = [O[ch + '_bodysit'].matrix_world @ Vector(c) for c in O[ch + '_bodysit'].bound_box]
            z0_, z1_ = min(v.z for v in bb0), max(v.z for v in bb0)
            lift = 0.0
            if zs is not None:
                im_ = next(nd for s_ in O[ch + '_bodysit'].material_slots for nd in s_.material.node_tree.nodes if nd.type == 'TEX_IMAGE').image
                hr_ = hem_row(np.array(im_.pixels[:]), *im_.size)
                hzc = z1_ - (hr_ / im_.size[1]) * (z1_ - z0_)
                lift = zs - hzc + E('SINK', -.01)
                for tw in ('', '_SHW'):
                    r = O.get(ch + tw)
                    if not r: continue
                    ad = r.animation_data; act = ad.action if ad else None
                    fz = [fc for fc in (act.fcurves if act else []) if fc.data_path == 'location' and fc.array_index == 2]
                    if act is not None and ('z' + act.name) in seen_: continue
                    if act is not None: seen_.add('z' + act.name)
                    if fz:
                        fc = fz[0]
                        if not any(abs(k.co[0] - fs) < .5 for k in fc.keyframe_points): _kins(fc, fs, fc.evaluate(fs))
                        for k in fc.keyframe_points:
                            if k.co[0] >= fs - .5: k.co[1] += lift; k.handle_left[1] += lift; k.handle_right[1] += lift
                        prev = [k for k in fc.keyframe_points if k.co[0] < fs - .5]
                        if prev: max(prev, key=lambda k: k.co[0]).interpolation = 'CONSTANT'
                    else:
                        fc = (act or bpy.data.actions.new(ch + '_seatz')).fcurves.new('location', index=2) if act else None
                        if fc is None:
                            r.animation_data_create(); r.animation_data.action = bpy.data.actions.new(ch + '_seatz'); act = r.animation_data.action
                            fc = act.fcurves.new('location', index=2)
                        z_ = r.location.z
                        k1 = _kins(fc, fs - 1, z_); k2 = _kins(fc, fs, z_ + lift)
                        for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
                bpy.context.view_layer.update()
            # SNAPSIT (default on; owner v4 + clipgate AIR/sink, Dec 10): the old sit drop left a 5-frame settle wobble (z +.005/-.002/.007)
            # after the card swap, so the hem dipped INTO the cushion and bounced. Rick snaps the seated pose: the root holds its settled
            # f_sit position (x, y, z) from the swap frame on, constant.
            if os.environ.get('SNAPSIT', '1') != '0':
                import json as _j2
                F2s = _j2.loads(sc['shots'])['S12'][1]; seen2 = set()
                for tw in ('', '_SHW'):
                    r = O.get(ch + tw); act = r.animation_data.action if r and r.animation_data else None
                    if not act or act.name in seen2: continue
                    seen2.add(act.name)
                    for fc in [f for f in act.fcurves if f.data_path == 'location']:
                        v = fc.evaluate(f_sit)
                        for k in [k for k in fc.keyframe_points if fs - .5 <= k.co[0] <= F2s + .5][::-1]: fc.keyframe_points.remove(k)
                        kk = _kins(fc, fs, v); kk.interpolation = 'CONSTANT'
                        prev = [k for k in fc.keyframe_points if k.co[0] < fs - .5]
                        if prev: max(prev, key=lambda k: k.co[0]).interpolation = 'CONSTANT'
                        fc.update()
                bpy.context.view_layer.update()
            print('SEATLEGS', ch, 'setback %.2f seat surface %s lift %.3f' % (SETBACK, None if zs is None else round(zs, 3), lift), hits_[:4])
        sc.frame_set(f_sit)
        bb = [b.matrix_world @ Vector(c) for c in b.bound_box]; z0 = min(v.z for v in bb); z1 = max(v.z for v in bb)
        hz = z1 - (hr / h_) * (z1 - z0); ctr = sum(bb, Vector()) / 8
        cam = O['cam_S12'].matrix_world.translation; fwd = cam - ctr; fwd.z = 0; fwd.normalize()
        side = Vector((0, 0, 1)).cross(fwd).normalized()
        # legs aim 3/4 to one side (Rick #24/#13: a seated body's legs read from a low camera only when they angle across the frame)
        from mathutils import Matrix
        import math
        # Dec 11 v6 review (S12 f839): yawing each sitter toward the frame centre CROSSED dad's and mum's legs into an X between them
        # once the camera pushed in; legs now angle AWAY from the centre (YAWOUT=1, default), so neighbours splay apart.
        yaw = E('YAW', 0) * (1 if (ctr - cam).dot(side) > 0 else -1) * (-1 if os.environ.get('YAWOUT', '1') == '1' else 1)
        lf = (Matrix.Rotation(math.radians(yaw), 3, 'Z') @ fwd).normalized(); ls = Vector((0, 0, 1)).cross(lf).normalized()
        for s in (-1, 1):
            hip = Vector((ctr.x, ctr.y, hz + HIPUP)) + side * (s * HIPX) + fwd * 0.004
            knee = hip + lf * (E('SETBACK', .16) + E('OVER', .05)) + ls * (s * E('KNEEX', .045)); knee.z = hz + LEGR + .01 - E('KNEEDROP', .035)   # thighs LIE on the cushion to a knee just past the front edge, then the shin drops (real sitting geometry)
            # v3b (faces thread read, Rick #02): legs are NOT mirror twins: per character one shin angles in/out by +-6-10 deg and one
            # foot sits a little ahead (stable hash of the name, ASYM=0 off)
            import zlib
            hs = zlib.crc32(ch.encode()); rnd = lambda k: ((hs >> (k * 7)) % 1000) / 999.0
            shin = max(knee.z - FLOOR, .05); lead = 1 if (hs & 1) else -1
            ang = (6 + 4 * rnd(1 + (s > 0))) * (1 if rnd(3 + (s > 0)) > .45 else -1) if os.environ.get('ASYM', '1') != '0' else 0.0
            foot = knee + lf * (0.03 + (E('LEADF', .05) if s == lead and os.environ.get('ASYM', '1') != '0' else 0.0)) \
                   - ls * (s * E('FEETIN', 0.0)) + ls * (s * math.tan(math.radians(ang)) * shin); foot.z = FLOOR + LEGR   # shins hang down, each its own angle
            toe = foot + lf * FOOT + ls * (s * 0.01)
            cu = bpy.data.curves.new(f'{ch}_seatleg{s}', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = LEGR; cu.bevel_resolution = 4; cu.use_fill_caps = True
            # noodle leg (guide l.1426: curved limbs, no fixed knee): bezier, AUTO handles at hip/knee, VECTOR at the heel/toe
            sp = cu.splines.new('BEZIER'); pts = [hip, knee, foot, toe]; sp.bezier_points.add(len(pts) - 1)
            for i, (bp, v) in enumerate(zip(sp.bezier_points, pts)):
                bp.co = v
                bp.handle_left_type = bp.handle_right_type = ('AUTO' if (i < 2 and os.environ.get('NOODLE', '1') != '0') else 'VECTOR')
            cu.resolution_u = 8
            # v3b: Rick's small forward FOOT OVAL on the floor (faces thread: ~0.22 HW long, not a stick tip); FOOTOVAL=0 off
            fm = None
            if os.environ.get('FOOTOVAL', '1') != '0':
                import bmesh
                from mathutils import Matrix as _M
                bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=1.0)
                FL = E('FOOTL', .085); M_ = _M.Translation(foot + lf * (FL * .35) + Vector((0, 0, E('FOOTH', .016) - LEGR))) @ \
                     _M((lf.to_4d(), ls.to_4d(), Vector((0, 0, 1, 0)), Vector((0, 0, 0, 1)))).transposed() @ _M.Diagonal((FL / 2, E('FOOTW', .022), E('FOOTH', .016), 1))
                bmesh.ops.transform(bm, matrix=M_, verts=bm.verts); fm = bpy.data.meshes.new(f'{ch}_seatfoot{s}'); bm.to_mesh(fm); bm.free()
            for tw in ('', '_SHW'):
                par = O.get(ch + '_bodysit' + tw)
                if not par: continue
                if fm:
                    fo = bpy.data.objects.new(f'{ch}_seatfoot{s}{tw}', fm); fo.data.materials.append(mat) if not fm.materials else None
                    for c in par.users_collection: c.objects.link(fo)
                    fo.cycles.use_motion_blur = False
                    fo.parent = par; fo.matrix_parent_inverse = b.matrix_world.inverted()
                    for a_ in ('visible_camera', 'visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter'):
                        setattr(fo, a_, getattr(par, a_))
                    fo.animation_data_create(); fo.animation_data.action = par.animation_data.action
                ob = bpy.data.objects.new(f'{ch}_seatleg{s}{tw}', cu); ob.data.materials.append(mat)
                ob.cycles.use_motion_blur = False   # Reykjavik TUBENOMB: moving ink tubes smeared pale under motion blur
                for c in par.users_collection: c.objects.link(ob)
                # the _SHW twin is a shadow-only copy placed elsewhere: the leg rides it with the MAIN card's inverse (same offset as
                # the twin) and copies its ray visibility (camera off) - otherwise it draws a 3rd camera-visible leg line
                ob.parent = par; ob.matrix_parent_inverse = b.matrix_world.inverted()
                for a_ in ('visible_camera', 'visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter'):
                    setattr(ob, a_, getattr(par, a_))
                ob.animation_data_create(); ob.animation_data.action = par.animation_data.action   # same hide_render keys as the sit card
        # 3) LAPHANDS (default on): Rick #02 rests both mittens in the lap: h3 targets keyed per frame at the lap from the sit frame
        if os.environ.get('LAPHANDS', '1') != '0':
            import json as _j
            F2_ = _j.loads(sc['shots'])['S12'][1]
            for sd in ('-1', '1'):
                h = O.get(ch + '_h3' + sd)
                if not h: continue
                sh0 = O.get(ch + '_ap' + sd)
                acts = set()
                for nm in ('_h3', '_b3', '_b3b'):
                    bo = O.get(ch + nm + sd)
                    if bo and bo.animation_data and bo.animation_data.action and bo.animation_data.action.name not in acts:
                        acts.add(bo.animation_data.action.name)
                        for fc in bo.animation_data.action.fcurves:
                            if fc.data_path == 'location':
                                for k in [k for k in fc.keyframe_points if k.co[0] >= f_sit - 6][::-1]: fc.keyframe_points.remove(k)
                for f in range(f_sit - 6, F2_ + 1):   # from the SWAP frame (owner v4: hands sat inside the sofa for 6 f, then snapped)
                    sc.frame_set(f)
                    bb_ = [b.matrix_world @ Vector(c) for c in b.bound_box]; z0b = min(v.z for v in bb_); z1b = max(v.z for v in bb_)
                    c_ = sum(bb_, Vector()) / 8; hzf = z1b - (hr / h_) * (z1b - z0b)
                    # mittens CLASPED at the lap centre (Rick #02 full res), arms as short lines down the torso sides (no X across the body)
                    lap = Vector((c_.x, c_.y, hzf + E('LAPUP', .02))) + fwd * .10 + side * (float(sd) * E('LAPX', .02))
                    shp = sh0.matrix_world.translation
                    for nm, t_ in (('_h3', 1.0), ('_b3', .45), ('_b3b', .80)):
                        bo = O.get(ch + nm + sd)
                        if not bo: continue
                        if t_ == 1.0: wp = lap
                        elif os.environ.get('ARMOUTLINE', '1') == '1':   # Dec 11 (body thread, Rick #02 vs v6 f840): arms read as SUSPENDERS
                            # when they run straight down inset from the edge. Rick: upper arm ON the bean outline (mid at 0.98 half-width,
                            # 55 % down), elbow at the bottom corner (0.85, ~82 %), only the forearm turns in to the clasped mittens.
                            off = (shp - c_).dot(side); sg = 1 if off >= 0 else -1; HWd = max(abs(off) / E('SHX', .45), .05)   # shoulders (ap) sit at ~0.45 half-width on the bean card
                            u, vv = ((E('ARMU', .98), .55) if t_ < .7 else (E('ELBU', .85), .82))
                            zz = z1b - vv * (z1b - hzf)
                            wp = Vector((c_.x, c_.y, zz)) + side * (sg * u * HWd) + fwd * (.10 * t_)
                        else:   # old: down the side: keep the shoulder's x, drop toward the lap height, then curl in to the mitten
                            zz = shp.z + (lap.z - shp.z) * t_; wp = Vector((shp.x, shp.y, zz)) + fwd * (.10 * t_)
                            if t_ > .7: wp = wp.lerp(lap, .35)
                        bo.location = (bo.parent.matrix_world @ bo.matrix_parent_inverse).inverted() @ wp
                        bo.keyframe_insert('location', frame=f)
        print('SEATLEGS', ch, 'sit frame', f_sit, 'hem row', hr, 'hip z %.3f floor %.3f' % (hz, FLOOR))
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SEATLEGS_OK', OUT)
