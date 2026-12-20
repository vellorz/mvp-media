"""Torso cards end at the bean (owner Dec 20 22:23: "a little piece of the body sticking out from the bottom of the torso that
doesn't look connected to the leg"). The approved btop cards carry two short leg-top stubs under the bean; once the legs move
(walk, longer rig legs) they float. This clears every thin part hanging below the bean on <kind>_btop*.png (front, back, q,
every _btop_y+NNN turn) and *_armsX* is untouched. The leg cards already start under the torso (blegs top ~ row 413).
usage: python3 destub.py BODYDIR kind[,kind|all]"""
import os, sys, glob
import numpy as np, cv2
from PIL import Image


def destub(rgba):
    a = (rgba[..., 3] > 0).astype(np.uint8)
    if not a.any(): return rgba, 0
    bean = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(bean, 8)
    if n < 2: return rgba, 0
    big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    bean = lab == big
    yb = np.nonzero(bean.any(1))[0].max()
    H = a.shape[0]
    below = np.zeros_like(bean); below[yb - 8:] = True
    # keep the bean's own outline ring (within 3 px of the opened bean), drop what hangs below it
    near = cv2.dilate(bean.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))) > 0
    drop = (a > 0) & below & ~near
    out = rgba.copy(); out[drop, 3] = 0
    return out, int(drop.sum())


if __name__ == '__main__':
    d, ks = sys.argv[1], sys.argv[2]
    if ks == 'all':
        ks = sorted({os.path.basename(p).split('_btop')[0] for p in glob.glob(os.path.join(d, '*_btop.png'))})
    else: ks = ks.split(',')
    for k in ks:
        tot = 0
        for p in sorted(glob.glob(os.path.join(d, f'{k}_btop*.png'))):
            rgba = np.array(Image.open(p).convert('RGBA'))
            out, nd = destub(rgba); tot += nd
            if nd: Image.fromarray(out).save(p)
        print('DESTUB', k, 'px removed', tot, flush=True)
