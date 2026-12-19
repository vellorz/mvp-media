#!/usr/bin/env python3
"""mu_synth.py OUTROOT - builds the loop-4 music known-answer set (PREREG_music_v6.md s4).
24 own beds rendered from MIDI written here (fluidsynth + FluidR3_GM), 5 loops long (start 1 loop, build-up 2, climax 1, payoff 1),
per-section layer sets, note-rate and target level; truth (tonic, mode, BPM, loop s, instruments, mood, genre,
beat-boundary energy/density truth) is written to truth.json BEFORE any measuring tool runs.
Then: our own narration (vo_trim.wav) at a gap drawn in [14, 19] dB over the bed (integrated LUFS),
Rick-like chain (acompressor ratio 3 thr -18 dB, +3 dB high shelf at 6 kHz, loudnorm -14 LUFS / TP -2, limiter) -> master.wav.
AAC 128k + separators are done by mu_sep.sh. Everything is ours."""
import sys, os, json, subprocess, numpy as np, soundfile as sf, pretty_midi as pm, pyloudnorm as pyln
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; SR = 44100
NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
MAJ = [0, 2, 4, 5, 7, 9, 11]; MIN = [0, 2, 3, 5, 7, 8, 10]
# layer name -> (GM program or 'drums', vocab instrument, role)
LAYERS = {
 'kick': ('drums', 'kick'), 'clap': ('drums', 'snare/clap'), 'snare': ('drums', 'snare/clap'), 'hat': ('drums', 'hi-hat'), 'ohat': ('drums', 'hi-hat'),
 'toms': ('drums', 'percussion'), 'shaker': ('drums', 'percussion'), 'ride': ('drums', 'hi-hat'), 'timp': (47, 'percussion'),
 'synbass': (38, 'bass'), 'subbass': (39, 'bass'), 'fbass': (33, 'bass'), 'abass': (32, 'bass'), 'tuba': (58, 'brass'),
 'pad': (89, 'pad'), 'polypad': (90, 'pad'), 'halo': (94, 'pad'),
 'piano': (0, 'piano/keys'), 'epiano': (4, 'piano/keys'), 'organ': (17, 'piano/keys'),
 'pluck': (80, 'pluck/arp synth'), 'lead': (81, 'lead synth'),
 'strings': (48, 'strings'), 'slowstr': (49, 'strings'), 'pizz': (45, 'pizzicato strings'), 'harp': (46, 'strings'),
 'brass': (61, 'brass'), 'trumpet': (56, 'brass'),
 'clarinet': (71, 'woodwind'), 'bassoon': (70, 'woodwind'), 'flute': (73, 'woodwind'),
 'glock': (9, 'bells/mallets'), 'celesta': (8, 'bells/mallets'), 'marimba': (12, 'bells/mallets'), 'vibes': (11, 'bells/mallets'),
 'nylon': (24, 'guitar'), 'steel': (25, 'guitar'), 'egtr': (29, 'guitar'), 'choir': (52, 'choir/vocal chops'), 'chops': (53, 'choir/vocal chops'),
}
# id, genre, mood, tonic, mode, bpm, bars/loop, groove, progression(scale degrees), layers per section [start, build, climax, payoff], rate mult per section, level dB per section
B = [
 ('k01', 'melodic house', 'warm', 'F', 'major', 122, 4, 'house', [0, 5, 3, 4], ['pad kick', 'pad kick hat synbass', 'pad kick hat clap synbass pluck', 'pad pluck'], [1, 1, 2, 1], [-6, -3, 0, -6]),
 ('k02', 'melodic house', 'melancholic', 'D', 'minor', 120, 4, 'house', [0, 5, 2, 6], ['pad piano', 'pad piano kick synbass', 'pad piano kick hat clap synbass lead', 'pad piano'], [1, 1, 1, 1], [-8, -4, 0, -8]),
 ('k03', 'melodic house', 'mysterious', 'A', 'minor', 118, 4, 'house', [0, 6, 5, 4], ['halo pluck', 'halo pluck kick hat', 'halo pluck kick hat clap synbass', 'halo pluck kick hat clap synbass'], [1, 1, 2, 2], [-6, -3, 0, 0]),
 ('k04', 'melodic house', 'epic', 'G', 'minor', 124, 4, 'house', [0, 5, 2, 6], ['polypad kick hat', 'polypad kick hat clap synbass', 'polypad kick hat clap synbass lead strings', 'polypad kick hat'], [1, 1, 1, 1], [-6, -6, 0, -6]),
 ('k05', 'melodic house', 'calm', 'E', 'major', 116, 4, 'house', [0, 3, 5, 4], ['pad epiano', 'pad epiano kick', 'pad epiano kick hat synbass', 'pad epiano'], [1, 1, 1, 1], [-4, -4, -4, -4]),
 ('k06', 'melodic house', 'playful', 'C', 'major', 122, 4, 'house', [0, 4, 5, 3], ['pluck kick', 'pluck kick hat clap', 'pluck kick hat clap synbass marimba', 'pluck kick hat clap synbass marimba'], [1, 2, 2, 1], [-3, -3, 0, -3]),
 ('k07', 'melodic house', 'warm', 'A#', 'major', 120, 4, 'house', [0, 5, 3, 4], ['pad piano kick', 'pad piano kick hat', 'pad piano kick hat clap synbass', 'pad piano kick hat clap synbass'], [1, 1, 1, 1], [-5, -5, 0, 0]),
 ('k08', 'melodic house', 'melancholic', 'B', 'minor', 118, 4, 'house', [0, 5, 2, 6], ['pad lead', 'pad lead kick synbass', 'pad lead kick hat clap synbass', 'pad'], [1, 1, 2, 1], [-6, -3, 0, -9]),
 ('k09', 'UK garage', 'playful', 'G', 'major', 132, 4, 'garage', [0, 5, 3, 4], ['organ subbass', 'organ subbass kick hat snare', 'organ subbass kick hat snare chops', 'organ subbass kick hat snare chops'], [1, 1, 2, 2], [-6, -3, 0, 0]),
 ('k10', 'UK garage', 'tense', 'C#', 'minor', 134, 4, 'garage', [0, 5, 6, 4], ['subbass kick hat', 'subbass kick hat snare epiano', 'subbass kick hat snare epiano chops', 'subbass'], [1, 1, 1, 1], [-4, -4, 0, -8]),
 ('k11', 'UK garage', 'warm', 'D#', 'major', 130, 4, 'garage', [0, 3, 1, 4], ['epiano', 'epiano subbass kick', 'epiano subbass kick hat snare chops', 'epiano subbass kick hat snare chops'], [1, 1, 1, 1], [-6, -6, 0, 0]),
 ('k12', 'UK garage', 'mysterious', 'F#', 'minor', 132, 4, 'garage', [0, 6, 5, 6], ['halo chops', 'halo chops subbass kick', 'halo chops subbass kick hat snare', 'halo chops subbass kick hat snare'], [1, 1, 2, 1], [-5, -5, 0, -5]),
 ('k13', 'orchestral/cinematic', 'epic', 'D', 'minor', 90, 4, 'epic', [0, 5, 2, 6], ['strings timp', 'strings timp toms brass', 'strings timp toms brass choir', 'strings'], [1, 1, 2, 1], [-8, -4, 0, -8]),
 ('k14', 'orchestral/cinematic', 'tense', 'E', 'minor', 100, 4, 'ostinato', [0, 0, 5, 4], ['strings', 'strings pizz', 'strings pizz timp brass', 'strings pizz timp brass'], [1, 2, 2, 2], [-6, -3, 0, 0]),
 ('k15', 'orchestral/cinematic', 'mysterious', 'D', 'minor', 80, 4, 'sparse', [0, 6, 5, 4], ['celesta halo', 'celesta halo harp', 'celesta halo harp strings', 'celesta halo'], [1, 2, 2, 1], [-6, -6, 0, -6]),
 ('k16', 'cartoon/comedic', 'comic', 'F', 'major', 110, 4, 'oompah', [0, 4, 0, 4], ['tuba bassoon', 'tuba bassoon clarinet', 'tuba bassoon clarinet pizz glock', 'tuba bassoon'], [1, 1, 2, 1], [-6, -4, 0, -6]),
 ('k17', 'cartoon/comedic', 'comic', 'A#', 'major', 104, 4, 'oompah', [0, 3, 4, 0], ['tuba pizz', 'tuba pizz clarinet', 'tuba pizz clarinet trumpet', 'tuba pizz clarinet trumpet'], [1, 1, 1, 2], [-4, -4, 0, 0]),
 ('k18', 'cartoon/comedic', 'playful', 'D', 'major', 100, 4, 'bouncy', [0, 3, 4, 0], ['pizz glock', 'pizz glock marimba', 'pizz glock marimba flute shaker', 'pizz glock'], [1, 1, 2, 1], [-6, -6, 0, -6]),
 ('k19', 'lo-fi hip-hop', 'calm', 'G#', 'major', 76, 4, 'boombap', [0, 5, 1, 4], ['epiano', 'epiano fbass kick snare hat', 'epiano fbass kick snare hat vibes', 'epiano fbass kick snare hat vibes'], [1, 1, 1, 1], [-4, -4, -4, -4]),
 ('k20', 'acoustic/folk', 'warm', 'C', 'major', 96, 4, 'folk', [0, 3, 5, 4], ['nylon', 'nylon abass shaker', 'nylon abass shaker steel flute', 'nylon'], [1, 1, 2, 1], [-6, -4, 0, -8]),
 ('k21', 'ambient', 'calm', 'F#', 'major', 72, 4, 'ambient', [0, 3, 5, 3], ['pad', 'pad vibes', 'pad vibes strings', 'pad vibes'], [1, 1, 1, 1], [-4, -4, -4, -4]),
 ('k22', 'orchestral/cinematic', 'melancholic', 'A', 'minor', 72, 4, 'ballad', [0, 5, 3, 4], ['piano', 'piano slowstr', 'piano slowstr abass', 'piano'], [1, 1, 2, 1], [-6, -6, 0, -6]),
 ('k23', 'pop/rock', 'epic', 'E', 'major', 100, 4, 'rock', [0, 4, 5, 3], ['egtr kick', 'egtr kick snare hat fbass', 'egtr kick snare hat fbass brass toms', 'egtr'], [1, 1, 2, 1], [-6, -3, 0, -8]),
 ('k24', 'other', 'tense', 'G', 'minor', 95, 4, 'pulse', [0, 0, 5, 6], ['synbass', 'synbass kick hat', 'synbass kick hat strings lead', 'synbass kick hat strings lead'], [1, 2, 2, 2], [-6, -6, 0, 0]),
]
def chord_pcs(tpc, sc, deg):
    return [tpc+sc[(deg+k) % 7]+(12 if deg+k >= 7 else 0) for k in (0, 2, 4)]
