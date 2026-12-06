"""PS2 (proposed, G35/T013): Rick keeps a continuous location ambience under the music in 8/8 videos, switching cleanly at location
or time cuts. Procedural beds (no samples, no licence): wind, harbour (wind + low water lapping), room (soft room tone), street (air +
distant traffic rumble), night (quiet air + sparse high ticks). A CC0 recording may replace any kind later (rule 480, log licence).
run: python3 ambience.py PLAN.json OUT.wav [dur_s] [sr 48000]
PLAN.json: [[t0_s, kind], ...] (each segment runs to the next t0); switches are instant with 20 ms ramps (no crossfade), like Rick's.
Level: written at about -30 dBFS RMS; the mix sets it (suggest 8-12 dB under the music bed, never masking the VO)."""
import json, sys, numpy as np, wave
from scipy.signal import butter, sosfilt
def bp(x, lo, hi, sr): return sosfilt(butter(2, [lo, hi], "bandpass", fs=sr, output="sos"), x)
def lp(x, fc, sr): return sosfilt(butter(2, fc, "lowpass", fs=sr, output="sos"), x)
def slow(n, sr, rate, rng, depth=0.5):
    k = max(2, int(n / sr * rate) + 2); c = rng.uniform(1 - depth, 1, k); return np.interp(np.arange(n), np.linspace(0, n, k), c)
def pink(n, rng):
    w = rng.normal(0, 1, n); f = np.fft.rfft(w); f[1:] /= np.sqrt(np.arange(1, len(f))); return np.fft.irfft(f, n)
def kind_wav(kind, n, sr, rng):
    if kind == "wind":
        x = bp(rng.normal(0, 1, n), 150, 1400, sr) * slow(n, sr, 0.35, rng, 0.75) + 0.25 * bp(rng.normal(0, 1, n), 900, 3500, sr) * slow(n, sr, 0.8, rng, 0.9)
    elif kind == "harbour":
        x = 0.6 * kind_wav("wind", n, sr, rng); t = np.arange(n) / sr
        lap = lp(rng.normal(0, 1, n), 500, sr) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.23 * t + rng.uniform(0, 6)) ** 8)
        x = x + 1.4 * lap
    elif kind == "room":
        t = np.arange(n) / sr; x = lp(pink(n, rng), 400, sr) * 0.8 + 0.02 * np.sin(2 * np.pi * 100 * t)
    elif kind == "street":
        x = 0.5 * lp(pink(n, rng), 250, sr) * slow(n, sr, 0.2, rng, 0.6) + 0.35 * bp(rng.normal(0, 1, n), 300, 2500, sr) * slow(n, sr, 0.5, rng, 0.7)
    elif kind == "night":
        x = 0.4 * lp(pink(n, rng), 600, sr); tk = np.zeros(n); idx = rng.choice(n, max(1, n // (sr * 2)), replace=False)
        for i in idx: m = min(n - i, int(0.03 * sr)); tk[i:i + m] += np.sin(2 * np.pi * 4200 * np.arange(m) / sr) * np.exp(-np.arange(m) / (0.004 * sr))
        x = x + 0.15 * tk
    else: x = np.zeros(n)
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-9)
def render(plan, dur, sr=48000, seed=7):
    rng = np.random.default_rng(seed); N = int(dur * sr); out = np.zeros((N, 2)); plan = sorted(plan) + [[dur, None]]
    for (t0, k), (t1, _) in zip(plan, plan[1:]):
        a, b = int(t0 * sr), min(N, int(t1 * sr))
        if b <= a or k is None: continue
        n = b - a; L = kind_wav(k, n, sr, rng); R = kind_wav(k, n, sr, rng)   # decorrelated sides = width
        st = np.stack([0.8 * L + 0.2 * R, 0.2 * L + 0.8 * R], 1); r = min(n // 2, int(0.02 * sr)); env = np.ones(n)
        env[:r] = np.linspace(0, 1, r); env[-r:] = np.linspace(1, 0, r); out[a:b] = st * env[:, None]
    return out * 10 ** (-30 / 20)
if __name__ == "__main__":
    a = sys.argv[1:]; plan = json.load(open(a[0])); dur = float(a[2]) if len(a) > 2 else max(p[0] for p in plan) + 5; sr = int(a[3]) if len(a) > 3 else 48000
    x = np.clip(render(plan, dur, sr), -1, 1); w = wave.open(a[1], "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close(); print("AMBIENCE", a[1], round(dur, 2), "s", len(plan), "segments")
