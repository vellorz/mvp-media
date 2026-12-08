"""G167 SOUND PLANNER + MIXER (Rick sound findings G73/T017 + rule 622, G97/G98 + rule 628, G107, G149; G131 is WITHDRAWN, not used).

Three parts a video builder runs in order:
  (a) plan_cues(shots)        -> 4-5 music cues per ~60 s with INSTANT swaps on narration tone/time cuts, 1-3 stingers (622)
      render_cues(plan, dir)  -> one wav per cue (original synthesis via kit/music73 instruments, VO-safe percussion, 628)
  (b) plan_sfx(events, bank)  -> SFX hits 0..+3 f after each visual event, clicks/pops ~= swishes, 10-35 per min,
                                 peaks 7-10 dB under VO p90 and ~16 dB over the bed (G149, G107, rule 394)
  (c) mix(vo, cues, hits)     -> constant-gain mix (no ducking, no pumping): bed shelved -10 dB above 3 kHz and set
                                 ~26 dB under VO p90 (Rick bed -38..-41 dBFS vs VO -13), SFX bus per hit, -14 LUFS.
      check(mix)              -> rule 628 gates (kit/sfx97 period.py <= 0.05, low.py kick <= 0.10, low share -13..-18 dB)
      levels_truth(stems)     -> G149 level/type measures on our own stems (exact)
      levels_demucs(mix)      -> G149 measures the way Rick was measured (demucs two-stem, sfx.py math)

CLI
  python3 soundplan.py cues   shots.json  [--dur S] [--n N] [--vo vo.wav] > cue_plan.json
  python3 soundplan.py render cue_plan.json OUTDIR                      (writes cue_00.wav.., stingers.wav, cues.json)
  python3 soundplan.py sfx    events.json --bank BANKDIR --vo vo.wav [--dur S] > hits.json
  python3 soundplan.py mix    vo.wav OUTDIR/cues.json hits.json out.wav   (also writes out_stems/{vo,bed,sfx}.wav)
  python3 soundplan.py check  out.wav [--stems out_stems] [--demucs]
Input formats: see the docstrings of plan_cues and plan_sfx. Times are seconds from the start of the VO/video.
"""
import sys, os, json, subprocess, re, math
import numpy as np
from scipy.signal import lfilter
from scipy.ndimage import median_filter

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # .../gap-audit/kit
SR = 48000
FPS = 30

# ------------------------------------------------------------------ audio io
def load(p, sr=SR, mono=False):
    """any file ffmpeg reads -> float32 (n,2) or (n,) at sr"""
    ch = 1 if mono else 2
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-'],
                       capture_output=True, check=True).stdout
    x = np.frombuffer(b, np.float32).astype(np.float64)
    return x if mono else x.reshape(-1, 2)

def save(p, x, sr=SR):
    import soundfile as sf
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    sf.write(p, np.clip(x, -1, 1).astype(np.float32), sr, subtype='PCM_16')

def env_db(x, sr=SR, hop_s=0.01):
    """10 ms RMS in dB (G149 sfx.py metric); stereo is averaged first (rule 322)"""
    if x.ndim == 2: x = x.mean(1)
    hop = int(sr * hop_s); n = len(x) // hop
    return 20 * np.log10(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12))

