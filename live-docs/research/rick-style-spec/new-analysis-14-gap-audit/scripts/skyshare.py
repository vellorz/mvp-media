"""Openness proxy (gap audit G32): share of 1 fps frames that show sky (smooth blue-ish or bright pale region in the top 60 %
covering >= 5 % of the frame), and the median sky share. Also 'flat wall' frames: top 60 % mostly one smooth/patterned
vertical surface is not detected directly; we report sky only. usage: skyshare.py VIDEO..."""
import cv2, numpy as np, sys, subprocess, statistics as st, os
def frames(v):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', 'fps=1,scale=180:320', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    n = len(p) // (180 * 320 * 3)
    return np.frombuffer(p[:n * 180 * 320 * 3], np.uint8).reshape(n, 320, 180, 3)
for v in sys.argv[1:]:
    F = frames(v); sh = []
    for im in F:
        top = im[:192]; g = cv2.cvtColor(top, cv2.COLOR_BGR2GRAY).astype(np.float32)
        grad = cv2.blur(np.abs(cv2.Laplacian(g, cv2.CV_32F)), (5, 5))
        hsv = cv2.cvtColor(top, cv2.COLOR_BGR2HSV); H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
        blue = (H >= 90) & (H <= 135) & (S > 40) & (V > 90)
        pale = (V > 200) & (S < 40)
        warm_sky = (V > 170) & (H < 25) & (S < 140)   # sunset / golden haze
        sky = (blue | pale | warm_sky) & (grad < 4)
        sh.append(sky.sum() / (320 * 180))
    a = np.array(sh)
    print(os.path.basename(v), 'frames', len(a), 'sky>=5%%: %.2f' % (a >= 0.05).mean(), 'median sky %.3f' % np.median(a), flush=True)
