# stancevary.py (track C, OWNER_ISSUE_CHECKS row 17). Owner, Dec 21 22:46Z: "the neutral stance, they all are like identical ... one foot
# a little in front of the other ... similar to how Rick does it and how he keeps it fresh and unique throughout."
# Reads what is DRAWN: the visible standing-leg card of every resting character and where both hands are, once per held picture.
#   WALKCARD a resting person stands on a frame of the walk (<kind>_blegsw1/2): the cause of the fault, everybody froze mid-step
#   TWINS    two people in one shot with the same legs (gap and knee within .06 HW) and the same arms (both hands within .25 HW)
#   HALFSTEP more than a quarter of the people have one sole > .10 HW below the other (Rick 7 of 44); one alone is a WARN
#   SAME     one stance (legs + arms) is shared by more than a quarter of the different people, from 5 people up (Rick: 3 of 44 at most)
#   GAP      ankles further apart than Rick's widest resting tenth; WARN, a wide stance can be on purpose
#   STUCK    one person keeps one stance through 4 shots or more; WARN (Rick changes it when the scene changes)
# Rick, assets/rick_stances.csv: 44 standing people in 20 videos, read by eye from stills on a grid (+-.05 HW). Limits come from the odd
# videos, --rick tests the even ones. Known exception: #28 @32 s, two riders strapped into the same seat stand alike.
#   python3.11 checks/stancevary.py X.blend [REPORT.json]     |  python3 checks/stancevary.py --rick
#   python3 checks/stancevary.py --all REPORT.json ...        the whole video: SAME over all journeys together
import sys, os, re, json, csv
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
STEP, LEGTOL, HANDTOL, MAXGAP, MAXSHARE, HALFMAX = .10, .06, .25, .55, .25, .25


def same_legs(p, q): return p['card'] == q['card'] or all(abs(p[k] - q[k]) <= LEGTOL for k in ('gap', 'bend', 'dy')) and p['crossed'] == q['crossed']
def same_arms(p, q):
    if 'arms' in p: return sorted(p['arms']) == sorted(q['arms'])
    return all(abs(a - b) <= HANDTOL for h, g in zip(p['hands'], q['hands']) for a, b in zip(h, g))


def who(r): return re.sub(r'^S\d+_', '', r['char'])                # S19_shopman and S20_shopman are one person


def judge(rows):
    """rows: [{char, shot, frame, card, gap, dy, bend, crossed, hands: [[x, y], [x, y]]}], one per person and shot (or held stance)"""
    fail, warn = [], []
    people = []                                             # one entry per person and stance, however many shots he keeps it
    for r in rows:
        if not any(who(r) == who(p) and same_legs(r, p) and same_arms(r, p) for p in people): people.append(r)
    half = [r for r in people if r['dy'] > STEP]
    for r in rows:
        if re.match(r'blegs(w|wk|W|K)\w*\d$', r['card']): fail.append('WALKCARD %s %s f%s: stands on walk frame %s' % (r['shot'], r['char'], r['frame'], r['card']))
        if r['gap'] > MAXGAP: warn.append('GAP %s f%s: ankles %.2f HW apart' % (r['char'], r['frame'], r['gap']))
    for r in half: warn.append('HALFSTEP %s f%s: one foot %.2f HW lower' % (r['char'], r['frame'], r['dy']))
    if len(people) >= 5 and len(half) / len(people) > HALFMAX: fail.append('HALFSTEP %d of %d people stand in a half-step' % (len(half), len(people)))
    for ch in sorted({who(r) for r in rows}):
        mine = [r for r in rows if who(r) == ch]
        if len({r['shot'] for r in mine}) >= 4 and all(same_legs(mine[0], r) and same_arms(mine[0], r) for r in mine): warn.append('STUCK %s: one stance in %d shots' % (ch, len(mine)))
    for i, p in enumerate(rows):
        for q in rows[i + 1:]:
            if p['shot'] == q['shot'] and p['char'] != q['char'] and abs(p['frame'] - q['frame']) <= 45 and same_legs(p, q) and same_arms(p, q):
                fail.append('TWINS %s + %s in %s f%s: same legs, same arms' % (p['char'], q['char'], p['shot'], p['frame']))
    share = 0.
    if len({who(r) for r in people}) >= 5:
        n, r = max(((len({who(q) for q in people if same_legs(p, q) and same_arms(p, q)}), p) for p in people), key=lambda t: t[0])
        share = n / len({who(q) for q in people})
        if share > MAXSHARE: fail.append('SAME %d people stand like %s f%s' % (n, r['char'], r['frame']))
    return dict(verdict='FAIL' if fail else 'PASS' if rows else 'NOBODY RESTS', people=len(rows), top_share=round(share, 2), fail=fail, warn=warn, rows=rows)