def lufs(x, sr=SR):
    """integrated loudness via ffmpeg ebur128"""
    tmp = '/tmp/_sp167_lufs.wav'; save(tmp, x if x.ndim == 2 else np.stack([x, x], 1), sr)
    r = subprocess.run(['ffmpeg', '-nostats', '-i', tmp, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r)
    return float(m[-1]) if m else None

def high_shelf(x, f0=3000.0, gain_db=-10.0, sr=SR, S=1.0):
    """RBJ high shelf (applied to the BED only, G97)"""
    A = 10 ** (gain_db / 40); w0 = 2 * math.pi * f0 / sr; cs, sn = math.cos(w0), math.sin(w0)
    al = sn / 2 * math.sqrt((A + 1 / A) * (1 / S - 1) + 2)
    b = [A * ((A + 1) + (A - 1) * cs + 2 * math.sqrt(A) * al), -2 * A * ((A - 1) + (A + 1) * cs), A * ((A + 1) + (A - 1) * cs - 2 * math.sqrt(A) * al)]
    a = [(A + 1) - (A - 1) * cs + 2 * math.sqrt(A) * al, 2 * ((A - 1) - (A + 1) * cs), (A + 1) - (A - 1) * cs - 2 * math.sqrt(A) * al]
    b = np.array(b) / a[0]; a = np.array(a) / a[0]
    return lfilter(b, a, x, axis=0)

def vo_onsets(vo, sr=SR, gap_s=0.2, rel_db=30):
    """phrase onsets after VO pauses >= gap_s (pause = 10 ms RMS < p90 - rel_db; relative threshold per rule 434 note)"""
    e = env_db(vo, sr); th = np.percentile(e, 90) - rel_db; sil = e < th; out = []; i = 0
    while i < len(e):
        if sil[i]:
            j = i
            while j < len(e) and sil[j]: j += 1
            if j - i >= gap_s * 100 and j < len(e): out.append(round(j / 100, 2))
            i = j
        else: i += 1
    return out

# ------------------------------------------------------------------ (a) cue planner (G73 / T017 / rule 622)
TONES = {   # tone tag -> (bpm range, progressions, extra families, drums on)
    'upbeat':    ((116, 134), ['maj', 'maj2'],   ['marimba', 'keys', 'brass'], True),
    'urgent':    ((124, 138), ['min', 'quirky'], ['brass', 'keys', 'marimba'], True),
    'explainer': ((108, 124), ['quirky', 'maj2'], ['marimba', 'keys', 'glock'], True),
    'calm':      ((96, 112),  ['maj2', 'maj'],   ['pad', 'glock', 'keys'], True),
    'warm':      ((96, 112),  ['maj2', 'maj'],   ['pad', 'keys', 'glock'], True),
    'dark':      ((86, 100),  ['dark', 'min2'],  ['pad', 'glock', 'keys'], False),
    'night':     ((86, 100),  ['min2', 'dark'],  ['pad', 'glock', 'keys'], False),
    'reveal':    ((86, 100),  ['dark', 'min2'],  ['pad', 'glock', 'brass'], False),
}
KEYS = ['D', 'E', 'C', 'G', 'A', 'F', 'Bb', 'Eb']
FAMILY = {'pizz': 'plucked', 'guitar': 'plucked', 'drums': 'drums', 'rim': 'drums', 'bass': 'bass', 'marimba': 'mallets',
          'glock': 'mallets', 'pad': 'pads', 'keys': 'keys', 'brass': 'brass'}

def plan_cues(shots, dur=None, n_cues=None, onsets=None, seed=0, mean_cue=14.2):
    """shots: [{"t0":s, "t1":s, "tone":"upbeat|urgent|explainer|calm|warm|dark|night|reveal",
                "cut":"time"|"tone"|null   (narration cut AT this shot's start: "The next morning", "But...", "Then one night"),
                "punch":bool, "reveal":bool (stinger candidates), "swap":"xfade"|"stop" (optional, rare)}]
    onsets: optional VO phrase onsets (vo_onsets()); a swap snaps to the nearest one within 0.6 s (the cut is the word).
    Returns {"dur", "cues":[{t0,t1,bpm,key,prog,inst,tone,swap_in}], "stingers":[{t,kind}], "notes":[...]}.
    Rules: 4-5 cues per ~60 s (n = round(dur/14.2), >= 4 when dur >= 45 s), cues ~10-20 s, swaps only at tone/time cuts,
    instant by default; <= 1 crossfade (0.4-0.8 s), <= 1 stop (<= 2.7 s); 1-3 stingers on punchlines/reveals."""
    rng = np.random.default_rng(seed)
    shots = sorted(shots, key=lambda s: s['t0'])
    dur = dur or max(s['t1'] for s in shots)
    if n_cues is None:
        n_cues = int(np.clip(round(dur / mean_cue), 1, 5))
        if dur >= 45: n_cues = max(4, n_cues)
    notes = []
    # candidate swap points: narration time cuts (preferred), then tone cuts / tone changes
    cand = []
    for i, s in enumerate(shots):
        if i == 0: continue
        prev = shots[i - 1]
        if s.get('cut') == 'time': cand.append((s['t0'], 0.0, i))
        elif s.get('cut') == 'tone' or s.get('tone') != prev.get('tone'): cand.append((s['t0'], 4.0, i))
    # DP: choose n_cues-1 swap points minimising (len - mean)^2 + preference cost; min cue 6 s (Rick cues ~10-20 s)
    pts = [c[0] for c in cand]; pen = [c[1] for c in cand]
    def best(k, minlen):
        import functools
        @functools.lru_cache(None)
        def f(j, k):   # cue starts at pts[j] (j=-1 -> 0), k swaps left
            t = 0.0 if j < 0 else pts[j]
            if k == 0:
                L = dur - t
                return ((L - mean_cue) ** 2 if L >= minlen else 1e9, ())
            bestv = (1e9, ())
            for jj in range(j + 1, len(pts)):
                L = pts[jj] - t
                if L < minlen: continue
                v, path = f(jj, k - 1); v += (L - mean_cue) ** 2 + pen[jj] * 4
                if v < bestv[0]: bestv = (v, (jj,) + path)
            return bestv
        return f(-1, k)
    for k in range(n_cues - 1, -1, -1):
        for minlen in (8.0, 6.0, 4.0):
            v, path = best(k, minlen)
            if v < 1e9: break
        if v < 1e9: break
    if k != n_cues - 1: notes.append(f'only {k + 1} cues fit the tone/time cuts (asked {n_cues}); add cut tags')
    bounds = [0.0] + [pts[j] for j in path] + [dur]
    idx = [0] + [cand[j][2] for j in path]
    if onsets:   # the swap is on the word: snap to the phrase onset
        for b in range(1, len(bounds) - 1):
            near = min(onsets, key=lambda o: abs(o - bounds[b]))
            if abs(near - bounds[b]) <= 0.6: bounds[b] = near
    cues = []; used_keys = []; xf_used = stop_used = False
    for c in range(len(bounds) - 1):
        t0, t1 = bounds[c], bounds[c + 1]
        ins = [s for s in shots if s['t1'] > t0 and s['t0'] < t1]
        w = {}
        for s in ins: w[s.get('tone', 'explainer')] = w.get(s.get('tone', 'explainer'), 0) + min(s['t1'], t1) - max(s['t0'], t0)
        tone = max(w, key=w.get) if w else 'explainer'
        (b0, b1), progs, extra, drums = TONES.get(tone, TONES['explainer'])
        bpm = int(rng.integers(b0, b1 + 1))
        if cues and abs(bpm - cues[-1]['bpm']) < 8: bpm = int(np.clip(bpm + (10 if bpm < (b0 + b1) / 2 else -10), 86, 138))
        key = next(k for k in KEYS[int(rng.integers(len(KEYS))):] + KEYS if k not in used_keys[-2:])
        used_keys.append(key)
        inst = [('guitar' if c % 2 else 'pizz'), 'bass'] + (['drums'] if drums else []) + list(extra[:3 if drums else 3])
        fam = {FAMILY[i] for i in inst}
        if len(fam) < 5: inst.append('keys' if 'keys' not in inst else 'brass')
        cue = dict(t0=round(t0, 3), t1=round(t1, 3), tone=tone, bpm=bpm, key=key,
                   prog=progs[int(rng.integers(len(progs)))], inst=inst, families=len({FAMILY[i] for i in inst}), swap_in='instant')
        sw = shots[idx[c]].get('swap') if c > 0 else None
        if sw == 'xfade' and not xf_used: cue['xfade_in'] = 0.6; cue['swap_in'] = 'xfade 0.6 s'; xf_used = True
        if sw == 'stop' and not stop_used: cue['stop_before'] = 2.5; cue['swap_in'] = 'stop 2.5 s'; stop_used = True
        cues.append(cue)
    st = [s for s in shots if s.get('punch') or s.get('reveal')]
    stingers = [dict(t=round(s['t0'] + 0.05, 3), kind='chime' if s.get('reveal') else 'hit') for s in st][:3]
    if not stingers: notes.append('no punch/reveal shot tagged: 622 asks for 1-3 stingers')
    return dict(dur=dur, cues=cues, stingers=stingers, notes=notes)

# ------------------------------------------------------------------ cue renderer (music73 instruments, VO-safe percussion)
def render_cues(plan, outdir, seed=7, safe=True):
    """One wav per cue (its loop restarts on its own downbeat at t0 = instant swap) + stingers.wav. Original synthesis
    with kit/music73's instruments. safe=True (rule 628): no eighth-note hats/shakers, kick only on beat 1 (velocity
    varied, some bars skipped), soft brush on 3, +-12 ms humanised timing and varied velocity on the plucked eighths."""
    sys.path.insert(0, KIT + '/music73'); import cues as M
    rng = np.random.default_rng(seed); os.makedirs(outdir, exist_ok=True); out = []
    for ci, c in enumerate(plan['cues']):
        L = c['t1'] - c['t0'] + 1.0; N = int(L * M.SR); buf = np.zeros((N, 2))
        beat = 60 / c['bpm']; bar = 4 * beat; key = M.NOTE[c['key']]; prog = M.PROG[c['prog']]; inst = set(c['inst'])
        def put(t, x, g=1.0, pan=0.0, hum=0.0):
            if hum: t += rng.uniform(-hum, hum); g *= 10 ** (rng.uniform(-3, 1.5) / 20)
            i = max(0, int(t * M.SR)); j = min(N, i + len(x))
            if i >= N or j <= i: return
            buf[i:j, 0] += x[:j - i] * g * (1 - pan); buf[i:j, 1] += x[:j - i] * g * (1 + pan)
        hum = 0.012 if safe else 0.0; b = 0
        while b * bar < L:
            tb = b * bar; r, q = prog[b % 4]; ch = [(m - 12 if m > 72 else m) for m in M.chord_notes(key + r, q)]
            if 'bass' in inst:
                for k, o in ((0, 0), (2, 7), (2.5, 0), (3, 0)):
                    put(tb + k * beat, M.bass(36 + (key + r) % 12 + o - (12 if (key + r) % 12 > 7 else 0), beat * 0.9), 0.30, hum=hum)
            if 'pad' in inst: put(tb, M.pad(ch, bar), 0.16)
            arp = [ch[0], ch[1], ch[2], ch[1] + 12, ch[2], ch[1], ch[0] + 12, ch[2]]
            # safe: plucks on 5 of the 8 eighths (beat 1 kept, others drawn per bar) so no steady eighth grid reads (628)
            keep = set(range(8)) if not safe else {0} | set(rng.choice(range(1, 8), 4, replace=False).tolist())
            for k in range(8):
                if k not in keep: continue
                tt = tb + k * beat / 2
                if 'pizz' in inst: put(tt, M.pluck(arp[k], 0.35, bright=0.6, decay=0.985), 0.34, pan=-0.3, hum=hum)
                if 'guitar' in inst and k % 2 == 0: put(tt, M.pluck(arp[k] - 12, 0.7, bright=0.8, decay=0.994), 0.26, pan=-0.2, hum=hum)
                if 'marimba' in inst and k in (0, 3, 4, 6): put(tt, M.mallet(arp[(k + 2) % 8] + 12, 0.5, d=7), 0.26, pan=0.3, hum=hum)
                if 'glock' in inst and k in (0, 5): put(tt, M.bell(arp[k] + 24, 0.8), 0.06, pan=0.4, hum=hum)
                if 'keys' in inst and k in (0, 3, 6): put(tt, sum(M.keys(m, 0.6) for m in ch) / 3, 0.16, pan=0.1, hum=hum)
            if 'brass' in inst: put(tb, M.brass([m - 12 for m in ch]), 0.10); put(tb + 2.5 * beat, M.brass([m - 12 for m in ch], 0.2), 0.07)
            if 'drums' in inst:
                if safe:
                    if rng.random() > 0.25: put(tb, M.kick(), 0.22 * rng.uniform(0.6, 1.0), hum=hum)
                    if rng.random() > 0.4: put(tb + 2 * beat, M.snare(True), 0.10, hum=hum)
                else:
                    for k in range(4):
                        if k in (0, 2): put(tb + k * beat, M.kick(), 0.30)
                        if k in (1, 3): put(tb + k * beat, M.snare(False), 0.25)
                    for k in range(8): put(tb + k * beat / 2, M.hat(), 0.18 if k % 2 else 0.25, pan=0.2)
            b += 1
        buf /= max(1e-9, np.abs(buf).max()) / 0.89
        p = os.path.join(outdir, f'cue_{ci:02d}.wav'); save(p, buf, M.SR)
        out.append(dict(wav=p, t0=c['t0'], t1=c['t1'], xfade_in=c.get('xfade_in', 0), stop_before=c.get('stop_before', 0), bpm=c['bpm'], key=c['key'], tone=c['tone']))
    # stingers (~1 s): chime for reveals, brass hit for punchlines; kept as one track on the stinger bus
    N = int((plan['dur'] + 2) * M.SR); st = np.zeros((N, 2))
    for s in plan.get('stingers', []):
        x = (sum(M.bell(84 + k * 3 + (0 if k < 3 else 5), 1.2) * (0.8 ** k) for k in range(5)) if s['kind'] == 'chime'
             else M.brass([48, 55, 60, 64], 0.9) * 1.2)
        x = np.asarray(x, float); x /= np.abs(x).max(); i = int(s['t'] * M.SR); j = min(N, i + len(x)); st[i:j] += x[:j - i, None] * 0.7
    sp = os.path.join(outdir, 'stingers.wav'); save(sp, st, M.SR)
    meta = dict(cues=out, stingers=sp, stinger_times=plan.get('stingers', []), dur=plan['dur'])
    json.dump(meta, open(os.path.join(outdir, 'cues.json'), 'w'), indent=1)
    return meta

# ------------------------------------------------------------------ (b) SFX planner (G149, G107, rule 394)
SWISH_NAMES = ('cloth', 'flip', 'paper', 'draw', 'knife', 'swish', 'whoosh', 'book_flip', 'belt')
def index_bank(bank):
    """scan a folder of CC0 sounds -> [{path, kind: click|swish|hit, eff_s, cent}]; eff_s = time within 20 dB of the peak"""
    items = []
    for root, _, fs in os.walk(bank):
        for f in sorted(fs):
            if not f.lower().endswith(('.wav', '.ogg', '.mp3', '.flac')): continue
            p = os.path.join(root, f)
            try: x = load(p, mono=True)
            except Exception: continue
            if len(x) < 480: continue
            e = env_db(x); pk = e.max(); eff = float((e > pk - 20).sum()) / 100
            S = np.abs(np.fft.rfft(x[:int(0.3 * SR)] * np.hanning(min(len(x), int(0.3 * SR))))); fr = np.fft.rfftfreq(min(len(x), int(0.3 * SR)), 1 / SR)
            cent = float((S * fr).sum() / (S.sum() + 1e-9)); name = f.lower()
            if any(k in name for k in SWISH_NAMES) and eff >= 0.12: kind = 'swish'
            elif eff < 0.12: kind = 'click'
            else: kind = 'hit'
            items.append(dict(path=p, kind=kind, eff_s=round(eff, 3), cent=int(cent), name=f))
    return items

KIND_OF_EVENT = {'contact': 'click', 'press': 'click', 'pop': 'click', 'face': 'click', 'tick': 'click',
                 'swish': 'swish', 'whip': 'swish', 'move': None, 'glint': 'glint', 'impact': 'hit'}
OFFSET_F = {'click': (1, 2), 'hit': (0, 2), 'swish': (0, 1), 'glint': (1, 3)}       # hits land 0..+3 f after the event
LEVEL_DB = {'click': -8.0, 'hit': -7.0, 'swish': -9.5, 'glint': -10.0}               # peak vs VO p90 (Rick -7..-10.5)

PREF = {   # sample-name preferences per event type (falls back to the kind pool)
    'pop': ('metalclick', 'latch', 'misc_0', 'keys_0', 'bookclose', 'lock'), 'press': ('metalclick', 'latch', 'lock', 'switch'),
    'tick': ('metalclick', 'keys_0'), 'contact': ('wood_hit', 'bookplace', 'metal_hit', 'droplether', 'dropleather', 'metalpot'),
    'impact': ('wood_slam', 'metal_slam', 'wood_hit', 'hammer'), 'swish': ('cloth', 'book_flip', 'bookflip'),
    'whip': ('drawknife', 'book_flip', 'cloth')}
def plan_sfx(events, dur, bank_items, vo_p90_db=None, fps=FPS, seed=0, max_per_min=35.0, min_per_min=10.0, min_gap=0.4, synth_pops=True):
    """events: [{"t":s, "type":"contact|press|pop|face|tick|swish|whip|move|glint|impact", "prio":0-3 (opt), "id":..}]
       ("move" = either a swish or a pop: the planner picks the type that keeps clicks/pops ~= swishes, G149 finding 3)
    Returns {"hits":[{t, event_t, offset_f, kind, path, level_db_vs_vo}], "stats":{...}, "notes":[...]}"""
    rng = np.random.default_rng(seed); notes = []
    ev = sorted([dict(e) for e in events], key=lambda e: e['t'])
    for e in ev: e['kind'] = KIND_OF_EVENT.get(e.get('type', 'pop'), 'click')
    # resolve ambiguous moves toward balance
    for e in ev:
        if e['kind'] is None:
            c = sum(1 for x in ev if x['kind'] == 'click'); s = sum(1 for x in ev if x['kind'] == 'swish')
            e['kind'] = 'click' if c <= s else 'swish'
    # merge events closer than min_gap (one hit carries both)
    m = []
    for e in ev:
        if m and e['t'] - m[-1]['t'] < min_gap:
            if e.get('prio', 1) > m[-1].get('prio', 1): m[-1] = e
        else: m.append(e)
    ev = m
    # thin to <= max_per_min: drop from the over-represented class (clicks vs swishes), lowest prio, most crowded first
    cap = int(math.floor(max_per_min * dur / 60))
    while len(ev) > cap:
        c = [i for i, e in enumerate(ev) if e['kind'] in ('click', 'hit')]; s = [i for i, e in enumerate(ev) if e['kind'] in ('swish', 'glint')]
        pool = s if len(s) >= len(c) else c
        def crowd(i): return min([abs(ev[i]['t'] - ev[j]['t']) for j in (i - 1, i + 1) if 0 <= j < len(ev)] or [9])
        i = min(pool, key=lambda i: (ev[i].get('prio', 1), crowd(i)))
        ev.pop(i)
    if len(ev) < min_per_min * dur / 60: notes.append(f'{len(ev) / dur * 60:.1f} SFX/min is under Rick\'s 10/min floor: add contacts/pops')
    by = {}
    for it in bank_items: by.setdefault(it['kind'], []).append(it)
    hits = []; last = {}
    for e in ev:
        k = e['kind']
        a, b = OFFSET_F[k]; off = int(rng.integers(a, b + 1))
        if k == 'glint': path = 'synth:glint'
        else:
            pool = by.get(k) or by.get('click' if k == 'hit' else 'hit') or []
            pref = [p for p in bank_items if any(n in p['name'].lower() for n in PREF.get(e.get('type'), ()))]
            if pref: pool = pref
            if e.get('type') == 'face' and synth_pops: pool = [dict(path='synth:pop')]
            if k == 'swish' and not pool: path = 'synth:whoosh'
            else:
                choices = [p for p in pool if p['path'] != last.get(k)] or pool
                path = choices[int(rng.integers(len(choices)))]['path']
        last[k] = path
        lvl = LEVEL_DB[k] + float(rng.uniform(-1.0, 1.0))
        hits.append(dict(t=round(e['t'] + off / fps, 4), event_t=e['t'], offset_f=off, kind=k, type=e.get('type'), path=path, level_db_vs_vo=round(lvl, 1)))
    nc = sum(h['kind'] in ('click', 'hit') for h in hits); ns = sum(h['kind'] == 'swish' for h in hits)
    stats = dict(n=len(hits), per_min=round(len(hits) / dur * 60, 1), clicks_pops=nc, swishes=ns, glints=len(hits) - nc - ns,
                 offset_f=[min(h['offset_f'] for h in hits), max(h['offset_f'] for h in hits)] if hits else None)
    if ns and not (0.5 <= nc / ns <= 2.0): notes.append(f'clicks/pops {nc} vs swishes {ns}: Rick has them about equal')
    return dict(hits=hits, stats=stats, notes=notes, vo_p90_db=vo_p90_db)

def synth_sfx(kind, rng):
    """original fall-backs (no recording needed): glint = short bright ring, whoosh = band-swept noise"""
    if kind == 'pop':      # cartoon face/sign pop: 25 ms sine blip with a fast pitch drop
        n = int(0.06 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * (380 * t + 900 * (1 - np.exp(-t * 60)) / 60)) * np.exp(-t * 70) * np.minimum(1, t / 0.001)
    if kind == 'glint':
        n = int(0.35 * SR); t = np.arange(n) / SR
        x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((2637, 9), (3951, 12), (5274, 16))) * np.minimum(1, t / 0.002)
        return x
    n = int(0.35 * SR); t = np.arange(n) / SR; x = rng.normal(0, 1, n)
    from scipy.signal import butter, sosfilt
    x = sosfilt(butter(2, [600, 4000], 'band', fs=SR, output='sos'), x)
    return x * np.sin(np.pi * t / t[-1]) ** 2

