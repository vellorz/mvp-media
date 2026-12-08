# G165 strip: Rick (top) vs ours rickpack v2 (bottom), every 8th frame, word stamps (Rick onsets shifted to f0 = 14.24 s); < 300 KB
import os
from PIL import Image, ImageDraw
W_ = [(14.24, 'Then'), (15.2, 'one'), (15.48, 'strange'), (16.04, 'rule'), (16.44, 'Every'), (17.8, 'comes'), (18.6, 'exactly'), (19.24, '15'),
      (19.72, 'minutes'), (20.44, 'wait'), (20.88, 'door'), (21.36, 'stopwatch')]
wf = {round((t - 14.24) * 30): w for t, w in W_}
G = '/root/g165'; fs = list(range(0, 240, 8)); w, h = 72, 128
o = Image.new('RGB', (w * len(fs), 2 * h + 14), (0, 0, 0)); d = ImageDraw.Draw(o)
for i, f in enumerate(fs):
    o.paste(Image.open(f'/root/g163/rk/rk_{f + 1:04d}.png').convert('RGB').resize((w, h)), (w * i, 14))
    o.paste(Image.open(f'{G}/v2/f_{f:04d}.png').convert('RGB').resize((w, h)), (w * i, 14 + h))
    lab = [v for k, v in wf.items() if f <= k < f + 8]; d.text((w * i + 2, 1), f'f{f}' + (' ' + lab[0] if lab else ''), fill=(255, 255, 0))
out = G + '/g165_rickpack_shot_strip.jpg'; q = 75
while True:
    o.save(out, quality=q)
    if os.path.getsize(out) < 300000 or q < 30: break
    q -= 10
print(out, os.path.getsize(out))