def rick(odd=None):
    out = []
    for r in csv.DictReader(open(os.path.join(HERE, '..', 'assets', 'rick_stances.csv'))):
        if odd is not None and (int(r['video']) % 2 == 1) != odd: continue
        v = {k: float(r[k]) / float(r['hw']) for k in ('ankL', 'ankR', 'dy', 'bendL', 'bendR')}
        out.append(dict(char=r['still'], shot=r['video'] + '@' + r['still'].split('_')[-1], frame=0, card=r['still'], gap=abs(v['ankR'] - v['ankL']), dy=v['dy'],
                        bend=max(v['bendL'], v['bendR']), crossed=r['crossed'] == '1', arms=[r['armL'], r['armR']]))
    return out


def from_blend():
    import bpy, numpy as np
    from mathutils import Vector
    from bpy_extras.object_utils import world_to_camera_view as w2c
    import stancecards as SC
    sc, O = bpy.context.scene, bpy.data.objects; a, b = sc.frame_start, sc.frame_end
    marks = sorted({m.frame: m.name for m in sc.timeline_markers if a <= m.frame <= b}.items()) or [(a, 'ALL')]

    def hid(o, f):
        fc = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
        return fc.evaluate(f) > .5 if fc else o.hide_render
    seen = {}

    def legs(o):
        im = next(n.image for m in o.data.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image); k = im.name
        if k not in seen:
            s = re.search(r'_blegsS([a-z]+?)(face[RL])?\.png', k)
            if s and s.group(1) in SC.STANCES:
                t = SC.STANCES[s.group(1)]; seen[k] = dict(gap=abs(t['gap']), dy=0., bend=max(t.get('bend', (0,)), key=abs), crossed=t['gap'] < 0)
            else:
                W, H = im.size; px = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(px); seen[k] = SC.measure((px.reshape(H, W, 4)[::-1] * 255).astype(np.uint8))
        return dict(card=re.sub(r'^[^_]+_|face[RL]|\.png.*$', '', k), **{q: v if isinstance(v, bool) else float(v) for q, v in seen[k].items()})
    rows = []
    for r in sorted((o for o in O if o.type == 'EMPTY' and O.get(o.name + '_btop')), key=lambda o: o.name):
        ch = r.name; cards = [o for o in O if o.type == 'MESH' and re.fullmatch(re.escape(ch) + r'_body_blegs(_st\d+)?', o.name)]
        heads = [O.get(ch + '_hp'), O.get(ch + '_ap-1'), O.get(ch + '_ap1')]
        if not cards or None in heads: continue
        for i, (m0, name) in enumerate(marks):
            m1 = marks[i + 1][0] - 1 if i + 1 < len(marks) else b
            held = {}
            for f in range(m0, m1 + 1):
                on = [o for o in cards if not hid(o, f)]
                if len(on) == 1: held.setdefault(legs(on[0])['card'], []).append((f, on[0]))
            for fr in held.values():
                if len(fr) < 12: continue                                   # under .4 s nobody reads it as a stance
                f, o = fr[len(fr) // 2]; sc.frame_set(f); c = w2c(sc, sc.camera, O[ch + '_lean'].matrix_world.translation)
                if not (c.z > 0 and 0 <= c.x <= 1 and -.3 <= c.y <= 1.1): continue
                hw = O[ch + '_body_blegs'].dimensions.z * SC.HW / 1050 * 1.0; X = sc.camera.matrix_world.to_3x3() @ Vector((1, 0, 0)); hands = []
                for s in (-1, 1):
                    h, p = O.get(f'{ch}_h3{s}'), O[f'{ch}_ap{s}']
                    d = (h or p).matrix_world.translation - p.matrix_world.translation; hands.append([round(d.dot(X) / hw, 2), round(d.z / hw, 2)])
                rows.append(dict(char=ch, shot=name, frame=f, hands=hands, **legs(o)))
    return rows


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if argv[0] == '--rick':
        bad = 0
        for nm, odd in (('odd videos (set the limits)', True), ('even videos (test)', False)):
            R = rick(odd); vids = sorted({r['shot'].split('@')[0] for r in R}); f = [x for x in judge(R)['fail'] if not x.startswith('TWINS 28C')]; bad += len(f)
            print('STANCEVARY rick', nm, len(R), 'people', len(vids), 'videos, top share', judge(R)['top_share'], 'FAIL' if f else 'PASS', *judge(R)['fail'], sep=' | ')
        sys.exit(1 if bad else 0)
    if argv[0] == '--all': rows, out = [r for p in argv[1:] for r in json.load(open(p))['rows']], []
    else:
        import bpy
        if argv[0].endswith('.blend'): bpy.ops.wm.open_mainfile(filepath=os.path.abspath(argv.pop(0)))
        rows, out = from_blend(), argv
    rep = judge(rows)
    for r in rows: print('   ', r['shot'], r['char'], 'f%d' % r['frame'], r['card'], 'gap', round(r['gap'], 2), 'dy', round(r['dy'], 2), 'hands', r['hands'])
    for x in rep['fail']: print('STANCEVARY FAIL', x)
    for x in rep['warn']: print('STANCEVARY WARN', x)
    print('STANCEVARY', rep['verdict'], rep['people'], 'people-shots, top share', rep['top_share'])
    if out: json.dump(rep, open(out[0], 'w'), indent=1)
    sys.stdout.flush(); os._exit(0 if rep['verdict'] != 'FAIL' else 1)
