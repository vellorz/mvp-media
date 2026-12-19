#!/usr/bin/env python3
"""mu_measure.py NONVOCAL.wav OUT.json - loop-4 music fields on one non-vocal residual (PREREG_music_v6.md s5).
Written before its first run on any clip; the mood/genre/instrument mappings below are fixed.
Key:   K1-K4 loop-3 (au_keytempo), KA = CQT chroma + Temperley profile (harmonic part), KB = bass tonic tracking
       (CQT C1-B3 bass pitch per frame, onset-weighted histogram, beat 1 of each bar double weight; mode from the 3rd above
       tonic in full chroma), KC = Essentia KeyExtractor (edma), KC2 = Essentia KeyExtractor (temperley),
       KE = hybrid: KA's best key or its relative, whichever tonic has more bass weight (KB histogram).
Tempo: T1-T3 loop-3, TA = librosa beat_track on full residual, TC = Essentia RhythmExtractor2013 multifeature.
       Every tempo folded to [64, 128) (prereg s2).
Loop:  L1-L3 loop-3 (chroma / log-mel / own pitch-class lag similarity).
Tags:  GA = Essentia discogs-effnet + heads (genre_discogs400, mtg_jamendo moodtheme, mtg_jamendo instrument),
       GB = CLAP zero-shot (laion/larger_clap_music_and_speech), GC = rule-based from features."""
import sys, json, os, numpy as np, soundfile as sf, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, '/root/work/tools4'); import au_keytempo as kt
import librosa
NAMES = kt.NAMES; MD = '/root/work/scratch_music/models/'
MOODS = ['tense', 'playful', 'warm', 'mysterious', 'epic', 'calm', 'melancholic', 'comic']
GENRES = ['melodic house', 'UK garage', 'lo-fi hip-hop', 'orchestral/cinematic', 'ambient', 'acoustic/folk', 'jazz/swing', 'cartoon/comedic', 'pop/rock', 'other']
VOCAB = ['kick', 'snare/clap', 'hi-hat', 'bass', 'pad', 'piano/keys', 'pluck/arp synth', 'lead synth', 'strings', 'brass', 'woodwind', 'bells/mallets', 'guitar', 'pizzicato strings', 'percussion', 'choir/vocal chops']
# ---- fixed mappings (prereg) ----
JM_MOOD = {'tense': ['dramatic', 'action', 'heavy'], 'playful': ['fun', 'happy', 'upbeat', 'party', 'positive'], 'warm': ['romantic', 'love', 'hopeful', 'summer'],
           'mysterious': ['dark', 'space', 'deep', 'dream'], 'epic': ['epic', 'trailer', 'powerful', 'adventure'], 'calm': ['calm', 'relaxing', 'meditative', 'soft'],
           'melancholic': ['melancholic', 'sad', 'emotional', 'ballad'], 'comic': ['funny', 'children']}
JM_INST = {'bass': 'bass', 'acousticbassguitar': 'bass', 'doublebass': 'bass', 'drums': ['kick', 'snare/clap', 'hi-hat'], 'drummachine': ['kick', 'snare/clap', 'hi-hat'],
           'beat': ['kick', 'snare/clap', 'hi-hat'], 'percussion': 'percussion', 'bongo': 'percussion', 'pad': 'pad', 'piano': 'piano/keys', 'electricpiano': 'piano/keys',
           'rhodes': 'piano/keys', 'keyboard': 'piano/keys', 'organ': 'piano/keys', 'pipeorgan': 'piano/keys', 'synthesizer': 'lead synth', 'computer': 'pluck/arp synth',
           'sampler': 'pluck/arp synth', 'strings': 'strings', 'violin': 'strings', 'viola': 'strings', 'cello': 'strings', 'orchestra': 'strings', 'harp': 'strings',
           'brass': 'brass', 'trumpet': 'brass', 'trombone': 'brass', 'horn': 'brass', 'flute': 'woodwind', 'clarinet': 'woodwind', 'oboe': 'woodwind', 'saxophone': 'woodwind',
           'bell': 'bells/mallets', 'guitar': 'guitar', 'acousticguitar': 'guitar', 'classicalguitar': 'guitar', 'electricguitar': 'guitar', 'voice': 'choir/vocal chops',
           'accordion': 'piano/keys', 'harmonica': 'woodwind'}
