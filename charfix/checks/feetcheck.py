"""Feet v2 + hem check (owner Dec 20 22:23). PASS when, in BODYDIR:
  - (REVIEW only) leg cards whose foot widens gradually like a disc are listed for a visual look,
  - no ghost (half-opacity) leg remains,
  - no torso card has a tab hanging below the bean (destub finds nothing to remove).
usage: python3 checks/feetcheck.py BODYDIR[,BODYDIR..]      exit 0 PASS / 1 FAIL"""
import os, sys, glob
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import feet, destub
bad, review, n = [], [], 0
for d in sys.argv[1].split(','):
    for p in sorted(glob.glob(os.path.join(d, '*_blegs*.png'))):
        n += 1
        rgba = np.array(Image.open(p).convert('RGBA'))
        if not np.array_equal(feet.solid_legs(rgba)[..., 3], rgba[..., 3]): bad.append((os.path.basename(p), 'ghost leg'))
        nd = feet.disc_feet(rgba)
        if nd: review.append((os.path.basename(p), '%d disc-like foot' % nd))
    for p in sorted(glob.glob(os.path.join(d, '*_btop*.png'))):
        n += 1
        _, px = destub.destub(np.array(Image.open(p).convert('RGBA')))
        if px > 40: bad.append((os.path.basename(p), 'hem tab %d px' % px))
for b in bad: print('FEETCHECK FAIL', *b)
# the disc-shape test is a heuristic (it catches ~half the old discs and also fires on crossing-feet walk frames where two
# stubs overlap), so it only lists cards for a visual look; it does not fail the check
for r in review: print('FEETCHECK REVIEW', *r)
print('FEETCHECK', 'PASS' if not bad else 'FAIL', n, 'cards', len(bad), 'faults')
sys.exit(1 if bad else 0)
