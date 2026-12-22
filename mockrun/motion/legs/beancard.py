"""beancard.py (track M): the bean silhouette of a torso card WITHOUT the two leg-top tabs some kits still paint under it.
C's destub.py removes them from the PNGs (owner Dec 20 22:23Z), but the baker kits reached the J3/J5/J6 blends with tabs, and every tool
that asked 'where does the body end?' got the tab end, .05 HW too low (J5 S20 f1477: legs hung under a gap). Import, do not run."""
import numpy as np
_A = {}; TABW = .085      # HW: a painted run this narrow under the bean is a leg tab (.062 HW stroke), not body
def image_of(o):
    # material_slots, NOT data.materials: turned cards share one mesh and carry their own art in an object-linked slot, so
    # data.materials returned the FRONT card's art for every turned card
    for m in [sl.material for sl in o.material_slots]:
        if m and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == 'TEX_IMAGE' and n.image and n.image.size[0]: return n.image
    return None
def _runs(row):
    d = np.diff(np.concatenate(([0], row.astype(np.int8), [0]))); return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))
def raw(im):
    w, h = im.size; a = np.empty(w * h * 4, dtype=np.float32); im.pixels.foreach_get(a); return a.reshape(h, w, 4)
def bean(o, HW):
    """(alpha bool array row 0 = bottom, tab mask) of card o; HW in the card's own world units"""
    im = image_of(o)
    if im is None: return None, None
    pxhw = im.size[0] * HW / o.dimensions.x if o.dimensions.x else im.size[0] / 2
    k = (im.name, round(pxhw))
    if k not in _A:
        A = raw(im)[:, :, 3] > .5; tab = np.zeros_like(A)
        for r in np.nonzero(A.any(1))[0]:
            R = _runs(A[r])
            if any(b - a >= TABW * pxhw for a, b in R): break      # first real body row: everything under it is tab
            for a, b in R: tab[r, a:b] = True
        if tab.any(1).sum() < .025 * pxhw: tab[:] = False           # a few narrow rows are the bean's own round tip
        _A[k] = (A & ~tab, tab)
    return _A[k]
def destub(o, HW):
    """clear the tabs in the packed image itself; returns pixels cleared"""
    B, tab = bean(o, HW)
    if B is None or not tab.any(): return 0
    im = image_of(o); P = raw(im); im_a = P[:, :, 3]; n = int(tab.sum())
    ys = np.nonzero(tab.any(1))[0]; im_a[:ys.max() + 1] = 0        # antialiased tab edges too
    im.pixels.foreach_set(P.ravel()); im.update(); im.pack()
    return n
