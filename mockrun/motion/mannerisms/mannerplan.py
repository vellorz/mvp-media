"""mannerplan.py (track M; owner Dec 21 21:15Z: a fixed approach to choosing mannerisms for what the narrator says, and to inventing
new ones). Claude fills in the beat sheet by READING the script (METHOD.md); this file brings Rick's numbers and catches bad plans.
  python3 mannerplan.py suggest BEATS.json WORDS.json            shortlist per line: what Rick did on lines with this meaning
  python3 mannerplan.py compile BEATS.json WORDS.json CUES.json  check the plan, then write narract cues + the face list
BEATS.json {"video", "rows": [{"line", "who", "at", "n"?, "meaning", "emotion", "object"?, "relation"?, "role"?, "move"?, "dir"?,
  "target"?, "hold"?, "rest"?: "why nothing moves", "why"?, "keep"?: {narract fields such as "clip_f"}}]}
Data: rick_beats.json (263 beats, 18 videos, track Q), moves.json (build_moves.py)."""
import json, os, re, sys, collections as C
D = os.path.dirname(os.path.abspath(__file__)); FPS = 30
RB = json.load(open(D + '/rick_beats.json')); RB = RB if isinstance(RB, list) else next(v for v in RB.values() if isinstance(v, list))
MV = json.load(open(D + '/moves.json'))
MEAN = sorted({b['meaning'] for b in RB}); REL = ('literal', 'reaction', 'added_gag', 'contrast', 'filler')
# hold (median, longest) and attack by emotion: MANNERISM_RULES.md section 2 + 3 (6 f reading steps)
EMO = dict(fear=(7, 19, 6), shock=(7, 19, 6), puzzled=(7, 25, 9), calm=(7, 16, 9), effort=(7, 19, 9), joy=(7, 31, 9), mockery=(13, 25, 9),
           tired=(19, 49, 12), anger=(13, 55, 9), pride=(13, 25, 15))
# p10-p90 of what Rick's parts travel (Q15); outside = too timid to read or bigger than he goes
BAND = dict(head_tilt=(6, 28), torso_tilt=(3, 30), hand=(.2, 1.4))
OWN = {'belly_laugh', 'recoil', 'startle', 'nod', 'knock', 'heave', 'headshake'}     # acts with their own measured timing in narract
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def word(W, w, n=1):
    k = 0
    for x in W:
        if norm(x['word']) == norm(w):
            k += 1
            if k == n: return round(x['start'] * FPS), round(x['end'] * FPS)
    raise SystemExit('word not in the voice-over: %s (n=%d)' % (w, n))
def shortlist(row, used):
    sc = C.Counter()
    for b in RB:
        k = b['kind']
        if k not in MV: continue
        if b['meaning'] == row['meaning']: sc[k] += 2
        if row['emotion'] in (b.get('emotion') or ''): sc[k] += 1
    out = []
    for k, v in sc.items(): out.append((round(v / (1 + 2 * used[k]), 1), k, 'body' if MV[k]['body'] else 'face'))
    ex = [b for b in RB if b['meaning'] == row['meaning'] and row['emotion'] in (b.get('emotion') or '')][:2]
    return sorted(out, reverse=True)[:6], ['%s f%d "%s" -> %s' % (b['video'], b['f_start'], b['narration'][:60], b['seen']) for b in ex]
