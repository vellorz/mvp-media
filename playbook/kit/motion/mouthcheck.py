"""mouthcheck.py X.blend OUT.json: a face drawing with two mouths (Dec 23, S17: the yawning man had a second mouth at the chin; three small previews were passed with it).
Every face picture that can be shown is read once. A mouth is found by its pink (tongue, lips). Two pink spots on one face = FAIL TWOMOUTHS; two blushing cheeks at the same height don't count.
LIMIT: a second mouth that is only a black line is not seen, because moustaches, soot, freckles and chin lines look the same."""
import bpy, sys, os, re, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
SPOT, SIDE = .0004, 256                      # smallest pink spot (share of the face width squared), size the picture is read at
def label(m):
    """list of the connected spots of a yes/no picture, as arrays of (y, x)"""
    m = m.copy(); out = []
    for y, x in zip(*np.nonzero(m)):
        if not m[y, x]: continue
        m[y, x] = False; st, q = [(y, x)], []
        while st:
            a, b = st.pop(); q.append((a, b))
            for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= c < m.shape[0] and 0 <= d < m.shape[1] and m[c, d]: m[c, d] = False; st.append((c, d))
        out.append(np.array(q))
    return out
def wide(m, k):
    for _ in range(k): n = m.copy(); n[1:] |= m[:-1]; n[:-1] |= m[1:]; n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]; m = n
    return m
def mouths(im):
    """pink spots (x, y from the top, size) in shares of the white of the face; None: no white face in this picture"""
    a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(im.size[1], im.size[0], 4)[::-1]; s = max(1, max(im.size) // SIDE); a = a[s // 2::s, s // 2::s]
    r, g, b, al = np.moveaxis(a, 2, 0); L = label((al > .5) & (a[..., :3].min(2) > .72)); sk = max(L, key=len, default=np.zeros((0, 2)))
    if len(sk) < .02 * al.size: return None
    (y0, x0), (y1, x1) = sk.min(0), sk.max(0); w, h = x1 - x0, y1 - y0; pink = (al > .5) & (r > .59) & (g < .59) & (b < .67) & (r - g > .21) & (b > g - .04); Y, X = np.indices(pink.shape); pink &= (Y > y0 + .4 * h) & (Y < y1 + .06 * w) & (X > x0) & (X < x1); out = []
    for q in label(wide(pink, max(1, round(.012 * w)))):
        q = q[pink[q[:, 0], q[:, 1]]]
        if len(q) >= SPOT * w * w: out.append((round((q[:, 1].mean() - x0) / w, 2), round((q[:, 0].mean() - y0) / h, 2), round(len(q) / w / w, 4)))
    return out
if __name__ == '__main__':
    kitrig.adopt(); use = {}; F = []; tested = 0
    for o in bpy.data.objects:
        if o.type != 'MESH' or '_d_' not in o.name or '_SHW' in o.name or not R.ever(o): continue
        for m in [s.material for s in o.material_slots]:      # not data.materials: turned faces carry their own picture on the object
            for n in m.node_tree.nodes if m and m.use_nodes else []:
                if n.type == 'TEX_IMAGE' and n.image and n.image.size[0]: use.setdefault(n.image.name, set()).add(o.name.split('_d_')[0])
    for name, who in sorted(use.items()):
        z = mouths(bpy.data.images[name])
        if z is None: continue
        tested += 1; z = [p for p in z if not any(q is not p and abs(p[1] - q[1]) < .025 and abs(p[0] - q[0]) > .2 and .5 < p[2] / q[2] < 2 for q in z)]
        if len(z) > 1: F.append(dict(kind='TWOMOUTHS', image=name, who=sorted(who), spots=z))
    R.finish('MOUTHCHECK', F, tested, '%d face pictures of %d read, %d faults' % (tested, len(use), len(F)))
    for x in F: print('   TWOMOUTHS', x['image'], 'on', ', '.join(x['who']), 'pink at', x['spots'])
    json.dump(dict(faults=F, tested=tested), open(sys.argv[-1], 'w'), default=str); sys.stdout.flush(); os._exit(0)
