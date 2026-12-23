"""limbcount.py (track M, owner Dec 20 21:51Z: "pictures with characters that have multiple pairs of limbs ... absurd").
Every frame, every visible character must show exactly ONE body, ONE pair of legs and ONE arm per side (Rick: one bean, two noodle
legs, two noodle arms; crossed arms = one _armsX card replacing both arms). Counts only parts that really render: hide_render off,
visible to the camera, non-zero scale (the FK _noodle curves are kept at scale 0 in our rig and do not count).
  body   : _body (full card, has its own legs) | _btop* (torso incl. turn twins _btop_y+NNN, _btop_q*) | _bodysit*
  legs   : _body (full card) | _body_blegs* cards | _wleg+-1 curves (walkrig; +F far twin is the same leg) | _bodysit*
  arm sd : _n3<sd> (IK noodle) | _noodle<sd> (FK noodle, if scaled) | _arm<sd>_arm* (FK arm card) | _armsX* (covers both sides)
FAIL: more than one body source, more than one leg source, more than one arm source on a side, or a visible hand with no arm.
--fix keys hide_render (CONSTANT) so the rig's own parts win: torso+legs over the full _body card, IK noodle over FK arm card/noodle,
_armsX over both arms, walkrig legs over leg cards. Run right after assembly and again at the end of the chain (turn passes swap cards).
  blender -b X.blend -P limbcount.py -- OUT.json [--shots S05,S06] [--fix OUT.blend]
"""
import bpy, sys, re, json
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
SHOTS = set(filter(None, (arg('--shots', '') or '').split(','))); FIX = arg('--fix')
O = bpy.data.objects; sc = bpy.context.scene
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_whole') and (O.get(o.name + '_ap1') or O.get(o.name + '_n31'))]
def shown(o):
    if o.hide_render or not o.visible_camera or '_SHW' in o.name: return False
    s = o.matrix_world.to_scale()
    return abs(s.x * s.y * s.z) > 1e-9
def parts(ch):
    n = ch.name; P = {}
    for o in list(ch.children_recursive) + [x for x in O if x.name.startswith(n + '_wleg')]:
        if o.type not in ('MESH', 'CURVE') or '_SHW' in o.name: continue
        k = o.name[len(n) + 1:]
        if re.fullmatch(r'body', k): P.setdefault('body_full', []).append(o)
        elif re.match(r'btop', k): P.setdefault('torso', []).append(o)
        elif re.match(r'bodysit', k): P.setdefault('sit', []).append(o)
        elif re.match(r'body_blegs', k): P.setdefault('legcard', []).append(o)
        elif re.match(r'wleg[+-]1', k): P.setdefault('wleg', []).append(o)
        elif re.match(r'armsX', k): P.setdefault('armsX', []).append(o)
        else:
            m = re.match(r'(n3|noodle|arm)(-?1)(_arm.*)?$', k)
            if m and (m.group(1) != 'arm' or m.group(3)): P.setdefault('arm' + m.group(2) + ':' + m.group(1), []).append(o)
            m = re.match(r'h3?(-?1)_hand', k)
            if m: P.setdefault('hand' + m.group(1), []).append(o)
    return P
faults = []; plan = {}   # plan[obj] = {frame: hide}
rows = {}
for S, (f0, f1) in sorted(shots.items()):
    if SHOTS and S not in SHOTS: continue
    cs = [c for c in chars if c.name.split('_')[0] == S]
    PS = {c.name: parts(c) for c in cs}
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        for c in cs:
            if c.hide_render: continue
            P = PS[c.name]; V = {k: [o for o in v if shown(o)] for k, v in P.items()}
            if not any(V.values()): continue
            r = rows.setdefault(c.name, dict(frames=0, bad=0, worst=None))
            r['frames'] += 1; why = []; hide = []
            body = [k for k in ('body_full', 'torso', 'sit') if V.get(k)]
            if len(body) > 1:
                why.append('bodies %s' % body)
                if 'body_full' in body: hide += V['body_full']
            legsrc = [k for k in ('body_full', 'legcard', 'wleg', 'sit') if V.get(k)]
            nlegcards = len(V.get('legcard', []))
            if len(legsrc) > 1 or nlegcards > 1:
                why.append('legs %s%s' % (legsrc, ' (%d leg cards)' % nlegcards if nlegcards > 1 else ''))
                if V.get('wleg'): hide += V.get('legcard', []) + V.get('body_full', [])
                elif V.get('legcard') and V.get('body_full'): hide += V['body_full']
                if nlegcards > 1 and not V.get('wleg'): hide += V['legcard'][1:]
            for sd in ('-1', '1'):
                srcs = [k.split(':')[1] for k in V if k.startswith('arm' + sd + ':') and V[k]]
                if V.get('armsX'):
                    if srcs: why.append('arm%s %s + armsX' % (sd, srcs)); hide += sum((V['arm' + sd + ':' + s] for s in srcs), [])
                elif len(srcs) > 1:
                    why.append('arm%s %s' % (sd, srcs))
                    keep = 'n3' if 'n3' in srcs else srcs[0]
                    hide += sum((V['arm' + sd + ':' + s] for s in srcs if s != keep), [])
                elif not srcs and V.get('hand' + sd):
                    why.append('hand%s with no arm' % sd)
            if why:
                r['bad'] += 1
                if r['worst'] is None: r['worst'] = (f, why)
                for o in hide: plan.setdefault(o.name, {})[f] = True
total = sum(r['frames'] for r in rows.values()); bad = {k: r for k, r in rows.items() if r['bad']}
print('LIMBCOUNT %s %d/%d characters clean | %d bad character-frames of %d' % ('OK' if not bad else 'FAIL', len(rows) - len(bad), len(rows), sum(r['bad'] for r in bad.values()), total))
for k, r in bad.items(): print('  EXTRA LIMBS', k, '%d frames, first f%d: %s' % (r['bad'], r['worst'][0], '; '.join(r['worst'][1])))
json.dump(dict(rows=rows), open(OUTJ, 'w'), indent=1, default=str)
if FIX and plan:
    for n, D in plan.items():
        o = O[n]
        if not o.animation_data: o.animation_data_create()
        A = o.animation_data.action or bpy.data.actions.new(n + 'Action'); o.animation_data.action = A
        fc = A.fcurves.find('hide_render') or A.fcurves.new('hide_render')
        fr = sorted(D); orig = {f + 1: fc.evaluate(f + 1) if len(fc.keyframe_points) else float(o.hide_render) for f in fr if (f + 1) not in D}
        for f in fr:
            prev = orig.get(f + 1)
            kp = fc.keyframe_points.insert(f, 1.0, options={'REPLACE', 'FAST'}); kp.interpolation = 'CONSTANT'
            if (f + 1) not in D:                         # restore the original value right after the run
                kp2 = fc.keyframe_points.insert(f + 1, prev, options={'REPLACE', 'FAST'}); kp2.interpolation = 'CONSTANT'
        fc.update()
    print('LIMBFIX hid extra parts on %d objects' % len(plan))
    sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX); print('LIMBFIX_OK', FIX)
