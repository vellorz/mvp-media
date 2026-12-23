"""the music director's nightshirt losing its colour from the top down: drn1, drn2, drn3 from the night0 cards (same cloth, same cut)"""
import glob, os
import numpy as np
from PIL import Image
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards', 'bodycards')
for p in glob.glob(H + '/night0_*.png'):
    im = np.asarray(Image.open(p).convert('RGBA')).astype(np.float32); a = im[..., 3] > 8; ys = np.where(a.any(1))[0]; y0, y1 = ys[0], ys[-1]
    g = im[..., :3] @ np.array([.3, .59, .11], np.float32); lift = np.where(g > 90, np.clip(g * 1.05 + 14, 0, 250), g); grey = np.stack([lift, lift, np.minimum(lift * 1.01, 255)], -1)      # the ink stays ink
    v = (np.arange(im.shape[0]) - y0) / max(1, y1 - y0)
    for n, cut in ((1, .45), (2, .82), (3, 1.2)):
        k = np.clip((cut - v) / .05 + .5, 0, 1)[:, None, None] if 'hand' not in p else float(n == 3); o = im.copy(); o[..., :3] = im[..., :3] * (1 - k) + grey * k
        Image.fromarray(o.astype(np.uint8)).save(p.replace('night0_', 'drn%d_' % n))
