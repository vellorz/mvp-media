# pressinsert (motion thread, Dec 9): S10 rebuilt as a Rick insert (G104/G106): open TIGHT, top-down on the printed journal; the
# printer's own arm (ink line + dark mitten) enters -2 f before "a big list" (589), pulls the sheet out from under the press ending ON
# "out," (636); then a 12 f crane/pull-back lands on a medium of the printer holding the journal up to the lens on "The" (649)
# ("The Journal of Books", prop show G153 R5), slow push to the shot end. Was: medium first, then a push INTO a 0.43 m f/1.8 blur.
# Word frames from sound/vo_v2_narrator690.words.json (frame = 30 t). Run AFTER leverfix/insertfix, BEFORE eyeline:
#   blender -b rvk7f_interior.blend -P pressinsert.py -- OUT.blend          PRESSINSERT=0 = off
import bpy, sys, os, math
from mathutils import Vector, Euler
OUT = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene; O = bpy.data.objects
def sm(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a.lerp(b, sm(u))
def clear(o, path, f0, f1):
    ad = o.animation_data
    if not (ad and ad.action): return
    for fc in [f for f in ad.action.fcurves if f.data_path == path]:
        for k in [k for k in fc.keyframe_points if f0 <= k.co[0] <= f1][::-1]: fc.keyframe_points.remove(k)
if os.environ.get('PRESSINSERT', '1') != '0':
    F0, ENTER, PULL0, OUTW, LIFT0, THEW, F1 = 582, 587, 600, 636, 638, 650, 702
    pr = 'S10_printer'
    for o in [O[x] for x in (pr, pr + '_SHW') if x in O]:            # beside the press, in front of its side post
        o.location.x = 401.22; o.location.y = 1.05
    J = O['G_journal']; J.rotation_mode = 'XYZ'
    J0 = Vector((400.62, 0.95, 0.926)); J1 = Vector((400.86, 0.80, 0.926)); J2 = Vector((401.20, 0.70, 0.88))
    # Dec 11 (owner v6 0:15): J2 (401.02, 0.93, 0.80) held the upright sheet INSIDE G_pressbed (x<=401.0, y>=0.8, z .79-.91): the black bed
    # bar crossed the page all through the medium. Now held clear of the bed: past its x end and in front of its front face, toward the lens.
    # z .918 sat ON the bed ink hull top (.918) -> .926.
    R0 = Euler((0, 0, 0)); R2 = Euler((math.radians(80), 0, math.radians(-8)))
    def jpos(f):
        if f <= PULL0: return J0, R0
        if f <= OUTW: return lerp(J0, J1, (f - PULL0) / (OUTW - PULL0)), R0
        if f <= THEW:   # rise clear of the bed edge first, then swing up to the lens (no pass through the press bed)
            u = (f - LIFT0) / (THEW - LIFT0); up = J1 + Vector((0.04, -0.06, float(os.environ.get('LIFTZ', .07))))   # Dec 11: .20 swept the flat sheet across the printer's face
            if u < 0.4: return lerp(J1, up, u / 0.4), R0
            v = sm((u - 0.4) / 0.6); mid = Vector((J2.x, up.y, up.z))   # across ABOVE the bed first, then down in front of it
            p = up.lerp(mid, min(1, v * 2)) if v < 0.5 else mid.lerp(J2, (v - 0.5) * 2); return p, Euler((R2.x * v, 0, R2.z * v))
        return J2 + Vector((0, 0, 0.01 * math.sin((f - THEW) / 9.0))), R2
    clear(J, 'location', F0, F1); clear(J, 'rotation_euler', F0, F1)
    for f in range(F0, F1 + 1):   # from the S10 cut on (keying F0-1 moved the sheet inside S09's last frame: clipgate GRIP S09 581)
        p, r = jpos(f); J.location = p; J.rotation_euler = r
        J.keyframe_insert('location', frame=f); J.keyframe_insert('rotation_euler', frame=f)
    J.location = Vector((400.55, 1.15, 0.92)); J.rotation_euler = R0       # back on the bed outside the shot
    J.keyframe_insert('location', frame=F1 + 1); J.keyframe_insert('rotation_euler', frame=F1 + 1)
    J.keyframe_insert('location', frame=F0 - 1); J.keyframe_insert('rotation_euler', frame=F0 - 1)
    for fc in J.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            if k.co[0] in (F0 - 1, F1): k.interpolation = 'CONSTANT'   # snap only on the cuts
    # the sheet glowed to pure white in the close-up (emission 0.35 + an emission mix): paper takes the room light only
    for sl in J.material_slots:
        for n in sl.material.node_tree.nodes:
            if n.type == 'BSDF_PRINCIPLED': n.inputs['Emission Strength'].default_value = 0.0
            if n.type == 'EMISSION': n.inputs['Strength'].default_value = 0.45
    # platen: keep the 587 strike, drop the 614 strike (the sheet is being pulled out then)
    for fc in O['G_platen'].animation_data.action.fcurves:
        if fc.data_path == 'location' and fc.array_index == 2:
            for k in fc.keyframe_points:
                if 612 <= k.co[0] <= 622: k.co[1] = 1.25; k.handle_left[1] = 1.25; k.handle_right[1] = 1.25
    # ORDER FIX (owner v4 Dec 10: 'his hand isn't even holding the paper'; clipgate GRIP 0.22-0.28 m): the character roots LOCKED_TRACK
    # the shot camera, so the camera must be final BEFORE hand targets are solved in the parent's space (else the root turns under them).
    # camera: tight top-down on the sheet -> 12 f crane/pull-back -> medium (face ~ upper third, journal held up) -> slow push
    cam = O['cam_S10']; tg = O['tgt_S10']
    for o, p in ((cam, 'location'), (tg, 'location')): clear(o, p, F0, F1)
    if cam.data.animation_data and cam.data.animation_data.action:
        for fc in [x for x in cam.data.animation_data.action.fcurves if x.data_path == 'lens']:
            for k in [k for k in fc.keyframe_points if F0 <= k.co[0] <= F1][::-1]: fc.keyframe_points.remove(k)
    MED_T = Vector((401.12, 1.05, 0.86)); MED_C = Vector((400.95, -0.72, 1.10)); END_C = MED_C.lerp(MED_T, 0.12)
    for f in range(F0, F1 + 1):
        jc, _ = jpos(min(f, OUTW))
        tightT = jc + Vector((0.06, 0, 0)); tightC = tightT + Vector((0.12, -0.30, 0.42))
        if f <= LIFT0: c, t, L = tightC, tightT, 35.0
        elif f <= THEW: u = (f - LIFT0) / (THEW - LIFT0); c, t, L = lerp(tightC, MED_C, u), lerp(tightT, MED_T, u), 35 + (30 - 35) * sm(u)
        else: u = (f - THEW) / (F1 - THEW); c, t, L = MED_C.lerp(END_C, u), MED_T, 30.0
        cam.location = c; tg.location = t; cam.data.lens = L
        cam.keyframe_insert('location', frame=f); tg.keyframe_insert('location', frame=f); cam.data.keyframe_insert('lens', frame=f)
    # hand: the press-side hand goes to the journal's near edge and carries it
    side = -1
    def grip(f):
        p, r = jpos(f); M = Euler(r).to_matrix(); return p + M @ Vector((0.14, -0.05, 0.015))
    for tw in ('', '_SHW'):
        h = O.get(f'{pr}_h3{side}{tw}'); b1 = O.get(f'{pr}_b3{side}{tw}'); b2 = O.get(f'{pr}_b3b{side}{tw}'); ap = O.get(f'{pr}_ap{side}{tw}')
        if not h: continue
        if tw and O.get(f'{pr}_h3{side}') and h.animation_data and O[f'{pr}_h3{side}'].animation_data and \
                h.animation_data.action == O[f'{pr}_h3{side}'].animation_data.action:
            continue   # _SHW twin SHARES the action: keying it again wrote twin-space values into the main hand (S10 f582-588 hand 400 m away)
        sc.frame_set(F0); rest = h.matrix_world.translation.copy()
        clear(h, 'location', F0, F1)
        for b in (b1, b2):
            if b: clear(b, 'location', F0, F1)
        for f in range(F0, F1 + 1):
            g = rest if f < ENTER else lerp(rest, grip(f), (f - ENTER) / 3.0) if f < ENTER + 3 else grip(f)
            sc.frame_set(f)
            if tw: g = O[pr + '_SHW'].matrix_world @ (O[pr].matrix_world.inverted() @ g)
            pinv = h.parent.matrix_world.inverted(); hl = pinv @ g; sh = pinv @ ap.matrix_world.translation if ap else hl
            h.location = hl; h.keyframe_insert('location', frame=f)
            for b, s in ((b1, 0.35), (b2, 0.7)):
                if b: b.location = sh.lerp(hl, s) + Vector((0, 0, -0.03)); b.keyframe_insert('location', frame=f)
    print('PRESSINSERT S10 rebuilt: tight sheet', F0, '-', LIFT0, ', hand enters', ENTER, ', pull ends', OUTW, ', reveal lands', THEW)
sc.frame_set(0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('PRESSINSERT_OK', OUT)
