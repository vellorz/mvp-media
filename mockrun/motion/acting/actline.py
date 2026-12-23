"""actline.py: script line -> acting in Rick's style, with its checks. Rows: acttable.py. The page is printed by `page`.
  python3 actline.py page  > ../legs/ACTING.md
  python3 actline.py check LINES.json          is the plan complete and sensible (run before building)
LINES.json: {"chars": {"boss": {"dir": -1}, ...}, "props": {"loaf": "baker"}  who holds it on the first frame,
  "lines": [{"text", "w": frame of the trigger word, "type": row, "who", "other", "why": what he wants and why he moves,
             "thing": the thing in the line, "after": {"loaf": "boss"} who holds it when the line ends (only when it changes),
             "joke": what the picture adds that the words leave out, "rest": {"name": "why he stays still"},
             "tune": {"who": {"face": [...], ...}, "other": {...}}   replaces single tracks of the row}],
  "pace": {...} or the name of a file: words, places and framings of the whole video or sample, see rickpace.py; without it the check fails}
In a scene: `tracks(plan, f0, f1)` gives perf.py-ready keys per person."""
import json, sys, os, random, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from acttable import R, CLOCK; import rickpace
# hand spots of the near arm: x forward from the body axis, z above the lean pivot (perf.py space; shoulder .285, chin .36, head centre .40)
SPOT = dict(hang=None, hip=None, chest=(.19, .17), half=(.27, .24), palm=(.31, .20), offer=(.35, .27), point=(.42, .30), fist=(.26, .46), high=(.27, .52), up=(.17, .64), mouth=(.17, .37), eyes=(.25, .40),
            pocket=(.06, .03), belly=(.11, .10), guard=(.10, .20), behind=(-.17, .03), cheek=(.13, .41))
HOLD = dict(snap=7, say=13, show=19, sink=24, hold=20, work=6)
def merge(old, keys, base, w):
    """append a beat to a track: it starts from whatever value the person has at that moment"""
    if not keys: return old
    ks = sorted((w + f, v) for f, v in keys); old = [x for x in old if x[0] < ks[0][0]] or [(ks[0][0] - 1, base)]
    return old + [(ks[0][0], old[-1][1])] * (len(ks) > 1) + (ks[1:] if len(ks) > 1 else ks)
def life(c, f0, f1, big=1.):
    """what the body does between two actions (Rick never freezes): every 16 to 26 frames the weight goes to the other leg, the trunk and head follow. {frame: (lean, hip, hx, head)}"""
    r = random.Random(zlib.crc32(c.encode())); K = [(f0, (0., 0., 0., 0.))]; f = f0 + r.randint(4, 14); g = r.choice((1, -1))
    while f < f1 + 30: K.append((f + 9, (g * r.uniform(1.6, 2.8) * big, -r.uniform(.006, .016) * big, g * r.uniform(.010, .020) * big, -g * r.uniform(1.5, 3.5) * big))); g = -g; f += r.randint(16, 26); K.append((f, K[-1][1]))
    return K
def tracks(P, f0, f1):
    T = {c: dict(lean=[(f0, 0.)], hip=[(f0, 0.)], head=[(f0, 0.)], face=[(f0, v.get('face', 'neutral'))], arm=[(f0, v.get('arm', 'hang'), 6)], x=[(f0, v.get('x', 0.))], steps=[]) for c, v in P['chars'].items()}
    L = P['lines']; hold = dict(P.get('props', {}))
    for i, l in enumerate(L):
        hold.update(l.get('after', {})); row = R[l['type']]; end = L[i + 1]['w'] - 10 if i + 1 < len(L) else f1
        for role, part in (('who', 'A'), ('other', 'B')):
            c = l.get(role)
            if not c: continue
            K = dict(row[part]); K.update(l.get('tune', {}).get(role, {})); t = T[c]; d = P['chars'][c]['dir']
            for n in ('lean', 'hip', 'head'):
                t[n] = merge(t[n], K[n], 0., l['w'])
                if K[n]:                                   # settles half way back when the hold is over and nothing new comes
                    q = t[n][-1]; z = q[0] + HOLD[row['clock']]
                    if z + 10 < end: t[n] = t[n] + [(z, q[1]), (z + 10, q[1] * .45)]
            for f, v in K['face']: t['face'] = [x for x in t['face'] if x[0] < l['w'] + f] + [(l['w'] + f, v)]
            for a in K['arm']: t['arm'] = [x for x in t['arm'] if x[0] < l['w'] + a[0]] + [(l['w'] + a[0], a[1], a[2] if len(a) > 2 else 7)]
            z = l['w'] + (K['arm'][-1][0] if K['arm'] else 0) + HOLD[row['clock']] + 6
            if K['arm'] and c not in hold.values() and z + 12 < end: t['arm'].append((z + 9, P['chars'][c].get('arm', 'hang'), 9))      # an empty hand goes home after the hold
            for f, s in K['step']:
                x = t['x'][-1][1]; t['x'] += [(l['w'] + f, x), (l['w'] + f + 9, x + s * d)]; t['steps'].append((l['w'] + f, l['w'] + f + 9))
    return T