def lint(rows, W):
    bad, note = [], []; acts = [r for r in rows if r.get('move')]; rest = [r for r in rows if r.get('rest')]
    dur = W[-1]['end'] / 60; rate = len(acts) / dur
    for r in rows:
        w = '"%s"' % r['line'][:34]
        if r['meaning'] not in MEAN: bad.append('%s meaning %s is not one of %s' % (w, r['meaning'], MEAN))
        if r['emotion'] not in EMO: bad.append('%s emotion %s is not one of %s' % (w, r['emotion'], sorted(EMO)))
        if not r.get('move') and not r.get('rest'): bad.append(w + ' has neither a move nor a reason to stay still')
        if not r.get('move'): continue
        m = MV.get(r['move'])
        if not m: bad.append('%s unknown move %s' % (w, r['move'])); continue
        if not m.get('face'): note.append('%s %s: no face change written; every one of Rick\'s 263 beats has one' % (w, r['move']))
        if m['src'] == 'new' and not all(m.get(k) for k in ('verb', 'after', 'why')): bad.append(r['move'] + ' is new but has no verb / source moves / reason')
        for ph in ([dict(parts=m['recipe']['parts'])] if m.get('recipe') and 'parts' in m['recipe'] else (m.get('recipe') or {}).get('phases', [])):
            P = ph['parts']
            if len(P) > 4: bad.append('%s moves %d parts at once; Rick 2-3' % (r['move'], len(P)))
            for p in ('head', 'torso'):
                t = abs(P.get(p, {}).get('tilt', 0))
                if t > BAND[p + '_tilt'][1]: bad.append('%s %s tilts %d deg; Rick up to %d' % (r['move'], p, t, BAND[p + '_tilt'][1]))
    if not 12.3 <= rate <= 17.6: note.append('%.1f beats per minute; Rick 12.3-17.6 (selected beats, so a guide, not a quota)' % rate)
    cnt = C.Counter(r['move'] for r in acts)
    for k, n in cnt.items():
        if n > 2: bad.append('%s used %d times; change the part or the prop, not only the timing' % (k, n))
    for a, b in zip(acts, acts[1:]):
        if a['move'] == b['move'] and not b.get('callback'): bad.append('%s twice in a row (%s / %s)' % (a['move'], a['line'][:20], b['line'][:20]))
    rel = C.Counter(r.get('relation', 'literal') for r in acts); n = max(1, len(acts))
    if rel['added_gag'] == 0: bad.append('no added gag: about one Rick beat in six is a joke the words do not say')
    if rel['literal'] / n > .75: bad.append('%d %% of the beats just act out the words; Rick 53 %%' % (100 * rel['literal'] / n))
    if not rest: bad.append('nothing rests: leave at least the lines that carry a camera or prop shot still')
    return bad, note, dict(beats=len(acts), per_min=round(rate, 1), rest=len(rest), relation=dict(rel), new=sorted({r['move'] for r in acts if MV[r['move']]['src'] == 'new'}))
def compile_(rows, W):
    cues, faces = [], []; busy = {}
    for r in rows:
        if not r.get('move'): continue
        m = MV[r['move']]; f, fe = word(W, r['at'], r.get('n', 1)); hold, longest, att = EMO[r['emotion']]
        pk = f + (3 if r['emotion'] == 'shock' else 6)                       # pose lands just after the word, move starts ~3 f before
        k = r.get('keep', {}); h = r.get('hold') or hold
        if r['move'] in OWN and 'to' in k: f1 = word(W, k['to'], k.get('n_to', 1))[1]
        else: f1 = pk + h
        if m.get('recipe') and 'phases' in m['recipe']: f1 = max(f1, pk + m['recipe']['phases'][-1]['at'] + hold)
        c = dict(at=r['at'], f0=pk, f1=f1, who=r['who'], act=m['act'] or 'move', move=r['move'])
        if r['move'] not in OWN: c.update(att=att, rel=6)
        if m.get('recipe'): c['recipe'] = m['recipe']
        for q in ('dir', 'target'):
            if q in r: c[q] = r[q]
        c.update({a: b for a, b in k.items() if a not in ('to', 'n_to')})
        if m['body'] and (m['act'] or m.get('recipe')):
            p = busy.get(r['who'])
            if p and pk - att <= p[1]:                                        # the earlier move gives way, it still gets 3 f of pose
                p[0]['f1'] = max(p[0]['f0'] + 3, pk - att - 5); p[0]['rel'] = 4
            cues.append(c); busy[r['who']] = (c, f1 + 6)
        if m.get('face'): faces.append(dict(who=r['who'], f0=f - 3, f1=f1, face=m['face'], cards=r.get('cards', m.get('cards', '')), move=r['move']))
    return cues, faces
if __name__ == '__main__':
    mode, B, WJ = sys.argv[1:4]; rows = json.load(open(B))['rows']; W = json.load(open(WJ))
    if mode == 'suggest':
        used = C.Counter()
        for r in rows:
            top, ex = shortlist(r, used); print('\n%s\n   %s / %s%s' % (r['line'], r['meaning'], r['emotion'], '  object: ' + r['object'] if r.get('object') else ''))
            print('   Rick: ' + ', '.join('%s %s(%s)' % (s, k, t) for s, k, t in top)); [print('     e.g. ' + e) for e in ex]
            if r.get('move'): print('   CHOSEN', r['move']); used[r['move']] += 1
    else:
        bad, note, st = lint(rows, W); print('MANNERPLAN %s %s' % ('FAIL' if bad else 'OK', json.dumps(st)))
        for x in bad: print('   FAIL', x)
        for x in note: print('   note', x)
        if not bad:
            cues, faces = compile_(rows, W); json.dump(dict(fps=FPS, cues=cues, faces=faces), open(sys.argv[4], 'w'), indent=1); print('wrote', len(cues), 'body cues and', len(faces), 'face changes')
        sys.exit(bool(bad))