def sfx_clip(path, kind, rng):
    if path.startswith('synth:'): x = synth_sfx(path[6:], rng)
    else: x = load(path, mono=True)
    e = env_db(x); i0 = max(0, int(np.argmax(e > e.max() - 30)) * 480 - 240)     # trim leading silence to the attack
    x = x[i0:]
    cap = {'click': 0.35, 'hit': 0.6, 'swish': 0.6, 'glint': 0.4}[kind]; x = x[:int(cap * SR)].copy()
    f = min(len(x), int(0.03 * SR)); x[-f:] *= np.linspace(1, 0, f)
    return x

# ------------------------------------------------------------------ (c) mixer
def mix(vo_path, cues_meta, sfx_plan, out_path, bed_gap_db=26.0, shelf_db=-10.0, sting_db=-11.0, target_lufs=-14.0, seed=0, swap_fade_ms=8):
    """Constant gains only (no ducking, no pumping, rules 604f/628). VO untouched. Bed: cue wavs laid end to end
    (instant swap: cue n+1 starts at its own sample 0 at t0; 8 ms edge fade against clicks; optional 0.4-0.8 s xfade,
    optional stop), high-shelf shelf_db above 3 kHz, one gain so its median 10 ms RMS sits bed_gap_db under VO p90
    (Rick: bed -38..-41 dBFS vs VO p90 -13.2..-13.6 -> 25-27 dB). SFX: each hit scaled so its 10 ms-RMS peak sits
    level_db_vs_vo under VO p90. Stingers sting_db under VO p90. Master: one linear gain to target_lufs, peak guard -1 dBFS."""
    rng = np.random.default_rng(seed)
    vo = load(vo_path); N = len(vo) + int(0.5 * SR)
    vo = np.pad(vo, ((0, N - len(vo)), (0, 0)))
    vp90 = float(np.percentile(env_db(vo[:len(vo) - int(0.5 * SR)]), 90))
    bed = np.zeros((N, 2)); fade = int(swap_fade_ms / 1000 * SR)
    for c in cues_meta['cues']:
        x = load(c['wav']); i0 = int(c['t0'] * SR); i1 = min(N, int(c['t1'] * SR)); L = i1 - i0
        xf = int(c.get('xfade_in', 0) * SR)
        if len(x) < L + xf: x = np.tile(x, (int(np.ceil((L + xf) / len(x))), 1))
        seg = x[:L].copy()
        if c.get('stop_before'): seg[:int(c['stop_before'] * SR)] = 0
        w = np.ones(L); w[:max(fade, xf)] = np.linspace(0, 1, max(fade, xf)); w[-fade:] *= np.linspace(1, 0, fade)
        bed[i0:i1] += seg * w[:, None]
    # let a cue ring under the next cue's crossfade
    for a, b in zip(cues_meta['cues'], cues_meta['cues'][1:]):
        if b.get('xfade_in'):
            x = load(a['wav']); La = int((a['t1'] - a['t0']) * SR); xf = int(b['xfade_in'] * SR); i = int(a['t1'] * SR)
            if len(x) >= La + xf: bed[i:i + xf] += x[La:La + xf] * np.linspace(1, 0, xf)[:, None]
    bed = high_shelf(bed, 3000, shelf_db)
    eb = env_db(bed[:len(vo) - int(0.5 * SR)]); live = eb > eb.max() - 60
    bed_gain = 10 ** ((vp90 - bed_gap_db - float(np.median(eb[live]))) / 20); bed *= bed_gain
    sfx = np.zeros((N, 2))
    for h in sfx_plan['hits']:
        x = sfx_clip(h['path'], h['kind'], rng); g = 10 ** ((vp90 + h['level_db_vs_vo'] - env_db(x).max()) / 20)
        i = int(h['t'] * SR); j = min(N, i + len(x)); pan = float(rng.uniform(-0.15, 0.15))
        sfx[i:j, 0] += x[:j - i] * g * (1 - pan); sfx[i:j, 1] += x[:j - i] * g * (1 + pan)
    if cues_meta.get('stingers') and os.path.exists(cues_meta['stingers']):
        st = load(cues_meta['stingers'])[:N]; st = np.pad(st, ((0, N - len(st)), (0, 0)))
        if np.abs(st).max() > 0:
            sg = 10 ** ((vp90 + sting_db - env_db(st).max()) / 20); sfx += st * sg
    m = vo + bed + sfx
    L0 = lufs(m); g = 10 ** ((target_lufs - L0) / 20) if L0 else 1.0
    pk = np.abs(m).max() * g
    if pk > 0.89: g *= 0.89 / pk
    stems = out_path.rsplit('.', 1)[0] + '_stems'
    for name, x in (('vo', vo), ('bed', bed), ('sfx', sfx)): save(os.path.join(stems, name + '.wav'), x * g)
    save(out_path, m * g)
    info = dict(out=out_path, stems=stems, vo_p90_db_pre=round(vp90, 1), bed_gap_db=bed_gap_db, shelf_db=shelf_db,
                lufs=round(lufs(m * g), 2), peak_dbfs=round(20 * np.log10(np.abs(m * g).max()), 2), master_gain_db=round(20 * np.log10(g), 2))
    json.dump(info, open(stems + '/mixinfo.json', 'w'), indent=1)
    return info

