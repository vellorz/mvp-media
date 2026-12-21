"""make_camplan.py (J4): K's camera_plan.json -> camplan_j4.json: only J4 shots, subjects renamed to the J4 objects.
  python make_camplan.py camera_plan.json camplan_j4.json [S12,S13,...]"""
import json, sys
d = json.load(open(sys.argv[1])); W = sys.argv[3].split(',') if len(sys.argv) > 3 else ['S%02d' % i for i in range(12, 19)]
d['beat_mode'] = True
d['shots'] = [s for s in d['shots'] if s['shot'] in W]; d['beats'] = [b for b in d.get('beats', []) if b['shot'] in W]
d['subjects'].update(monk='S12_monk', shopman='S12_shopman', boy='S12_boy', passer1='S12_extra_1', family='S12_family_1',
                     queue_tracker='queue_tracker', tray='J4_tray_S12')
INS = {('S13', 'shopman'): 'S13_shopman', ('S15', 'boy'): 'S13_boy'}   # insert cameras frame the insert rigs
for s in d['shots']:
    fs = s['frame_spec']
    if fs['kind'] == 'insert':       # plan leaves inserts to the builder (cam_h null): level camera like the rest
        fs.pop('cam_h', None); fs.update(cam_h_rel=0.72, tilt_deg=0, yaw=10, side=-1)
    for e in s.get('crash', []) + s.get('follow', []): e['subject'] = INS.get((s['shot'], e.get('subject')), e.get('subject'))
    fs['hero'] = INS.get((s['shot'], fs['hero']), fs['hero'])
out = []
for b in d['beats']:
    b['subject'] = INS.get((b['shot'], b.get('subject')), b.get('subject'))
    if b['subject'] == 'queue_tracker': b['subject'] = 'S12_crowd_4'   # size the framing on a person in the line (the tracker is an empty)
    if b['shot'] == 'S15' and b['f0'] < 1121:   # the 'little boy took one bite' beat starts inside S14: frame the boy there too
        out.append(dict(b, shot='S14', subject='boy', f1=1121)); b['f0'] = 1121
    out.append(b)
d['beats'] = out; json.dump(d, open(sys.argv[2], 'w'), indent=1)
