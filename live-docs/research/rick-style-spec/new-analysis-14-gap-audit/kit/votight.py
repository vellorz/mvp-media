"""PV1 (proposed, G43): Rick's narration is near-continuous. Same tool on 10 Rick final mixes vs 6 of ours (demucs vocals,
silence = 22 dB under the p90 frame level): pauses >= 250 ms per video Rick 0-1, ours 7-25 (rvk4 25); silent share Rick 1-5 %,
ours 6-19 %. Rick's pauses are trimmed to ~0.1 s and the voice reads at its natural rate; we sped the take up 1.19x and kept gaps.
This tool shortens every pause in a raw take, then (optional) time-stretches to a target length.
  python3 votight.py RAW.wav OUT.wav [--target SEC] [--maxgap 0.14] [--endgap 0.16]
Pauses after sentence ends (detected as the longest 30 % of gaps) keep --endgap, others --maxgap; 12 ms crossfades.
Prints the before/after pause counts with the same measure as scripts (gap-audit G43)."""
import sys, subprocess, argparse, numpy as np, soundfile as sf, tempfile, os
# G44 (Dec 6): Rick's VO level is even: std of voiced-frame RMS dB 2.7-3.5 (10 videos, demucs vocals of final mixes); ours 5.2-7.0
# (rvk4 6.0, ams/ldn 3.5). This chain brought the tightened rvk take from ~6.7 to 3.0.
COMP = "acompressor=threshold=-28dB:ratio=6:attack=3:release=60:makeup=9dB,alimiter=limit=0.9"
def load(p, sr=48000):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy(), sr
def frames_db(x, sr, hop_s=0.01, win_s=0.025):
    hop = int(sr * hop_s); win = int(sr * win_s); e = np.sqrt(np.convolve(x ** 2, np.ones(win) / win, "same")[::hop] + 1e-12)
    return 20 * np.log10(e), hop
def silences(x, sr, rel=22, min_s=0.10):
    db, hop = frames_db(x, sr); th = np.percentile(db[db > -80], 90) - rel; act = db > th
    idx = np.where(act)[0]; a, b = idx[0], idx[-1]; out = []; i = a
    while i <= b:
        if not act[i]:
            j = i
            while j <= b and not act[j]: j += 1
            if (j - i) * hop / sr >= min_s: out.append((i * hop, j * hop))
            i = j
        else: i += 1
    return out, a * hop, (b + 1) * hop
def count(x, sr):
    s, _, _ = silences(x, sr, 22, 0.10); d = np.array([(b - a) / sr for a, b in s]) if s else np.zeros(1)
    return dict(p100=int((d >= 0.10).sum()), p150=int((d >= 0.15).sum()), p250=int((d >= 0.25).sum()))
def tighten(x, sr, maxgap=0.14, endgap=0.16, fade=0.012):
    s, a0, b0 = silences(x, sr); lens = np.array([(b - a) / sr for a, b in s])
    cut = np.percentile(lens, 70) if len(lens) else 1
    out = [x[max(0, a0 - int(0.05 * sr)):s[0][0]]] if s else [x]; f = int(fade * sr); ramp = np.linspace(0, 1, f, dtype=np.float32)
    for k, (a, b) in enumerate(s):
        keep = endgap if lens[k] >= cut else maxgap
        L = b - a; K = min(L, int(keep * sr))
        seg = np.concatenate([x[a:a + K // 2], x[b - (K - K // 2):b]]) if K < L else x[a:b]
        out.append(seg)
        nxt = s[k + 1][0] if k + 1 < len(s) else min(len(x), b0 + int(0.25 * sr))
        out.append(x[b:nxt])
    y = out[0]
    for seg in out[1:]:
        if len(y) > f and len(seg) > f:
            seg = seg.copy(); seg[:f] = seg[:f] * ramp + y[-f:] * (1 - ramp); y = np.concatenate([y[:-f], seg])
        else: y = np.concatenate([y, seg])
    return y
def stretch(y, sr, target):
    t = len(y) / sr / target
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, "i.wav"), os.path.join(d, "o.wav"); sf.write(i, y, sr)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-af", f"rubberband=tempo={t:.4f}:formant=preserved:pitch=1", o], check=True)
        z, _ = sf.read(o, dtype="float32")
    return z, t
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("raw"); ap.add_argument("out"); ap.add_argument("--target", type=float)
    ap.add_argument("--maxgap", type=float, default=0.14); ap.add_argument("--endgap", type=float, default=0.16)
    ap.add_argument("--comp", action="store_true", help="PV2: even loudness like Rick (voiced-frame level std ~3 dB)"); A = ap.parse_args()
    x, sr = load(A.raw); print("BEFORE", round(len(x) / sr, 2), "s", count(x, sr))
    y = tighten(x, sr, A.maxgap, A.endgap); print("TIGHT ", round(len(y) / sr, 2), "s", count(y, sr))
    if A.target: y, t = stretch(y, sr, A.target); print(f"STRETCH tempo {t:.3f} ->", round(len(y) / sr, 2), "s", count(y, sr))
    sf.write(A.out, y, sr)
    if A.comp:
        tmp = A.out + ".c.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", A.out, "-af", COMP, tmp], check=True); os.replace(tmp, A.out); print("COMP", COMP)
    print("WROTE", A.out)
