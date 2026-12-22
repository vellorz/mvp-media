"""farhide.py (track M, owner Dec 22 02:31Z, point 1): "When a character is angled, the arm on the far side should be hidden behind the body."
Every frame, every character whose visible torso is turned 22-105 degrees: the arm on the far side (viewer's right when he faces right, else left).
  FARARM  the far arm shows although its hand has no job (no contact, no planned move)
  FAROVER the far arm has a job but part of it lies in front of the torso card
--fix: a far arm with no job is switched off for those frames (tube, hand, shadow twin). It comes back REACH f before a job and goes REL f after.
Job arms are not moved here; armpose puts them behind the body. A push by contact counts as a job only for the near hand (owner: the pushing
soldiers' far arms "should be hidden"), unless the contact says "far": true. LAST arm step, after armpose twice.
  python bpyrun.py -- X.blend farhide.py OUT.json [--contacts C.json] [--fix OUT.blend] [--shots S01,...]     env REACH 5 REL 6
"""
import bpy, sys, os, re, json
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
CJ, FIX = arg('--contacts'), arg('--fix'); ONLY = set(filter(None, (arg('--shots', '') or '').split(','))); REACH, REL = int(os.environ.get('REACH', 5)), int(os.environ.get('REL', 6))
O = bpy.data.objects; sc = bpy.context.scene; TORSO = re.compile(r'_btop(_y([+-]\d+))?$')
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
ev = json.load(open(CJ)) if CJ and os.path.exists(CJ) else []; ev = ev.get('events', ev) if isinstance(ev, dict) else ev; JOB = {}; PUSH = {}
for e in ev:
    if e.get('kind') == 'bellylaugh':
        for s in ('1', '-1'): PUSH.setdefault((e['char'], s), []).append((e['f0'], e['f1']))      # an angled laugh: the near hand holds the belly, the far arm stays hidden
    elif 'grab' in e and e.get('hand'): (PUSH if not e.get('far') and (e.get('kind') == 'push' or re.search(r'_btop', e.get('prop') or '')) else JOB).setdefault((e['char'], re.sub(r'^h3', '', e['hand'])), []).append((e['grab'], e['release']))
for c, s, x, y in json.loads(sc.get('move_hold', '[]')): PUSH.setdefault((c, str(s)), []).append((x, y))
def hid(o, f): c = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None; return c.evaluate(f) > .5 if c and len(c.keyframe_points) else o.hide_render
def pts(o):
    if o.type == 'CURVE': return [o.matrix_world @ Vector(p.co[:3]) for s in o.data.splines for p in (s.points if len(s.points) else s.bezier_points)]
    return [sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8]
faults, plan, rows = {}, {}, {}
for S, (f0, f1) in sorted(shots.items()):
    if ONLY and S not in ONLY: continue
    for c in [o for o in O if o.type == 'EMPTY' and o.name.split('_')[0] == S and O.get(o.name + '_whole') and O.get(o.name + '_lean')]:
        tor = [o for o in c.children_recursive if o.type == 'MESH' and TORSO.search(o.name)]
        arm = {s: [x for x in [O.get('%s_n3%s' % (c.name, s))] + list(O['%s_h3%s' % (c.name, s)].children_recursive if O.get('%s_h3%s' % (c.name, s)) else []) + [o for o in O if re.match(re.escape(c.name) + r'_(armcap|cap)\w*%s$' % s, o.name)] if x and x.type in ('MESH', 'CURVE')] for s in ('1', '-1')}
        for f in range(f0, f1 + 1):
            if hid(c, f): continue
            tv = next((o for o in tor if not hid(o, f)), None)
            if not tv: continue
            y = int(TORSO.search(tv.name).group(2) or 0)
            if not 22 <= abs(y) <= 105: continue
            s = '1' if y > 0 else '-1'; vis = [x for x in arm[s] if not hid(x, f) and not x.name.endswith('_SHW')]
            r = rows.setdefault(c.name, [0, 0]); r[0] += 1
            if not vis: continue
            if any(g - REACH <= f <= r_ + REL for g, r_ in JOB.get((c.name, s), [])):
                sc.frame_set(f); n = (tv.matrix_world.to_3x3() @ tv.data.polygons[0].normal).normalized(); tc = sum((tv.matrix_world @ Vector(v) for v in tv.bound_box), Vector()) / 8; cp = (O.get('cam_' + S) or sc.camera).matrix_world.translation
                if (cp - tc).dot(n) < 0: n = -n
                w = tv.dimensions.x * .3; X = tv.matrix_world.to_3x3().col[0].normalized()
                if any((p - tc).dot(n) > .005 and abs((p - tc).dot(X)) < w for x in vis if x.type == 'CURVE' for p in pts(x)[:-1]): faults.setdefault(('FAROVER', c.name, s), []).append(f)
            else: faults.setdefault(('FARARM', c.name, s), []).append(f); plan.setdefault((c.name, s), set()).add(f); r[1] += 1
def span(L):
    out = []
    for f in L:
        if out and f == out[-1][1] + 1: out[-1][1] = f
        else: out.append([f, f])
    return ' '.join('f%d-%d' % tuple(x) for x in out[:8]) + (' ...' if len(out) > 8 else '')
print('FARHIDE', 'FAIL' if faults else 'OK' if rows else 'NOBODY ANGLED', '%d characters angled on %d frames' % (len(rows), sum(r[0] for r in rows.values())))
for (k, c, s), L in faults.items(): print('  ', k, c, 'arm', s, '%d frames' % len(L), span(L))
json.dump([dict(kind=k, ch=c, arm=s, frames=L) for (k, c, s), L in faults.items()], open(OUTJ, 'w'))
if FIX:
    for (c, s), F in plan.items():
        L = [x for x in [O.get('%s_n3%s' % (c, s))] + list(O['%s_h3%s' % (c, s)].children_recursive) + [o for o in O if re.match(re.escape(c) + r'_(armcap|cap)\w*%s$' % s, o.name)] if x and x.type in ('MESH', 'CURVE')]
        for x in list(L):
            t = O.get(x.name + '_SHW')
            if t and t not in L: L.append(t)
        for x in L:
            fr = sorted({g for f in F for g in (f, f + 1)}); st = {f: 1.0 if f in F else float(hid(x, f)) for f in fr}
            if not x.animation_data: x.animation_data_create()
            if not x.animation_data.action: x.animation_data.action = bpy.data.actions.new(x.name + 'Action')
            fc = x.animation_data.action.fcurves.find('hide_render') or x.animation_data.action.fcurves.new('hide_render')
            for f, v in st.items(): k = fc.keyframe_points.insert(f, v, options={'FAST'}); k.interpolation = 'CONSTANT'
            fc.update()
        print('FARHIDE_FIX', c, 'arm', s, 'off on', len(F), 'frames')
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX)
