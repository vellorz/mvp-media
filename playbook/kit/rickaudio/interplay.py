"""How voice, music and effects fit together, measured on 3 stems (speech/music/sfx, cinematic demucs CDX23).
usage: interplay.py STEM_DIR OUT.json name1 name2 ...   (files name_speech.wav, name_music.wav, name_sfx.wav)
Every level is dB against the narrator's p90 20 ms RMS in the same file, so videos and our mix are comparable. Run OUR finished mix through the same splitter first."""
import sys, json, numpy as np, soundfile as sf, scipy.signal as ss
from scipy.ndimage import median_filter, minimum_filter1d
from concurrent.futures import ProcessPoolExecutor as P
B = [(40, 120), (120, 250), (250, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, 14000)]
db = lambda x: 10 * np.log10(np.maximum(x, 1e-12)); H = 0.01
def spec(x, sr):
    n = 1024; h = int(sr * H); f, t, Z = ss.stft(x, sr, nperseg=n, noverlap=n - h, boundary=None); return f, abs(Z) ** 2 * 2
def rms(x, sr, w=0.02):
    k = int(sr * w); h = int(sr * H); c = np.cumsum(np.r_[0, x ** 2]); i = np.arange(0, len(x) - k, h); return (c[i + k] - c[i]) / k
def one(a):
    d, n = a; X = {}
    for s in ('speech', 'music', 'sfx'): X[s], sr = sf.read(f'{d}/{n}_{s}.wav', dtype='float32')
    M = {k: v.mean(1) for k, v in X.items()}; e = {k: db(rms(v, sr)) for k, v in M.items()}
    vp = np.percentile(e['speech'], 90); e = {k: v - vp for k, v in e.items()}; N = len(e['speech']); T = N * H
    act = np.convolve(e['speech'] > -18, np.ones(9), 'same') > 0
    r = dict(dur=round(T, 1), talk_pct=100 * act.mean(), music_talk=np.median(e['music'][act]), music_pause=np.median(e['music'][~act]) if (~act).sum() > 20 else None,
             music_p10=np.percentile(e['music'], 10), music_p90=np.percentile(e['music'], 90), sfx_med=np.median(e['sfx']), sfx_p90=np.percentile(e['sfx'], 90), sfx_p99=np.percentile(e['sfx'], 99),
             sfx_floor_p10=np.percentile(e['sfx'], 10), sfx_active_pct=100 * (e['sfx'] > -30).mean())
    Sp = {k: spec(v, sr) for k, v in M.items()}; f = Sp['music'][0]
    S = {k: v[1][:, :N] for k, v in Sp.items()}
    tot = lambda k: S[k].mean(1).sum()
    r['music_bands'] = [float(db(S['music'][(f >= a) & (f < b)].mean(1).sum()) - db(tot('music'))) for a, b in B]
    r['sfx_bands'] = [float(db(S['sfx'][(f >= a) & (f < b)].mean(1).sum()) - db(tot('sfx'))) for a, b in B]
    vb = [db(S['speech'][(f >= a) & (f < b)].sum(0)) for a, b in B]; q = min(N, S['speech'].shape[1]); tk = act[:q]
    r['music_minus_voice_bands'] = [float(np.median(db(S['music'][(f >= a) & (f < b)].sum(0))[:q][tk] - v[:q][tk])) for (a, b), v in zip(B, vb)]
    for k in ('music', 'sfx'):
        w = X[k]; m, s = w.mean(1), (w[:, 0] - w[:, 1]) / 2; sos = ss.butter(3, [700, 6000], 'bp', fs=sr, output='sos'); r[k + '_side_mid'] = float(db((ss.sosfilt(sos, s) ** 2).mean()) - db((ss.sosfilt(sos, m) ** 2).mean()))
    # effect hits: peaks of the sfx stem, >= -26 dB vs voice, >= 8 dB above what the sfx stem did in the 250 ms before
    x = e['sfx']; pk, _ = ss.find_peaks(x, distance=12); ev = []
    for k in pk:
        if x[k] < -26 or k < 26 or k > N - 60: continue
        pre = np.percentile(x[k - 25:k - 3], 30)
        if x[k] - pre < 8: continue
        on = k
        while on > k - 20 and x[on - 1] > x[k] - 12 and x[on - 1] > pre + 3: on -= 1
        w = x[k:k + 150]; j = np.where(w < x[k] - 20)[0]; j6 = np.where(w < x[k] - 10)[0]
        P_ = S['sfx'][:, k - 1:k + 6].mean(1); T_ = P_.sum(); m14 = (f >= 1000) & (f < 4000)
        vl = e['speech'][max(0, k - 3):k + 8]; seg = act[max(0, k - 60):k + 60]; idx = np.where(~act[max(0, k - 100):k + 100])[0] - min(k, 100)
        ev.append(dict(t=k * H, lvl=x[k], pop=x[k] - pre, att=(k - on) * 10, d10=(j6[0] if len(j6) else 150) * 10, d20=(j[0] if len(j) else 150) * 10,
            voice_at=float(np.median(vl)), in_pause=bool((~act[max(0, k - 2):k + 6]).any()), to_pause=float(abs(idx).min() * 10) if len(idx) else 2000.,
            over_voice_1_4k=float(db(P_[m14].sum()) - db(np.percentile(S['speech'][m14].sum(0), 90))),
            over_music=float(x[k] - np.median(e['music'][k:k + 10])), music_dip=float(np.median(e['music'][k:k + 25]) - np.median(e['music'][max(0, k - 60):k - 5])),
            cen=float((f * P_).sum() / T_), low=float(db(P_[f < 150].sum() / T_)), hi=float(db(P_[f > 5000].sum() / T_)), subs=int(((pk > k) & (pk < k + 40) & (x[pk] > x[k] - 14)).sum())))
    r['n_hits'] = len(ev); r['hits_min'] = len(ev) / T * 60; r['big_min'] = sum(z['lvl'] > -10 for z in ev) / T * 60
    if ev:
        o = np.argsort([-z['lvl'] for z in ev])
        for nm, sel in (('hit', ev), ('top8', [ev[i] for i in o[:8]])):
            for k in ('lvl', 'pop', 'att', 'd10', 'd20', 'voice_at', 'to_pause', 'over_voice_1_4k', 'over_music', 'music_dip', 'cen', 'low', 'hi', 'subs'): r[f'{nm}_{k}'] = float(np.median([z[k] for z in sel]))
            r[f'{nm}_in_pause_pct'] = 100 * float(np.mean([z['in_pause'] for z in sel]))
        r['hit_lvl_p90'] = float(np.percentile([z['lvl'] for z in ev], 90)); r['longest_quiet_s'] = float(np.diff([0] + [z['t'] for z in ev] + [T]).max())
    r['pause_share_pct'] = 100 * float((~act).mean()); r['worst_mask_1_4k'] = float(max([z['over_voice_1_4k'] for z in ev if not z['in_pause']] or [-99]))
    v = e['speech'][:N]; r['music_voice_corr'] = float(np.corrcoef(np.maximum(v, -30), e['music'])[0, 1])
    fl = S['music'][(f > 200)]; L = np.log(fl + 1e-9 * fl.max()); fx = np.maximum(L[:, 2:] - L[:, :-2], 0).mean(0); p2, _ = ss.find_peaks(fx, height=np.median(fx) * 1.6, distance=7); r['music_notes_s'] = len(p2) / T
    n10 = N // 10; r['music_story'] = [float(np.median(e['music'][i * n10:(i + 1) * n10])) for i in range(10)]; r['sfx_story'] = [float(np.percentile(e['sfx'][i * n10:(i + 1) * n10], 95)) for i in range(10)]
    ev2 = [{k: (round(v, 2) if isinstance(v, float) else (v if isinstance(v, (int, bool)) else float(v))) for k, v in z.items()} for z in ev]
    return n, json.loads(json.dumps(r, default=float)), ev2