JM_INST_THR = 0.10
def genre_family(label):
    L = label
    if any(k in L for k in ['UK Garage', 'Speed Garage', 'Bassline', 'Grime']): return 'UK garage'
    if 'House' in L: return 'melodic house'
    if L.startswith('Hip Hop') or 'Trip Hop' in L or 'Lo-Fi' in L: return 'lo-fi hip-hop'
    if L.startswith("Children's") or 'Novelty' in L or 'Comedy' in L or 'Polka' in L or 'Ragtime' in L: return 'cartoon/comedic'
    if L.startswith('Stage & Screen') or L.startswith('Classical'): return 'orchestral/cinematic'
    if any(k in L for k in ['Ambient', 'Drone', 'New Age']): return 'ambient'
    if L.startswith('Folk, World, & Country'): return 'acoustic/folk'
    if L.startswith('Jazz'): return 'jazz/swing'
    if L.startswith('Rock') or L.startswith('Pop'): return 'pop/rock'
    return 'other'
CLAP_MOOD = {m: f'{m} background music' for m in MOODS}
CLAP_GENRE = {'melodic house': 'melodic house music', 'UK garage': 'UK garage 2-step music', 'lo-fi hip-hop': 'lo-fi hip hop beat', 'orchestral/cinematic': 'orchestral cinematic film score',
              'ambient': 'ambient music', 'acoustic/folk': 'acoustic folk music', 'jazz/swing': 'swing jazz music', 'cartoon/comedic': 'cartoon comedy music',
              'pop/rock': 'pop rock music'}   # A1: no prompt for 'other'
CLAP_INST = {'kick': 'a kick drum', 'snare/clap': 'a snare drum or hand clap', 'hi-hat': 'hi-hat cymbals', 'bass': 'a bass line', 'pad': 'a synth pad', 'piano/keys': 'piano or electric piano',
             'pluck/arp synth': 'a plucked synth arpeggio', 'lead synth': 'a synth lead melody', 'strings': 'string section', 'brass': 'brass instruments', 'woodwind': 'woodwind instruments',
             'bells/mallets': 'bells, glockenspiel or marimba', 'guitar': 'guitar', 'pizzicato strings': 'pizzicato strings', 'percussion': 'toms, timpani or shaker percussion', 'choir/vocal chops': 'choir or vocal chops'}
CLAP_TOPK = 5
def fold(b):
    if b is None or b <= 0: return None
    while b >= 128: b /= 2
    while b < 64: b *= 2
    return round(float(b), 2)
def KA(h22, sr):
    ch = librosa.feature.chroma_cqt(y=h22, sr=sr, hop_length=512).mean(1); return kt.best_key(ch, kt.TP_MAJ, kt.TP_MIN), ch
def KB(h22, sr, beats_t, bpm):
    C = np.abs(librosa.cqt(h22, sr=sr, hop_length=512, fmin=librosa.note_to_hz('C1'), n_bins=36, bins_per_octave=12))
    pc = C.reshape(3, 12, -1).sum(0); t = librosa.frames_to_time(np.arange(pc.shape[1]), sr=sr, hop_length=512)
    e = pc.sum(0); top = pc.argmax(0); w = e/(e.max()+1e-9); w[w < 0.1] = 0
    if bpm and len(beats_t) > 4:   # downbeat weight: frames within 60 ms of every 4th beat counted twice (phase = strongest bass phase)
        ph = [sum(w[np.abs(t[:, None]-beats_t[k::4][None, :]).min(1) < 0.06].sum() for _ in [0]) for k in range(4)]; k0 = int(np.argmax(ph))
        w = w*(1+(np.abs(t[:, None]-beats_t[k0::4][None, :]).min(1) < 0.06))
    h = np.zeros(12); np.add.at(h, top, w); return h/(h.sum()+1e-12)
def mode_from(ton, full): return 'major' if full[(ton+4) % 12] > full[(ton+3) % 12] else 'minor'
def essentia_key_rhythm(y44):
    import essentia.standard as es
    y = y44.astype(np.float32); out = {}
    for prof in ('edma', 'temperley'):
        k, s, st = es.KeyExtractor(profileType=prof, sampleRate=44100)(y); out['KC' if prof == 'edma' else 'KC2'] = dict(tonic=k.replace('Bb', 'A#').replace('Eb', 'D#').replace('Ab', 'G#').replace('Db', 'C#').replace('Gb', 'F#'), mode=s, strength=round(float(st), 3))
    bpm, beats, conf, _, _ = es.RhythmExtractor2013(method='multifeature')(y); out['TC_raw'] = round(float(bpm), 2); out['TC_conf'] = round(float(conf), 2); out['TC'] = fold(bpm)
    return out