# ------------------------------------------------------------------ checks
def check628(path):
    """rule 628 gates with the kit's own probes (kit/sfx97 period.py, low.py)"""
    out = {}
    for s in ('period.py', 'low.py'):
        r = subprocess.run([sys.executable, s, os.path.abspath(path)], cwd=KIT + '/sfx97', capture_output=True, text=True, check=True)
        out.update(json.loads(r.stdout.strip().splitlines()[-1]))
    out.pop('file', None)
    out['pass_628'] = bool(out['periodicity'] <= 0.05 and out['kick_period'] <= 0.10 and -18 <= out['low_share_db'] <= -13)
    return out

def g149_events(nv, vo, sr):
    """the G149 sfx.py math: events in the non-vocal signal > 6 dB over its 3 s rolling median; SFX = > 12 dB over"""
    E = env_db(nv, sr); V = env_db(vo, sr); bed = median_filter(E, size=301); on = E - bed > 6; ev = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and (on[j] or (j + 1 < len(on) and on[j + 1])): j += 1
            if j - i >= 3:
                pk = float(E[i:j].max()); vl = float(np.percentile(V[max(0, i - 50):j + 50], 90))
                ev.append(dict(t=i / 100, dur=(j - i) / 100, over_bed=pk - float(bed[i]), vs_vo=pk - vl))
            i = j
        else: i += 1
    dur = len(E) / 100; S = [e for e in ev if e['over_bed'] > 12]
    return dict(dur=round(dur, 1), bed_db=round(float(np.median(E)), 1), vo_p90_db=round(float(np.percentile(V, 90)), 1),
                sfx_n=len(S), sfx_per_min=round(len(S) / dur * 60, 1),
                sfx_vs_vo_med=round(float(np.median([e['vs_vo'] for e in S])), 1) if S else None,
                sfx_over_bed_med=round(float(np.median([e['over_bed'] for e in S])), 1) if S else None,
                clicks_lt_0_1s=sum(e['dur'] < 0.1 for e in S), swishes_ge_0_15s=sum(e['dur'] >= 0.15 for e in S))

