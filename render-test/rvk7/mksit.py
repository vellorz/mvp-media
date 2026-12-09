# seated body card from the kind's CURRENT standing body (owner 0:20: clothes must not change when sitting)
# torso kept 1:1; legs below the hem compressed to K of their length (thighs foreshortened toward the lens), feet stay on the bottom row
import sys, numpy as np
from PIL import Image
K = 0.78
for kind in sys.argv[1:]:
    im = Image.open(f'/root/cc/tex/{kind}_body.png').convert('RGBA'); a = np.array(im)
    H, W = a.shape[:2]; al = a[:, :, 3] > 40
    w = al.sum(1); top = int(np.argmax(w > 0)); mx = w.max()
    hem = next(r for r in range(top + int(0.2 * (H - top)), H) if w[r] < 0.4 * mx)
    bot = H - 1 - int(np.argmax(al[::-1].any(1)))
    torso = im.crop((0, 0, W, hem)); legs = im.crop((0, hem, W, bot + 1))
    nl = max(1, int(round(legs.height * K)))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.alpha_composite(legs.resize((W, nl), Image.LANCZOS), (0, hem))
    out.alpha_composite(torso, (0, 0))   # torso keeps its place; the character drops by drop_frac of the card's top..feet span
    out.save(f'/root/cc/p7/sit/{kind}_bodysit.png')
    print('SIT', kind, 'H', H, 'top', top, 'hem', hem, 'bot', bot, 'leglen_px', legs.height, '->', nl, 'drop_frac', round((legs.height - nl) / (bot - top), 3))
