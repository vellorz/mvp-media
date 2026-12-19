#!/usr/bin/env python3
"""synth_dissolves.py OUTDIR SEED - known-answer dissolve clips for the joins track (definitions v4 s3, rule 261).

Each clip blends two REAL moving segments of two different shots of one of the 7 reference videos
(outgoing shot keeps moving during the blend, incoming shot too), with a scripted blend curve of
duration D frames (D = 3..16; 0 = hard cut) and one of the curves linear / smoothstep / ease-in / ease-out.
Frame k of the dissolve (k = 0..D-1) gets incoming weight w = curve((k + 0.5) / D).
Truth length = number of frames with 0.03 < w < 0.97 (definitions v3/v4), truth start = first such frame.
Clip: PRE (14) frames of the outgoing shot, the D blend frames, POST (14) frames of the incoming shot,
built at 1080x1920 from frames-1080 (q2 jpg dumps of the source), re-encoded with x264 at the source's
bitrate (5.3 Mbit/s), then decoded to 540x960 q3 jpgs with the same ffmpeg command as the real dumps
(setup.sh). Output: OUTDIR/<clip>/f/fNNNN.jpg, OUTDIR/truth.json.
"""
import sys, os, json, csv, subprocess, shutil
import numpy as np, cv2

REC = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
VIDS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
PRE = POST = 14


def curve(kind, u):
    u = np.clip(u, 0, 1)
    if kind == 'linear': return u
    if kind == 'smoothstep': return 3 * u ** 2 - 2 * u ** 3
    if kind == 'ease-in': return u ** 2
    if kind == 'ease-out': return 1 - (1 - u) ** 2
    raise ValueError(kind)


def shots(vid):
    J = [(int(r['start_frame']), int(r['len_f'])) for r in csv.DictReader(open(REC + vid + '/joins.verified.csv'))]
    N = len(os.listdir('/root/work/%s/frames-1080' % vid))
    b = [1]
    out = []
    prev_end = 0
    for s, L in sorted(J):
        out.append((prev_end + 4, s - 4))
        prev_end = s + max(L, 1) - 1
    out.append((prev_end + 4, N - 3))
    return [x for x in out if x[1] - x[0] >= 50]


def main(out, seed):
    rng = np.random.default_rng(seed)
    os.makedirs(out, exist_ok=True)
    plan = []
    lengths = list(range(3, 17))
    kinds = ['linear'] * 4 + ['smoothstep'] * 4 + ['ease-in', 'ease-out']
    ci = 0
    for vid in VIDS:
        S = shots(vid)
        for j in range(9):
            D = 0 if j == 8 else int(lengths[(ci) % len(lengths)])
            kind = 'cut' if D == 0 else kinds[int(rng.integers(len(kinds)))]
            ci += 1
            T = PRE + D + POST
            a, b = rng.choice(len(S), 2, replace=False)
            sa, sb = S[a], S[b]
            if sa[1] - sa[0] < T or sb[1] - sb[0] < T:
                continue
            xa = int(rng.integers(sa[0], sa[1] - T + 1)); xb = int(rng.integers(sb[0], sb[1] - T + 1))
            plan.append(dict(clip='%s_%02d' % (vid[:2], j), vid=vid, D=D, kind=kind, out_from=xa, in_from=xb, T=T))
    truth = []
    for p in plan:
        d = os.path.join(out, p['clip']); os.makedirs(d + '/f', exist_ok=True)
        w = np.zeros(p['T'])
        if p['D'] == 0:
            w[PRE:] = 1.0
        else:
            k = np.arange(p['D'])
            w[PRE:PRE + p['D']] = curve(p['kind'], (k + 0.5) / p['D'])
            w[PRE + p['D']:] = 1.0
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-',
                                '-c:v', 'libx264', '-b:v', '5300k', '-maxrate', '6500k', '-bufsize', '10000k', '-pix_fmt', 'yuv420p',
                                '-preset', 'medium', d + '/clip.mp4'], stdin=subprocess.PIPE)
        for k in range(p['T']):
            A = cv2.imread('/root/work/%s/frames-1080/f%04d.jpg' % (p['vid'], p['out_from'] + k)).astype(np.float32)
            B = cv2.imread('/root/work/%s/frames-1080/f%04d.jpg' % (p['vid'], p['in_from'] + k)).astype(np.float32)
            I = (1 - w[k]) * A + w[k] * B
            enc.stdin.write(np.clip(I + 0.5, 0, 255).astype(np.uint8).tobytes())
        enc.stdin.close(); enc.wait()
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d + '/clip.mp4', '-vsync', '0', '-vf', 'scale=540:960', '-q:v', '3', d + '/f/f%04d.jpg'], check=True)
        os.remove(d + '/clip.mp4')
        inr = [i + 1 for i in range(p['T']) if 0.03 < w[i] < 0.97]
        first_in = PRE + 1  # first frame with any incoming picture (1-based)
        t = dict(p, weights=[round(float(x), 4) for x in w], true_start=(inr[0] if inr else first_in), true_len=len(inr),
                 # recorded guess for the window (like a by-eye log): start +-1, length +-2
                 guess_start=(inr[0] if inr else first_in) + int(rng.integers(-1, 2)),
                 guess_len=(max(1, len(inr) + int(rng.integers(-2, 3))) if inr else 0))
        truth.append(t)
        print(t['clip'], t['kind'], t['D'], t['true_start'], t['true_len'], flush=True)
    json.dump(truth, open(os.path.join(out, 'truth.json'), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]))
