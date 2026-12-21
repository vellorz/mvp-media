# lipflap.py (track C check, owner Dec 21 07:10Z): THE QUOTED CHARACTER SAYS IT, LIKE RICK.
# For every quoted/reported line in QUOTES (lipplan.py output) and every on-screen character playing that role, over the line window
# (first word +2 f .. last word end) on frames where his face is visible:
#   1 coverage   talk mouths (+t<M> drawings) on >= 70 % of the window          (Rick: lips move on quoted and reported lines)
#   2 rate       4.5-7.5 mouth changes/s on lines >= 0.4 s, median run 3-6 f, no shape held > 10 f except the last word
#                (<= 21 f)   (Q16 Dec 21, frame-measured on Rick #22/#35: ~6 changes/s, holds 2-10 f median ~4, last word held 0.4-0.7 s)
#   3 variety    >= 4 different shapes on lines >= 1 s, >= 2 on shorter lines    (Rick: 4-6 shapes)
#   4 no A-B-A-B ping-pong                                                       (FM1 R2)
#   5 same face  the expression under the mouth (<key> before +t) does not change inside a word (rule 575: only the mouth moves)
#   6 quiet      no talk mouth more than 6 f outside every line                  (Rick: the narrator is never lip-synced)
# Rule 698: tests/test_lipflap.py builds a timeline from Rick's measured #22 line (12 changes in 1.9 s, held last word) -> PASS, and the
# owner's fault (quoted line, mouth shut) -> FAIL.
#   blender -b X.blend -P checks/lipflap.py -- QUOTES.json [REPORT.json]     env SHOTS
#   python3 checks/lipflap.py TIMELINE.json QUOTES.json [REPORT.json]          (TIMELINE {ch: {frame: drawing_or_null}})
import sys, os, re, json
from statistics import median


def shape(d):
    m = re.search(r'\+t([A-Z])(?:~|@|$)', d or '')
    return m.group(1) if m else None


def base_key(ch, d):
    k = d[len(ch) + 3:] if d.startswith(ch + '_d_') else d
    return re.split(r'\+t[A-Z]|~|@', k.replace('+browup', ''))[0]


def judge(tl, Q):
    rep = {'lines': [], 'verdict': 'PASS'}
    windows = {}
    for line in Q['lines']:
        f0 = min(w[0] for w in line['words']) + 2
        f1 = max(max(w[1] for w in line['words']), f0 + 5)
        chars = [ch for ch in tl if line['ch'].lower() in ch.lower()]
        for ch in chars:
            fr = {int(k): v for k, v in tl[ch].items()}
            seen = [f for f in range(f0, f1 + 1) if fr.get(f)]
            if not seen: continue                      # not on screen for this line: nothing to say with
            windows.setdefault(ch, []).append((f0 - 2, f1 + 6))
            sh = [shape(fr[f]) for f in seen]
            talk = [s for s in sh if s and s != 'C']
            cov = sum(1 for s in sh if s) / len(seen)
            runs = []; cur = None
            for f in seen:
                s = shape(fr[f])
                if cur and cur[0] == s and cur[2] == f - 1: cur[1] += 1; cur[2] = f
                else: cur = [s, 1, f]; runs.append(cur)
            oruns = [n for s, n, _ in runs if s and s != 'C']
            seq = [s for s, n, _ in runs if s]
            pingpong = any(seq[i] == seq[i + 2] and seq[i + 1] == seq[i + 3] for i in range(len(seq) - 3))
            words = {f for w in line['words'] for f in range(w[0], w[1] + 1)}
            keys = {base_key(ch, fr[f]) for f in seen if f in words and fr.get(f)}
            dur = (f1 - f0 + 1) / Q.get('fps', 30)
            need = 4 if dur >= 1.0 else 2
            why = []
            if cov < 0.70: why.append('mouth moves on %.0f %% of the line (< 70 %%)' % (100 * cov))
            lastw = max(w[0] for w in line['words'])
            fps = Q.get('fps', 30)
            inner = [r for r in runs[1:-1]]                    # first/last run are cut by the window edges
            if oruns and not (3 <= median(oruns) <= 6): why.append('median shape run %.1f f (Rick 3-6)' % median(oruns))
            for s_, n_, e_ in runs:
                if s_ and s_ != 'C' and n_ > (21 if e_ >= lastw else 10): why.append('a mouth shape held %d f' % n_); break
            if dur >= 0.4 and len(seen) == f1 - f0 + 1:
                lw = [w for w in line['words'] if w[0] == lastw][0]
                held = max((n_ for s_, n_, e_ in runs if e_ >= lastw and n_ > 10), default=0)
                span = (f1 - f0 + 1 - held) / fps
                rate = (len(runs) - 1 - (1 if held else 0)) / span if span > 0.2 else 6
                if not (4.5 <= rate <= 7.5): why.append('%.1f mouth changes/s (Rick 4.5-7.5)' % rate)
            if len(set(talk)) < need: why.append('%d shapes (< %d)' % (len(set(talk)), need))
            if pingpong: why.append('A-B-A-B mouth ping-pong')
            if len(keys) > 2: why.append('expression changes under the talking mouth: %s' % sorted(keys))
            r = dict(ch=ch, text=line.get('text', ''), window=[f0, f1], coverage=round(cov, 2),
                     median_run=median(oruns) if oruns else None, shapes=sorted(set(talk)), why=why,
                     verdict='FAIL' if why else 'PASS')
            if why: rep['verdict'] = 'FAIL'
            rep['lines'].append(r)
    # 6 quiet: talk mouths outside every line window
    for ch, fr in tl.items():
        w = windows.get(ch, [])
        out = [int(f) for f, d in fr.items() if shape(d) and shape(d) != 'C' and not any(a <= int(f) <= b for a, b in w)]
        if out:
            rep['verdict'] = 'FAIL'
            rep['lines'].append(dict(ch=ch, text='(outside quotes)', why=['talk mouth on %d frames outside every quoted line, first f%d' % (len(out), min(out))], verdict='FAIL'))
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
        for r in [o for o in O if o.type == 'EMPTY' and any(x.name.startswith(o.name + '_d_') for x in O) and (S == 'ALL' or o.name.startswith(S + '_'))]:
            ch = r.name
            faces = [o for o in O if o.name.startswith(ch + '_d_') and o.type == 'MESH' and not o.name.endswith('_SHW')]
            d = tl.setdefault(ch, {})
            for f in range(a, b + 1):
                v = [o.name for o in faces if not hid(o, f)]
                d[f] = v[0] if len(v) == 1 else ('|'.join(sorted(v)) if v else None)
    return tl


if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    try:
        import bpy
        inside = bool(bpy.data.filepath)
    except ImportError:
        inside = False
    if inside:
        tl = from_blend(); Q = json.load(open(argv[0])); out = argv[1] if len(argv) > 1 else None
    else:
        tl = json.load(open(argv[0])); Q = json.load(open(argv[1])); out = argv[2] if len(argv) > 2 else None
    rep = judge(tl, Q)
    for r in rep['lines']:
        print('LIPFLAP', r['ch'], '"%s"' % r['text'], r.get('coverage'), r.get('median_run'), r.get('shapes'), r['verdict'], '; '.join(r['why']))
    print('LIPFLAP', rep['verdict'])
    if out: json.dump(rep, open(out, 'w'), indent=1)
    sys.exit(0 if rep['verdict'] == 'PASS' else 1)
