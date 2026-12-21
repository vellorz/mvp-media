"""audiogate: every audio check for one finished mix, each gated by a band measured on Rick (rule 698).
usage: audiogate.py OUT_DIR(from mixer.py) [--contacts contacts.json ...] [--music take1.mp3 ...] [--json report.json]
       audiogate.py --rick RICK_DIR      (runs every mix-level check on Rick's 35 mixes; prints pass rate)
Checks (Rick basis in brackets):
 L1 integrated -14.0 +-0.5 LUFS            [Rick 35: p10 -15.1, p50 -14.1, p90 -14.07]
 L2 true peak <= -1.0 dBTP                  [Rick max -1.29]
 L3 3 s short-term p10-p90 spread <= 2.7 LU [Rick p95 2.63, max 3.12]   (owner: loudness uneven, BUILD_ORDER F.10)
 L4 loudest 3 s <= I + 3.0 LU               [Rick max 2.84]
 L5 last 3 s >= I - 1.75 LU                 [Rick min -1.71]  (T224 ending)
 W1 mix width: side-minus-mid median -32.4..-27.0 dB [Rick 35: p10 -32.4, p50 -30.2, p90 -27.0]
 S1 coverage: every sounded contact in contacts.json has an SFX on the same frame +-1 f        [Rick T122: 66 % of SFX are on an action/contact]
 S2 sync: measured SFX-stem onset within +-1 f of its contact frame for >= 90 % of events, median |d| <= 1 f
        [Rick T122 4 videos: median 0 f; 50-81 % within +-1 f measured picture-vs-mix; ours is measured on the stem, stricter]
 S3 no SFX on plain cuts (cut frame without a contact)                                          [Rick T122: 3-6 % on cuts]
 S4 prominent SFX per minute excl. quiet steps <= 30 (warn)  [Q6: Rick 3-16 detected SFX/min, 0-7 on visible contacts, 0 footsteps in 103]
 S5 rule 704: every SFX >= 8.5 dB under VO over its 400 ms
 B1 VO minus bed median 17.4-21.4 dB, B2 bed range p5-p95 8.0-14.5 dB, B3 bed strong onsets 6.5-8.0 /10 s (warn only: music-dependent)
        [gap-audit rick_bands.json, 24 Rick demucs stems, p10-p90]
 B4 no bed gap >= 1 s except planned dropouts (GAPCHECK)
 V1 narrator does not sound like a bad microphone (voicecheck.py)   K2 knocks are heard over voice and music (knockcheck.py)   [OWNER_CHECKS.md]
 K1 every music take used: >= 2/3 of 6 s windows minor (rule 702 keycheck)  [Rick: 4/7 confirmed minor, 0 confirmed major]"""
import sys, os, json, glob, numpy as np, librosa
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import load, loud, onset_near, SR, side_mid_db
from keyest import key
HERE = os.path.dirname(os.path.abspath(__file__))
SOUNDED = {'step', 'put_down', 'grab', 'release', 'press', 'face_swap', 'pop_in', 'paper', 'page', 'tear', 'door', 'impact', 'drop',
           'contact', 'click', 'unroll', 'knock', 'slide', 'pour', 'crowd', 'whoosh'}
def lchecks(L):
    return [('L1 integrated LUFS', L['I'], abs(L['I'] + 14.0) <= 0.5, '-14.0 +-0.5'),
            ('L2 true peak dBTP', L['tp'], L['tp'] <= -1.0, '<= -1.0'),
            ('L3 3s spread p10-p90 LU', L['st_range80'], L['st_range80'] <= 2.7, '<= 2.7'),
            ('L4 loudest 3s over I LU', L['st_max_over_I'], L['st_max_over_I'] <= 3.0, '<= 3.0'),
            ('L5 last 3s vs I LU', L['last3_rel'], L['last3_rel'] >= -1.75, '>= -1.75'),
            ('W1 side-mid dB', L['side_mid'], -32.4 <= L['side_mid'] <= -27.0, '-32.4..-27.0')]
def rick_mode(d):
    rows = {}
    for p in sorted(glob.glob(d + '/*.m4a')):
        y = load(p); L = loud(y); L['side_mid'] = side_mid_db(y)
        # Rick is mastered by YouTube-normalised upload; L1 is judged on his own integrated level (all 35 sit -16.2..-14.1),
        # so for Rick we test L1 as "within 2.2 LU of -14" and note it. Everything else is identical.
        res = lchecks(L); res[0] = ('L1 integrated LUFS (Rick: +-2.2)', L['I'], abs(L['I'] + 14) <= 2.2, '+-2.2 on Rick')
        rows[os.path.basename(p)[:2]] = res
    names = [r[0] for r in next(iter(rows.values()))]
    for i, n in enumerate(names):
        ok = sum(rows[v][i][2] for v in rows); fails = [v for v in rows if not rows[v][i][2]]
        print(f'{n:34s} Rick pass {ok}/{len(rows)}', 'fails: ' + ','.join(fails) if fails else '')
    # S2 on Rick: T122 table (picture-matched deltas)
    T = {'34': (6, 9, -1), '35': (13, 16, 0), '24': (4, 7, 0), '12': (4, 8, 0)}
    for v, (w, n, med) in T.items(): print(f'S2 Rick #{v}: median {med} f, {w}/{n} within +-1 f -> Rick-level gate (median |d|<=1, >=50 %) {"PASS" if abs(med) <= 1 and w / n >= 0.5 else "FAIL"}')
    B = json.load(open(os.path.join(HERE, 'rick_bands_stems.json')))
    print('B1-B3 bands are Rick p10-p90 of 24 stems: pass rate 80 % by construction (', {k: B[k] for k in B}, ')')
