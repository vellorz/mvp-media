"""voicecheck (owner Dec 21: narrator sounded like "a really bad microphone"). Standing check on every mix.
usage: voicecheck.py VOICE.wav [...]   voice alone: our stem_vo.wav, or the speech part of a finished mix from sep_cinematic.py
Five signs of a cheap microphone, limits = the 7 Rick videos #04 #10 #12 #22 #24 #34 #35 plus a small margin (1 dB; 3 dB at 16 kHz; 0.5 dB level range).
FAIL = two or more signs. One sign alone is a warning: 7 of the other 28 Rick videos show exactly one, none shows two (OWNER_CHECKS.md)."""
import sys, os, tempfile, numpy as np, soundfile as sf, scipy.signal as ss
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voice'))
import voprof
# metric: (side, limit, what it sounds like); side -1 = must be at least, +1 = must be at most
LIMITS = {'b160': (-1, 4.8, 'thin, no chest at 160 Hz'), 'b5000': (1, -4.4, 'harsh at 5 kHz'), 'hf_p50_vs_body': (1, -21.3, 'constant hiss/edge at 5-9 kHz'),
          'b16000': (-1, -30.2, 'no air at 16 kHz'), 'p95_p50': (-1, 4.6, 'squashed, over-compressed')}
def measure(path):
    x, sr = sf.read(path, always_2d=True)
    if sr != 48000:
        g = np.gcd(sr, 48000); x = ss.resample_poly(x, 48000 // g, sr // g, axis=0)
    with tempfile.TemporaryDirectory() as d:
        q = os.path.join(d, 'v.wav'); sf.write(q, x, 48000, subtype='FLOAT'); L, r = voprof.prof(q)
    r = dict(r); r.update({f'b{c}': v for c, v in zip(voprof.C, L)})
    return {k: float(r[k]) for k in LIMITS}
def judge(m):
    signs = [f'{w} ({m[k]:.1f}, limit {l})' for k, (s, l, w) in LIMITS.items() if (m[k] - l) * s > 0]
    return len(signs) < 2, signs
def check(path): return judge(measure(path))
if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        ok, s = check(p); bad += not ok; print('PASS' if ok else 'FAIL', p, '; '.join(s))
    sys.exit(2 if bad else 0)
