# heldprop (motion thread, Dec 15 2026, AI-clip pivot): puts an asset-library HELD prop (asset-lib grip_* empties, ajqd7l 19a71624+)
# in a character's mitten for the keyframe stills, replacing the flat prop hand card (<ch>_h3<sd>_hand_<card>) with the plain mitten.
# The prop follows the hand target every frame from the first keyframe - HOLD to the last + HOLD (so LTX mid guides also hold it),
# its grip empty sits on the mitten, its broad face turns to the lens (Rick shows held paper face-on), tucked GAP m behind the mitten
# card so the mitten overlaps it and reads as a grip.
#   blender -b X.blend -P heldprop.py -- KF_FRAMES.json ASSET.blend OUT.blend
#   ARM read: book centred on the body just under the chin (READY HW below the shoulders), mittens on both edges (READW HW out).
#   ARM chest (default) re-keys the holding arm every frame to a locked carry at the chest in front of the torso; ARM=keep leaves it.
#   TWOHAND 1 (default): the free hand also holds the far end of the prop (walkers' free arm otherwise pokes off the body).
#   env HELD "S11_postman:letter_bundle:1:bag" (shot_char:asset id:side:card to replace), HOLD 2, GAP .02, SCALE 1, TILT 12 (deg, roll)
# ASSET.blend = asset-lib ownbuilt output (blender -b -P asset-lib/ownbuilt/ownbuilt.py -- ROOT letter_bundle) or any blend whose
# collection ALIB_<id> holds the prop and a grip_hand (or grip_R/grip_L) empty.
import bpy, sys, os, json, math
from mathutils import Vector, Matrix
args = sys.argv[sys.argv.index('--') + 1:]; KFJ, ASSET, OUT = args
E = os.environ.get; sc = bpy.context.scene; O = bpy.data.objects
HOLD = int(E('HOLD', 2)); GAP = float(E('GAP', .02)); SCALE = float(E('SCALE', 1)); TILT = math.radians(float(E('TILT', 12))); ARM = E('ARM', 'chest'); READY = float(E('READY', .20)); READW = float(E('READW', .34)); TWOHAND = E('TWOHAND', '1') == '1'; FRONT = float(E('FRONT', .35))
HELD = [h.split(':') for h in E('HELD', 'S11_postman:letter_bundle:1:bag').split(',') if h]
kf = json.load(open(KFJ))

def kins(fc, f, v, interp='CONSTANT'):
    kp = fc.keyframe_points.insert(f, v, options={'REPLACE'})
    if kp is None:
        kp = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .01), None)
        if kp is None: fc.keyframe_points.add(1); kp = fc.keyframe_points[-1]
        kp.co = (f, v)
    kp.interpolation = interp
def act(o):
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
    return o.animation_data.action
def key_hide(o, f, hidden):
    a = act(o); fc = a.fcurves.find('hide_render') or a.fcurves.new('hide_render'); kins(fc, f, 1.0 if hidden else 0.0)

