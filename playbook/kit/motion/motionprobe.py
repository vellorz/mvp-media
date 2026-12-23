"""motionprobe.py (track M, mock run Dec 19 2026). Dumps, per frame and per character, the world positions of every rig part the
motion checks need, so walkphase / idlecheck / bodycohesion / handprop run outside Blender in seconds.
  blender -b X.blend -P motionprobe.py -- OUT.json [SHOTS=S04,S11] [F0= F1=]
Rig (rvk7 / Sample A): root S##_name (empty, location) > _whole (loc/scale) > _lean (rot) > _ap+-1 shoulder (FK arm card arm+-1_arm, elbow _el+-1,
hand mesh _h+-1_hand) and _h3+-1 hand target (noodle arm, hand meshes _h3+-1_hand*), _hp head pivot (face cards d_*); legs = walk cards
_body_blegswk* or walkrig tubes _wleg+-1 (+F foot bar); held props = objects with custom prop 'held_by' or named *held_* under the character.
Output: {"fps", "shots", "cam": {f: [4x4 world, lens, sensor, resx, resy]}, "chars": {ch: {"shot", "walkspans", "frames": {f: rec}}}}
rec = {root, lean, head, sh-1, sh1, hand-1, hand1, hv-1, hv1 (visible hand mesh name), foot-1, foot1 (wleg ankle or null), face (visible
face card), body (visible body/leg card names), props {name: [x,y,z, qw,qx,qy,qz]}, vis (any mesh of the character renders)}
"""
import bpy, sys, os, re, json
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = argv[0]; KW = dict(a.split('=', 1) for a in argv[1:] if '=' in a)
O = bpy.data.objects; sc = bpy.context.scene
SH = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {k: list(v) for k, v in dict(sc['shots']).items()}
want = set(filter(None, KW.get('SHOTS', os.environ.get('SHOTS', '')).split(',')))
def hfc(o):
    ad = o.animation_data
    return ad.action.fcurves.find('hide_render') if ad and ad.action else None
def visible(o, f):
    fc = hfc(o)
    v = (fc.evaluate(f) < .5) if fc else (not o.hide_render)
    p = o.parent
    return v
def W(o): return [round(x, 5) for x in o.matrix_world.translation]
def Q(o):
    q = o.matrix_world.to_quaternion(); return [round(x, 5) for x in q]
roots = [o for o in O if o.type == 'EMPTY' and o.parent is None and O.get(o.name + '_hp') and re.match(r'S\w+?_[^_]+$', o.name)]
out = {'fps': sc.render.fps, 'shots': SH, 'cam': {}, 'chars': {}}
for S, (a, b) in sorted(SH.items()):
    if want and S not in want: continue
    a = int(KW.get('F0', a)); b = int(KW.get('F1', b))
    chs = [r for r in roots if r.name.startswith(S + '_')]
    if not chs: continue
    meshes = {r.name: [c for c in r.children_recursive if c.type in ('MESH', 'CURVE')] for r in chs}
    legs = {r.name: {lg: O.get(f'{r.name}_wleg{lg:+d}') for lg in (1, -1)} for r in chs}
    props = {r.name: [o for o in O if (o.get('held_by') == r.name) or (o.name.startswith(r.name + '_') and 'held' in o.name.lower() and o.type in ('MESH', 'EMPTY'))] for r in chs}
    for r in chs:
        out['chars'][r.name] = {'shot': S, 'walkspans': json.loads(r.get('walkspans', '[]')), 'frames': {}}
    for f in range(a, b + 1):
        sc.frame_set(f)
        cam = bpy.data.objects.get('cam_' + S) or sc.camera
        out['cam'][f] = [[round(x, 5) for x in row] for row in cam.matrix_world] + [[cam.data.lens, cam.data.sensor_width, sc.render.resolution_x, sc.render.resolution_y]]
        dg = bpy.context.evaluated_depsgraph_get()
        for r in chs:
            ch = r.name; g = lambda s: O.get(ch + s)
            rec = {'root': W(r)}
            for k, s in (('whole', '_whole'), ('lean', '_lean'), ('head', '_hp')):
                o = g(s); rec[k] = W(o) if o else None
            for sd in ('-1', '1'):
                o = g('_ap' + sd); rec['sh' + sd] = W(o) if o else None
                hv = None; hp_ = None
                for c in meshes[ch]:
                    if re.search(r'_h3?' + re.escape(sd) + r'_hand', c.name) and not c.name.endswith('_SHW') and visible(c, f):
                        hv = c.name; hp_ = W(c); break
                if hp_ is None:
                    o = g('_h3' + sd); hp_ = W(o) if o else None
                rec['hand' + sd] = hp_; rec['hv' + sd] = hv
            for lg in (1, -1):
                lo = legs[ch][lg]; ft = None
                if lo and visible(lo, f):
                    ev = lo.evaluated_get(dg)
                    try:
                        pts = ev.data.splines[0].points
                        ft = [round(x, 5) for x in (lo.matrix_world @ pts[len(pts) - 1].co.xyz)]
                    except Exception: ft = None
                rec['foot%+d' % lg] = ft
            vis = [c.name for c in meshes[ch] if not c.name.endswith('_SHW') and visible(c, f)]
            hp = g('_hp')
            rec['face'] = [n for n in vis if hp and n.startswith(ch + '_d_')]
            rec['body'] = [n for n in vis if '_body' in n or '_btop' in n]
            rec['arms'] = [n for n in vis if re.search(r'_(arm|noodle|n3)', n)]
            rec['vis'] = bool(vis)
            rec['props'] = {p.name: W(p) + Q(p) for p in props[ch] if p.type == 'EMPTY' or visible(p, f)}
            out['chars'][ch]['frames'][f] = rec
    print('PROBE', S, a, b, len(chs), flush=True)
json.dump(out, open(OUT, 'w'))
print('MOTIONPROBE_OK', OUT, len(out['chars']))
