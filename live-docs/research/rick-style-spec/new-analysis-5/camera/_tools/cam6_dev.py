#!/usr/bin/env python3
"""cam6_dev.py CLIPDIR TOOL - dev print of truth vs tool per move (development clips only)"""
import sys, json
sys.path.insert(0, '/root/work/tools6'); from cam6_lib import ease_class
d, t = sys.argv[1:3]; T = json.load(open(d+'/truth.json')); R = {(r['a'], r['b']): r for r in json.load(open(d+'/%s.json' % t))}
for m in T['moves']:
    r = R.get((m['start_f'], m['end_f']), {})
    if r.get('status') != 'ok': print(m['type'], 'FAIL', r.get('error')); continue
    print('%-10s L%3d whip=%d cut=%d | scale %.3f/%.3f pan %.1f/%.1f tilt %.1f/%.1f roll %.2f/%.2f par %.2f/%s ease %s/%s rank_scored %s bands %s' % (m['type'], m['length_f'], bool(m['whip']), m['cut'] is not None,
      r['scale_ratio'], m['scale_ratio'], r['pan'], m['pan'], r['tilt'], m['tilt'], r['roll'], m['roll'], m['parallax_screen'], r.get('parallax_screen') and round(r['parallax_screen'], 2), r.get('ease'), ease_class(m['far_profile']), m['rank_scored'], r.get('band_labels')))
    print('     layers tool', {L: (round(v['dx'], 1), round(v['dy'], 1), round(v['scale'], 3)) for L, v in r['layers'].items()}, ' truth', {L: (round(v['dx'], 1), round(v['dy'], 1), round(v['scale'], 3)) for L, v in m['layers'].items()})
