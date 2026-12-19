#!/usr/bin/env python3
"""au_real.py VID [what...]  what in {bed, kt, sfx}; writes /root/work/scratch_audio/real/<vid>_<what>.json"""
import sys, json, os
sys.path.insert(0, '/root/work/tools4')
v = sys.argv[1]; what = sys.argv[2:] or ['bed', 'kt', 'sfx']; st = f'/root/work/out/{v}/stems/'; O = '/root/work/scratch_audio/real/'; os.makedirs(O, exist_ok=True)
if 'bed' in what:
    import au_bed
    tv, Lv, Iv = au_bed.seriesA(st+'vocals.wav'); tvb, Lvb, Ivb = au_bed.seriesB(st+'vocals.wav')
    r = dict(A=au_bed.stats(*au_bed.seriesA(st+'nonvocal.wav')[:2], tv, Lv, Iv), B=au_bed.stats(*au_bed.seriesB(st+'nonvocal.wav')[:2], tvb, Lvb, Ivb),
             C=au_bed.stats(*au_bed.seriesC(st+'nonvocal.wav')[:2], tv, Lv, Iv))
    dd = f'/root/work/scratch_audio/demucs/{v}/'
    if os.path.exists(dd+'d_nonvocal.wav'): r['M2'] = au_bed.stats(*au_bed.seriesA(dd+'d_nonvocal.wav')[:2], *au_bed.seriesA(dd+'d_vocals.wav'))
    json.dump(r, open(O+v+'_bed.json', 'w'), indent=1); print(v, 'bed', {k: (x['range_v4'], x['range_v3'], x.get('closest_v4'), x.get('closest_v3')) for k, x in r.items()})
if 'kt' in what:
    import au_keytempo
    r = au_keytempo.run(st+'nonvocal.wav'); json.dump(r, open(O+v+'_kt.json', 'w'), indent=1); print(v, 'kt', json.dumps(r))
if 'sfx' in what:
    import au_sfx
    r = au_sfx.run(st+'nonvocal.wav', st+'effects.wav'); json.dump(r, open(O+v+'_sfx.json', 'w'), indent=1); print(v, 'sfx', len(r['S1']), len(r['S2']), r['info'])