if __name__ == '__main__':
    d, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]; R, E = {}, {}
    with P(3) as ex:
        for n, r, ev in ex.map(one, [(d, n) for n in names]): R[n] = r; E[n] = ev
    json.dump(dict(stats=R, events=E), open(out, 'w'), indent=0)
    rk = [n for n in names if n.startswith('r')]; ot = [n for n in names if not n.startswith('r')]
    print('metric'.ljust(26), f'RICK p10 / median / p90 (n={len(rk)})'.ljust(40), *ot)
    for k in R[names[0]]:
        v = [R[n].get(k) for n in rk]; v = [x for x in v if x is not None]
        if isinstance(v[0], list): print(k, '\n   ', 'p10', np.percentile(v, 10, 0).round(1).tolist(), '\n    med', np.median(v, 0).round(1).tolist(), '\n    p90', np.percentile(v, 90, 0).round(1).tolist()); [print('    ', n, np.round(R[n][k], 1).tolist()) for n in ot]; continue
        a = np.percentile(v, [10, 50, 90]); print(k.ljust(26), ('%.1f / %.1f / %.1f' % tuple(a)).ljust(40), *[('%.1f%s' % (R[n].get(k) or 0, '' if a[0] <= (R[n].get(k) or 0) <= a[2] else '*')) for n in ot])
