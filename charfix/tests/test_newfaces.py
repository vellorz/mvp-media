import os, sys, numpy as np, pytest
from PIL import Image
R = os.path.join(os.path.dirname(__file__), '..'); sys.path[:0] = [R]
import newfaces as N
ALL = [(kit, c) for kit, v in N.USE.items() for c in v]


@pytest.mark.parametrize('kit,kind', ALL)
def test_ink_stays_on_the_face_and_off_the_hair(kit, kind):
    b, at = N.bare(N.neutral(os.path.join(R, kit, 'face2cards'), kind, 'QR')); h, w = b.shape[:2]; cy = N.CY + h - 1024
    Y, X = np.mgrid[0:h, 0:w]; hair = (b[..., :3].astype(int).mean(2) < 190) & (((X - 512) / 372) ** 2 + ((Y - cy) / 352) ** 2 < 1.05) & (Y < at[1])
    for k in N.USE[kit][kind].split():
        im = N.draw(b, at, k, kind in N.TIGHT, browup=18); d = np.abs(im.astype(int) - b).sum(2) > 60
        assert not (d & (((X - 512) / 382) ** 2 + ((Y - cy) / 366) ** 2 > 1)).any(), k + ' leaves the head'
        ink = d & (Y < at[1] - 30) & (im[..., :3].astype(int).mean(2) < 90)
        if ink.any() and hair.any():
            D = N.cv2.distanceTransform((~hair).astype(np.uint8), N.cv2.DIST_L2, 5); assert D[ink].min() > 8, (k, D[ink].min())


def test_blink_really_shuts_the_eyes():
    b, at = N.bare(N.neutral(os.path.join(R, 'kit_lisbon', 'face2cards'), 'monk', 'F'))
    for k in set(N.FACES) - N.SHUT: assert np.abs(N.draw(b, at, k).astype(int) - N.draw(b, at, k, lid=1.)).sum() > 1e5, k
