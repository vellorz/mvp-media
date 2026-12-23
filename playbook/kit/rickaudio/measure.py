"""rickaudio.measure: mix-level audio measures used by audiogate (same code runs on Rick and on us).
All measures work on a finished stereo mix only, so they run identically on Rick's 35 mixes (rule 698)."""
import subprocess, numpy as np, pyloudnorm as pyln, scipy.signal as ss
SR = 48000

def load(p, sr=SR):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(sr), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32).reshape(-1, 2).T.copy()

def true_peak_db(y):
    up = ss.resample_poly(y, 4, 1, axis=1)
    return float(20 * np.log10(np.max(np.abs(up)) + 1e-12))

def loud(y):
    m = pyln.Meter(SR)
    I = m.integrated_loudness(y.T)
    st = []
    for i in range(0, y.shape[1] - 3 * SR, SR // 2):           # 3 s short-term, 0.5 s hop
        v = m.integrated_loudness(y[:, i:i + 3 * SR].T)
        if np.isfinite(v): st.append(v)
    st = np.array(st)
    last3 = m.integrated_loudness(y[:, -3 * SR:].T)
    return dict(I=float(I), tp=true_peak_db(y), st_p10=float(np.percentile(st, 10)), st_p90=float(np.percentile(st, 90)),
                st_range80=float(np.percentile(st, 90) - np.percentile(st, 10)), st_max_over_I=float(st.max() - I),
                last3_rel=float(last3 - I))

def _blk(x, b):
    n = len(x) // b
    return 20 * np.log10(np.sqrt((x[:n * b].reshape(n, b) ** 2).mean(1)) + 1e-9)

def side_onsets(y, prom_db=9.0, min_gap_s=0.12, blk_ms=10):
    """Transient onsets in the stereo side channel (T122 detector family: Rick's SFX live in the side channel,
    VO is centred). Onset = 10 ms block >= prom_db over the median of the previous 300 ms and a local max
    within 60 ms. Returns onset times (s)."""
    S = (y[0] - y[1]) / 2
    S = ss.sosfilt(ss.butter(2, 150, 'hp', fs=SR, output='sos'), S)
    b = int(SR * blk_ms / 1000); r = _blk(S, b)
    floor = np.percentile(r, 20)
    pre = int(0.3 / (blk_ms / 1000)); w = int(0.06 / (blk_ms / 1000)); gap = int(min_gap_s / (blk_ms / 1000))
    on, last = [], -10 ** 9
    for i in range(pre, len(r) - w):
        base = np.median(r[i - pre:i])
        if r[i] - base >= prom_db and r[i] - r[i - 1] >= 3 and r[i] > floor + 12 and i - last >= gap:
            on.append(i * blk_ms / 1000); last = i
    return np.array(on)

def onset_near(y, t, fps=30, search_f=3, blk_ms=5):
    """Onset time of the SFX nearest planned time t, from a stem or mix: steepest 5 ms energy rise
    within +-search_f frames. Returns delta in frames (measured - planned)."""
    M = y.mean(0) if y.ndim > 1 else y
    a = int((t - search_f / fps - 0.05) * SR); z = int((t + search_f / fps) * SR)
    a = max(a, 0); seg = M[a:z]
    b = int(SR * blk_ms / 1000); r = _blk(seg, b)
    if len(r) < 3: return None
    d = np.diff(r); k = int(np.argmax(d)) + 1
    if d[k - 1] < 6: return None
    return (a / SR + k * blk_ms / 1000 - t) * fps

def vo_minus_bed(v, nov, sr=SR):
    """gap-audit audscore B1 formula (median VO-minus-(bed+sfx) dB over speech 100 ms frames)."""
    import librosa
    db = lambda x: 20 * np.log10(np.maximum(x, 1e-6)); hop = int(sr * 0.1)
    rv = librosa.feature.rms(y=v.astype(np.float32), frame_length=hop * 2, hop_length=hop)[0]
    rb = librosa.feature.rms(y=nov.astype(np.float32), frame_length=hop * 2, hop_length=hop)[0]
    sp = db(rv) > db(rv).max() - 25
    return float(np.median(db(rv[sp]) - db(rb[sp])))

def side_mid_db(y):
    """median over 100 ms frames of side-minus-mid level (stereo width of the whole mix)."""
    M = (y[0] + y[1]) / 2; S = (y[0] - y[1]) / 2; b = 4800; n = len(M) // b
    m = 20 * np.log10(np.sqrt((M[:n * b].reshape(n, b) ** 2).mean(1)) + 1e-9); s = 20 * np.log10(np.sqrt((S[:n * b].reshape(n, b) ** 2).mean(1)) + 1e-9)
    return float(np.median(s - m))
