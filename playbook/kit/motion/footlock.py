"""footlock.py (track M; owner Dec 21 07:09Z on v3e S05: "his body is just sliding left to right. And his feet don't move ... he's
sliding across the pavement"). Cause: weight shifts keyed on _whole (soles origin, it carries the leg cards and feet), so the feet
skate +-2 cm (21 px at 1440) while the leg drawing stays still. Rick: a standing character's feet are LOCKED to the ground; weight
shifts live in the hips/upper body; when he goes somewhere he takes steps (walkrig).
Per frame, every visible character whose legs are card legs (no walkrig _wleg visible):
  FOOTSLIDE  soles (_whole world xy) move from where they were planted by > TOL HW without a walk (planted span = run of card-leg
             frames; anchor = soles at the span start; a span restarts after a cut/hide)
  TRAVEL     the soles travel > STEPD HW in a planted span: that is a move that needs real steps (walkrig AUTOWALK=1) - reported
--fix (only drift <= STEPD): pin _whole xy to the anchor every frame and hand the same move to _lean (upper body) at SHARE of its size,
so the weight shift reads in the hips/torso while the feet stay on their spot.
  python bpyrun.py -- X.blend footlock.py OUT.json [--shots S05,S06] [--fix OUT.blend]   env TOL .02, STEPD .15, SHARE .7
"""
import bpy, sys, os, re, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix')
E = os.environ.get; TOL, STEPD, SHARE = float(E('TOL', .02)), float(E('STEPD', .15)), float(E('SHARE', .7))
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and O.get(o.name + '_lean')]
def hw_of(c):
    face = next((o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'), None)
    return face.dimensions.x * 810 / 1024 if face else .43
res = {'faults': [], 'rows': {}}; work = []
RX = sc.render.resolution_x
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cam = O.get('cam_' + S) or sc.camera
    for c in [c for c in chars if c.name.split('_')[0] == S]:
        HW = hw_of(c); wh = O[c.name + '_whole']
        wl = [o for o in O if o.name.startswith(c.name + '_wleg') and re.search(r'_wleg[+-]1(\.\d+)?$', o.name)]
        spans = []; cur = None
        for f in range(f0, f1):
            sc.frame_set(f)
            walking = any(not o.hide_render for o in wl)
            if c.hide_render or walking:
                cur = None; continue
            p = wh.matrix_world.translation.copy()
            if cur is None: cur = dict(a=f, anchor=p, rows={}); spans.append(cur)
            d = p - cur['anchor']; d.z = 0
            px = (w2c(sc, cam, p).x - w2c(sc, cam, cur['anchor'] + Vector((0, 0, p.z - cur['anchor'].z))).x) * RX
            cur['rows'][f] = (d, px)
        for sp in spans:
            if not sp['rows']: continue
            mx = max(d.length for d, _ in sp['rows'].values()) / HW; mpx = max(abs(px) for _, px in sp['rows'].values())
            fr = sorted(sp['rows']); bad = [f for f in fr if sp['rows'][f][0].length / HW > TOL]
            key = '%s %d-%d' % (c.name, fr[0], fr[-1]); res['rows'][key] = dict(max_hw=round(mx, 3), max_px=round(mpx, 1), bad=len(bad))
            if not bad: continue
            kind = 'TRAVEL' if mx > STEPD else 'FOOTSLIDE'
            res['faults'].append(dict(kind=kind, ch=c.name, what='feet skate %.3f HW (%.0f px at %d wide) over %d frames f%d-f%d without a step' % (mx, mpx, RX, len(bad), bad[0], bad[-1])))
            if kind == 'FOOTSLIDE': work.append((c, sp))
kinds = {}
for x in res['faults']: kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
print('FOOTLOCK %s %d planted spans | faults %s' % ('OK' if not kinds else 'FAIL', len(res['rows']), kinds))
for x in res['faults']: print('  ', x['kind'], x['ch'], x['what'])
json.dump(res, open(OUTJ, 'w'), indent=1, default=str)
if FIX and work:
    def fcs(o):
        if not o.animation_data: o.animation_data_create()
        if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name + 'Action')
        A = o.animation_data.action
        return [A.fcurves.find('location', index=i) or A.fcurves.new('location', index=i) for i in range(3)]
    for c, sp in work:
        wh = O[c.name + '_whole']; ln = O[c.name + '_lean']; fw = fcs(wh); fl = fcs(ln)
        fr = sorted(sp['rows']); vals = {}
        for f in fr:
            sc.frame_set(f)
            d = sp['rows'][f][0]
            pw = wh.parent.matrix_world.to_3x3().inverted() if wh.parent else None
            dw = (pw @ d) if pw else d                       # soles back to the anchor (parent space of _whole)
            pl = (wh.matrix_world.to_3x3().inverted() @ (d * SHARE))  # same move on the upper body (_lean lives under _whole)
            vals[f] = ([wh.location[i] - dw[i] for i in range(2)], [ln.location[i] + pl[i] for i in range(3)])
        for f in fr:
            (wx, wy), lv = vals[f]
            for i, v in ((0, wx), (1, wy)):
                k = fw[i].keyframe_points.insert(f, v, options={'FAST'}); k.interpolation = 'LINEAR'
            for i in range(3):
                k = fl[i].keyframe_points.insert(f, lv[i], options={'FAST'}); k.interpolation = 'LINEAR'
        for x in fw + fl: x.update()
        print('FOOTLOCK_FIX', c.name, 'feet pinned f%d-f%d, weight shift moved to the upper body (x%.1f)' % (fr[0], fr[-1], SHARE))
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('FOOTLOCK_FIX_OK', FIX)
