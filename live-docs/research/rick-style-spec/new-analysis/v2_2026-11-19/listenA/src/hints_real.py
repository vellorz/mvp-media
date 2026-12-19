# Step C data for real videos (unverified hints + plain measurements). Writes real/<id>.json
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, soundfile as sf
import engine
from earshot import api, vocab
D = '/root/work/v2/listenA'
IDS = ['21_e9NoHjAXYIY', '22_i4hYq1oSXTg', '23_TRUkQ1wbV2E', '24_aD73kaL_PtY', '25_R-mWVMM-LAs', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', 'BF_round3_small']
os.makedirs(f'{D}/real', exist_ok=True)
def rms(a): return float(np.sqrt(np.mean(np.square(a))) + 1e-12)
for vid in IDS:
    of = f'{D}/real/{vid}.json'
    if os.path.exists(of): continue
    music = f'/root/work/out/{vid}/stems/music.wav'; orig = f'/root/work/out/{vid}/stems/original.wav'
    r = {'id': vid}
    for nm, p in (('music', music), ('original', orig)):
        dur = sf.info(p).duration
        wins = engine.windows(dur)
        Eh = vocab.embed_file(p)
        Ew = vocab._norm(vocab.embed_spans([(p, a, b) for a, b in wins]))
        g, m = engine.hints(Eh)
        win = []
        for (a, b), e in zip(wins, Ew):
            gw, mw = engine.hints(e, k=3); win.append(dict(start=round(a, 2), end=round(b, 2), genre=gw, mood=mw))
        r[nm] = dict(genre_whole=g, mood_whole=m, windows=win)
    d = api.describe(music)
    r['describe_music'] = dict(top_tags=[dict(term=t['term'], category=t['category'], z=t['z']) for t in d['top_tags'][:8]],
                               audioset=d['audioset'], summary=d['summary'])
    # Demucs stem levels on original.wav (dB re the mix), whole and per 10 s window
    sd = f'{D}/sep_real/{vid}__original'
    import time
    while not os.path.exists(f'{sd}/piano.wav'): time.sleep(10)
    time.sleep(2)
    st = {s: sf.read(f'{sd}/{s}.wav', always_2d=True)[0].mean(1) for s in ['mix', 'drums', 'bass', 'other', 'vocals', 'guitar', 'piano']}
    sr = 44100; dur = len(st['mix']) / sr
    lv = {'whole': {s: round(20 * np.log10(rms(st[s]) / rms(st['mix'])), 1) for s in st if s != 'mix'}}
    for a, b in engine.windows(dur):
        i0, i1 = int(a * sr), int(b * sr)
        lv[f'{a:.1f}-{b:.1f}'] = {s: round(20 * np.log10(rms(st[s][i0:i1]) / rms(st['mix'][i0:i1])), 1) for s in st if s != 'mix'}
    r['stem_levels_db_re_mix_original'] = lv
    # events: earshot timeline at detail high on music.wav
    tl = api.timeline(music, detail='high')
    r['timeline_summary'] = tl.get('summary')
    r['events'] = tl.get('events')
    json.dump(r, open(of, 'w'), indent=1, default=float)
    print('done', vid, flush=True)
