import json, os, sys, numpy as np, pytest
from PIL import Image
R = os.path.join(os.path.dirname(__file__), '..'); sys.path.insert(0, R)
import hats as H
K = os.path.join(R, 'kit_draft', 'face2cards'); L = os.path.join(R, 'hatlayers')
im = lambda p: np.array(Image.open(p))


@pytest.mark.parametrize('kind', H.WEAR)
def test_layers_are_complete_and_the_card_wears_the_layer(kind):
    for v, f in (('F', 'neutral@F'), ('QR', 'neutral@QR'), ('QL', 'neutral@QL'), ('PR', 'neutral@PR'), ('PL', 'neutral@PL'), ('B', 'back@B')):
        m, h, u = (im(f'{L}/{kind}/{v}_{w}.png') for w in ('mask', 'hat', 'under')); c = im(f'{K}/{kind}_h_{f}.png').astype(int); s = m > 250
        assert m.shape == h.shape[:2] == u.shape[:2] == c.shape[:2] and s.sum() > 30000
        assert not m[:2].any() and not m[:, :2].any() and not m[:, -2:].any()          # not cut off by the card
        assert np.abs(c[s][:, :3] - h[s][:, :3]).mean() < 2 and c[s][:, 3].min() > 250


@pytest.mark.parametrize('kind', H.WEAR)
def test_hat_ends_above_the_brows(kind):
    """brows sit within 170 px of the middle; below the hat there must be bare head before the next ink (Rick: .06 head widths = 48 px)"""
    if kind in ('dad', 'rainman', 'hatman'): pytest.skip('hair shows under the hat; brow to hair is covered by test_newfaces')
    for f in ('neutral@F', 'surprise@F', 'happy@QR'):
        c = im(f'{K}/{kind}_h_{f}.png')[..., :3].astype(int).mean(2); m = im(f'{L}/{kind}/{f.split("@")[1]}_mask.png') > 20
        for x in range(380, 650, 10):
            y = np.where(m[:, x])[0].max() + 6; assert (c[y:y + 44, x] > 120).all(), (f, x)
