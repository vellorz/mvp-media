"""rickaudio mixer (rules 702-705 + BUILD_ORDER items 10/11 + T180 duck release + T224 end lift).
usage: mixer.py mixplan.json OUT_DIR
mixplan = {"vo": "vo.wav", "length_s": 62.0, "sfx_edl": "sfx_edl.json", "sfx_bank": "bank/", "cc0_dir": optional,
  "cues": [{"file": "m2a.mp3", "t0": 0.0, "t1": 21.3, "src_in": 0.0}, ...],   # bed cues on the VO timeline (2-3 per video)
  "dropouts": [{"t0": 44.8, "t1": 45.6}],                                     # bed out before the punchline
  "vo_over_bed_db": 19.0}
Bed: stereo, VO ~19 dB over bed (Rick stems 17.4-21.4), 3 dB duck under VO with 200 ms release, bed swells +6 dB in VO
gaps >= 0.5 s (Rick bed range p5-p95 8-14.5 dB), 150 ms crossfades at cue swaps, cadence held to the end.
SFX (rule 704): peak 6 dB under VO p99.9 (+edl gain_db), equal-power pan, Haas 6 ms copy x0.3 to the far side,
then every event auto-trimmed to >= 8.5 dB under VO over its 400 ms (rule 192/704). LP 6 kHz is in elbank.prep (705).
Master: -14.0 LUFS integrated, true peak <= -1.5 dBTP (lookahead limiter), last 3 s >= -1.5 LU vs integrated."""
import sys, os, json, glob, numpy as np, soundfile as sf, pyloudnorm as pyln, scipy.signal as ss
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import load, SR, true_peak_db, loud, vo_minus_bed, side_mid_db
import elbank
def blk(x, b=4800):
    n = len(x) // b; return 20 * np.log10(np.sqrt((x[:n * b].reshape(n, b) ** 2).mean(1)) + 1e-9)
def smooth_env(g, att_s, rel_s, hop_s):
    out = np.empty_like(g); v = g[0]; aa = np.exp(-hop_s / max(att_s, 1e-4)); ar = np.exp(-hop_s / max(rel_s, 1e-4))
    for i, x in enumerate(g):
        a = aa if x < v else ar; v = a * v + (1 - a) * x; out[i] = v
    return out
def vo_activity(V, hop=480):
    m = blk(V.mean(0), hop); thr = m.max() - 30; act = m > thr
    # close gaps < 0.25 s (inside words) so only real pauses count
    g = int(0.25 * SR / hop); i = 0
    while i < len(act):
        if not act[i]:
            j = i
            while j < len(act) and not act[j]: j += 1
            if j - i < g and i > 0 and j < len(act): act[i:j] = True
            i = j
        else: i += 1
    return act, hop
def build_bed(plan, N):
    B = np.zeros((2, N)); xf = int(0.15 * SR)
    for c in plan['cues']:
        y = load(c['file']); a = int(c.get('src_in', 0) * SR); s = int(c['t0'] * SR); e = min(int(c['t1'] * SR), N)
        seg = y[:, a:a + (e - s)]; L = seg.shape[1]
        if L < e - s: e = s + L
        seg = seg * 10 ** (c.get('gain_db', 0) / 20); seg = seg.copy()
        if s > 0: seg[:, :xf] *= np.linspace(0, 1, xf)
        if e < N and c is not plan['cues'][-1]: seg[:, -xf:] *= np.linspace(1, 0, xf)
        B[:, s:e] += seg[:, :e - s]
    return B
def limiter(M, ceil_db=-1.5, look_ms=5, rel_ms=80):
    c = 10 ** (ceil_db / 20); up = ss.resample_poly(M, 4, 1, axis=1); pk = np.abs(up).max(0).reshape(-1, 4).max(1)[:M.shape[1]]
    pk = np.pad(pk, (0, M.shape[1] - len(pk)))
    w = int(look_ms / 1000 * SR); from scipy.ndimage import maximum_filter1d
    need = np.minimum(1, c / np.maximum(maximum_filter1d(pk, 2 * w + 1), 1e-9))
    g = np.empty_like(need); v = 1.0; ar = np.exp(-1 / (rel_ms / 1000 * SR))
    for i, x in enumerate(need):
        v = x if x < v else ar * v + (1 - ar) * x; g[i] = v
    return M * g
