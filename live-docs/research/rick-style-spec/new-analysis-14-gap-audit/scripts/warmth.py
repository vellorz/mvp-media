"""Light warmth proxy (gap audit G33): per 1 fps frame, (R-B)/(R+B) of the bright-but-not-clipped pixels (luma p80-p97),
and of the shadows (luma p5-p25). Positive = warm. usage: warmth.py VIDEO..."""
import numpy as np, sys, subprocess, os
for v in sys.argv[1:]:
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', 'fps=1,scale=180:320', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    n = len(p) // (180 * 320 * 3); F = np.frombuffer(p[:n * 180 * 320 * 3], np.uint8).reshape(n, -1, 3).astype(np.float32) / 255
    hi = []; lo = []
    for im in F:
        L = im.mean(1); a, b, c, d = np.percentile(L, [80, 97, 5, 25])
        H = im[(L >= a) & (L <= b)]; S = im[(L >= c) & (L <= d)]
        if len(H): hi.append(((H[:, 0] - H[:, 2]) / (H[:, 0] + H[:, 2] + 1e-3)).mean())
        if len(S): lo.append(((S[:, 0] - S[:, 2]) / (S[:, 0] + S[:, 2] + 1e-3)).mean())
    print(os.path.basename(v), 'hi_warm %.3f lo_warm %.3f split %.3f' % (np.median(hi), np.median(lo), np.median(hi) - np.median(lo)), flush=True)
