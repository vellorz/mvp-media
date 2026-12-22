import os, sys, numpy as np, pytest
from PIL import Image
R = os.path.join(os.path.dirname(__file__), '..'); sys.path[:0] = [R, os.path.join(R, 'checks')]
import queuecast as Q, stancecards as SC, wrapcostume as WC
B = os.path.join(R, 'kit_draft', 'bodycards')


@pytest.mark.parametrize('q', ['OLD', 'NOW'])
def test_nobody_in_a_queue_shares_an_outfit_and_neighbours_share_no_head_or_legs(q):
    c = Q.CAST[q]; assert len({x[1] for x in c}) == len(c)
    for a, b in zip(c, c[1:]): assert a[0] != b[0] and a[2][0] != b[2][0]
    assert all(x[1] in Q.COST and x[2][0] in SC.STANCES for x in c)
    assert len({(x[2][0], *x[2][1:]) for x in c}) == len(c)


def look(cos, view):
    n = f'crowd1_btop{view}.png'; im = WC.card(np.array(Image.open(os.path.join(B, n)).convert('RGBA')), cos, WC.yaw_of(n)); return im[..., :3][im[..., 3] > 200].mean(0)


@pytest.mark.parametrize('q', ['OLD', 'NOW'])
def test_neighbours_differ_in_colour_from_the_side(q):
    v = [look(x[1], '_y-060') for x in Q.CAST[q]]
    assert min(np.linalg.norm(a - b) for a, b in zip(v, v[1:])) > 25, [round(float(np.linalg.norm(a - b))) for a, b in zip(v, v[1:])]
