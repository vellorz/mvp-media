"""hatlayers/make.py: caps as their own layer, for hats that lift, lag and land crooked (track M). Same canvas as the face cards; the cap is
in the same place on every expression of a view. <view>_mask.png (white = cap with its ink), <view>_hat.png (the cap itself, cut out),
<view>_under.png (bare head with hair, no face). usage: python3 make.py BALDDIR KITDIR      BALDDIR = soldier cards of git 2b2d012a (before armycap.py)
Soldiers are the only people who wear a hat: the boy's ear flaps are part of his hair card, bakers, family and queue are bareheaded."""
import os, sys, numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..'))
import armycap as C, turncards as T, newfaces as N
bald, kit = sys.argv[1:3]; back = T.load(f'{bald}/soldier_h_back.png'); cy = T.disc_cy(back); out = os.path.join(H, 'soldier')
for v, f in (('F', 'neutral@F'), ('QR', 'neutral@QR'), ('PR', 'neutral@PR'), ('B', 'back@B')):
    b = T.load(f'{bald}/soldier_h_{f}.png'); rgb, a = C.layer(v[0], cy, b.shape[:2]); hc, ha = C.hair(back, v[0], cy)
    if v in ('F', 'QR'): b = N.bare(b)[0]
    u = b.astype(np.float32); u[..., :3] = hc * ha + u[..., :3] * (1 - ha); hat = np.dstack([rgb / np.maximum(a, 1e-4), a * 255]).clip(0, 255).round().astype(np.uint8)
    for w, im in (('mask', (a[..., 0] * 255).round().astype(np.uint8)), ('hat', hat), ('under', u.round().astype(np.uint8))):
        for vv, x in ((v, im), (v[0] + 'L', im[:, ::-1])) if v[-1] == 'R' else ((v, im),): Image.fromarray(x).save(f'{out}/{vv}_{w}.png')
    card = T.load(f'{kit}/soldier_h_{f}.png').astype(int); m = a[..., 0] > .99; print(v, b.shape, card.shape, 'cap equals the card within', int(np.abs(card[m][:, :3] - hat[m][:, :3].astype(int)).max()) if card.shape == b.shape else 'SIZE')
