#!/usr/bin/env python3
"""mot_final.py - assemble results.json for the motion track from agreement_motion_v4.json and the known-answer score.
Status per field (definitions v4): rule >= 99 % with n >= 20; guidance 75..98.9 %; uncertain < 75 %."""
import json
OUT = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/motion/'
T = json.load(open(OUT + 'agreement_motion_v4.json'))
K = json.load(open(OUT + 'known_answer_score.json'))['fields']
def status(r, n):
    if r is None: return 'n/a'
    return 'rule' if (r >= 99 and n >= 20) else ('guidance' if r >= 75 else 'uncertain')
rows = []
idx = {(r['version'], r['pair'], r['field']): r for r in T['table']}
fields = ['found', 'start', 'end', 'travel', 'class', 'overshoot', 'settle']
f3 = ['start', 'end', 'travel_phase', 'anticipation', 'overshoot_f', 'settle', 'motion_type']
for pair in ['A-B', 'A-M1', 'A-M2', 'B-M1', 'B-M2', 'M1-M2']:
    for f in sorted(set(fields + f3), key=lambda x: (x not in fields, x)):
        r4 = idx.get(('v4', pair, f)); r3 = idx.get(('v3', pair, f))
        if not r4 and not r3: continue
        n = (r4 or r3)['n']
        rows.append(dict(field=f, pair=pair, n=n, agree=(r4 or r3)['ok'], rate_v4=(r4 or {}).get('rate'), n_v3=(r3 or {}).get('n'), rate_v3=(r3 or {}).get('rate'),
                         status_v4=status((r4 or {}).get('rate'), (r4 or {}).get('n', 0))))
    r = idx.get(('hold', pair, 'hold'))
    if r: rows.append(dict(field='hold', pair=pair, n=r['n'], agree=r['ok'], rate_v4=r['rate'], rate_v3=r['rate'], status_v4=status(r['rate'], r['n'])))
json.dump(dict(results=rows, known_answer=K, note='pairs: A = sparse LK point tracking, B = dense difference, M1 = first measurer (merged.json), M2 = blind second measurer (measurerB_motion.json). rate_v3 uses v3 tolerances (start/end +-1 when total <= 10 f else +-2; phases +-1; motion_type identical); rate_v4 uses v4 (+-2, class from travel).'),
          open(OUT + 'results.json', 'w'), indent=1)
for r in rows:
    if r['pair'] in ('A-B', 'A-M1', 'A-M2', 'B-M1', 'M1-M2'): print(r)