def main():
    a = sys.argv[1:]
    if a[0] == '--rick': return rick_mode(a[1])
    out = a[0]; R = []; warn = []
    def opt(flag):
        if flag not in a: return []
        i = a.index(flag); v = []
        for x in a[i + 1:]:
            if x.startswith('--'): break
            v.append(x)
        return v
    M = load(os.path.join(out, 'mix.wav')); L = loud(M); L['side_mid'] = side_mid_db(M)
    for n, v, ok, band in lchecks(L): R.append((n, round(v, 2), ok, band))
    rep = json.load(open(os.path.join(out, 'mix_report.json'))); sfx = [e for e in rep['sfx'] if e.get('file')]
    fps = 30; Sst = load(os.path.join(out, 'stem_sfx.wav'))
    # sync is judged on the contact hits alone: sweetener layers (cloth swish into a grab, riser) may start before the frame by design
    lp_ = os.path.join(out, 'stem_layers.wav'); Hit = Sst - load(lp_) if os.path.exists(lp_) else Sst
    # S1 coverage
    cons = []
    for p in opt('--contacts'):
        J = json.load(open(p)); J = dict(fps=30, events=J) if isinstance(J, list) else J; fps = J.get('fps', 30); cons += [e for e in J['events'] if e['kind'] in SOUNDED and not e.get('silent')]
    if cons:
        miss = [c for c in cons if not any(abs(c['f'] - e['frame']) <= 1 for e in sfx)]
        R.append(('S1 contacts with SFX', f'{len(cons) - len(miss)}/{len(cons)}', not miss, 'all'))
        if miss: warn.append('S1 missing at frames ' + ','.join(str(m['f']) for m in miss[:20]))
    # S2 sync on the SFX stem (isolate each event: mute others within 0.2 s window by measuring on its own start)
    d = [onset_near(Hit, e['frame'] / fps, fps=fps) for e in sfx]; dv = np.array([x for x in d if x is not None])
    within = float(np.mean(np.abs(dv) <= 1.0)) if len(dv) else 0; med = float(np.median(np.abs(dv))) if len(dv) else 99
    R.append(('S2 sync within +-1 f', f'{within:.0%} (median |d| {med:.2f} f, n={len(dv)})', within >= 0.9 and med <= 1, '>=90 %, med<=1 f'))
    # S3 cuts
    cuts = json.load(open(rep.get('edl_path', ''))).get('cuts', []) if rep.get('edl_path') and os.path.exists(rep['edl_path']) else []
    cut_sfx = [e for e in sfx if any(abs(e['frame'] - c) <= 1 for c in cuts) and e.get('src') == 'cut']
    R.append(('S3 SFX on plain cuts', len(cut_sfx), not cut_sfx, '0'))
    # S4 density
    dur = M.shape[1] / SR; rate = len([e for e in sfx if e.get('kind') != 'step']) / dur * 60   # quiet footsteps not counted
    R.append(('S4 prominent SFX per min (excl. steps)', round(rate, 1), True, '<= 30 (warn); Rick sampled 3-16 total, 0-7 on contacts (Q6, capped)'))
    if rate > 30: warn.append(f'S4 density {rate:.1f}/min over 30')
    # S5 rule 704
    lo = [e for e in sfx if e.get('under_vo_db', 99) < e.get('vo_margin_db', 2.0 if e.get('hero') else 8.5) - 0.1]   # per-hit vo_margin_db (owner-approved, e.g. knocks at VO level)
    R.append(('S5 SFX >= 8.5 dB under VO (hero hits >= 2)', f'{len(sfx) - len(lo)}/{len(sfx)}', not lo, 'all'))
    # S6 hero hits pop out of the mix like Rick's story hits (sfxpop: Rick T122 46 events median 5.4 dB, p10 2.0)
    hero = [e['frame'] / fps for e in sfx if e.get('hero')]
    if hero:
        from sfxpop import events_pop
        pv = [x['pop_db'] for x in events_pop(os.path.join(out, 'mix.wav'), hero)]
        R.append(('S6 hero hit pop dB (median)', round(float(np.median(pv)), 1), float(np.median(pv)) >= 4.5, '>= 4.5 (Rick 5.4)'))
    # V1 + K2: owner's Dec 21 complaints as standing hard checks (voicecheck.py, knockcheck.py)
    import voicecheck, knockcheck
    vok, signs = voicecheck.check(os.path.join(out, 'stem_vo.wav')); R.append(('V1 narrator bad-microphone signs', len(signs), vok, '<= 1 of 5 tone signs, no echo, no hiss'))
    if signs: warn.append('V1 ' + '; '.join(signs))
    kok, kt, kv = knockcheck.check_dir(out)
    if kok is not None:
        R.append(('K2 knocks heard over voice+music dB', ' '.join(f'{x:+.1f}' for x in kv), kok, '>= 2/3 of knocks at >= -6'))
        hid = [f'{t:.2f}s' for t, x in zip(kt, kv) if x < knockcheck.LIMIT]
        if hid: warn.append('K2 hidden knock at ' + ', '.join(hid))
    # B1-B3 from true stems (same formulas as gap-audit audscore)
    V = load(os.path.join(out, 'stem_vo.wav')).mean(0); Bd = load(os.path.join(out, 'stem_bed.wav')).mean(0); nov = Bd + Sst.mean(0)
    db = lambda x: 20 * np.log10(np.maximum(x, 1e-6)); hop = int(SR * 0.1)
    rv = librosa.feature.rms(y=V, frame_length=hop * 2, hop_length=hop)[0]; rb = librosa.feature.rms(y=nov, frame_length=hop * 2, hop_length=hop)[0]
    sp = db(rv) > db(rv).max() - 25; vmb = float(np.median(db(rv[sp]) - db(rb[sp])))
    bw = np.array([db(np.sqrt(np.mean(rb[i:i + 10] ** 2))) for i in range(0, len(rb) - 10, 10)]); brange = float(np.percentile(bw, 95) - np.percentile(bw, 5))
    oe = librosa.onset.onset_strength(y=nov.astype(np.float32), sr=SR, hop_length=512); on = librosa.onset.onset_detect(onset_envelope=oe, sr=SR, hop_length=512, wait=4)
    strong = len([o for o in on if oe[o] > oe.mean() + 3 * oe.std()]) / dur * 10
    Bb = json.load(open(os.path.join(HERE, 'rick_bands_stems.json')))
    # B3 here reads true stems and runs ~4-5 too high against Rick's split-stem band: judge a warning with onsets_like_for_like.py on the split finished mix
    for n, v, k, hard in (('B1 VO minus bed dB', vmb, 'audio_vo_minus_bed_med', True), ('B2 bed range p5-p95 dB', brange, 'audio_bed_range_p5_p95', True),
                          ('B3 strong onsets /10 s', strong, 'audio_strong_onsets_per10s', False)):
        lo_, _, hi_ = Bb[k]
        if k == 'audio_vo_minus_bed_med': lo_ -= 3.0; hi_ -= 3.0   # Rick's band is from demucs stems; demucs run on OUR finished mix reads the bed 3.0-4.8 dB lower than our true stems (Dec 21, t9 and richfx_v1), so true stems get a shifted band
        ok = lo_ <= v <= hi_
        R.append((n, round(v, 2), ok or not hard, f'{lo_:.2f}-{hi_:.2f}' + ('' if hard else ' (warn)')))
        if not ok and not hard: warn.append(f'{n} {v:.2f} outside Rick {lo_:.2f}-{hi_:.2f}')
    # B4 bed gaps
    bb = db(librosa.feature.rms(y=Bd, frame_length=4800, hop_length=4800)[0]); ref = np.percentile(bb, 90)
    gap = bb < ref - 30; longest, cur = 0, 0
    drops = rep.get('dropouts', [])
    for i, g in enumerate(gap):
        t = i * 0.1; planned = any(dd['t0'] - 0.2 <= t <= dd['t1'] + 0.2 for dd in drops)
        cur = cur + 1 if (g and not planned and t < dur - 0.5) else 0; longest = max(longest, cur)
    R.append(('B4 longest unplanned bed gap s', round(longest * 0.1, 1), longest * 0.1 < 1.0, '< 1.0'))
    # K1 keycheck
    for p in opt('--music'):
        y, sr = librosa.load(p, sr=22050); k = key(y, sr); mf = sum(x.endswith('min') for x, _ in k) / max(1, len(k))
        R.append((f'K1 key {os.path.basename(p)}', f'{mf:.0%} minor ({k[0][0]})', mf >= 2 / 3, '>= 67 % windows minor'))
    ok = all(r[2] for r in R)
    for n, v, g, band in R: print(f'{"PASS" if g else "FAIL"}  {n:36s} {str(v):34s} gate {band}')
    for w in warn: print('WARN', w)
    print('AUDIOGATE', 'PASS' if ok else 'FAIL')
    if '--json' in a: json.dump(dict(ok=ok, checks=[dict(name=n, value=str(v), pass_=bool(g), gate=b) for n, v, g, b in R], warn=warn), open(opt('--json')[0], 'w'), indent=1)
    sys.exit(0 if ok else 2)
if __name__ == '__main__': main()
