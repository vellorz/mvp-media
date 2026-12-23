"""voicecheck (owner Dec 21: narrator sounded like "a really bad microphone"). Standing check on every mix.
usage: voicecheck.py VOICE.wav [...]   voice alone: our stem_vo.wav, or the speech part of a finished mix from sep_cinematic.py
Five signs of a cheap microphone, limits = the 7 Rick videos #04 #10 #12 #22 #24 #34 #35 plus a small margin (1 dB; 3 dB at 16 kHz; 0.5 dB level range).
FAIL = two or more signs. One sign alone is a warning: 7 of the other 28 Rick videos show exactly one, none shows two (OWNER_CHECKS.md).
Echo, hiss and hum are checked on their own; any one alone = FAIL (added after Q's damage test, Dec 21)."""
import sys, os, tempfile, numpy as np, soundfile as sf, scipy.signal as ss
from scipy.ndimage import uniform_filter1d
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voice'))
import voprof
# metric: (side, limit, what it sounds like); side -1 = must be at least, +1 = must be at most
LIMITS = {'b160': (-1, 4.8, 'thin, no chest at 160 Hz'), 'b5000': (1, -4.4, 'harsh at 5 kHz'), 'hf_p50_vs_body': (1, -21.3, 'constant hiss/edge at 5-9 kHz'),
          'b16000': (-1, -30.2, 'no air at 16 kHz'), 'p95_p50': (-1, 4.6, 'squashed, over-compressed')}
HARD = {'hum': (-36.8, 'mains hum or rumble in the pauses'), 'hiss': (-44.5, 'steady hiss in the pauses'), 'refl_near': (5.0, 'room echo, 7-13 ms'), 'refl_far': (3.8, 'room echo, 13-80 ms')}
def echo_hiss(x, sr=48000):
    """hiss: quietest 5 % of 5-12 kHz (10 ms frames) against loud speech at 250-4000 Hz, dB.
    refl_*: strongest repeat of the voice at that delay, % of the direct sound (autocorrelation of the flattened 300-7000 Hz spectrum)."""
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-12); n, h = 480, 240
    def env(lo, hi):
        c = np.concatenate([[0], np.cumsum(ss.sosfiltfilt(ss.butter(4, [lo, hi], 'bp', fs=sr, output='sos'), x) ** 2)]); i = np.arange(0, len(x) - n, h); return 10 * np.log10((c[i + n] - c[i]) / n + 1e-12)
    o = dict(hiss=np.percentile(env(5000, 12000), 5) - np.percentile(env(250, 4000), 90))
    def lev(lo, hi):   # 50 ms frames for the low band
        c = np.concatenate([[0], np.cumsum(ss.sosfiltfilt(ss.butter(3, [lo, hi], 'bp', fs=sr, output='sos'), x) ** 2)]); i = np.arange(0, len(x) - 2400, 1200); return 10 * np.log10((c[i + 2400] - c[i]) / 2400 + 1e-12)
    o['hum'] = np.percentile(lev(40, 250), 5) - np.percentile(lev(250, 4000), 90)
    N = 1 << 22; S = np.abs(np.fft.rfft(x[:N], 2 * N)) ** 2; df = sr / (2 * N); f = np.arange(len(S)) * df
    a = np.fft.irfft(np.where((f > 300) & (f < 7000), S / (uniform_filter1d(S, int(150 / df)) + 1e-9), 0)); a = np.abs(a / a[0]) * 100
    o['refl_near'] = a[int(.007 * sr):int(.013 * sr)].max(); o['refl_far'] = a[int(.013 * sr):int(.08 * sr)].max(); return o
def measure(path):
    x, sr = sf.read(path, always_2d=True)
    if sr != 48000:
        g = np.gcd(sr, 48000); x = ss.resample_poly(x, 48000 // g, sr // g, axis=0)
    with tempfile.TemporaryDirectory() as d:
        q = os.path.join(d, 'v.wav'); sf.write(q, x, 48000, subtype='FLOAT'); L, r = voprof.prof(q)
    r = dict(r); r.update({f'b{c}': v for c, v in zip(voprof.C, L)}); r.update(echo_hiss(x.mean(1)))
    return {k: float(r[k]) for k in [*LIMITS, *HARD]}
def judge(m):
    signs = [f'{w} ({m[k]:.1f}, limit {l})' for k, (s, l, w) in LIMITS.items() if (m[k] - l) * s > 0]
    hard = [f'{w} ({m[k]:.1f}, limit {l})' for k, (l, w) in HARD.items() if m[k] > l]
    return len(signs) < 2 and not hard, hard + signs
def check(path): return judge(measure(path))
if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        ok, s = check(p); bad += not ok; print('PASS' if ok else 'FAIL', p, '; '.join(s))
    sys.exit(2 if bad else 0)