def essentia_tags(y44):
    import essentia.standard as es
    y16 = es.Resample(inputSampleRate=44100, outputSampleRate=16000)(y44.astype(np.float32))
    emb = es.TensorflowPredictEffnetDiscogs(graphFilename=MD+'discogs-effnet-bs64-1.pb', output='PartitionedCall:1')(y16)
    res = {}
    gm = json.load(open(MD+'genre_discogs400-discogs-effnet-1.json'))['classes']
    g = es.TensorflowPredict2D(graphFilename=MD+'genre_discogs400-discogs-effnet-1.pb', input='serving_default_model_Placeholder', output='PartitionedCall:0')(emb).mean(0)
    fam = {f: 0.0 for f in GENRES}
    for lab, p in zip(gm, g): fam[genre_family(lab)] += float(p)
    res['genre_top5'] = [(gm[i], round(float(g[i]), 3)) for i in np.argsort(-g)[:5]]; res['genre_family_scores'] = {k: round(v, 3) for k, v in fam.items()}
    # A1: family of the highest-probability label whose family is not 'other' (top 5); else 'other'
    res['genre'] = next((genre_family(gm[i]) for i in np.argsort(-g)[:5] if genre_family(gm[i]) != 'other'), 'other')
    for head, key in (('mtg_jamendo_moodtheme', 'mood'), ('mtg_jamendo_instrument', 'inst')):
        cl = json.load(open(MD+head+'-discogs-effnet-1.json'))['classes']
        p = es.TensorflowPredict2D(graphFilename=MD+head+'-discogs-effnet-1.pb', output='model/Sigmoid')(emb).mean(0)
        sc = dict(zip(cl, map(float, p)))
        if key == 'mood':
            ms = {m: float(np.mean([sc[t] for t in tags])) for m, tags in JM_MOOD.items()}; res['mood_scores'] = {k: round(v, 4) for k, v in ms.items()}; res['mood'] = max(ms, key=ms.get)
            res['moodtheme_top8'] = [(c, round(sc[c], 3)) for c in sorted(sc, key=sc.get, reverse=True)[:8]]
        else:
            ins = set()
            for c, v in sc.items():
                if v >= JM_INST_THR and c in JM_INST:
                    m = JM_INST[c]; ins.update(m if isinstance(m, list) else [m])
            res['instruments'] = sorted(ins); res['inst_top10'] = [(c, round(sc[c], 3)) for c in sorted(sc, key=sc.get, reverse=True)[:10]]
    return res
