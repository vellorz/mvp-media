import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import route3_forms as F
D = '/root/work/v2/listenA'; R = f'{D}/r3'
S = json.load(open(f'{R}/route3_score.json')); E = json.load(open(f'{R}/real_E.json')); A = json.load(open(f'{R}/real_A.json'))
U = '[uncertain]'
def qscore(q, tagger, inst=None, p=None):
    _, ce, ca = F.TARGETS[q]
    if tagger == 'E': return max(inst[c] for c in ce)
    cl = [c for c in ca if c in p]; return max(p[c] for c in cl)
def top(d, k): return [[a, round(b, 3)] for a, b in sorted(d.items(), key=lambda x: -x[1])[:k]]
res, hints = {}, {}
for vid in E:
    e, a = E[vid], A[vid]
    qs = {}
    for q, fz in S['frozen'].items():
        th, tg = fz['threshold'], fz['tagger']
        w = qscore(q, tg, e['whole']['inst'], a['whole'])
        ws = [qscore(q, tg, ew['inst'], aw['p']) for ew, aw in zip(e['windows'], a['windows'])]
        qs[q] = dict(answer='yes' if w >= th else 'no', score=round(w, 4), threshold=th, tagger=tg,
                     windows_scores=[round(x, 4) for x in ws], windows_yes_share=round(sum(x >= th for x in ws) / len(ws), 2),
                     held_out_acc=S['held_out'][q], passed=S['held_out'][q]['passed'])
    passed = {q: v for q, v in qs.items() if v['passed']}
    res[vid] = dict(signal='Demucs htdemucs_6s non-vocal sum of stems/original.wav', instruments=passed)
    hints[vid] = dict(status=U, signal='Demucs htdemucs_6s non-vocal sum of stems/original.wav',
        questions_not_passed={q: dict(v, tag=U) for q, v in qs.items() if not v['passed']},
        untested_questions=F.UNTESTED,
        top_instrument_tags_essentia=dict(whole=top(e['whole']['inst'], 6), windows=[dict(start=w['start'], end=w['end'], top=top(w['inst'], 4)) for w in e['windows']], tag=U),
        top_audioset_tags_whole=dict(top=a['top_whole'], tag=U),
        genre_top5_discogs400=dict(whole=top(e['whole']['genre'], 5), windows=[dict(start=w['start'], end=w['end'], top=top(w['genre'], 5)) for w in e['windows']], tag=U, validated=False),
        mood_top5_jamendo=dict(whole=top(e['whole']['mood'], 5), windows=[dict(start=w['start'], end=w['end'], top=top(w['mood'], 5)) for w in e['windows']], tag=U, validated=False))
json.dump(res, open(f'{D}/results3.json', 'w'), indent=1)
json.dump(hints, open(f'{D}/hints3_unverified.json', 'w'), indent=1)
# route3.md
L = ['# Route 3: trained music taggers validated on real labelled music (OpenMIC-2018)', '',
     'Pre-registration: `src/route3_forms.py` (written before scoring). Data: OpenMIC-2018 v1.0.0, Zenodo record 1432913, CC BY 4.0 (audio from the Free Music Archive; labels by crowd annotators), used only inside /root/work. Seeds: sampling 0, half split 1, voice-over offsets 2.',
     'Taggers: E = Essentia discogs-effnet + MTG-Jamendo instrument head; A = AudioSet AST (earshot). Per question the tagger and the single threshold were chosen on the TUNE half (narrated, Demucs non-vocal stems), then frozen and scored on the HELD-OUT half.',
     'Narration: our own voice-over (vo_trim.wav) at +16 dB over the clip, random offset. Pass = held-out accuracy >= 99 % on narrated non-vocal stems.', '',
     '| question | tagger | threshold | tune acc | held-out n (pos) | clean | narrated mix | narrated non-vocal | pass |', '|---|---|---|---|---|---|---|---|---|']
for q, fz in S['frozen'].items():
    h = S['held_out'][q]
    L.append(f"| {q} | {fz['tagger']} | {fz['threshold']} | {fz['tune_acc']*100:.0f} % | {h['n_held']} ({h['n_held_pos']}) | {h['clean']*100:.1f} % | {h['narr_mix']*100:.1f} % | {h['narr_nonvocal']*100:.1f} % | {'PASS' if h['passed'] else 'fail'} |")
L += ['', f"Untested (no OpenMIC label matches the question): {', '.join(F.UNTESTED)}. G_ rows are coarse groups (drum kit, cymbals, synthesizer, sung voice), not the 14 questions as worded.",
      'Truth caveat: for multi-member questions a clip counts as "absent" when the first member is labelled absent and no member is labelled present; other members may be unlabelled [uncertain]. AST has no "Crash cymbal" class (ignored). Held-out halves are small (about 16 clips per question), so a pass means 0 errors on those clips, not proof of 99 % in general [uncertain].', '',
      '## Real videos (frozen map, non-vocal stems of original.wav)', '', '| video | ' + ' | '.join(S['frozen']) + ' |', '|---|' + '---|' * len(S['frozen'])]
for vid in E:
    row = []
    for q in S['frozen']:
        v = res[vid]['instruments'].get(q) or hints[vid]['questions_not_passed'][q]
        row.append(f"{v['answer']} {v['score']:.2f} ({v['windows_yes_share']})" + ('' if v['passed'] else '*'))
    L.append(f'| {vid} | ' + ' | '.join(row) + ' |')
L += ['', 'Cell = answer, score on whole file (share of 10 s windows saying yes). * = question did not pass: hint only [uncertain].', '',
      '## Genre and mood hints (not validated) [uncertain]', '', '| video | top genre (Discogs-400) | top mood/theme (Jamendo) |', '|---|---|---|']
for vid in E:
    g = hints[vid]['genre_top5_discogs400']['whole'][:3]; m = hints[vid]['mood_top5_jamendo']['whole'][:3]
    L.append(f"| {vid} | {', '.join(f'{a} {b:.2f}' for a, b in g)} | {', '.join(f'{a} {b:.2f}' for a, b in m)} |")
open(f'{D}/route3.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
