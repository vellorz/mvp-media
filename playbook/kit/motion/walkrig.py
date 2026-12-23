# walkrig (copied to mockrun/motion by track M Dec 20 with the Rick cadence lock; original rvk7src) (motion thread, Dec 15; owner v8 review: "the walk is horrible", copy Rick exactly). Replaces the drawn walk-leg CARDS during
# walks with Rick's construction, measured frame by frame (handoff/2026-12-15_walk/trace_*.md + census.md, Reykjavik
# handoff/2026-12-15_swarm/WALK_SPEC.md; 8 measurers agree):
#   * on ONES (every frame a new leg pose); step P = 10 f normal (12 unhurried, 8 brisk), cycle 2P; root travels at CONSTANT speed
#   * legs = thin ink noodle lines ~1.1-1.2 HW long (radius LEGR = .03 HW), no knee corner: a quadratic curve through an IK knee that
#     bends FORWARD; stance leg near straight, swing leg folds 60-100 deg and kicks the foot up behind (#07 f647-657 key table)
#   * feet = short bars ~.25 HW pointing along the walk, toe hangs down in the swing, heel lands first; planted foot LOCKED to the ground
#   * swing foot lands .45 L ahead of the hip; far leg drawn grey (~45 % ink, #12/#24)
#   * head/body bob: fast drop over 3 f after contact, slow rise for the rest of the step, BOB HW p-p by gait (Rick .06-.41, median ~.2)
#   * body and face turned 3/4 toward the travel (face @L2/@R2 twins; turnpass then shows btop_qL/qR) - FACE=0 off
# Walk windows = frames where the character's walk cards (blegswk*) are shown (walkcad). Cards and their _SHW twins are hidden there.
# Run AFTER walkcad (and feetlock), INSTEAD of walkbob (WALKBOB=0 in the chain), before turnpass/eyeline.
#   blender -b X.blend -P walkrig.py -- OUT.blend   env WALKRIG=0 off, SHOTS, CHARS, P (by gait st:12,nm:10,br:8), BOB (st:.12,nm:.18,br:.22),
#   LIFT (st:.45,nm:.7,br:1.0 x Rick's brisk foot-lift table), LEGL (1.15 HW), LEGR (.03 HW), FOOTL (.25 HW), FARGREY (.45), FACE (1)
import bpy, sys, os, re, json, math, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from linklike import link_like
from mathutils import Vector
def _kins(fc, f, v, options=None):   # Blender 4.2: keyframe_points.insert can return None -> add the key by hand (Reykjavik smoke test Dec 15)
    kp = getattr(fc.keyframe_points, 'insert')(f, v, options=options) if options else getattr(fc.keyframe_points, 'insert')(f, v)
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v); kp.handle_left = (f - .5, v); kp.handle_right = (f + .5, v)
    return kp
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene; E = os.environ.get
ONLY = set(filter(None, E('SHOTS', '').split(','))); CHS = set(filter(None, E('CHARS', '').split(',')))
def _lin(fc, f, v):   # Blender 4.2: keyframe_points.insert can return None (Reykjavik smoke test) -> fall back to add()
    kp = _kins(fc, f, v, options={'REPLACE'})
    if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]; kp.co = (f, v)
    kp.interpolation = 'LINEAR'; return kp