def build_midi(b, sec_layers, rate, nloops, seed):
    _, genre, mood, ton, mode, bpm, bars, groove, prog, *_ = b
    rng = np.random.default_rng(seed); tpc = NAMES.index(ton); sc = MAJ if mode == 'major' else MIN
    beat = 60.0/bpm; bar = 4*beat; loopL = bars*bar
    m = pm.PrettyMIDI(initial_tempo=bpm); insts = {}
    def inst(name):
        prog_, _ = LAYERS[name]
        key = 'drums' if prog_ == 'drums' else name
        if key not in insts:
            insts[key] = pm.Instrument(program=0 if prog_ == 'drums' else prog_, is_drum=(prog_ == 'drums'), name=key); m.instruments.append(insts[key])
        return insts[key]
    def note(name, p, t0, d, v=90):
        inst(name).notes.append(pm.Note(velocity=int(np.clip(v, 1, 127)), pitch=int(p), start=float(t0), end=float(t0+d)))
    bars_per_chord = bars//len(prog)
    # one fixed melody per loop (makes the loop period = bars)
    mel = []
    for q in range(bars*8):
        deg = prog[(q//8)//bars_per_chord]; pcs = chord_pcs(tpc, sc, deg)
        if rng.random() < 0.55: p = 72+int(rng.choice(pcs)) % 12+(0 if rng.random() < .7 else 12)
        else: p = 72+(tpc+sc[int(rng.integers(0, 7))]) % 12
        mel.append(p if rng.random() < 0.6 else None)
    for L in range(nloops):
        s = 0 if L == 0 else (1 if L in (1, 2) else (2 if L == 3 else 3)); lay = sec_layers[s].split(); r = rate[s]; t0L = L*loopL
        for bi in range(bars):
            tb = t0L+bi*bar; deg = prog[bi//bars_per_chord]; pcs = chord_pcs(tpc, sc, deg); root = tpc+sc[deg]
            for name in lay:
                if name in ('pad', 'polypad', 'halo', 'strings', 'slowstr', 'choir'):
                    if name == 'strings' and groove == 'ostinato':
                        for q in range(8*r): note(name, 48+root % 12+(12 if q % 2 else 0), tb+q*bar/(8*r), bar/(8*r)*.8, 85)
                    elif name == 'strings' and groove == 'epic':
                        for q in range(4*r): [note(name, 48+p % 12+12*o, tb+q*beat/r, beat/r*.9, 95) for o in (0, 1) for p in pcs]
                    else:
                        for p in pcs: note(name, 60+p % 12 if name != 'choir' else 60+p % 12, tb, bar*.98, 70)
                elif name in ('piano', 'epiano', 'organ'):
                    if groove in ('garage',) and name == 'organ':
                        for off in (0.5, 1.75, 2.5, 3.5)[:2*r if r < 2 else 4]: [note(name, 60+p % 12, tb+off*beat, beat*.35, 95) for p in pcs]
                    elif groove == 'ballad':
                        for q in range(4*r): note(name, 60+pcs[q % 3] % 12+(12 if q % 4 == 3 else 0), tb+q*beat/r, beat/r*1.5, 75)
                        note(name, 36+root % 12, tb, bar, 70)
                    else:
                        for q in range(2*r): [note(name, 60+p % 12, tb+q*bar/(2*r), bar/(2*r)*.9, 75) for p in pcs]
                elif name in ('pluck', 'marimba', 'glock', 'celesta', 'harp', 'vibes', 'nylon', 'steel'):
                    n = (8 if name in ('pluck', 'marimba', 'nylon', 'steel', 'harp') else 4)*r
                    if groove == 'sparse' and name == 'celesta': n = 2*r
                    seq = [pcs[0], pcs[1], pcs[2], pcs[1]+12, pcs[0]+12, pcs[2], pcs[1], pcs[2]+12]
                    base = 60 if name in ('pluck', 'harp', 'nylon', 'steel') else 72
                    for q in range(n): note(name, base+seq[q % 8] % 12+(12 if seq[q % 8] >= 12 else 0), tb+q*bar/n, bar/n*.8, 80)
                elif name in ('lead', 'flute', 'clarinet', 'trumpet', 'chops', 'brass'):
                    if name == 'brass' and groove in ('epic', 'ostinato', 'rock'):
                        for p in pcs: note(name, 55+p % 12, tb, bar*.95, 90)
                        continue
                    if name == 'chops':
                        for off in (0.75, 2.25, 3.0)[:3 if r > 1 else 2]: note(name, 72+pcs[int(rng.integers(0, 3))] % 12, tb+off*beat, beat*.3, 85)
                        continue
                    step = bar/8
                    for q in range(8):
                        p = mel[bi*8+q]
                        if p is None: continue
                        note(name, p-(12 if name in ('clarinet',) else 0), tb+q*step, step*.9*(2 if r == 1 else 1), 85)
                        if r > 1: note(name, p+(0 if q % 2 else 7) - (12 if name == 'clarinet' else 0), tb+q*step+step/2, step*.45, 70)
                elif name in ('synbass', 'subbass', 'fbass', 'abass', 'tuba', 'bassoon'):
                    lo = 36+root % 12 if name not in ('tuba', 'bassoon') else 36+root % 12
                    if groove == 'house':
                        for q in range(4): note(name, lo, tb+q*beat+beat/2, beat*.4, 100)
                    elif groove == 'garage':
                        for off in (0, 0.75, 2.0, 2.5): note(name, lo, tb+off*beat, beat*.5, 105)
                    elif groove == 'oompah' or name == 'bassoon':
                        for q in range(4*(1 if name == 'tuba' else r)):
                            tq = tb+q*bar/(4*(1 if name == 'tuba' else r))
                            if name == 'tuba': note(name, lo if q % 2 == 0 else lo+7, tq, beat*.5, 100)
                            else: note(name, 48+pcs[1+q % 2] % 12, tq+beat/2*(1 if name == 'tuba' else 0), beat*.3, 80)
                    elif groove == 'pulse':
                        for q in range(8*r): note(name, lo+(12 if q % 4 == 3 else 0), tb+q*bar/(8*r), bar/(8*r)*.7, 100)
                    elif groove in ('folk', 'ballad', 'rock', 'boombap'):
                        for q in range(2): note(name, lo+(7 if q else 0), tb+q*2*beat, beat*1.8, 95)
                    else:
                        note(name, lo, tb, bar*.95, 95)
                elif name in ('pizz',):
                    n = 4*r
                    for q in range(n): note(name, 48+pcs[q % 3] % 12+(12 if q % 4 == 2 else 0), tb+q*bar/n, .2, 95)
                elif name == 'timp':
                    note(name, 36+tpc, tb, beat, 110); note(name, 36+tpc, tb+2.5*beat, beat, 90)
                elif name in ('kick', 'clap', 'snare', 'hat', 'ohat', 'toms', 'shaker', 'ride'):
                    D = {'kick': 36, 'clap': 39, 'snare': 38, 'hat': 42, 'ohat': 46, 'toms': 45, 'shaker': 70, 'ride': 51}[name]
                    if name == 'kick':
                        offs = {'house': [0, 1, 2, 3], 'garage': [0, 1.75, 2.5], 'boombap': [0, 1.5, 2.25], 'rock': [0, 2, 2.5], 'pulse': [0, 1, 2, 3]}.get(groove, [0, 2])
                    elif name in ('clap', 'snare'): offs = [1, 3]
                    elif name == 'hat':
                        k = {'house': [0.5, 1.5, 2.5, 3.5], 'garage': [0.33, 0.83, 1.33, 1.83, 2.33, 2.83, 3.33, 3.83]}.get(groove, [0, .5, 1, 1.5, 2, 2.5, 3, 3.5])
                        offs = k if r == 1 else sorted(set(k+[x+0.25 for x in k if x+0.25 < 4]))
                    elif name == 'toms': offs = [0, 0.5, 1.5, 3, 3.5]
                    elif name == 'shaker': offs = [x*0.5 for x in range(8*r//r)] if r == 1 else [x*0.25 for x in range(16)]
                    else: offs = [0, 1, 2, 3]
                    for off in offs: inst(name).notes.append(pm.Note(velocity=110 if name == 'kick' else 85, pitch=D, start=float(tb+off*beat), end=float(tb+off*beat+0.1)))
    return m, loopL
def render(m, path):
    m.write(path+'.mid')
    subprocess.run(['fluidsynth', '-ni', '-g', '0.5', '-r', str(SR), '-F', path+'.wav', SF2, path+'.mid'], check=True, capture_output=True)
    x, sr = sf.read(path+'.wav', always_2d=True); return x.mean(1)
def onset_rate(m, t0, t1):
    ts = sorted({round(n.start, 3) for i in m.instruments for n in i.notes if t0 <= n.start < t1}); return len(ts)/(t1-t0)
if __name__ == '__main__':
    vo, svo = sf.read('/root/work/known/sfx/vo_trim.wav', always_2d=True); vo = vo.mean(1)
    import librosa; vo = librosa.resample(vo, orig_sr=svo, target_sr=SR)
    meter = pyln.Meter(SR); allt = []
    for i, b in enumerate(B):
        bid, genre, mood, ton, mode, bpm, bars, groove, prog, lay, rate, lev = b
        d = f'{OUT}/{bid}'; os.makedirs(d, exist_ok=True); seed = 2026112140+i; rng = np.random.default_rng(seed)
        NL = 5; loopL = bars*4*60.0/bpm; secs = [(0, loopL), (loopL, 3*loopL), (3*loopL, 4*loopL), (4*loopL, 5*loopL)]
        # render each section separately (own MIDI, then gain to target level), overlap-add the tails
        dur = NL*loopL+1.5; N = int(dur*SR); bed = np.zeros(N); full, _ = build_midi(b, lay, rate, NL, seed)
        for s, (a, e) in enumerate(secs):
            ms = pm.PrettyMIDI(initial_tempo=bpm)
            for ins in full.instruments:
                ni = pm.Instrument(program=ins.program, is_drum=ins.is_drum, name=ins.name)
                ni.notes = [pm.Note(n.velocity, n.pitch, n.start-a, n.end-a) for n in ins.notes if a-1e-6 <= n.start < e-1e-6]
                if ni.notes: ms.instruments.append(ni)
            x = render(ms, f'{d}/sec{s}')
            core = x[:int((e-a)*SR)]; rms = 10*np.log10(np.mean(core**2)+1e-12); g = 10**((lev[s]-20-rms)/20)
            i0 = int(round(a*SR)); x = x[:N-i0]*g; bed[i0:i0+len(x)] += x
        bed = bed[:N]
        # truth for beats from the construction (target levels and MIDI onset rates)
        ors = [onset_rate(full, a, e) for a, e in secs]
        bnd = []
        for s in range(3):
            de = lev[s+1]-lev[s]; dd = (ors[s+1]-ors[s])/ors[s]
            bnd.append(dict(boundary=['start>build', 'build>climax', 'climax>payoff'][s], t=round(secs[s+1][0], 3), energy_delta_db=de, energy_change=abs(de) >= 3,
                            density_rel=round(dd, 3), density_change=abs(dd) >= 0.25))
        insts = sorted({LAYERS[n][1] for L in lay for n in L.split()})
        # voice at a gap in [14, 19] dB, then the Rick-like chain
        gap = float(rng.uniform(14, 19)); vv = np.tile(vo, 3); off = int(rng.uniform(0, len(vo)/SR)*SR); v = vv[off:off+N]; v = np.pad(v, (0, N-len(v)))
        lb = meter.integrated_loudness(np.stack([bed, bed], 1)); lv = meter.integrated_loudness(np.stack([v, v], 1))
        bed = bed*10**((-31-lb)/20); v = v*10**((-31+gap-lv)/20); mix = bed+v
        sf.write(f'{d}/music_clean.wav', np.stack([bed, bed], 1), SR, subtype='FLOAT'); sf.write(f'{d}/vo.wav', np.stack([v, v], 1), SR, subtype='FLOAT')
        sf.write(f'{d}/premaster.wav', np.stack([mix, mix], 1), SR, subtype='FLOAT')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{d}/premaster.wav', '-af',
                        'acompressor=threshold=-18dB:ratio=3:attack=10:release=120:makeup=2,treble=g=3:f=6000,loudnorm=I=-14:TP=-2:LRA=11:linear=true,alimiter=limit=0.79:level=false',
                        '-ar', str(SR), f'{d}/master.wav'], check=True)
        for f in os.listdir(d):
            if f.startswith('sec'): os.remove(f'{d}/{f}')
        t = dict(id=bid, genre=genre, mood=mood, tonic=ton, mode=mode, bpm=bpm, bpm_folded=bpm if bpm < 128 else bpm/2, bars_per_loop=bars, loop_s=round(loopL, 4),
                 instruments=insts, sections=[dict(name=n, t0=round(a, 3), t1=round(e, 3), layers=l, level_db=lv_, onset_rate=round(o, 3)) for n, (a, e), l, lv_, o in zip(['start', 'build-up', 'climax', 'payoff'], secs, lay, lev, ors)],
                 boundaries=bnd, gap_db=round(gap, 2), duration_s=round(dur, 3), progression=prog, groove=groove, seed=seed)
        json.dump(t, open(f'{d}/truth.json', 'w'), indent=1); allt.append(t); print(bid, genre, mood, ton, mode, bpm, round(loopL, 2), insts, round(gap, 1), flush=True)
    json.dump(allt, open(f'{OUT}/truth_all.json', 'w'), indent=1)
