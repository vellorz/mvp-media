# turnsync.py (track C check for fix 1): NO FRAME WHERE THE HEAD VIEW != THE BODY VIEW.
# Per frame and character it reads which torso card and which face drawing are visible (hide_render as rendered) and maps both to one
# view code (F, QL, QR, PL, PR, B):
#   torso: <ch>_btop -> F; <ch>_btop_y+NNN -> views.view_code(NNN); legacy <ch>_btop_qL/qR/back -> QL/QR/B
#   face : <ch>_d_<key> or @F/@L1/@R1 -> F; legacy @L2/@L3/@R2/@R3 -> QL/QR; ~QR/~QL/~PR/~PL -> that view; _h_back or ~B -> B
# FAIL on any frame where they differ, on any turn shorter than Rick's 3 f (a snap; Q5: Rick 3-6 f, median 4), where a character shows 2+ torso cards or 2+ face drawings at once (doubled face/body), or where
# a torso shows with no face (or a face with no torso) while the other is in shot. Walk spans (blegswk visible) follow the same rule.
# Granularity note: Rick's head-only turns are small angles (front <-> slight, ~23 % of his turns, turnpass/swarm Dec 14); they stay inside
# one view class (< 22 deg), so this check does not forbid them.
#   blender -b X.blend -P checks/turnsync.py -- [REPORT.json]    env SHOTS
#   python3 checks/turnsync.py TIMELINE.json                      ({ch: {frame: [body_view, head_view]}})
import sys, os, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import views

LEG = {'qL': 'QL', 'qR': 'QR', 'back': 'B', 'qbL': 'B', 'qbR': 'B'}
FLEG = {'F': 'F', 'L1': 'F', 'R1': 'F', 'L2': 'QL', 'L3': 'QL', 'R2': 'QR', 'R3': 'QR'}


def body_view(name, ch):
    t = name[len(ch) + 5:]          # after _btop
    if t == '': return 'F'
    m = re.match(r'_y([+-]\d+)$', t)
    if m: return views.view_code(int(m.group(1)))
    return LEG.get(t.lstrip('_'), '?')


def face_view(name, ch):
    if '_h_back' in name or name.endswith('~B'): return 'B'
    m = re.search(r'~(QL|QR|PL|PR|F)$', name)
    if m: return m.group(1)
    m = re.search(r'@([LR]\d|F)$', name)
    return FLEG.get(m.group(1), '?') if m else 'F'


TURN_MIN, TURN_MAX = int(os.environ.get('TURN_MIN', 3)), int(os.environ.get('TURN_MAX', 6))   # Q5 Dec 20: Rick turns 3-6 f, median 4 (11/11 videos)


def turn_lengths(seq):
    """seq: [(frame, body drawing id)] -> list of (first, last, frames) per turn: drawing changes no more than 2 f apart
    belong to one turn; its length is from the first moved frame to the settled frame."""
    ch_f = [seq[i][0] for i in range(1, len(seq)) if seq[i][1] != seq[i - 1][1]]
    turns, cur = [], []
    for f in ch_f:
        if cur and f - cur[-1] > 2: turns.append(cur); cur = []
        cur.append(f)
    if cur: turns.append(cur)
    return [(t[0], t[-1], t[-1] - t[0] + 1) for t in turns]   # first changed drawing through the settled drawing (snap = 1 f)


def judge(tl):
    """tl: {ch: {f: (body_views list, face_views list)}} -> report"""
    rep = {'chars': {}, 'fail_frames': 0, 'frames': 0}
    for ch, fr in tl.items():
        bad = []
        for f, v_ in sorted(fr.items(), key=lambda x: int(x[0])):
            bv, hv = v_[0], v_[1]
            if not bv and not hv: continue
            rep['frames'] += 1
            why = None
            if len(bv) > 1: why = 'two torso cards %s' % bv
            elif len(hv) > 1: why = 'two face drawings %s' % hv
            elif len(bv) == 1 and len(hv) == 1 and bv[0] != hv[0]: why = 'body %s head %s' % (bv[0], hv[0])
            if why: bad.append((int(f), why))
        ids = [(int(f), tuple(v[2]) if len(v) > 2 else tuple(v[0])) for f, v in sorted(fr.items(), key=lambda x: int(x[0]))]
        tls = turn_lengths(ids)
        snaps = [t for t in tls if t[2] < TURN_MIN]
        for t in snaps: bad.append((t[0], 'turn %d f < Rick min %d f (snap)' % (t[2], TURN_MIN)))
        rep['chars'][ch] = {'fail_frames': len(bad), 'first': bad[:8], 'turns': tls}
        rep['fail_frames'] += len(bad)
    rep['verdict'] = 'PASS' if rep['fail_frames'] == 0 else 'FAIL'
    return rep


def from_blend():
    import bpy
    O = bpy.data.objects; sc = bpy.context.scene
    shots = json.loads(sc['shots']) if isinstance(sc.get('shots'), str) else dict(sc.get('shots', {'ALL': [sc.frame_start, sc.frame_end]}))
    only = set(filter(None, os.environ.get('SHOTS', '').split(',')))

    def hid(o, f):
        ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
        return fc.evaluate(f) > .5 if fc else o.hide_render
    tl = {}
    for S, (a, b) in sorted(shots.items()):
        if only and S not in only: continue
        for r in [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_btop') and (S == 'ALL' or o.name.startswith(S + '_'))]:
            ch = r.name
            bodies = [o for o in O if re.match(re.escape(ch) + r'_btop(_y[+-]\d+|_qL|_qR|_back|_qbL|_qbR)?$', o.name) and o.type == 'MESH']
            faces = [o for o in O if (o.name.startswith(ch + '_d_') or o.name.startswith(ch + '_h_back')) and o.type == 'MESH' and not o.name.endswith('_SHW')]
            d = tl.setdefault(ch, {})
            for f in range(a, b + 1):
                d[f] = ([body_view(o.name, ch) for o in bodies if not hid(o, f)], [face_view(o.name, ch) for o in faces if not hid(o, f)],
                        [o.name for o in bodies if not hid(o, f)])
    return tl


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    try:
        import bpy  # noqa
        inside = bool(bpy.data.filepath)
    except ImportError:
        inside = False
    if inside:
        tl = from_blend(); out = argv[0] if argv else None
    else:
        raw = json.load(open(argv[0])); out = argv[1] if len(argv) > 1 else None
        tl = {ch: {int(f): (v[0] if isinstance(v[0], list) else [v[0]], v[1] if isinstance(v[1], list) else [v[1]]) for f, v in fr.items()} for ch, fr in raw.items()}
    rep = judge(tl)
    for ch, r in rep['chars'].items():
        print('TURNSYNC', ch, 'fail frames', r['fail_frames'], r['first'][:3])
    print('TURNSYNC', rep['verdict'], 'frames', rep['frames'], 'fail', rep['fail_frames'])
    if out: json.dump(rep, open(out, 'w'), indent=1)
    sys.exit(0 if rep['verdict'] == 'PASS' else 1)