def kv(s): return {k: float(v) for k, v in (x.split(':') for x in s.split(','))}
PER = kv(E('P', 'st:12,nm:10,br:8')); BOBA = kv(E('BOB', 'st:.12,nm:.18,br:.22')); LIFT = kv(E('LIFT', 'st:.45,nm:.7,br:1.0'))
# LEGL Dec 20: legs 1.25 HW (rule 336 1.20-1.30; track C measured ours 1.09 = 12 % short)
AUTOWALK = E('AUTOWALK', '1') != '0'; AUTOV = float(E('AUTOV', .004))
STAIRS = E('STAIRS', '1') != '0'; STEPMAX = float(E('STEPMAX', .5))   # max riser per step, HW (~.22 m)
# Rick #24: legs and arms both .062 HW thick (stroke = outline), so LEGR (radius) .031; both legs the same ink (FARGREY 0)
LEGL = float(E('LEGL', 1.25)); LEGR = float(E('LEGR', .031)); FOOTL = float(E('FOOTL', .25)); FARGREY = float(E('FARGREY', 0.0))
# VARIATION (owner Dec 15: no fixed pattern, natural like Rick): every walk gets its own profile from (a) a per-character+span seed,
# (b) build (body width vs head, kids), (c) MOOD env "S11_postman:hurry,S04_sailor:tired" (hurry/tired/sneaky/proud/happy/sad), and
# (d) step-to-step jitter (landing distance, lift, bob). Ranges are INFERRED until the capture thread's measured Rick distributions land;
# PROFILE env "ch:stride=1.1:bob=.8" overrides any field.
MOODS = {'hurry': dict(stride=1.1, bob=1.2, lift=1.3, kick=1.1, slow=-2), 'tired': dict(stride=.85, bob=.6, lift=.5, kick=.7, slow=2),
         'sneaky': dict(stride=.9, bob=.4, lift=1.25, kick=.8, crouch=.12), 'proud': dict(stride=1.05, bob=.8, lift=.9, kick=1.0),
         'happy': dict(stride=1.0, bob=1.4, lift=1.15, kick=1.1), 'sad': dict(stride=.85, bob=.5, lift=.6, kick=.7, slow=2)}
MOOD = dict(x.split(':', 1) for x in E('MOOD', '').split(',') if ':' in x)
POVR = {}
for x in filter(None, E('PROFILE', '').split(',')):
    k, *kv_ = x.split(':'); POVR[k] = {a: float(b) for a, b in (y.split('=') for y in kv_)}
def profile(ch, w0, HW, bl):
    rnd = __import__('random').Random(zlib.crc32(('%s:%d' % (ch, w0)).encode()))
    u = lambda: rnd.uniform(-1, 1)
    bobhw = min(.45, max(.06, math.exp(rnd.gauss(math.log(.27), .4))))   # Rick bob p-p: swarm .06-.41 (median ~.2), capture thread #24 ~.45, Codex #10 .05-.13
    pr = dict(stride=1 + .10 * u(), bob=1.0, bobhw=bobhw, inc=math.radians(4 + 2 * u()), incosc=math.radians(4 + 2 * u()), lift=1 + .20 * u(), kick=1 + .12 * u(), lead=.45 + .05 * u(), slow=0, crouch=0.0,
              jit_land=.05 + .03 * rnd.random(), jit_lift=.12 + .08 * rnd.random(), jit_bob=.12 + .08 * rnd.random(), rnd=rnd)
    k = ch.split('_', 1)[1]
    wide = (bl.dimensions.x / HW) if bl else 1.0
    if wide > 1.25: pr['stride'] *= .9; pr['bob'] *= 1.2; pr['lift'] *= .8          # heavy build: shorter steps, more body bounce
    if re.search(r'(boy|girl|kid|child)', k): pr['slow'] -= 2; pr['bob'] *= 1.2; pr['lift'] *= 1.15
    m = MOODS.get(MOOD.get(ch, MOOD.get(k, '')), {})
    for f_, v in m.items(): pr[f_] = pr[f_] + v if f_ in ('slow', 'crouch') else pr[f_] * v
    pr.update(POVR.get(ch, POVR.get(k, {})))
    return pr
# Rick #07 f647-657 (WALK_SPEC sec.2): swing foot relative to the hip along the walk (L) and its height (L), u = 0..1 over the swing
XT = [-.60, -.60, -.55, -.45, -.30, .00, .20, .40, .50, .45, .45]
HT = [.15, .30, .47, .60, .60, .49, .35, .25, .17, .02, .00]
def tab(T, u):
    u = max(0.0, min(1.0, u)) * (len(T) - 1); i = min(int(u), len(T) - 2); return T[i] + (T[i + 1] - T[i]) * (u - i)
def hfc(o):
    ad = o.animation_data; return ad.action.fcurves.find('hide_render') if ad and ad.action else None
def hid(o, f):
    c = hfc(o); return (c.evaluate(f) > .5) if c else o.hide_render