def mix(plan, out):
    V = load(plan['vo']); N = int(plan.get('length_s', V.shape[1] / SR) * SR); V = np.pad(V, ((0, 0), (0, max(0, N - V.shape[1]))))[:, :N]
    B = build_bed(plan, N)
    # bed brightness (Dec 21): EL cues come out dark (>4 kHz ~0.02 % of bed power, Rick stems median 1.75 %), which reads as a muffled mix under the voice.
    # Smooth rising EQ: 0 dB at 400 Hz -> bed_bright_db at 4 kHz and above, eased off over 14 kHz.
    if plan.get('bed_bright_db'):
        gb = plan['bed_bright_db']; fq = np.array([0, 400, 1000, 2000, 4000, 13000, 17000, SR / 2]); gq = gb * np.array([0, 0, .35, .7, 1, 1, .5, 0])
        B = np.stack([ss.fftconvolve(b, ss.firwin2(2049, fq, 10 ** (gq / 20), fs=SR), 'same') for b in B])
    w = plan.get('bed_width', 0.6)  # start point; auto width calibration below when bed_width is not set.   # 0.6 lands the mix side/mid at Rick's median (-30.2 dB, 35 videos) and cut SFX distance 8.5 -> 7.2 on the bench   # mid/side width of the bed (1 = as delivered)
    if w != 1.0: Mb, Sb = (B[0] + B[1]) / 2, (B[0] - B[1]) / 2 * w; B = np.stack([Mb + Sb, Mb - Sb])
    act, hop = vo_activity(V)
    vb = blk(V.mean(0), hop); bb = blk(B.mean(0), hop); n = min(len(vb), len(bb)); sp = act[:n]
    base = np.median(vb[:n][sp]) - plan.get('vo_over_bed_db', 19.0) - np.median(bb[:n][sp])
    # gain curve: base; -3 dB duck under VO (200 ms release); +6 dB swell in VO gaps >= 0.5 s; dropouts -> silence
    gdb = np.where(act, -3.0, 0.0); i = 0
    while i < len(act):
        if not act[i]:
            j = i
            while j < len(act) and not act[j]: j += 1
            if (j - i) * hop / SR >= 0.5: gdb[i:j] = plan.get("gap_swell_db", 6.0)
            i = j
        else: i += 1
    gdb = smooth_env(gdb, 0.08, 0.2, hop / SR)
    for d in plan.get('dropouts', []):
        a, b = int(d['t0'] * SR / hop), int(d['t1'] * SR / hop); gdb[a:b] = -80
    gdb = smooth_env(gdb, 0.03, 0.12, hop / SR)
    g = np.repeat(10 ** ((base + gdb) / 20), hop); g = np.pad(g, (0, max(0, N - len(g))), mode='edge')[:N]; B = B * g
    # SFX
    E = json.load(open(plan['sfx_edl'])); edl = elbank.assign(E['events'], plan['sfx_bank'], plan.get('cc0_dir'))
    vpk = np.percentile(np.abs(V.mean(0)), 99.9); d6 = int(0.006 * SR)
    vlu = np.median(blk(V.mean(0), int(0.4 * SR))[blk(V.mean(0), int(0.4 * SR)) > blk(V.mean(0), int(0.4 * SR)).max() - 25])
    for it in range(4):
        S = np.zeros((2, N))
        for e in edl:
            if e.get('y') is None: continue
            x = e['y'] * 10 ** ((plan.get('sfx_peak_db', -6.0) + (e.get('boost_db', plan.get('hero_boost_db', 6.0)) if e.get('hero') else 0)) / 20) * vpk / (np.max(np.abs(e['y'])) + 1e-9) * 10 ** (e['gain_db'] / 20)
            p = e['pan']; L = x * np.sqrt((1 - p) / 2) * 1.414; R = x * np.sqrt((1 + p) / 2) * 1.414
            if p <= 0: R = R + 0.3 * np.concatenate([np.zeros(d6), L[:-d6]])
            else: L = L + 0.3 * np.concatenate([np.zeros(d6), R[:-d6]])
            s = int(e["frame"] / E["fps"] * SR); m = min(len(x), N - s)
            if m <= 0: e["dropped"] = "past end"; continue
            S[0, s:s + m] += L[:m]; S[1, s:s + m] += R[:m]
        bad = 0
        for e in edl:
            if e.get('y') is None or e.get('dropped'): continue
            s = int(e['frame'] / E['fps'] * SR); w = S.mean(0)[s:s + int(0.4 * SR)]
            under = vlu - 20 * np.log10(np.sqrt((w ** 2).mean()) + 1e-9); e['under_vo_db'] = round(float(under), 1)
            lim = e.get('vo_margin_db', plan.get('hero_under_vo_db', 2.0) if e.get('hero') else plan.get('sfx_under_vo_db', 8.5))   # hero hits: Rick's story hits jump ~5.4 dB out of the mix (sfxpop, 46 T122 events)
            if under < lim: e['gain_db'] -= (lim - under) + 0.1; bad += 1
        if not bad: break
    # B2 guard: Rick's bed range (1 s windows, p5-p95) tops out at 14.53 dB. Lift bed windows that sit more than 13.5 dB under the p95
    # (quiet cue intros, not planned dropouts) with a slow gain curve. Lisbon take 2 measured 14.58 without it.
    win = SR; nb = N // win
    if nb > 4:
        lv = np.array([20 * np.log10(np.sqrt(np.mean((B.mean(0) + S.mean(0))[i * win:(i + 1) * win] ** 2)) + 1e-9) for i in range(nb)])
        drop_w = np.zeros(nb, bool)
        for d in plan.get('dropouts', []): drop_w[int(d['t0']):int(np.ceil(d['t1']))] = True
        floor = np.percentile(lv, 95) - plan.get('bed_range_max_db', 13.5)
        lift = np.where((lv < floor) & ~drop_w, np.minimum(floor - lv + 0.5, 9.0), 0.0)
        if lift.any():
            gl = np.interp(np.arange(N), (np.arange(nb) + 0.5) * win, lift); gl = ss.sosfiltfilt(ss.butter(1, 1.0, 'lp', fs=SR, output='sos'), gl)
            B = B * 10 ** (np.maximum(gl, 0) / 20)
    # fast sidechain (Dec 21): Rick's music comes up between words (mix p95-p5 19-23 dB, bed side moves against the voice, corr -0.15);
    # ours stayed ducked through short gaps (27 dB, corr +0.2). Duck by the voice envelope: full bed in word gaps, duck_fast_db under vowels.
    if plan.get('duck_fast_db'):
        ev = blk(V.mean(0), 240); hi = np.percentile(ev, 95); q = np.clip((ev - (hi - 26)) / 16, 0, 1)
        gq = smooth_env(-plan['duck_fast_db'] * q, 0.006, plan.get('duck_fast_rel', 0.07), 240 / SR)
        B = B * 10 ** (np.interp(np.arange(N), np.arange(len(gq)) * 240 + 120, gq) / 20)
    # calibrate the bed to the audscore B1 target (Rick stems median 20.0, band 17.4-21.4) with the same formula the gate uses
    tgt = plan.get('vo_over_bed_db', 20.8)   # Rick stems 17.4-21.4, median 20.0; higher end gives SFX room (bench)
    for it in range(3):
        cur = vo_minus_bed(V.mean(0), B.mean(0) + S.mean(0)); B *= 10 ** ((cur - tgt) / 20)
        if abs(cur - tgt) < 0.2: break
    # vocal reactions (laugh, gulp, stomach growl, small crowd 'ooh'): Rick puts a short character sound in the VO gap right after the
    # narration names it ("laughing", "harder"), ~-21 dBFS in his voice stem vs ~-31 in normal gaps (rick-proof, Nov 15, measured).
    # Each sits inside its gap: cut 40 ms before the next word with a fade; level = active-speech RMS + vocal_db (default -7 dB).
    vact = blk(V.mean(0), hop)[:len(act)][act[:len(blk(V.mean(0), hop))]]; vrms = float(np.median(vact)) if len(vact) else -20.0
    for vc in plan.get('vocals', []):
        c = sorted(glob.glob(os.path.join(plan['sfx_bank'], vc['key'] + '_[0-9]*.mp3')))
        if not c: continue
        y = load(c[vc.get('take', 0) % len(c)]).mean(0); y = ss.sosfilt(elbank.LP, y)
        r = blk(y, 480); on = int(np.argmax(r > r.max() - 25)) * 480; y = y[on:][:int(vc['max_s'] * SR)].copy()
        f = min(int(0.06 * SR), len(y) // 3); y[-f:] *= np.linspace(1, 0, f) ** 2
        g = 10 ** ((vrms + plan.get('vocal_db', -7.0) + vc.get('gain_db', 0) - np.median(blk(y, hop)[blk(y, hop) > blk(y, hop).max() - 20])) / 20)
        s0 = int(vc['t'] * SR); m = min(len(y), N - s0); p = vc.get('pan', 0.0)
        S[0, s0:s0 + m] += y[:m] * g * np.sqrt((1 - p) / 2) * 1.414; S[1, s0:s0 + m] += y[:m] * g * np.sqrt((1 + p) / 2) * 1.414
    # width: steer the bed's side channel so the mix side-mid lands on Rick's median (-30.2 dB, 35 mixes; W1 band p10-p90 -32.4..-27.0).
    # A fixed bed_width (0.6) hit -30.05 on the Reykjavik bench but -33.2 on Lisbon (narrower EL cues), so it is calibrated per mix unless bed_width is given.
    if 'bed_width' not in plan:
        wt = plan.get('width_target_db', -30.2)
        for it in range(4):
            cur = side_mid_db(V + B + S)
            if abs(cur - wt) < 0.3: break
            Mb, Sb = (B[0] + B[1]) / 2, (B[0] - B[1]) / 2 * 10 ** ((wt - cur) / 20); B = np.stack([Mb + Sb, Mb - Sb])
    # presence width (Dec 21, "bad mic" fix): Rick's mix side in 1-4 kHz sits ~-30 dB under the mid while he speaks (7 videos, -24..-34);
    # ours was -44, so the voice sat in a near-mono mix. Widen only the bed above 700 Hz until the median lands on the target; the bass stays mono-ish.
    if 'presence_side_db' in plan:
        bpf = ss.butter(3, [1000, 4000], 'bp', fs=SR, output='sos'); hpf = ss.butter(2, 700, 'hp', fs=SR, output='sos')
        for it in range(6):
            em, es = blk(ss.sosfiltfilt(bpf, (V + B + S).mean(0)), 480), blk(ss.sosfiltfilt(bpf, (V + B + S)[0] - (V + B + S)[1]) / 2, 480)
            a_ = em > np.percentile(em, 95) - 12; cur = float(np.median(es[a_] - em[a_]))
            if abs(cur - plan['presence_side_db']) < 0.5: break
            Sb = (B[0] - B[1]) / 2; h_ = ss.sosfiltfilt(hpf, Sb); d_ = h_ * (10 ** (np.clip(plan['presence_side_db'] - cur, -6, 6) / 20) - 1); B = np.stack([B[0] + d_, B[1] - d_])
        print('presence side', round(cur, 1), 'mix side-mid', round(float(side_mid_db(V + B + S)), 1))
    M = V + B + S
    # master: -14 LUFS, TP <= -1.5, end lift
    meter = pyln.Meter(SR)
    for it in range(4):
        k = 10 ** ((-14.0 - meter.integrated_loudness(M.T)) / 20); M *= k; V *= k; B *= k; S *= k
        L = loud(M)
        if L['last3_rel'] < -1.5:   # VO ended: lift the bed tail (T224)
            t = int(3.5 * SR); B[:, -t:] *= 10 ** ((-1.5 - L['last3_rel'] + 0.3) / 20); M = V + B + S; continue
        if true_peak_db(M) > -1.5:
            Ml = limiter(M); r = Ml / np.where(np.abs(M) > 1e-9, M, 1); M = Ml; continue
        break
    os.makedirs(out, exist_ok=True)
    for n_, x in (('mix', M), ('stem_vo', V), ('stem_bed', B), ('stem_sfx', S)): sf.write(os.path.join(out, n_ + '.wav'), x.T, SR, subtype='PCM_24')
    rep = dict(loud=loud(M), dropouts=plan.get('dropouts', []), edl_path=os.path.abspath(plan['sfx_edl']), sfx=[{k: v for k, v in e.items() if k != 'y'} for e in edl], bed_base_db=float(base))
    json.dump(rep, open(os.path.join(out, 'mix_report.json'), 'w'), indent=1)
    print(json.dumps(rep['loud'])); return rep
if __name__ == '__main__':
    mix(json.load(open(sys.argv[1])), sys.argv[2])