def perform(P, T, cam, f0, f1, kit=None):
    """one actor per person from the tracks (inside Blender). kit = the videokit's rig module: new people, chars need head= and body= (cards); then a.bake(f0, f1, cam.pos).
    Without kit: perf.py on a finished Lisbon-style blend, chars need rig= (root object) and kind= (cards); then s.bake()"""
    import perf
    def has(v, n, w):
        try: kit.find('face2cards', '%s_h_%s@%s.png' % (v['head'], n, w)) if kit else perf.card(v['kind'], 'face2cards', '%s_h_%s@%s.png' % (v['kind'], n, w)); return True
        except FileNotFoundError: return False
    out = {}
    for c, v in P['chars'].items():
        d = v['dir']; t = T[c]; view = 'QR' if d > 0 else 'QL'; face = []
        s = kit.Actor(c, v['head'], v['body'], v.get('size', 1.), v.get('girth', 1.)) if kit else perf.Perf(v['rig'], v['kind'], f0, f1, cam, v.get('size', 1.), v.get('girth', 1.))
        for f, n in t['face']:
            g = next((q for q in n.split('|') if has(v, q, view)), None)
            if g: face.append((f, g))
            elif n != 'look': print('ACTLINE no face card', c, n)
        if not kit:                                            # a face held long still blinks, 2 frames (the videokit does this itself)
            for (a, n), (b, _) in zip(list(face), list(face)[1:] + [(f1, '')]):
                for q in range(a + 34, b - 8, 47):
                    if has(v, n + '+blink', view): face += [(q, n + '+blink'), (q + 2, n)]      # same mouth, brows and cheeks; the plain 'blink' card swaps the whole face for 2 frames. No such card: no blink
        spot = lambda n: ('hang',) if n == 'hang' else ('hip',) if n == 'hip' else ('at', SPOT[n][0] * d, SPOT[n][1]) if isinstance(n, str) else n
        K = life(c, f0, f1); R = range(f0, f1); A = [(a[0] - (a[2] if len(a) > 2 else 7), a[0]) for a in t['arm'][1:]]; tr = perf.track
        push = lambda f: sum(4 * perf.sm((f - p) / 5.) * (1 - perf.sm((f - q - 3) / 9.)) for p, q in A if p <= f <= q + 12)      # no arm moves alone: the trunk goes with it
        B = {f: tr(K, f) for f in R}; s.set(x=t['x'], y=[(f0, v['y'])], yaw=[(f0, 45 * d)], lean=[(f, (tr(t['lean'], f) + min(5., push(f))) * d + B[f][0]) for f in R], hip=[(f, tr(t['hip'], f) + B[f][1]) for f in R], hx=[(f, B[f][2]) for f in R],
              head=[(f, ((tr(t['head'], f) * d + B[f][3]) * .0012, 0., tr(t['head'], f) * d + B[f][3])) for f in R], face=sorted(face))
        X = lambda f: perf.track(t['x'], f); s.walks = list(t.get('walks', [])); s.feet = {k: [(f0 - 9, f0 - 8, t['x'][0][1] + k * .055, v['y'])] for k in (1, -1)}
        for a, b in t['steps']:                                # a small step: front foot first, the other one follows, both land under him
            s.feet[d] += [(a, a + 6, X(b) + d * .06, v['y'])]; s.feet[-d] += [(a + 5, a + 11, X(b) - d * .06, v['y'])]
        s.arm[-d] = [(a[0], spot(a[1])) + tuple(a[2:]) for a in t['arm']]; out[c] = s
    return out