_CLAP = None
def clap_tags(y44):
    global _CLAP
    import torch
    from transformers import ClapModel, ClapProcessor
    torch.set_num_threads(2)
    if _CLAP is None:
        m = ClapModel.from_pretrained('laion/larger_clap_music_and_speech').eval(); p = ClapProcessor.from_pretrained('laion/larger_clap_music_and_speech')
        def txt(d):
            with torch.no_grad():
                e = m.get_text_features(**p(text=list(d.values()), return_tensors='pt', padding=True))
            e = e if isinstance(e, torch.Tensor) else e.pooler_output
            return list(d.keys()), torch.nn.functional.normalize(e, dim=-1)
        _CLAP = (m, p, txt(CLAP_MOOD), txt(CLAP_GENRE), txt(CLAP_INST))
    m, p, TM, TG, TI = _CLAP
    y48 = librosa.resample(y44, orig_sr=44100, target_sr=48000); W = 10*48000
    segs = [y48[s:s+W] for s in range(0, max(len(y48)-W, 0)+1, W//2)]
    with torch.no_grad():
        e = m.get_audio_features(**p(audio=segs, sampling_rate=48000, return_tensors='pt'))
    e = e if isinstance(e, torch.Tensor) else e.pooler_output
    a = torch.nn.functional.normalize(torch.nn.functional.normalize(e, dim=-1).mean(0, keepdim=True), dim=-1)
    out = {}
    for name, (keys, T) in (('mood', TM), ('genre', TG), ('inst', TI)):
        s = (a@T.T)[0].numpy(); out[name+'_scores'] = {k: round(float(v), 4) for k, v in zip(keys, s)}
        if name == 'inst': out['instruments'] = sorted([keys[i] for i in np.argsort(-s)[:CLAP_TOPK]])
        else: out[name] = keys[int(np.argmax(s))]
    return out
def rule_tags(y22, sr, bpm, mode, beats_t):
    """GC rules, fixed before running."""
    H, P = librosa.effects.hpss(y22); eh, ep = float(np.mean(H**2)), float(np.mean(P**2)); pshare = ep/(eh+ep+1e-12)
    S = np.abs(librosa.stft(y22, n_fft=2048, hop_length=512))**2; f = librosa.fft_frequencies(sr=sr, n_fft=2048)
    cent = float(np.mean(librosa.feature.spectral_centroid(S=np.sqrt(S), sr=sr)))
    low = float(S[f < 150].sum()/S.sum()); hi = float(S[f > 6000].sum()/S.sum())
    on = librosa.onset.onset_detect(y=y22, sr=sr, hop_length=512, units='time'); dens = len(on)/(len(y22)/sr)
    # kick: low-band onset strength periodic on every beat?
    lo = librosa.onset.onset_strength(S=librosa.power_to_db(S[f < 150]), sr=sr, hop_length=512); tt = librosa.frames_to_time(np.arange(len(lo)), sr=sr, hop_length=512)
    def at(times, env):
        return float(np.mean([env[max(np.searchsorted(tt, x)-2, 0):np.searchsorted(tt, x)+3].max() for x in times if np.searchsorted(tt, x)+3 < len(env)])) if len(times) else 0.0
    bt = np.asarray(beats_t); offb = (bt[:-1]+bt[1:])/2 if len(bt) > 1 else bt
    kick_on = at(bt, lo); kick_off = at(offb, lo); four_floor = kick_on > 1.5*kick_off and kick_on > np.median(lo)*2
    hh = librosa.onset.onset_strength(S=librosa.power_to_db(S[f > 7000]), sr=sr, hop_length=512); hat = float(np.percentile(hh, 95)) > 3*float(np.median(hh)+1e-6) and hi > 0.005
    T = bpm or 0
    if mode == 'minor':
        if dens >= 4 and pshare >= 0.25: mood = 'tense'
        elif low >= 0.45 and pshare >= 0.2: mood = 'epic'
        elif T < 85: mood = 'melancholic'
        elif cent > 2000 and dens < 2.5: mood = 'mysterious'
        else: mood = 'mysterious'
    else:
        if pshare < 0.1 and dens < 3: mood = 'calm'
        elif low >= 0.4 and pshare < 0.2 and dens >= 3: mood = 'comic'
        elif T >= 100 and dens >= 4 and pshare >= 0.2: mood = 'playful'
        else: mood = 'warm'
    if four_floor and 112 <= T < 128: genre = 'melodic house'
    elif hat and kick_on > np.median(lo)*2 and not four_floor and 64 <= T < 70: genre = 'UK garage'
    elif pshare >= 0.2 and 70 <= T < 90: genre = 'lo-fi hip-hop'
    elif pshare < 0.05 and dens < 2: genre = 'ambient'
    elif pshare < 0.12: genre = 'orchestral/cinematic'
    else: genre = 'other'
    ins = set()
    if kick_on > np.median(lo)*2: ins.add('kick')
    if hat: ins.add('hi-hat')
    if low > 0.2: ins.add('bass')
    if pshare >= 0.2: ins.add('snare/clap')
    if pshare < 0.25: ins.add('pad')
    return dict(mood=mood, genre=genre, instruments=sorted(ins), feats=dict(pshare=round(pshare, 3), centroid=round(cent, 1), low_share=round(low, 3), hi_share=round(hi, 4), onset_rate=round(dens, 2),
                kick_on=round(kick_on, 2), kick_off=round(kick_off, 2), four_floor=bool(four_floor), hat=bool(hat)))
def run(path, tags=True):
    y, sr = kt.load(path); r = kt.run(path)
    for k in ('T1_raw', 'T2_raw', 'T3_raw'): r[k.replace('_raw', '_f')] = fold(r[k])
    y22 = librosa.resample(y, orig_sr=sr, target_sr=22050); h22 = librosa.effects.harmonic(y22)
    ka, full = KA(h22, 22050); r['KA'] = ka
    tA, bf = librosa.beat.beat_track(y=y22, sr=22050, hop_length=256); bt = librosa.frames_to_time(bf, sr=22050, hop_length=256)
    r['TA_raw'] = round(float(np.atleast_1d(tA)[0]), 2); r['TA'] = fold(r['TA_raw'])
    hb = KB(h22, 22050, bt, r['TA']); ton = int(np.argmax(hb)); r['KB'] = dict(tonic=NAMES[ton], mode=mode_from(ton, full), bass_hist=[round(float(v), 3) for v in hb])
    t0 = NAMES.index(ka['tonic']); rel = (t0+9) % 12 if ka['mode'] == 'major' else (t0+3) % 12
    r['KE'] = dict(tonic=ka['tonic'], mode=ka['mode']) if hb[t0] >= hb[rel] else dict(tonic=NAMES[rel], mode='minor' if ka['mode'] == 'major' else 'major')
    r.update(essentia_key_rhythm(y))
    if tags:
        r['GA'] = essentia_tags(y); r['GB'] = clap_tags(y); r['GC'] = rule_tags(y22, 22050, r['TA'], r['KE']['mode'], bt)
    return r
if __name__ == '__main__':
    r = run(sys.argv[1]); r['file'] = sys.argv[1]; json.dump(r, open(sys.argv[2], 'w'), indent=1, default=str); print(os.path.basename(sys.argv[2]), 'ok')