def levels_truth(stems):
    import soundfile as sf
    vo, sr = sf.read(stems + '/vo.wav'); bed, _ = sf.read(stems + '/bed.wav'); sfx, _ = sf.read(stems + '/sfx.wav')
    r = g149_events(bed + sfx, vo, sr)
    eb = env_db(bed, sr); ev = env_db(vo, sr); speech = ev > np.percentile(ev, 90) - 20
    r['bed_median_dbfs'] = round(float(np.median(eb)), 1)
    r['vo_over_bed_speech_db'] = round(float(np.median(ev[speech] - eb[speech])), 1)    # rule 571 aims ~17.4-21.4 (stem probe)
    return r

def levels_demucs(path, work='/tmp/sp167_demucs'):
    """G149 method: demucs htdemucs --two-stems vocals on the mix, then the sfx.py math on its stems"""
    import soundfile as sf
    subprocess.run(['demucs', '--two-stems', 'vocals', '-n', 'htdemucs', '-o', work, path], capture_output=True, check=True)
    d = os.path.join(work, 'htdemucs', os.path.basename(path).rsplit('.', 1)[0])
    nv, sr = sf.read(d + '/no_vocals.wav'); vo, _ = sf.read(d + '/vocals.wav')
    return g149_events(nv.mean(1), vo.mean(1), sr)

