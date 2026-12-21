# exitface.py (track C, OWNER_ISSUE_CHECKS row 3): AFTER AN ACTION THE FACE MUST BE SEEN BEFORE THE WALK-OUT.
# Owner, Dec 21 22:30Z, about the gate closers: "I want their faces to already be visible after they close it and turn around ...
# they can then go to the side profile when they walk out of frame."
#   action end = last contact release of the character before the walk-out (X.contacts.json, the build's own list)
#   walk-out   = walking legs, moving root, and he leaves the frame, is hidden, or is last seen walking
#   seen face  = one head drawing at front or 3/4 (F, QL, QR), its centre inside the frame and nothing of the set in front of it
# FAIL: longest unbroken run of seen face between the action end and the walk-out's end is 0, or shorter than Rick's minimum.
# Rick's minimum lives in exitface_limit.json, written by --fit from his measured exits (odd videos set it, even videos test it).
# Without that file a run above 0 is NOT PROVEN, never PASS. A run of 0 fails either way: that is what the owner refused.
#   python3.11 checks/exitface.py X.blend X.contacts.json [REPORT.json]      (bpy module)
#   blender -b X.blend -P checks/exitface.py -- X.contacts.json [REPORT.json]
#   python3 checks/exitface.py --timeline T.json [REPORT.json]               (see judge() for the format)
#   python3 checks/exitface.py --fit exits.json                              exit codes: 0 PASS, 1 FAIL, 2 NOT PROVEN / REVIEW
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from turnsync import face_view
SEEN = ('F', 'QL', 'QR')
LIMIT = os.path.join(HERE, 'exitface_limit.json')


def longest(frames):
    """longest run of consecutive frames -> (length, first, last)"""
    best, start, prev = (0, None, None), None, None
    for f in sorted(frames):
        start = f if prev is None or f != prev + 1 else start
        prev = f
        if f - start + 1 > best[0]: best = (f - start + 1, start, f)
    return best


def judge(tl, limit_s=None):
    """tl: {'fps': 30, 'exits': [{'char', 'action_end': f or None, 'walk': [a, b], 'seen': [frames with the face seen]}]}"""
    fps, rows = tl.get('fps', 30), []
    for e in tl['exits']:
        r = dict(char=e['char'], action_end=e['action_end'], walk=e['walk'])
        if e['action_end'] is None:
            r.update(verdict='REVIEW', why='walks out, but no finished action is listed for him in the contacts file')
        else:
            n, a, b = longest([f for f in e['seen'] if e['action_end'] < f <= e['walk'][1]])
            r.update(seen_frames=n, seen_s=round(n / fps, 2), first=a, last=b)
            if n == 0: r.update(verdict='FAIL', why='face never seen between the action and the walk-out')
            elif limit_s is None: r.update(verdict='NOT PROVEN', why='Rick minimum not measured yet')
            elif n / fps + 1e-6 < limit_s: r.update(verdict='FAIL', why='face seen %.2f s, Rick minimum %.2f s' % (n / fps, limit_s))
            else: r.update(verdict='PASS', why='')
        rows.append(r)
    v = [r['verdict'] for r in rows]
    verdict = next((k for k in ('FAIL', 'NOT PROVEN', 'REVIEW') if k in v), 'PASS' if v else 'NO WALK-OUTS')
    return dict(verdict=verdict, limit_s=limit_s, exits=rows)


def fit(rows):
    """Q's exits -> limit. A row needs video, fps, action_end; face_first/face_last (null when he leaves without showing his face)."""
    ids = sorted({str(r['video']) for r in rows})
    def odd(v):
        m = re.findall(r'\d+', v) if re.fullmatch(r'\D*\d{1,3}\D*', v) else None
        return (int(m[0]) if m else ids.index(v) + 1) % 2 == 1
    secs = lambda r: 0. if r.get('face_first') is None or r.get('face_last') is None else (r['face_last'] - r['face_first'] + 1) / float(r['fps'])
    fitr, test = [r for r in rows if odd(str(r['video']))], [r for r in rows if not odd(str(r['video']))]
    shown = sorted(secs(r) for r in fitr if secs(r) > 0)
    if not shown: raise SystemExit('EXITFACE fit: no odd-numbered video shows a face before an exit')
    lim = shown[0]
    out = dict(limit_s=round(lim, 3), fit_videos=len({str(r['video']) for r in fitr}), fit_exits=len(fitr), fit_noface=sum(secs(r) == 0 for r in fitr),
               test_videos=len({str(r['video']) for r in test}), test_exits=len(test), test_pass=sum(secs(r) >= lim - 1e-6 for r in test),
               test_noface=[r['video'] for r in test if secs(r) == 0])
    out['proven'] = out['test_videos'] >= 7 and out['test_pass'] == out['test_exits']
    return out


