"""G111 dry run of classpick + verbplan offsets (rules 627/629/630 pending) on the rvk6 shot plan."""
import json, sys; sys.path.insert(0, '/root/mm/gap-audit/kit/plan92')
from classpick import pick
P = '/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/rvk6_shotplan.json'
S = {s['id']: s for s in json.load(open(P))['shots']}
OFF = {'gesture': 0, 'gesture_verb': -2, 'point': -3, 'offer': 1, 'glint': 0, 'prepose': 0, 'take': 4, 'throw': -2, 'shed': 0, 'reveal': -1, 'present': 0}
A = [  # shot, verb word in VO, facts for classpick (from VERB_TABLE_RVK + shot plan)
 ('S04', 'kept', dict(verb='press', obj_phrase=['most', 'gifts'], on_screen=True, stress='gifts')),
 ('S06', 'held', dict(verb='hold', obj_phrase=['a', 'stack', 'of', 'books,'], on_screen=True, held=True)),
 ('S10', 'came', dict(verb='came', obj_phrase=['the', 'Journal'], on_screen=False)),
 ('S11', 'went', dict(verb='toss', obj_phrase=['every', 'home'], on_screen=True, held=True)),
 ('S12', 'picked', dict(verb='point', obj_phrase=['books'], on_screen=True, held=True, tool_in_use=True)),
 ('S15', 'tore', dict(verb='tear', obj_phrase=['the', 'wrap'], on_screen=True, mass=True)),
 ('S15', 'found', dict(verb='take', obj_phrase=['books.'], on_screen=True)),
 ('S17', 'got', dict(verb='hold', obj_phrase=['one.'], on_screen=True, held=True)),
 ('S20', 'held', dict(verb='hit', obj_phrase=['back,'], on_screen=True)),
 ('S23', 'took', dict(verb='hold', obj_phrase=['Christmas.'], on_screen=True, held=True)),
 ('S27', 'homework.', dict(verb='hold', obj_phrase=['homework.'], on_screen=True, held=True)),
]
HANDLESS = {'prepose', 'glint', 'present', 'reveal', 'shed'}
print('| shot | verb | class -> anchor | key frame | cut_gap | staging (629) |'); print('|---|---|---|---|---|---|')
for sid, vw, f in A:
    s = S[sid]; W = s['words']
    vf = next(w['f'] for w in W if w['w'] == vw)
    f['cut_gap'] = vf - s['start'] if f.get('held') else f.get('cut_gap', 99)
    if f['verb'] == 'hit': cls, anc, why = 'hit', 'back,', 'contact ON the stressed word (G71)'
    else: cls, anc, why = pick(f)
    af = next((w['f'] for w in W if w['w'] == anc), vf)
    key = af + OFF.get(cls, 0)
    MAIN = {'throw', 'take', 'hit', 'gesture_verb', 'point'}
    stg = 'main shot, hand on the word (629 exception)' if cls in MAIN else 'no hand move on the word: pose at the cut / camera + face +1..+5 f' if cls in HANDLESS else \
          'INSERT: tight on the prop 25-45 f, contact on the word, 6-16 f crane/pull-out landing on the next phrase'
    print(f'| {sid} | {vw} | {cls} -> {anc} | f{key} | {f["cut_gap"] if f["cut_gap"] != 99 else "-"} | {stg} |')

# 630 join check: shot start (join frame = start + 3, middle of the 6 f overlap) vs the first word of the sentence it opens
print('\n| join | first VO word after the join | join - word onset (f) |'); print('|---|---|---|')
allw = sorted({(w['f'], w['w']) for s in S.values() for w in s['words']})
for sid, s in sorted(S.items(), key=lambda kv: kv[1]['start'])[1:]:
    j = s['start'] + 3; prev = [w for w in allw if w[0] < j]; nxt = [w for w in allw if w[0] >= j - 6]
    sent = prev and prev[-1][1].rstrip('"').endswith(('.', '?', '!', ','))
    w0 = nxt[0]; print(f"| {sid} f{j} | {w0[1]} f{w0[0]}{' (sentence start)' if sent else ''} | {j - w0[0]:+d} |")
