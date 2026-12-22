"""make_camplan.py (J4): K's camera_plan.json -> camplan_j4.json: only J4 shots, subjects renamed to the J4 objects.
  python make_camplan.py camera_plan.json camplan_j4.json [S12,S13,...]"""
import json, sys
d = json.load(open(sys.argv[1])); W = sys.argv[3].split(',') if len(sys.argv) > 3 else ['S%02d' % i for i in range(12, 19)]
d['beat_mode'] = True
d['shots'] = [s for s in d['shots'] if s['shot'] in W]; d['beats'] = [b for b in d.get('beats', []) if b['shot'] in W]
d['subjects'].update(monk='S12_monk', shopman='S12_shopman', boy='S12_boy', passer1='S12_extra1', family='S12_family1',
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
    if b['subject'] == 'queue_tracker': b['subject'] = 'S12_crowd4'   # size the framing on a person in the line (the tracker is an empty)
    if b['shot'] == 'S15' and b['f0'] < 1121:   # the 'little boy took one bite' beat starts inside S14: frame the boy there too
        out.append(dict(b, shot='S14', subject='boy', f1=1121)); b['f0'] = 1121
    # draft calls (INFERRED, logged): 'place' beats at K's .10 put the camera across the canal (quay wall fills the bottom third) -> people at .2;
    # walkers and the run-back are tracked; S17 looks down the line (yaw 50) so the queue recedes along the street
    if b['named'] == 'place': b.update(named='crowd', subject='shopman' if b['shot'] == 'S17' else 'monk', target={'char_h': 0.2})
    elif b['shot'] == 'S12': b.update(named='char')
    elif b['shot'] == 'S16' and b['subject'] == 'family': b.update(named='char', subject='boy', target={'char_h': 0.33})
    elif b['shot'] == 'S17': b.update(subject='S12_crowd2', target={'char_h': 0.38})
    out.append(b)
# a new background per beat (lead, 21 Dec): side -1 looks right along the street, side +1 the other way (teal house, lamp post)
VIEW = {'S12': (-1, 45), 'S13': (1, 6), 'S14': (-1, 22), 'S15': (1, 40), 'S16': (1, 45), 'S17': (-1, 50), 'S18': (-1, 8)}
for s in d['shots']:
    s['frame_spec'].update(side=VIEW[s['shot']][0], yaw=VIEW[s['shot']][1])
    if s['shot'] == 'S18':       # opposite side of the street: a cut, not a 7-frame orbit through the queue
        s['join_in'] = 'cut'
        for b in out:
            if b['shot'] == 'S18': b['f0'] = s['f0']
for b in out:      # 'burnt.' is a punch-in, not a pull-back after the slow push (Q94)
    if b['shot'] == 'S13' and b['words'].startswith('burnt'): b['target'] = {'char_h': 0.50}      # a small punch-in that keeps both men: he pushes the tart back at the monk
    elif b['shot'] == 'S13': b.update(subject='S13_monk')      # K's size; opens on the monk with his tray, the shop man steps into the picture (owner 0:35)
for b in out:      # S14 'on the second day' was too far away (D21)
    if b['shot'] == 'S14' and b['named'] == 'crowd': b['target'] = {'char_h': 0.44}      # opens closer (Q, final)
for b in out:      # S18: his face is the point, and nobody from the queue in front of him
    if b['shot'] == 'S18': b.update(target={'char_h': 0.68, 'face_h': 0.21}, hold_zoom=0.08)
for b in [b for b in out if b['shot'] == 'S15']:      # beat cameras ignore 'crash' lists, so the snap zoom on his eyes is a beat of its own
    out.append(dict(b, f0=1138, words='(eyes go huge)', target={'char_h': 0.95, 'face_h': 0.34}, hold_zoom=0.05)); b['f1'] = 1138; b['target'] = {'char_h': 0.5, 'face_h': 0.15}
out.sort(key=lambda b: (b['f0'], b['shot']))
last = max(x['f1'] for x in d['shots'])
for b in out: b['f0'], b['f1'] = max(b['f0'], next(x['f0'] for x in d['shots'] if x['shot'] == b['shot'])), min(b['f1'], last)   # beats end inside the blend
s13 = sorted([b for b in out if b['shot'] == 'S13'], key=lambda b: b['f0'])
if len(s13) == 2: s13[0]['f1'] = s13[1]['f0'] = 1060      # 'Burnt' is spoken from f1061, the word list had 1069
d['beats'] = out; json.dump(d, open(sys.argv[2], 'w'), indent=1)
