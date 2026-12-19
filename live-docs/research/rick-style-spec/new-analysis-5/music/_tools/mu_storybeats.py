#!/usr/bin/env python3
"""mu_storybeats.py OUT.json - story beats per video (PREREG_music_v6.md s3), from transcript sentences (new-analysis-3 placement.words split)
and pacing.json narration.payoff_start_s. start = 0..end of sentence 1 (= next sentence start); climax = last 2 sentences starting before payoff;
build-up = between; payoff = payoff start..end. Beats under 2 s merged into the neighbour (reported)."""
import sys, json
sys.path.insert(0, '/root/work/tools4'); import placement as P
R = P.R; V = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
pr = json.load(open(R+'new-analysis-3/joins/placement_raw.json')); out = {}
for v in V:
    W, S = P.words(v); pc = json.load(open(R+f'new-analysis-2/{v}/pacing.json')); dur = pc['duration_s']; pay = pc['narration']['payoff_start_s']
    s1_end = S[1]['s'] if len(S) > 1 else S[0]['next_s']
    before = [x for x in S if x['s'] < pay - 1e-6]; cl = before[-2]['s'] if len(before) >= 2 else s1_end
    b = [['start', 0.0, s1_end], ['build-up', s1_end, cl], ['climax', cl, pay], ['payoff', pay, dur]]; notes = []
    for i in range(len(b)):
        if b[i][2]-b[i][1] < 2.0: notes.append(f'{b[i][0]} {b[i][2]-b[i][1]:.2f} s < 2 s')
    out[v] = dict(beats=[dict(name=n, t0=round(a, 3), t1=round(e, 3)) for n, a, e in b], sentences=len(S), sentences_placement_raw=pr[v]['sentences'], payoff_start_s=pay, duration_s=dur, notes=notes,
                  climax_sentence_starts=[round(x['s'], 3) for x in before[-2:]])
    print(v, [(n, round(a, 2), round(e, 2)) for n, a, e in b], len(S), pr[v]['sentences'], notes)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