for ch, aid, sd, card in HELD:
    S = ch.split('_')[0]; frames = kf.get(S)
    if not frames: print('HELDPROP no keyframes for', S); continue
    cam = O.get('cam_' + S); h3 = O.get(ch + '_h3' + sd)
    if not (cam and h3): print('HELDPROP missing cam/h3', ch); continue
    with bpy.data.libraries.load(ASSET) as (src, dst): dst.collections = ['ALIB_' + aid]
    col = dst.collections[0]; sc.collection.children.link(col); col.name = 'HELD_' + ch + '_' + aid
    objs = list(col.objects); grip = next((o for o in objs if o.name.startswith('grip_hand')), None) or next((o for o in objs if o.name.startswith('grip_')), None)
    piv = O.new('HELD_' + ch, None); col.objects.link(piv)
    grips = [o for o in objs if o.name.startswith('grip_')]
    g0 = (sum((o.location for o in grips), Vector()) / len(grips)) if len(grips) > 1 else (grip.location.copy() if grip else Vector())   # 2-grip props: centre between the hands
    for o in objs:
        if o.parent is None: o.parent = piv; o.location = (o.location - g0) * SCALE; o.scale = o.scale * SCALE
    f0, f1 = min(frames) - HOLD, max(frames) + HOLD
    cardo = O.get(ch + '_h3' + sd + '_hand_' + card) if card else None; plain = O.get(ch + '_h3' + sd + '_hand')
    ap, b3, b3b = (O.get(ch + n + sd) for n in ('_ap', '_b3', '_b3b')); root = O.get(ch); lean = O.get(ch + '_lean') or root
    d = next((x for x in O if x.name.startswith(ch + '_d_') and x.type == 'MESH'), None); HW = d.dimensions.x * 810 / 1024 if d else .3
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        R = cam.matrix_world.to_3x3().normalized(); cf = R @ Vector((0, 0, 1)); cr = R @ Vector((1, 0, 0)); cu = R @ Vector((0, 1, 0))
        BC = None
        if ARM == 'read' and ap:   # Rick #03 f938 / #23: book held up in front of the chest-chin, open face to the lens, both mittens on its edges
            s0 = ap.matrix_world.translation.copy(); C = lean.matrix_world.translation; out = 1.0 if (s0 - C).dot(cr) >= 0 else -1.0
            BC = C + cr * ((s0 - C).dot(cr) * 0) + cu * ((s0 - C).dot(cu) - READY * HW) + cf * (FRONT * HW)
            BC = BC - cr * (BC - C).dot(cr)   # centred on the body
            hand = BC + cr * (out * READW * HW); el = s0 + cr * (out * .30 * HW) + cu * (-.50 * HW) + cf * (.4 * FRONT * HW)
            for o_, w in ((h3, hand), (b3, s0.lerp(el, .93)), (b3b, el.lerp(hand, .07))):
                if not o_: continue
                pm = o_.parent.matrix_world @ o_.matrix_parent_inverse if o_.parent else Matrix()
                o_.location = pm.inverted() @ w; aa = act(o_)
                for i in range(3):
                    fc = aa.fcurves.find('location', index=i) or aa.fcurves.new('location', index=i); kins(fc, f, o_.location[i], 'LINEAR')
            sc.frame_set(f)
        if ARM == 'chest' and ap:   # Rick carriers hold the prop in front at the chest, arm locked, also while walking (AG T147/T150)
            s0 = ap.matrix_world.translation.copy(); C = lean.matrix_world.translation
            out = 1.0 if (s0 - C).dot(cr) >= 0 else -1.0
            hand = s0 + cr * (out * -.10 * HW) + cu * (-.42 * HW) + cf * (FRONT * HW)
            el = s0 + cr * (out * .36 * HW) + cu * (-.52 * HW) + cf * (.5 * FRONT * HW)
            for o_, w in ((h3, hand), (b3, s0.lerp(el, .75)), (b3b, el.lerp(hand, .35))):
                if not o_: continue
                pm = o_.parent.matrix_world @ o_.matrix_parent_inverse if o_.parent else Matrix()
                o_.location = pm.inverted() @ w; aa = act(o_)
                for i in range(3):
                    fc = aa.fcurves.find('location', index=i) or aa.fcurves.new('location', index=i); kins(fc, f, o_.location[i], 'LINEAR')
            sc.frame_set(f)
        hp = (BC - cf * GAP) if BC is not None else h3.matrix_world.translation - cf * GAP
        osd = '-1' if sd == '1' else '1'; oap, oh3 = O.get(ch + '_ap' + osd), O.get(ch + '_h3' + osd)
        if TWOHAND and oap and oh3:   # free hand joins the carry on the far end of the prop (Rick #07: both hands on the held thing)
            s1 = oap.matrix_world.translation.copy(); oo = 1.0 if (s1 - lean.matrix_world.translation).dot(cr) >= 0 else -1.0
            hand2 = (BC + cr * (oo * READW * HW)) if BC is not None else hp + cr * (oo * .16 * HW) + cf * (GAP + .02); el2 = s1 + cu * (-.40 * HW) + cr * (oo * .06 * HW) + cf * (.10 * HW)
            for o_, w in ((oh3, hand2), (O.get(ch + '_b3' + osd), s1.lerp(el2, .93)), (O.get(ch + '_b3b' + osd), el2.lerp(hand2, .07))):
                if not o_: continue
                pm = o_.parent.matrix_world @ o_.matrix_parent_inverse if o_.parent else Matrix()
                o_.location = pm.inverted() @ w; aa = act(o_)
                for i in range(3):
                    fc = aa.fcurves.find('location', index=i) or aa.fcurves.new('location', index=i); kins(fc, f, o_.location[i], 'LINEAR')
        rot = (R @ Matrix.Rotation(-math.radians(10), 3, 'X')) if BC is not None else R @ Matrix.Rotation(TILT * (1 if sd == '1' else -1), 3, 'Z')   # read: top tipped back 10 deg   # prop +z = toward the lens, slight roll like a held stack
        piv.matrix_world = Matrix.Translation(hp) @ rot.to_4x4()
        a = act(piv)
        for path, n, val in (('location', 3, piv.location), ('rotation_euler', 3, piv.rotation_euler)):
            for i in range(n):
                fc = a.fcurves.find(path, index=i) or a.fcurves.new(path, index=i); kins(fc, f, val[i], 'LINEAR')
    for o in [piv] + objs: key_hide(o, f0 - 1, True); key_hide(o, f0, False); key_hide(o, f1 + 1, True)
    if cardo and plain:   # swap the flat prop card for the plain mitten over the held span, restore after
        sc.frame_set(f0 - 1); hc = cardo.hide_render; hp_ = plain.hide_render
        for tw in ('', '_SHW'):
            c_, p_ = O.get(cardo.name + tw), O.get(plain.name + tw)
            for o_ in (c_, p_):   # drop the card swaps keyed inside the span so the held prop wins there
                fc = o_ and o_.animation_data and o_.animation_data.action and o_.animation_data.action.fcurves.find('hide_render')
                if fc:
                    for k in [k for k in fc.keyframe_points if f0 <= k.co[0] <= f1 + 1][::-1]: fc.keyframe_points.remove(k)
            if c_: key_hide(c_, f0, True); key_hide(c_, f1 + 1, hc)
            if p_: key_hide(p_, f0, False); key_hide(p_, f1 + 1, hp_)
    hpj = json.loads(sc.get('heldprop', '{}')); hpj.setdefault(ch, {})[sd] = aid; sc['heldprop'] = json.dumps(hpj)
    print('HELDPROP', ch, aid, 'side', sd, 'frames', f0, f1, 'grip', grip.name if grip else None, 'card', cardo.name if cardo else None)
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('HELDPROP_OK', OUT)