def check(P, base='.'):
    bad, note = [], []; hold = dict(P.get('props', {})); L = P['lines']; prev = None
    for i, l in enumerate(L):
        w = 'line %d "%s"' % (i + 1, l['text'][:32]); r = R.get(l['type'])
        if not r: bad.append('%s: no row %s. Name the change (who gets, loses, learns or feels what) and pick again, or write a new row' % (w, l['type'])); continue
        if l['type'] != 'fact':
            if len(l.get('why', '').split()) < 4: bad.append(w + ': no reason why he moves')
            if not l.get('thing'): bad.append(w + ': names no thing or person the body turns to')
        for c in P['chars']:
            if c not in (l.get('who'), l.get('other')) and c not in l.get('rest', {}): bad.append('%s: %s is in the picture without a job or a reason to be still' % (w, c))
        if l['type'] == prev: bad.append(w + ': same kind of action twice in a row')
        if i and l['w'] - L[i - 1]['w'] < 24: note.append('%s: only %d frames after the last one; a pose needs 24 to be read' % (w, l['w'] - L[i - 1]['w']))
        for p, c in l.get('after', {}).items():
            if p not in hold: bad.append('%s: %s was never in the scene' % (w, p))
            elif c != hold[p] and l['type'] not in ('take', 'give', 'offer', 'find', 'fail', 'hurt', 'arrive', 'eat'): bad.append('%s: %s goes from %s to %s but the line is no taking or giving' % (w, p, hold[p], c))
            hold[p] = c
        if l.get('other'):                                 # the answer comes after its cause
            get = lambda K: sorted({x[0] for n in ('lean', 'head', 'face', 'arm') for x in K[n] if x[0] >= -6})
            A, B = [get(dict(r[p], **l.get('tune', {}).get(q, {}))) for p, q in (('A', 'who'), ('B', 'other'))]; c0 = A[0] if A else 0      # keys before -6 are own business
            if not [x for x in B if c0 + 4 <= x <= c0 + 24] or [x for x in B if x < c0 + 4]: bad.append('%s: %s must answer 4 to 24 frames after the cause starts (cause %d, answers %s)' % (w, l['other'], c0, B))
        prev = l['type']
    if L and not any(l.get('joke') for l in L): bad.append('no line shows something the words leave out (Rick: one in six)')
    K = P.get('pace')                                      # as quick as Rick, samples too (owner, Dec 23)
    if isinstance(K, str): base = os.path.join(base, os.path.dirname(K)); K = json.load(open(os.path.join(base, os.path.basename(K))))
    bad += ['pace: ' + x for x in (rickpace.pace(K, base) if K else ['missing, nobody looked whether this is as quick as Rick'])]
    return bad, note
def contacts(P, f1):
    """who holds what and when, for limbchecks.sh. chars need rig= (object name); "objects": {"loaf": ["bread0", "bread1"]} when the prop is called something else in the blend"""
    H = {p: [(0, c)] for p, c in P.get('props', {}).items()}; f0 = min(l['w'] for l in P['lines'])
    for l in P['lines']:
        for p, c in l.get('after', {}).items(): H[p].append((l['w'], c))
    return [dict(shot=P.get('shot', 'S01'), char=P['chars'][c].get('rig', c), hand='h3%d' % -P['chars'][c]['dir'], prop=o, grab=a or f0, release=b - 1, kind='hold') for p, h in H.items() for (a, c), (b, _) in zip(h, h[1:] + [(f1, '')]) for o in P.get('objects', {}).get(p, [p])]
def answers(P):
    """scene["gate_answers"] = json.dumps(answers(P)): who must react to whom, from which frame on, looking at what (limbchecks reads it from the blend)"""
    n = lambda c: P['chars'][c].get('rig', c) if c in P['chars'] else P.get('objects', {}).get(c, [c])[0]; out = []
    for l in P['lines']:
        if l.get('other') and l['type'] != 'fact':
            K = dict(R[l['type']]['A']); K.update(l.get('tune', {}).get('who', {})); f = min([k[0] for t in ('lean', 'head', 'face', 'arm') for k in K[t] if k[0] >= -6] or [0]); out.append(dict(cause=n(l['who']), f=l['w'] + f, answer=n(l['other']), looks_at=n(l.get('look', l['who']))))
    return out
