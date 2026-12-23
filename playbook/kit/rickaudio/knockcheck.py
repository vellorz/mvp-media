"""knockcheck (owner Dec 21: "knock barely audible"). Standing check on every mix.
usage: knockcheck.py OUT_DIR              our mixer output (stem_sfx, stem_vo, stem_bed); knock times come from mix_report.json
       knockcheck.py --stems SFX REST[,REST2] T1,T2,...    any split mix
Why not knocklevel.py: it measures the whole mix, voice included, so a word on top of a hidden knock reads as a loud knock.
It PASSED the mix the owner complained about (-1.8, -0.7, +0.7 dB). This one asks if the knock itself rises above voice + music.
Per knock: loudest 20 ms (250 Hz-4 kHz) within -30..+100 ms (the hit may sit up to 70 ms off); effects minus everything else in 4 bands 250 Hz-4 kHz; best band counts.
Heard = best band >= -6 dB. PASS in our own mixes = every knock heard (Q, Dec 21: all are planned beats). --stems (Rick, split mixes) keeps 2 of 3."""
import sys, os, json, numpy as np, soundfile as sf, scipy.signal as ss
BANDS = [(250, 500), (500, 1000), (1000, 2000), (2000, 4000)]; LIMIT = -6.0; SHARE = 2 / 3
def _one(s, r, sr, t):
    a, b = max(0, int((t - .03) * sr)), int((t + .1) * sr); n = int(.02 * sr); h = n // 4
    lev = lambda x: 10 * np.log10(np.mean(x ** 2) + 1e-10); z = max(0, a - 2400)
    if b + n > len(s): return -99.0
    # the frame is picked by its 250 Hz-4 kHz level: picking by full level lands on the bass layer under a knock, where the knock itself is quiet
    mid = ss.sosfiltfilt(ss.butter(3, [250, 4000], 'bp', fs=sr, output='sos'), s[z:b + 2400])
    j = max(range(a, b, h), key=lambda i: lev(mid[i - z:i - z + n])) - z; o = []
    for lo, hi in BANDS:
        f = ss.butter(3, [lo, hi], 'bp', fs=sr, output='sos'); S = ss.sosfiltfilt(f, s[z:b + 2400]); R = ss.sosfiltfilt(f, r[z:b + 2400])
        o.append(lev(S[j:j + n]) - lev(R[j:j + n]))
    return float(max(o))
def heard(s, r, sr, times): return [max(_one(s, r, sr, t + d) for d in (-.07, 0, .07)) for t in times]
def judge(v, share=SHARE): return sum(x >= LIMIT for x in v) >= share * len(v) - 1e-9
def mono(p):
    x, sr = sf.read(p, always_2d=True); return x.mean(1), sr
def is_knock(e): return any('knock' in str(e.get(k, '')) for k in ('key', 'bank_key', 'what'))
def check_dir(d, fps=30):
    """our mix: the knocks alone (stem_knock.wav) against everything else, so no other effect can pass for a knock"""
    ev = [e for e in json.load(open(os.path.join(d, 'mix_report.json')))['sfx'] if is_knock(e)]
    if not ev: return None, [], []
    t = [e['frame'] / fps for e in ev]; s, sr = mono(os.path.join(d, 'stem_sfx.wav')); r = mono(os.path.join(d, 'stem_vo.wav'))[0] + mono(os.path.join(d, 'stem_bed.wav'))[0]
    p = os.path.join(d, 'stem_knock.wav')
    if os.path.exists(p): k = mono(p)[0]; r = r + s - k; s = k   # mixes made before Dec 21 23:15Z have no knock stem: all effects count there
    v = heard(s, r, sr, t)
    v = [x if 'knock' in os.path.basename(str(e.get('file') or '')) and not e.get('dropped') else -99.0 for x, e in zip(v, ev)]   # no file, or a file that is not a knock = not heard
    return judge(v, 1.0), t, v
if __name__ == '__main__':
    if sys.argv[1] == '--stems':
        s, sr = mono(sys.argv[2]); r = sum(mono(p)[0] for p in sys.argv[3].split(',')); t = [float(x) for x in sys.argv[4].split(',')]; v = heard(s, r, sr, t); ok = judge(v)
    else: ok, t, v = check_dir(sys.argv[1])
    print('NO KNOCKS' if ok is None else 'PASS' if ok else 'FAIL', ' '.join(f'{a:.2f}s {b:+.1f}' for a, b in zip(t, v))); sys.exit(2 if ok is False else 0)
