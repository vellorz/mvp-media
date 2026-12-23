#!/usr/bin/env python3
"""payoffcheck.py VIDEO IDEAS.tsv : the ending on the poster is a new, funny idea in every video (owner, Dec 23). List of used ones: PAYOFFS.tsv.
IDEAS.tsv: pick|spare <TAB> kind of joke (one word) <TAB> what happens, step by step, ending on the whole poster. Five ideas or more, one pick.
FAIL: fewer than 5 ideas or 3 kinds; no single pick; the pick's kind was used in the last 3 videos; over a third of its telling words were in an earlier payoff. If it is funny: the reviewers."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); STOP = set('the and that this with from they their then when into onto over again gets comes goes poster while who what his her its out off for too still there'.split())
W = lambda t: {w for w in re.findall(r'[a-z]{4,}', t.lower()) if w not in STOP}
used = [l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'PAYOFFS.tsv'), encoding='utf-8') if l.strip() and l[0] != '#']; used = [u for u in used if u[0] != sys.argv[1]]
I = [[x.strip() for x in l.rstrip('\n').split('\t')] for l in open(sys.argv[2], encoding='utf-8') if l.count('\t') >= 2]; pick = [i for i in I if i[0] == 'pick']; bad = []
if len(I) < 5 or len({i[1].lower() for i in I}) < 3: bad.append(f'{len(I)} ideas of {len({i[1].lower() for i in I})} kinds, needs 5 of 3 kinds')
if len(pick) != 1: bad.append(f'{len(pick)} picks, needs one')
for p in pick:
    if p[1].lower() in [u[1].lower() for u in used[-3:]]: bad.append(f'kind "{p[1]}" was used in the last three videos')
    for u in used:
        c = W(p[2]) & W(u[2])
        if len(c) > max(1, len(W(p[2])) / 3): bad.append(f'too close to {u[0]}: {" ".join(sorted(c))}')
for x in bad: print('PAYOFFCHECK FAIL', x)
print('PAYOFFCHECK', f'FAIL {len(bad)}' if bad else 'OK'); sys.exit(bool(bad))