# ------------------------------------------------------------------ CLI
def _arg(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d

if __name__ == '__main__':
    a = sys.argv[1:]; cmd = a[0] if a else ''
    if cmd == 'cues':
        shots = json.load(open(a[1])); on = vo_onsets(load(_arg(a, '--vo'), mono=True)) if '--vo' in a else None
        dur = float(_arg(a, '--dur')) if '--dur' in a else None; n = int(_arg(a, '--n')) if '--n' in a else None
        print(json.dumps(plan_cues(shots, dur, n, on), indent=1))
    elif cmd == 'render':
        print(json.dumps(render_cues(json.load(open(a[1])), a[2]), indent=1))
    elif cmd == 'sfx':
        ev = json.load(open(a[1])); bank = index_bank(_arg(a, '--bank'))
        vo = load(_arg(a, '--vo'), mono=True); dur = float(_arg(a, '--dur', len(vo) / SR))
        print(json.dumps(plan_sfx(ev, dur, bank, float(np.percentile(env_db(vo), 90))), indent=1))
    elif cmd == 'mix':
        print(json.dumps(mix(a[1], json.load(open(a[2])), json.load(open(a[3])), a[4]), indent=1))
    elif cmd == 'check':
        r = dict(rule628=check628(a[1]))
        if '--stems' in a: r['g149_truth'] = levels_truth(_arg(a, '--stems'))
        if '--demucs' in a: r['g149_demucs'] = levels_demucs(a[1])
        print(json.dumps(r, indent=1))
    else:
        print(__doc__)