def page():
    o = ["""# ACTING: from a script line to a move
Written by `actline.py page` from acttable.py, change it there. Rick column = video + frame (263 moments, 18 videos, 7 crowd scenes, one reader). Works on the videokit people (rig.py) and on finished Lisbon scenes (perf.py).

## 1. Per line, before building: LINES.json (example for the actions only: demo_bakery.py, its pace is refused)
1. **Change**: who gets, loses, learns or feels something? That person acts. Nobody: row `fact`, move the camera or the thing instead.
2. **Row** (`type`): fits the change, not the verb. None fits: add a row, do not bend one.
3. **Why**: "he wants ..., so he ...". No sentence, no move.
4. **Thing**: the body turns to it and touches it. It stays with its holder until a line hands it on.
5. **Other one**: answers 4 to 24 frames after the cause and looks at it. Everyone else: a reason to be still.
6. **Joke**: one line in six shows a result the words leave out, on the thing itself.

7. **Pace** (`pace`), from Rick's measurements only: 3.4 to 4.1 words a second, no pauses added between lines. 10 to 21 places a minute, middle one 3 s, 9 in 10 under 9 s, the first left within 10 s. One framing 7 s at most, 7 or more framings in the first 15 s. A story in one place gets short cutaways to other places. An action that needs longer than its words is cut down to its key poses; the voice never waits for it.

## 2. Rows
| type | line says | he does | the other one | clock | Rick |
|---|---|---|---|---|---|"""]
    o += ['| %s | %s | %s | %s | %s | %s |' % (t, r['says'], r['does'], r['other'], r['clock'], r['ev']) for t, r in R.items()]
    o += ['', 'Clock (frames): ' + '; '.join('**%s** %s' % x for x in CLOCK.items()) + '. Start 3 before the word, land about 6 after. Between two moves `life()` shifts the weight, nobody freezes.', '',
"""## 3. Bend the row to the moment (`tune`)
- Fear small and fast. Pride wide and slow. Anger still, then sudden. Tired and beaten long.
- The boss takes space and moves less. The small one bends, waits, looks up.
- Hands full: the thing makes the gesture. Hand on a person or fixed thing: arm spot `('w', fn)`.
- Same row twice: change the thing or the body part, not only the timing.
- **Seen first, then felt**: a face reacts only after its cause is visible in the picture, not when the word falls.
- **Contact in plain sight**: a bite at the open mouth, a grab at the hand. A held thing never covers the eyes of the one who acts.
- **From somewhere, to somewhere**: a small thing comes out of a pocket or from the table and goes back there.
- **A new view on each beat**: no framing over 3 s. Close on the thing that decides the joke, wide for the answer.
- **A blink changes the eyes only**: use the `<face>+blink` card, never the plain `blink` (actline.py does this by itself).
- **Words and picture agree**: no line the picture disproves, no half sign or cut-off word in view.
- Lines and crowds: `$PB/own/LINES_AND_CROWDS.md`.

## 4. Commands
    python3 $PB/acting/actline.py check LINES.json
    in the scene: T = actline.tracks(P, f0, f1); S = actline.perform(P, T, cam, f0, f1, kit=rig)     then bake. demo_videokit.py = new people, demo_bakery.py = Lisbon people (no kit)
    $PB/motion/limbchecks.sh X.blend CONTACTS.json                                                   contacts: actline.contacts(P, f1); scene["shots"] and scene["gate_answers"] = json of actline.answers(P) must be set
    one more gesture on a finished Lisbon scene: $PB/legs/armact.py, then legact.py, then $PB/motion/facekey.py (not for videokit people)

## 5. Must pass, in this order
| Rule | Caught by |
|---|---|
| change, why and thing per line; a job or a reason for everyone; answer after its cause; no row twice running; one joke; things stay with their holder; as quick as Rick | actline.py check (rickpace.py; `--rick` = his own 7 videos pass) |
| the voice is the finished narrator, never the raw take | $PB/own/pipeline/narratorcheck.py |
| nobody freezes over 24 frames, no arm moves alone or stays put over 48, steps not hops, elbows, leg openings, held things, nothing through a body | limbchecks.sh (it also times the answers in the blend) |
| every step of a job is there | stepcheck.py (STEPS table) |
| "No sound, no plan: what does this person want and why do they move?" Every person. No sentence, or another one than the line = FAIL | viewer |
| "Next to the nearest Rick moment, what would he not do here?" Who acts, where they face, how many at once = FAIL; small pose differences are notes | viewer |
| the one who reacts looks at the cause; a thing from one shot is still there in the next | viewer |
| the six bold rules of section 3 | viewer, first on stills of every contact, then on every 4th frame |

Viewer = somebody who gets frames and the spoken line only. The owner sees nothing before all eight pass."""]
    return '\n'.join(o)
if __name__ == '__main__':
    if sys.argv[1] == 'page': print(page())
    else:
        P = json.load(open(sys.argv[2])); bad, note = check(P, os.path.dirname(os.path.abspath(sys.argv[2]))); print('ACTLINE %s, %d lines' % ('FAIL' if bad else 'OK', len(P['lines']))); [print('  FAIL', x) for x in bad]; [print('  note', x) for x in note]; sys.exit(bool(bad))
