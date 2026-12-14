# limbread (motion thread, Dec 14 2026): LIMB / PROP READABILITY probe for clipgate (Codex T095 #8: "S11 legs merge with the envelope,
# S12 inner legs cross, S08 crossed forearms + badge + paper blob"). Rick's limbs read as separate strokes; a held prop is always seen.
#   MERGE   a character's two arm noodles (curves <ch>_noodle-1 / _noodle1) run closer than K x stroke width (projected, camera space)
#           over more than FRAC of the shorter arm's length -> the arms read as one blob (sample every STEP frames).
#   (J<n> join/transition overlay planes are not occluders.)
#   PROPHID a shown held-prop hand card (<ch>_h3<sd>_hand_<prop>, not open/point) has more than HID of its 3x3 sample points hidden behind
#           other geometry (ray from the shot camera; the card itself and its _SHW twin are ignored).
# Output lines 'LIMBREAD MERGE|PROPHID shot frame object value' + 'LIMBREAD_PASS|LIMBREAD_FAIL n' and JSON at OUT.
#   blender -b X.blend -P tests/limbread.py -- OUT.json    env SHOTS, STEP 3, K 1.5, FRAC .2, HID .25
import bpy, sys, os, re, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT = sys.argv[sys.argv.index('--') + 1]; O = bpy.data.objects; sc = bpy.context.scene; E = os.environ.get
STEP = int(E('STEP', 3)); K = float(E('K', 1.5)); FRAC = float(E('FRAC', .2)); HID = float(E('HID', .25))
SHOTS = [s for s in E('SHOTS', '').split(',') if s]
dg = bpy.context.evaluated_depsgraph_get()

def hid(o, f):
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    return fc.evaluate(f) > .5 if fc else o.hide_render

def curve_px(o, cam, W, H):
    """evaluated curve points in pixels + stroke width in px."""
    ev = o.evaluated_get(dg); me = ev.to_mesh()
    pts = [ev.matrix_world @ v.co for v in me.vertices]; ev.to_mesh_clear()
    if not pts: return [], 0
    bd = o.data.bevel_depth if o.type == 'CURVE' else .01
    c = sum(pts, Vector()) / len(pts); p0 = w2c(sc, cam, c); p1 = w2c(sc, cam, c + cam.matrix_world.to_3x3() @ Vector((bd * 2, 0, 0)))
    wpx = abs(p1.x - p0.x) * W
    px = [Vector(((q := w2c(sc, cam, p)).x * W, q.y * H)) for p in pts if w2c(sc, cam, p).z > 0]
    return px, max(wpx, 1.0)

HITS = {}
def run():
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc['shots'])
    W = sc.render.resolution_x * sc.render.resolution_percentage / 100; H = sc.render.resolution_y * sc.render.resolution_percentage / 100
    bad = []
    for S, (a, b) in sorted(shots.items()):
        if SHOTS and S not in SHOTS: continue
        cam = O.get('cam_' + S)
        if not cam: continue
        chars = [o.name for o in O if re.match(S + r'_[^_]+$', o.name) and o.type == 'EMPTY']
        for f in range(a, b + 1, STEP):
            sc.frame_set(f)
            for ch in chars:
                A, B = O.get(ch + '_noodle-1'), O.get(ch + '_noodle1')
                if A and B and not hid(A, f) and not hid(B, f):
                    pa, wa = curve_px(A, cam, W, H); pb, wb = curve_px(B, cam, W, H)
                    if pa and pb:
                        short, other = (pa, pb) if len(pa) <= len(pb) else (pb, pa)
                        thr = K * max(wa, wb)
                        close = sum(1 for p in short if min((p - q).length for q in other) < thr) / len(short)
                        if close > FRAC: bad.append(('MERGE', S, f, ch, round(close, 2)))
                for o in [o for o in O if re.match(re.escape(ch) + r'_h3-?1_hand_([a-z0-9]+)$', o.name)]:
                    if o.name.split('_hand_')[1] in ('open', 'point') or hid(o, f): continue
                    bb = [o.matrix_world @ Vector(v) for v in o.bound_box]; lo = Vector([min(v[i] for v in bb) for i in range(3)]); hi = Vector([max(v[i] for v in bb) for i in range(3)])
                    n = 0; hidden = 0; org = cam.matrix_world.translation
                    for i in (.2, .5, .8):
                        for j in (.2, .5, .8):
                            t = Vector((lo.x + (hi.x - lo.x) * i, (lo.y + hi.y) / 2, lo.z + (hi.z - lo.z) * j)); d = t - org
                            ok, loc, nrm, idx, ob, mx = sc.ray_cast(dg, org, d.normalized(), distance=d.length - 1e-3)
                            n += 1
                            if ok and ob and not ob.name.startswith(o.name) and not ob.name.startswith((ch + "_h3", ch + "_n3", ch + "_noodle")) and not ob.name.endswith("_SHW") and not re.match(r"J\d+", ob.name) and getattr(ob, "visible_camera", True) and not hid(ob, f): hidden += 1; HITS[ob.name] = HITS.get(ob.name, 0) + 1
                    if n and hidden / n > HID: bad.append(('PROPHID', S, f, o.name, round(hidden / n, 2)))
    for x in bad: print('LIMBREAD %s %s %d %s %.2f' % x)
    print('LIMBREAD hits', sorted(HITS.items(), key=lambda x: -x[1])[:10]); json.dump(bad, open(OUT, 'w')); print('LIMBREAD_%s %d' % ('PASS' if not bad else 'FAIL', len(bad)), OUT)

run()
