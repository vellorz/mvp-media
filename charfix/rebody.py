"""Rebuild <kind>_body.png (full front card) = <kind>_blegs.png under <kind>_btop.png, after feet.py / destub.py, so the full
card has the same stub feet and tab-free hem as the split cards (newchar.py composite).
usage: python3 rebody.py BODYDIR kind[,kind|all]"""
import os, sys, glob
import numpy as np
from PIL import Image
d, ks = sys.argv[1], sys.argv[2]
if ks == 'all': ks = sorted({os.path.basename(p)[:-9] for p in glob.glob(os.path.join(d, '*_btop.png'))})
else: ks = ks.split(',')
for k in ks:
    lp, tp = os.path.join(d, f'{k}_blegs.png'), os.path.join(d, f'{k}_btop.png')
    if not (os.path.exists(lp) and os.path.exists(tp)): print('REBODY', k, 'SKIP'); continue
    c = Image.new('RGBA', Image.open(tp).size, (0, 0, 0, 0))
    c.alpha_composite(Image.open(lp).convert('RGBA')); c.alpha_composite(Image.open(tp).convert('RGBA'))
    c.save(os.path.join(d, f'{k}_body.png')); print('REBODY', k)