def tex(o):
    m = o.material_slots[0].material if o.material_slots else None
    return m, (next((n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None) if m and m.node_tree else None)
def keyhide(o, frames, val):
    c = hfc(o); old = {f: hid(o, f) for f in range(min(frames) - 1, max(frames) + 2)}
    for f in sorted(frames):
        o.hide_render = val; o.keyframe_insert('hide_render', frame=f)
    for f in (min(frames) - 1, max(frames) + 1):
        if f not in frames: o.hide_render = old[f]; o.keyframe_insert('hide_render', frame=f)
    for k in hfc(o).keyframe_points: k.interpolation = 'CONSTANT'
def inkmat(name, grey):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    em = nt.nodes.new('ShaderNodeEmission'); c = .004 + grey * .55
    em.inputs['Color'].default_value = (c, c, c * 1.03 + .005, 1); out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(em.outputs[0], out.inputs[0]); return m
def hem_z_local(card):
    """lowest opaque row of the torso card (= hem), as a local z on the card plane"""
    m, nd = tex(card)
    if not nd: return None
    im = nd.image; w, h = im.size
    if not w: return None
    import numpy as np
    a = np.array(im.pixels[:]).reshape(h, w, 4)[:, :, 3] > .3     # row 0 = bottom
    rows = np.where(a.any(1))[0]
    if not len(rows): return None
    bb = card.bound_box; z0 = min(v[2] for v in bb); z1 = max(v[2] for v in bb)
    return z0 + (z1 - z0) * (rows.min() / h)
def ground_at(p, own, top):
    """highest upward-facing surface under p (x,y), searching down from z=top; own character, shadows and fx ignored (stairs, kerbs,
    steps: owner Dec 21 01:35Z 'the higher foot is properly placed on the elevated surface ... no feet glitching through a step')"""
    dg = bpy.context.evaluated_depsgraph_get(); o = Vector((p.x, p.y, top))
    for _ in range(10):
        ok, loc, nrm, idx, ob, mw = bpy.context.scene.ray_cast(dg, o, Vector((0, 0, -1)))
        if not ok: return None
        n = ob.name
        if nrm.z > .7 and not (n.startswith(own) or re.search(r'shadow|_SHW|^fx_|^CS_|dust|leaves|mote|glow|haze|light|_wleg', n, re.I)): return loc.z
        o = loc - Vector((0, 0, .001))
    return None
def make_leg(name, mat, coll, R):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = R; cu.bevel_resolution = 4; cu.use_fill_caps = True
    sp = cu.splines.new('NURBS'); sp.points.add(2); sp.order_u = 3; sp.use_endpoint_u = True; cu.resolution_u = 10
    ob = bpy.data.objects.new(name, cu); ob.data.materials.append(mat); coll.objects.link(ob)
    fcu = bpy.data.curves.new(name + 'F', 'CURVE'); fcu.dimensions = '3D'; fcu.bevel_depth = R * 1.15; fcu.bevel_resolution = 4; fcu.use_fill_caps = True
    fsp = fcu.splines.new('POLY'); fsp.points.add(1)
    fo = bpy.data.objects.new(name + 'F', fcu); fo.data.materials.append(mat); coll.objects.link(fo)
    for o in (ob, fo):
        o.cycles.use_motion_blur = False   # Reykjavik TUBENOMB lesson
    return ob, fo
def key_pts(ob, fo, f, hip, kc, ank, toe):
    for i, v in enumerate((hip, kc, ank)):
        p = ob.data.splines[0].points[i]; p.co = (v.x, v.y, v.z, 1); p.keyframe_insert('co', frame=f)
    for i, v in enumerate((ank, toe)):
        p = fo.data.splines[0].points[i]; p.co = (v.x, v.y, v.z, 1); p.keyframe_insert('co', frame=f)
def face_turn(ch, frames, ang):
    """face drawings -> approved face2 angle card twins (<drawing>~wk@<ang>) over the walk, as reactpass/pairturn"""
    n = 0
    for o in [o for o in O if re.match(re.escape(ch) + r'_d_[^~]+$', o.name) and o.type == 'MESH' and not o.name.endswith('_SHW') and hfc(o)]:
        vals = {f: hfc(o).evaluate(f) for f in range(min(frames) - 1, max(frames) + 2)}
        if all(vals[f] > .5 for f in frames) or '@' in o.name: continue
        m, nd = tex(o)
        if not nd: continue
        pth = bpy.path.abspath(nd.image.filepath) if nd.image.filepath else ''
        stem = os.path.splitext(os.path.basename(pth or nd.image.name))[0].split('@')[0]
        if '@' in (nd.image.name or ''): continue
        D = next((d for d in (E('FACEDIR'), os.path.dirname(pth), '/home/user/r31/render-test/rvk3/face2cards') if d and os.path.isdir(d)), '')
        fp = os.path.join(D, stem + '@' + ang + '.png')
        if not os.path.exists(fp): continue
        im = bpy.data.images.load(fp, check_existing=True); im.pack()
        t = o.copy(); t.animation_data_clear(); t.name = o.name + '~wk@' + ang
        link_like(t, o)
        mc = m.copy(); mc.name = m.name + '~wk@' + ang; t.material_slots[0].link = o.material_slots[0].link; t.material_slots[0].material = mc; tex(t)[1].image = im
        f0, f1 = min(frames), max(frames)
        t.hide_render = True; t.keyframe_insert('hide_render', frame=f0 - 1)
        for f in range(f0, f1 + 1):
            t.hide_render = vals[f] > .5; t.keyframe_insert('hide_render', frame=f)
            o.hide_render = True; o.keyframe_insert('hide_render', frame=f)
        t.hide_render = True; t.keyframe_insert('hide_render', frame=f1 + 1)
        o.hide_render = vals[f1 + 1] > .5; o.keyframe_insert('hide_render', frame=f1 + 1)
        for ff in (hfc(o), hfc(t)):
            for k in ff.keyframe_points: k.interpolation = 'CONSTANT'
        n += 1
    return n

if E('WALKRIG', '1') != '0':
    SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    for S, (a, b) in sorted(SH.items()):
        if ONLY and S not in ONLY: continue
        cam = O.get('cam_' + S)
        if not cam: continue
        for ch in [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and O.get(o.name + '_hp')]:
            if CHS and ch not in CHS: continue
            wk = [o for o in O if o.name.startswith(ch + '_') and 'blegswk' in o.name and not o.name.endswith('_SHW')]
            if wk: on = sorted(f for f in range(a, b + 1) if any(not hid(o, f) for o in wk))
            elif AUTOWALK and O[ch].animation_data and O[ch].animation_data.action:
                # AUTOWALK (owner Dec 21 07:09Z "sliding across the pavement ... feet don't move"): no walk cards, but the root
                # travels -> walk wherever it moves faster than AUTOV m/f (footlock.py TRAVEL lists these)
                rc_ = [O[ch].animation_data.action.fcurves.find('location', index=i) for i in range(2)]
                if not all(rc_): continue
                def rp(f): return Vector((rc_[0].evaluate(f), rc_[1].evaluate(f), 0))
                on = sorted(f for f in range(a, b + 1) if (rp(f + 1) - rp(f - 1)).length / 2 > AUTOV and not O[ch].hide_render)
            else: continue
            if len(on) < 8: continue
            spans = []; s0 = on[0]; pv = on[0]
            for f in on[1:] + [None]:
                if f is None or f - pv > 3:
                    if pv - s0 >= 7: spans.append((s0, pv))
                    if f is not None: s0 = f
                if f is not None: pv = f
            gm = re.search(r'blegswk[LR](st|nm|br)', wk[0].name) if wk else None; gait = gm.group(1) if gm else 'nm'
            root = O[ch]; bl = O.get(ch + '_body_blegs'); bt = O.get(ch + '_btop')
            d = next((x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None)
            HW = d.dimensions.x * 810 / 1024 if d else .3
            hz = hem_z_local(bt) if bt else None
            if not bl or hz is None: print('WALKRIG', ch, 'no blegs/btop hem: skip'); continue
            coll = bl.users_collection[0]
            for (w0, w1) in spans:
                PR = profile(ch, w0, d.dimensions.x * 810 / 1024 if d else .3, bl); RN = PR['rnd']
                L = LEGL * HW; frames = list(range(w0, w1 + 1))
                # 1) constant-speed travel along the original path (v8 postman surged 55-70 px/f then drifted back), 4 f ease at the ends
                rc = [root.animation_data.action.fcurves.find('location', index=i) for i in range(3)]
                path = [Vector([c.evaluate(f) for c in rc]) for f in frames]
                cum = [0.0]
                for i in range(1, len(path)): cum.append(cum[-1] + (path[i] - path[i - 1]).length)
                D = cum[-1]; n_ = len(frames) - 1; EZ = min(4, n_ // 3)
                def prog(i):
                    # trapezoid speed profile: ease in/out over EZ frames
                    T = n_ - EZ; t = float(i)
                    if EZ == 0: return t / max(1, n_)
                    if t < EZ: s = .5 * t * t / EZ
                    elif t > T: s = (EZ / 2 + (T - EZ)) + (t - T) - .5 * (t - T) ** 2 / EZ
                    else: s = EZ / 2 + (t - EZ)
                    return s / (EZ / 2 + (T - EZ) + EZ / 2)
                def at(s):
                    s *= D; j = next((k for k in range(1, len(cum)) if cum[k] >= s), len(cum) - 1)
                    seg = cum[j] - cum[j - 1]; u = 0 if seg < 1e-9 else (s - cum[j - 1]) / seg
                    return path[j - 1].lerp(path[j], u)
                newp = [at(prog(i)) for i in range(len(frames))]
                tdir = (path[-1] - path[0]); tdir.z = 0
                if tdir.length < .05: print('WALKRIG', ch, 'span', w0, w1, 'no travel: skip'); continue
                tdir.normalize()
                v_ = D / max(1, n_)   # Rick steps ~1.15 HW whatever the speed: cadence follows speed (slow 16 f ... run 4 f)
                # CADENCE LOCK (track M, Dec 20; track Q5: Rick 19/19 good steps in 6 videos at 2.3-2.8 steps/s = 11-13 f per step; our
                # M-A3b Gemini Dec 20: Rick p10/50/90 2.6/3.4/4.9 steps/s, step variation < .08 (steady), stride .5/.71/.89 HW -> P 8-12 f;
                # Reykjavik postman walked 1.7 steps/s because P followed the slow travel up to PMAX 16). Rick keeps the cadence and shortens
                # the step instead, so P is clamped to [PMIN, PMAX] (kids/small: 'slow' < 0 lets them step faster) and the stride follows v.
                P0 = round(float(E('STRIDE', 1.15)) * PR['stride'] * HW / max(v_, 1e-6)) + PR['slow']
                pmin = int(E('PMIN', 8)) + min(0, PR['slow']); pmax = int(E('PMAX', 12)) + max(0, min(2, PR['slow']))
                P = int(max(pmin, min(pmax, P0)))
                if P != P0: print('WALKRIG', ch, 'span', w0, w1, 'cadence P %d -> %d f/step (Rick 8-12), stride %.2f HW' % (P0, P, v_ * P / HW))
                # 2) bob: lowest 1 f after each contact, drop over 3 f, slow rise (sawtooth)
                A = (PR['bobhw'] if E('BOB') is None else BOBA[gait]) * HW * PR['bob']
                BJ = [1 + PR['jit_bob'] * RN.uniform(-1, 1) for _ in range(len(frames) // max(1, P) + 3)]
                ALT = 1 - min(.6, max(.15, .4 + .12 * RN.uniform(-1, 1)))   # Codex T125: left/right steps bob unequally (.33/.20 HW)
                BJ = [b_ * (1.0 if k % 2 == 0 else ALT) * 2 / (1 + ALT) for k, b_ in enumerate(BJ)]   # each step bobs a little differently
                def bob(i, _A=None):   # contact at ph 0 (still high), lowest at ph 2, slow rise to the peak 1 f before the next contact
                    # Dec 20 (track B found the S06 monk at .54 HW p-p, root dropping .14 m/f at the walk start -> 2 arm SNAPs): every
                    # step's bob is clamped to Rick's max .41 HW p-p (BOBMAX) and the first step from standing bobs at half height.
                    ph = i % P; Ak = min(A * BJ[i // P], float(E('BOBMAX', .41)) * HW) * (.5 if i < P else 1.0)
                    if ph <= 2: return Ak * .5 - Ak * (ph / 2.0) - PR['crouch'] * HW
                    return min(Ak * .5, -Ak * .5 + Ak * ((ph - 2) / float(P - 3))) - PR['crouch'] * HW
                for i, f in enumerate(frames):
                    v = newp[i] + Vector((0, 0, bob(i)))
                    for k in range(3):
                        _lin(rc[k], f, v[k])
                for c in rc: c.update()
                # 2b) torso incline through the step (Codex T118 #07: the whole upper body inclines and recovers each step): forward lean in
                # screen space toward the travel, deepest at the low point of the bob; additive on _lean rotation_euler[1]
                lnO = O.get(ch + '_lean')
                if lnO and E('INCLINE', '1') != '0':
                    sc.frame_set(w0); hp0 = O.get(ch + '_hp') or lnO
                    camR0 = cam.matrix_world.to_3x3() @ Vector((1, 0, 0))
                    trav = 1 if camR0.dot(tdir) > 0 else -1
                    r0 = lnO.rotation_euler[1]; x0 = hp0.matrix_world.translation.dot(camR0)
                    lnO.rotation_euler[1] = r0 + .1; bpy.context.view_layer.update(); x1 = hp0.matrix_world.translation.dot(camR0); lnO.rotation_euler[1] = r0
                    sg = trav * (1 if x1 > x0 else -1)
                    ad = lnO.animation_data or lnO.animation_data_create()
                    if not ad.action: ad.action = bpy.data.actions.new(lnO.name + 'Action')
                    fcl = ad.action.fcurves.find('rotation_euler', index=1) or ad.action.fcurves.new('rotation_euler', index=1)
                    base = {f: fcl.evaluate(f) for f in frames}
                    for i, f in enumerate(frames):
                        low = (A * .5 - bob(i)) / max(A, 1e-6)        # 0 at the high point, 1 at the low point
                        ez = min(1.0, i / 4.0, (len(frames) - 1 - i) / 4.0)
                        _lin(fcl, f, base[f] + sg * ez * (PR['inc'] + PR['incosc'] * low))
                    fcl.update()
                # 3) feet: contacts every P f alternating legs; planted foot locked; swing along Rick's table
                sc.frame_set(w0)
                camR = (cam.matrix_world.to_3x3() @ Vector((1, 0, 0))); camR.z = 0; camR.normalize()
                side = 'R' if camR.dot(tdir) > 0 else 'L'
                lat = Vector((0, 0, 1)).cross(tdir).normalize() if False else Vector((0, 0, 1)).cross(tdir).normalized()
                camF = (cam.matrix_world.to_3x3() @ Vector((0, 0, -1)))
                near_sign = 1 if lat.dot(camF) < 0 else -1      # +lat leg is nearer the lens when lat points back toward the camera
                hips = {}; grd = {}
                FZ = hem_z_local(bl); FZ = min(v[2] for v in bl.bound_box) if FZ is None else FZ   # drawn feet, not the plane edge
                for f in frames:
                    sc.frame_set(f); mw = bl.matrix_world
                    hc = bt.matrix_world @ Vector((0, 0, hz))                    # hem centre on the card plane (world)
                    hips[f] = hc; g = hc.copy(); g.z = (mw @ Vector((0, 0, FZ))).z; grd[f] = g
                floorz = sum(g.z for g in grd.values()) / len(grd)
                hemh = sum((hips[f].z - floorz) for f in frames) / len(frames)
                L = max(L, hemh * float(E('SLACK', 1.02)))
                print('WALKRIG', ch, 'hem %.2f HW, leg %.2f HW, profile' % (hemh / HW, L / HW), {k_: round(v, 2) for k_, v in PR.items() if k_ != 'rnd'}, 'mood', MOOD.get(ch, MOOD.get(ch.split('_', 1)[1], '-')))   # our hem sits ~1.4 HW up (Rick legs 1.0-1.2 HW): legs never longer than reach, soft knee at contact
                HIPX = .12 * HW; HIPF = float(E('HIPF', .1)) * HW; HIPLAT = float(E('HIPLAT', .25))
                mats = {+1: inkmat('walkleg_ink', 0.0), -1: inkmat('walkleg_far', FARGREY)}
                legs = {}
                for lg in (+1, -1):
                    nearf = (lg == near_sign)
                    ob, fo = make_leg(f'{ch}_wleg{lg:+d}', mats[+1] if nearf else mats[-1], coll, LEGR * HW * (1.0 if nearf else .9))
                    keyhide(ob, frames, False); keyhide(fo, frames, False)
                    ob.hide_render = True; ob.keyframe_insert('hide_render', frame=a); fo.hide_render = True; fo.keyframe_insert('hide_render', frame=a)
                    for f in (w0 - 1, w1 + 1):
                        ob.hide_render = True; ob.keyframe_insert('hide_render', frame=f); fo.hide_render = True; fo.keyframe_insert('hide_render', frame=f)
                    for o in (ob, fo):
                        for k in hfc(o).keyframe_points: k.interpolation = 'CONSTANT'
                    legs[lg] = (ob, fo)
                def hipg(f, lg):
                    h = hips[f] + lat * (lg * HIPX); g = h.copy(); g.z = floorz; return h, g
                lift = LIFT[gait] * min(1.0, max(.35, (v_ / HW) / .12)) * float(E('LIFTK', .6)) * PR['lift']   # Rick: brisk .12 HW/f kicks .6 L (#07), normal .10 HW/f ~.15-.35 L (#24, #12)
                LAND = {}
                for lg, ph0 in ((+1, 0), (-1, P)):
                    # contacts of this leg: w0 + ph0 + 2kP (and one before the span so the first frames have a planted foot)
                    cons = [w0 + ph0 + 2 * k * P for k in range(-1, (len(frames) // (2 * P)) + 3)]
                    land = {}; LJ = {c: 1 + PR['jit_lift'] * RN.uniform(-1, 1) for c in cons}
                    prev_c = None
                    for c in cons:
                        cf = max(w0, min(w1, c)); h, g = hipg(cf, lg); land[c] = g + tdir * ((PR['lead'] + PR['jit_land'] * RN.uniform(-1, 1)) * L) + tdir * ((c - cf) * (D / max(1, n_)))
                        gz = ground_at(land[c], ch, hips[cf].z - .1 * HW) if STAIRS else None
                        # a stair riser is at most STEPMAX; anything higher under the foot (a sack, a barrel, a sill) is not a step
                        # (v3: a foot 'landed' on a sack top and lifted the monk .6 m), so keep the previous ground there
                        pz = land[prev_c].z if prev_c is not None else floorz
                        land[c].z = gz if gz is not None and abs(gz - pz) <= STEPMAX * HW else pz   # each foot ON the surface under it
                        prev_c = c
                    LAND[lg] = (cons, land, LJ)
                # body rides the steps: hips follow the ground under the planted foot (the higher one in double support), eased
                rz = {}; last_ = floorz
                for f in frames:
                    zs = [LAND[q][1][max(x for x in LAND[q][0] if x <= f)].z for q in (+1, -1) if f - max(x for x in LAND[q][0] if x <= f) < P]
                    last_ = max(zs) if zs else last_; rz[f] = last_
                fl = sorted(frames); sm = {f: sum(rz[g] for g in fl[max(0, i - 3):i + 4]) / len(fl[max(0, i - 3):i + 4]) for i, f in enumerate(fl)}
                if any(abs(sm[f] - floorz) > .02 * HW for f in fl):
                    Wh = O[ch + '_whole']; swz = Wh.parent.matrix_world.to_scale().z if Wh.parent else 1.0
                    if not Wh.animation_data: Wh.animation_data_create()
                    Aw = Wh.animation_data.action or bpy.data.actions.new(Wh.name + 'Action'); Wh.animation_data.action = Aw
                    fz = Aw.fcurves.find('location', index=2); base_ = {f: (fz.evaluate(f) if fz and len(fz.keyframe_points) else Wh.location.z) for f in fl}
                    fz = fz or Aw.fcurves.new('location', index=2)
                    for f in fl:
                        dz = sm[f] - floorz; k_ = fz.keyframe_points.insert(f, base_[f] + dz / swz, options={'FAST'}); k_.interpolation = 'LINEAR'
                        hips[f] = hips[f] + Vector((0, 0, dz))
                    fz.update(); print('WALKRIG', ch, 'STEPS: body rides %.3f..%.3f m over the walk' % (min(sm.values()) - floorz, max(sm.values()) - floorz))
                ANK = {}
                for PASS, lg in ((0, +1), (0, -1), (1, +1), (1, -1)):   # pass 0 finds both ankles, pass 1 keys the legs
                    cons, land, LJ = LAND[lg]
                    ob, fo = legs[lg]
                    for f in frames:
                        h, g = hipg(f, lg)
                        c = max(x for x in cons if x <= f)            # last contact of this leg
                        if f - c < P:                                  # stance: planted
                            ank = land[c].copy(); ank.z = land[c].z + LEGR * HW; sw = None
                        else:                                          # swing from lift-off (c+P) to next contact (c+2P)
                            u = (f - (c + P)) / float(P); nxt = c + 2 * P
                            lo = land[c]; ln = land[nxt]
                            gl = g + tdir * (XT[0] * L); gn = g + tdir * (XT[-1] * L)
                            base = g + tdir * (tab(XT, u) * L)
                            corr = (lo - (gl)) * (1 - u) + (ln - gn) * u; corr.z = 0
                            zl = land[c].z + (land[nxt].z - land[c].z) * (u * u * (3 - 2 * u))   # lift-off ground -> landing ground
                            ank = base + corr; ank.z = zl + LEGR * HW + tab(HT, u) * L * lift * LJ[c]; sw = u
                            if STAIRS:                                 # swing foot (heel AND the hanging toe) clears any step edge under it
                                tl_ = math.radians(min(85, 70 * PR['kick'])) * math.sin(math.pi * min(1, u / .7)) - (math.radians(15) if u > .85 else 0)
                                toe_ = ank + tdir * (FOOTL * HW * math.cos(tl_)) - Vector((0, 0, FOOTL * HW * math.sin(tl_)))
                                need = 0.0
                                for q_, rad_ in ((ank, LEGR * HW), (toe_, LEGR * HW * 1.15), ((ank + toe_) / 2, LEGR * HW * 1.15)):
                                    gz = ground_at(q_, ch, hips[f].z - .1 * HW)
                                    if gz is not None and gz <= max(land[c].z, land[nxt].z) + STEPMAX * HW: need = max(need, gz + rad_ + .03 * HW - q_.z)
                                ank.z += need
                        if PASS == 0: ANK[(lg, f)] = ank.copy(); continue
                        # the LEADING leg comes out of the FRONT of the torso, the trailing leg out of the back, swapping with the
                        # stride (owner Dec 21 02:13Z; Rick #24/#07 side walks); only a little of the depth split stays
                        lead_ = max(-1.0, min(1.0, (ank - ANK[(-lg, f)]).dot(tdir) / max(1e-6, .3 * L)))
                        h = hips[f] + tdir * (lead_ * HIPF) + lat * (lg * HIPX * HIPLAT)
                        # IK knee in the plane of (hip->ankle, walk direction): bends FORWARD
                        v = ank - h; dd = v.length; l2 = L / 2
                        mid = h + v * .5
                        if dd < 2 * l2 - 1e-4:
                            fwd = tdir - v.normalized() * tdir.dot(v.normalized())
                            fwd = fwd.normalized() if fwd.length > 1e-5 else tdir
                            knee = mid + fwd * math.sqrt(max(0.0, l2 * l2 - (dd / 2) ** 2))
                        else:
                            knee = mid + tdir * (.04 * L)              # stretched: soft bow, never a stick
                        kc = knee * 2 - (h + ank) * .5                # quadratic NURBS passes THROUGH the knee at its middle
                        # foot bar: heel at the ankle, toe along the walk; toe hangs down in the swing, up just before landing
                        if sw is None: tilt = 0.0
                        else: tilt = math.radians(min(85, 70 * PR['kick'])) * math.sin(math.pi * min(1, sw / .7)) - (math.radians(15) if sw > .85 else 0)   # kicked foot hangs toe-down
                        toe = ank + tdir * (FOOTL * HW * math.cos(tilt)) - Vector((0, 0, FOOTL * HW * math.sin(tilt)))
                        key_pts(ob, fo, f, h, kc, ank, toe)
                    for o in (ob, fo):
                        ad = o.data.animation_data
                        if ad and ad.action:
                            for c_ in ad.action.fcurves:
                                for k in c_.keyframe_points: k.interpolation = 'LINEAR'
                # 4) hide the leg cards (and shadow twins) over the walk
                for o in [bl] + wk + [O.get(x.name + '_SHW') for x in [bl] + wk]:
                    if o: keyhide(o, frames, True)
                # shadows: the tubes cast their own (visible_shadow default on)
                nf = face_turn(ch, frames, side + '2') if E('FACE', '1') != '0' else 0
                # body stays 3/4 toward the travel for the WHOLE walk (Rick: torso 3/4/profile while walking, head may look front); turnpass reads this
                ws = json.loads(root.get('walkspans', '[]')); ws.append([min(frames), max(frames), 'q' + side]); root['walkspans'] = json.dumps(ws)
                print('WALKRIG %s %s f%d-%d gait %s P %d speed %.3f HW/f step %.2f HW bob %.2f HW p-p, face %s%s (%d drawings), near leg %+d'
                      % (S, ch, w0, w1, gait, P, D / max(1, n_) / HW, D / max(1, n_) * P / HW, A / HW, side, '2', nf, near_sign))
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('WALKRIG_OK', OUT)