def from_blend(contacts):
    import bpy
    from mathutils import Vector
    from bpy_extras.object_utils import world_to_camera_view as w2c
    sc, O = bpy.context.scene, bpy.data.objects
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else {'ALL': [sc.frame_start, sc.frame_end]}
    chars = [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_btop')]
    own = tuple(c.name + '_' for c in chars)

    def hid(o, f):
        fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
        return fc.evaluate(f) > .5 if fc else o.hide_render

    def alpha(o):       # flat picture cards: a ray hits their see-through corners too, so they can't count as cover
        return any(m and m.use_nodes and any(n.type == 'TEX_IMAGE' and n.outputs['Alpha'].is_linked for n in m.node_tree.nodes) for m in o.data.materials)

    def centre(o):
        return o.matrix_world @ (sum((Vector(c) for c in o.bound_box), Vector()) / 8)

    def covered(p, f):
        cam, dg = sc.camera.matrix_world.translation.copy(), bpy.context.evaluated_depsgraph_get()
        src, left = cam, (p - cam).length - .02
        d = (p - cam).normalized()
        for _ in range(40):
            ok, loc, _n, _i, o, _m = sc.ray_cast(dg, src, d, distance=left)
            if not ok: return None
            if not (o.name.startswith(own) or hid(O[o.name], f) or alpha(O[o.name])): return o.name
            step = (loc - src).length + .002
            src, left = src + d * step, left - step
            if left <= 0: return None
        return None
    exits = []
    for S, (a, b) in sorted(shots.items()):
        b = min(b, sc.frame_end)
        for r in chars:
            ch = r.name
            if S != 'ALL' and not ch.startswith(S + '_'): continue
            legs = [o for o in O if o.type in ('MESH', 'CURVE') and re.match(re.escape(ch) + r'_(body_blegswk\d|wleg[+-])', o.name)
                    and not o.name.endswith('_SHW')]     # walking legs: drawn cards (B) or bent tubes (M)
            faces = [o for o in O if o.type == 'MESH' and not o.name.endswith('_SHW') and o.name.startswith((ch + '_d_', ch + '_h_back'))]
            tops = [o for o in O if o.type == 'MESH' and re.fullmatch(re.escape(ch) + r'_btop(_y[+-]\d+|_qL|_qR|_back)?', o.name)]
            wk = [f for f in range(a, b + 1) if any(not hid(o, f) for o in legs)]
            spans = []
            for f in wk:                                        # walk cycles leave gaps of a few frames between leg drawings
                if spans and f - spans[-1][1] <= 4: spans[-1][1] = f
                else: spans.append([f, f])

            def look(f):
                sc.frame_set(f)
                t = [o for o in tops if not hid(o, f)]
                p = centre(t[0]) if t else None
                c = w2c(sc, sc.camera, p) if p else None
                return (p, bool(c and c.z > 0 and -.05 <= c.x <= 1.05 and -.05 <= c.y <= 1.05))
            for w0, w1 in spans:
                p0, in0 = look(w0)
                last = w1
                while last > w0 and not look(last)[1]: last -= 1
                p1, _ = look(last)
                gone = last < w1 or not any(look(f)[1] for f in range(w1 + 1, min(b, w1 + 12) + 1))
                if not (in0 and p0 and p1 and gone and (p1 - p0).length > .3): continue
                rel = [c['release'] for c in contacts if c['char'] == ch and a <= c['release'] <= w0 + 3]
                end = max(rel) if rel else None
                seen, cover = [], {}
                for f in range(end + 1 if end is not None else w0, last + 1):
                    on = [o for o in faces if not hid(o, f)]
                    if len(on) != 1 or face_view(on[0].name, ch) not in SEEN: continue
                    sc.frame_set(f)
                    p = centre(on[0]); c = w2c(sc, sc.camera, p)
                    if not (c.z > 0 and 0 <= c.x <= 1 and 0 <= c.y <= 1): continue
                    o = covered(p, f)
                    if o: cover[o] = cover.get(o, 0) + 1
                    else: seen.append(f)
                exits.append(dict(char=ch, action_end=end, walk=[w0, last], seen=seen, covered_by=cover))
    return dict(fps=sc.render.fps / sc.render.fps_base, exits=exits)


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if argv[0] == '--fit':
        res = fit(json.load(open(argv[1]))); json.dump(res, open(LIMIT, 'w'), indent=1); print('EXITFACE fit', res); sys.exit(0 if res['proven'] else 2)
    if argv[0] == '--timeline':
        tl, out = json.load(open(argv[1])), argv[2:]
    else:
        import bpy
        if argv[0].endswith('.blend'): bpy.ops.wm.open_mainfile(filepath=os.path.abspath(argv.pop(0)))
        tl, out = from_blend(json.load(open(argv[0]))), argv[1:]
    lim = json.load(open(LIMIT)) if os.path.exists(LIMIT) else {}
    rep = judge(tl, lim.get('limit_s'))
    for r in rep['exits']: print('EXITFACE', r['verdict'], r['char'], 'action ends', r['action_end'], 'walks out', r['walk'], 'face seen', r.get('seen_frames'), 'f', r['why'])
    print('EXITFACE', rep['verdict'], 'walk-outs', len(rep['exits']), 'minimum', rep['limit_s'])
    if out: json.dump(dict(rep, raw=tl), open(out[0], 'w'), indent=1)
    sys.exit({'PASS': 0, 'NO WALK-OUTS': 0, 'FAIL': 1}.get(rep['verdict'], 2))
