#!/usr/bin/env python3
"""cam6_mkmoves.py CLIPDIR - write CLIPDIR/moves.json ([a, b] per truth move) and CLIPDIR/shots.json (truth shots)"""
import sys, json
d = sys.argv[1]; T = json.load(open(d + '/truth.json'))
json.dump([[m['start_f'], m['end_f']] for m in T['moves']], open(d + '/moves.json', 'w'))
json.dump([s['frames'] for m in T['moves'] for s in m['shots']], open(d + '/shots.json', 'w'))
