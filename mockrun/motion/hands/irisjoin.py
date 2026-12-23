"""irisjoin.py A_FRAMES B_FRAMES OUT u v [n]: Rick's way through an eyepiece (34 f1843-1859). The through-view opens as a ragged round window at the glass (u, v = its place in the picture, 0..1) and grows over n = 16 frames until it is the whole picture.
A_FRAMES = the last n frames of the person looking, B_FRAMES = the first n frames of what they see, both moving on; same size, sorted by name. Writes n joined frames."""
import sys, os, glob, numpy as np
from PIL import Image, ImageFilter, ImageDraw
W_ = [.07, .08, .10, .14, .19, .26, .34, .44, .56, .68, .84, .98, 1.12, 1.27, 1.52, 1.9]      # width of the window as a share of the picture's width, read off his 16 frames
def main(a, b, out, u, v, n=16):
    g = lambda d: sorted(sum((glob.glob(os.path.join(d, e)) for e in ('*.png', '*.jpg')), [])); A, B = g(a)[-n:], g(b)[:n]; assert len(A) == len(B) == n, 'both sides need %d frames' % n; os.makedirs(out, exist_ok=True)
    for i, (p, q) in enumerate(zip(A, B)):
        x, y = Image.open(p).convert('RGB'), Image.open(q).convert('RGB'); w, h = x.size; k = i * 15 / (n - 1.); j = min(14, int(k)); d = W_[j] + (W_[j + 1] - W_[j]) * (k - j); s = min(1, i / (n * .7)); s = s * s * (3 - 2 * s); cx, cy = w * (u + (.5 - u) * s), h * (v + (.5 - v) * s); t = np.linspace(0, 2 * np.pi, 90, endpoint=False); r = d * w / 2 * (1 + .030 * np.sin(5 * t + 1) + .022 * np.sin(9 * t) + .012 * np.sin(14 * t + 2)); P = [(cx + a_ * np.cos(c), cy + a_ * np.sin(c)) for a_, c in zip(r, t)]
        m = Image.new('L', (w, h)); ImageDraw.Draw(m).polygon(P, fill=255); sh = m.filter(ImageFilter.GaussianBlur(max(2, d * w * .035))).point(lambda z: int(z * .55)); x = Image.composite(Image.new('RGB', (w, h), (18, 12, 10)), x, sh)
        if d < 1.6:      # the through-view is the whole picture made smaller while the window is small
            z = max(.45, min(1, d)); y2 = y.resize((max(1, int(w * z)), max(1, int(h * z))), Image.LANCZOS); y = Image.new('RGB', (w, h)); y.paste(y2, (int(cx - y2.width / 2), int(cy - y2.height / 2))) if z < 1 else y.paste(y2)
        x.paste(y, (0, 0), m); ImageDraw.Draw(x).line(P + P[:2], fill=(196, 150, 84), width=max(2, int(w * .010)), joint='curve'); x.save(os.path.join(out, 'i%04d.png' % i))
    print('IRISJOIN OK', n)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]) if len(sys.argv) > 6 else 16)
