"""answercheck.py -- OUT.json : when somebody does something, the other one answers, in time (acting page, ACTING.md: "answers 4 to 24 frames after the cause and looks at it").
Reads scene property gate_answers = [{"cause": who, "f": frame the cause starts, "answer": who, "looks_at": person or thing}], in scene frames (actline.answers(P) writes it).
An answer is a change the camera sees, within 8 frames, so slow breathing and shifting is no answer: another face (blinks and talking mouths don't count), another view of head or body, body or head tilted
7 degrees (the body's own weight shifts stay under 6), a hand .15 head widths or the body .12 head widths somewhere else.
  NOANSWER  nothing of him changes from 4 to 24 frames after the cause (LATE in the text: it comes, but only after that)
  NOTE early     something changes before frame 4 and nothing after it: he knew it before it happened
  NOTE away      he answers, but nothing of him goes towards the cause or thing and he doesn't face it. Right for somebody who refuses, lies or is ashamed: look at it
  NOTE unseen    he is not in the picture at that time: not tested
It proves THAT he answers, not that the answer fits. Limits 4 and 24 come from the acting page (Rick, one reader), the size of a change is set by eye. Result line: ANSWERCHECK OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json, math
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
FIRST, LAST, MORE, TILT, HAND, BODY = 4, 24, 20, 7., .15, .12; O = bpy.data.objects
def face(o): return re.sub(r'\+(t\w|blink\w*)', '', rr.beancard.image_of(o).name) if o and rr.beancard.image_of(o) else ''
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out = next(x for x in a if x.endswith('.json')); sc = bpy.context.scene; t = sc.get('gate_answers'); full = lambda n: rr.kitrig.ALIAS.get(n, n)
    A = [dict(x, cause=full(x['cause']), answer=full(x['answer']), looks_at=full(x.get('looks_at') or x['cause'])) for x in (json.loads(t) if isinstance(t, str) else [])]; names = rr.people()[0]; rows, notes, tested = [], [], 0
    def state(n):
        """what the camera sees of him now"""
        c = O[n]; K = c.children_recursive; f = next((o for o in K if '_d_' in o.name and o.type == 'MESH' and rr.shown(o)), None); b = next((o for o in K if o.type == 'MESH' and rr.TORSO.search(o.name) and '_SHW' not in o.name and rr.shown(o)), None)
        M = np.array(sc.camera.matrix_world.normalized().inverted())[:3, :3]; L, H = O[n + '_lean'].matrix_world, O.get(n + '_hp', O[n + '_lean']).matrix_world
        tilt = lambda m: (lambda u: math.degrees(math.atan2(u[0], u[1])))(M @ np.array(m.to_3x3().col[2].normalized())); hw = rr.headw(c); P = lambda m: M @ np.array(m.translation) / hw
        return dict(on=bool(b and rr.inframe(rr.Card(b).points(5), sc.camera).any()), face=face(f), view=(b.name if b else ''), lean=tilt(L), head=tilt(H), body=P(L)[:2], top=(M @ np.array(H @ Vector((0, 0, .3))) / hw)[:2], hand={s: P(O['%s_h3%s' % (n, s)].matrix_world)[:2] for s in ('1', '-1') if O.get('%s_h3%s' % (n, s)) and O.get('%s_n3%s' % (n, s)) and rr.shown(O['%s_n3%s' % (n, s)])},
                    yaw=int(rr.TORSO.search(b.name).group(2) or 0) if b else 0, at=P(L))
    def change(p, q):
        r = []
        if p['face'] != q['face'] and not re.search('blink', p['face'] + q['face']): r.append('face')
        if p['view'] != q['view']: r.append('turn')
        if abs(p['lean'] - q['lean']) > TILT: r.append('body')
        if abs(p['head'] - q['head']) > TILT: r.append('head')
        if np.linalg.norm(p['body'] - q['body']) > BODY: r.append('place')
        if any(np.linalg.norm(p['hand'][s] - q['hand'][s]) > HAND for s in p['hand'] if s in q['hand']): r.append('hand')
        return r
    want = {}
    for x in A:
        for f in range(x['f'] - 1, x['f'] + LAST + MORE + 1):
            if sc.frame_start <= f <= sc.frame_end: want.setdefault(f, []).append(x)
    G = {}
    for f in sorted(want):
        sc.frame_set(f)
        for x in want[f]:
            if x['answer'] not in names: continue
            G.setdefault(id(x), {})[f] = state(x['answer']); o = O.get(x['looks_at']) or O.get(x['cause'])
            if o: M = np.array(sc.camera.matrix_world.normalized().inverted())[:3, :3]; G[id(x)][f]['to'] = float((M @ (np.array(o.matrix_world.translation) - np.array(O[x['answer']].matrix_world.translation)))[0])
    for x in A:
        D = G.get(id(x), {}); f = x['f']; who = '%s f%d > %s' % (x['cause'], f, x['answer'])
        if x['answer'] not in names: rows.append(dict(kind='NOBODY', who=who, what='there is no person of that name in the blend', f=f)); continue
        if f - 1 not in D or f + LAST not in D: notes.append(('cut off', who, 'the blend does not hold all of f%d-%d' % (f - 1, f + LAST))); continue
        if sum(D[g]['on'] for g in range(f + FIRST, f + LAST + 1)) < 10: notes.append(('unseen', who, 'not in the picture')); continue
        tested += 1; p = D[f + 3]; step = lambda g: change(D[max(f + 3, g - 8)], D[g]); hit = next(((g, step(g)) for g in range(f + FIRST, f + LAST + 1) if step(g)), None)
        if not hit:
            late = next(((g, step(g)) for g in range(f + LAST + 1, f + LAST + MORE + 1) if g in D and step(g)), None); early = change(D[f - 1], p)
            if early: notes.append(('early', who, '%s before f%d, nothing after' % (', '.join(early), f + 3)))
            else: rows.append(dict(kind='NOANSWER', who=who, what='LATE, first change after %d frames: %s' % (late[0] - f, ', '.join(late[1])) if late else 'nothing of him changes in %d frames' % (LAST + MORE), f=f))
            continue
        E = [D[g] for g in range(hit[0], f + LAST + 1)]; s = np.sign(D[hit[0]].get('to', 0)); all_ = sorted({c for q in E for c in change(p, q)})
        side = [q['yaw'] for q in E if 0 < abs(q['yaw']) < 158]; front = [q for q in E if q['yaw'] == 0]      # a turned body looks where it is turned; a front view shows it by a tilt, a hand or his eyes
        toward = s == 0 or not side and not front or any(y * s > 0 for y in side) or any((q['top'] - p['top'])[0] * s > .04 or re.search('look|side_eye|sly', q['face']) or any((q['hand'][h] - p['hand'][h])[0] * s > HAND for h in p['hand'] if h in q['hand']) for q in front)
        print('   ok', who, 'after %d frames: %s' % (hit[0] - f, ', '.join(all_)))
        if not toward: notes.append(('away', who, 'answers with %s, nothing of it towards %s' % (', '.join(all_), x['looks_at'])))
    for r in rows: print('  ', r['kind'], r['who'], '|', r['what'])
    for k in notes: print('   NOTE', *k[:2], '|', k[2])
    st = rr.finish('ANSWERCHECK', rows, tested, '%d of %d answers tested, %d faults' % (tested, len(A), len(rows))); json.dump(dict(state=st, faults=rows, notes=notes), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()
