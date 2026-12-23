#!/usr/bin/env python3
"""payoffcheck.py VIDEO IDEAS.tsv : the ending on the poster is a new, funny idea in every video (owner, Dec 23). List of used ones: PAYOFFS.tsv.
IDEAS.tsv: pick|spare <TAB> kind of ending <TAB> what happens, step by step, the joke on the last word <TAB> where in the STORY'S OWN place the poster hangs. Five ideas or more, one pick.
Kinds (Rick's seven, gapkit/faces/FACES.md): weapon-turns quiet-winner disaster-behind dark-truth too-late never-finds-out new-habit, or: other
FAIL: fewer than 5 ideas or 3 kinds; no single pick; an unknown kind; no place, an earlier place, or a bare wall with lamps; the pick's kind was used in the last 3 videos; over a third of its telling words were in an earlier payoff. If it is funny: the reviewers."""
import os, re, sys
KINDS = 'weapon-turns quiet-winner disaster-behind dark-truth too-late never-finds-out new-habit other'.split()
H = os.path.dirname(os.path.abspath(__file__)); STOP = set('the and that this with from they their then when into onto over again gets comes goes poster while who what his her its out off for too still there'.split())
W = lambda t: {w for w in re.findall(r'[a-z]{4,}', t.lower()) if w not in STOP}
used = [l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'PAYOFFS.tsv'), encoding='utf-8') if l.strip() and l[0] != '#']; used = [u for u in used if u[0] != sys.argv[1]]
I = [[x.strip() for x in l.rstrip('\n').split('\t')] for l in open(sys.argv[2], encoding='utf-8') if l.count('\t') >= 2]; pick = [i for i in I if i[0] == 'pick']; bad = []
if len(I) < 5 or len({i[1].lower() for i in I}) < 3: bad.append(f'{len(I)} ideas of {len({i[1].lower() for i in I})} kinds, needs 5 of 3 kinds')
bad += [f'unknown kind "{i[1]}"' for i in I if i[1].lower() not in KINDS]
if len(pick) != 1: bad.append(f'{len(pick)} picks, needs one')
for p in pick:
    if p[1].lower() in [u[1].lower() for u in used[-3:]]: bad.append(f'kind "{p[1]}" was used in the last three videos')
    at = p[3] if len(p) > 3 else ''
    if len(W(at)) < 1: bad.append('no word on where in the story the poster hangs')
    if re.search(r'(beige|plain|bare|empty) wall|two lamps|gallery|museum wall', at.lower()): bad.append(f'"{at}" is the wall of balloon and Beethoven again, hang it in the story')
    for u in used:
        if len(u) > 3 and W(at) and W(at) == W(u[3]): bad.append(f'the poster hung at "{u[3]}" in {u[0]} already')
        c = W(p[2]) & W(u[2])
        if len(c) > max(1, len(W(p[2])) / 3): bad.append(f'too close to {u[0]}: {" ".join(sorted(c))}')
for x in bad: print('PAYOFFCHECK FAIL', x)
print('PAYOFFCHECK', f'FAIL {len(bad)}' if bad else 'OK'); sys.exit(bool(bad))
