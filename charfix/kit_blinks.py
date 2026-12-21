"""kit_blinks.py - blinks and glances for a kit cast from library heads (kit_draft has none, so extras held a dead stare).

For every kind in <KIT>/kit_draft.json: +blinkhalf, +blink, +lookL, +lookR of the common expressions, front, 3/4 and side,
through the same steps as every other card (facevariants -> turncards -> browfix -> edgefill). No +browup: on these heads a
raised brow would touch the hair (owner rule); bl_facealive skips a missing card.
usage: python3 kit_blinks.py LIB_FACE2 KITDIR [head,head]
"""
import os, sys, json, glob, shutil, tempfile
from multiprocessing import Pool
import cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import turncards as T, facevariants as FV, browfix as BF, edgefill as EF

KEYS = ['neutral', 'smile', 'happy', 'proud', 'skeptical', 'shock', 'surprise', 'grin', 'open_smile', 'content']
VARS = ('blinkhalf', 'blink', 'lookL', 'lookR')
GLASSES = ('archivist', 'fishwife', 'grandma', 'teen')      # lids drawn into the lens do not close cleanly: glances only
V19 = os.path.join(HERE, 'views19', 'face2cards')


def one(job):
    lib, kit, head, kinds = job
    cv2.setNumThreads(1)
    w = tempfile.mkdtemp(prefix=f'blk_{head}_'); src, var, out, fix = (os.path.join(w, x) for x in ('src', 'var', 'out', 'fix'))
    for d in (src, var, out, fix): os.makedirs(d)
    for k in KEYS + ['blink', 'blink_half']:
        for d in (V19, lib):
            p = os.path.join(d, f'{head}_h_{k}@F.png')
            if os.path.exists(p): shutil.copy(p, src); break
    shutil.copy(os.path.join(lib, f'{head}_h_back.png'), src); shutil.copy(os.path.join(src, f'{head}_h_neutral@F.png'), var)
    shutil.copy(os.path.join(lib, f'{head}_h_back.png'), var)
    FV.run(src, var, [head], KEYS)
    for p in glob.glob(os.path.join(var, '*+*')):
        if p[:-6].rsplit('+', 1)[1] not in (VARS[2:] if head in GLASSES else VARS): os.remove(p)
    ks = [k for k in T.kind_keys(var, head) if '+' in k]
    T.run(var, out, [head], ks)
    for p in glob.glob(os.path.join(var, '*+*@F.png')): shutil.copy(p, out)
    BF._kind((lib, out, fix, head))
    for p in glob.glob(os.path.join(fix, '*+*.png')): shutil.copy(p, out)
    bare, cy = BF.bare_heads(lib, head)
    for v, (im, _) in bare.items():
        pt = EF.patch(im, cy)
        if pt is None: continue
        for p in glob.glob(os.path.join(out, f'*+*@{v}.png')): T.save(EF.apply(T.load(p), im, pt), p)
    n = 0
    for p in glob.glob(os.path.join(out, '*+*.png')):
        for k in kinds: shutil.copy(p, os.path.join(kit, 'face2cards', k + os.path.basename(p)[len(head):])); n += 1
    shutil.rmtree(w); return head, kinds, n


def main():
    lib, kit = sys.argv[1:3]; heads = {}
    for k, r in json.load(open(os.path.join(kit, 'kit_draft.json')))['kinds'].items(): heads.setdefault(r['head'], []).append(k)
    if len(sys.argv) > 3: heads = {h: heads[h] for h in sys.argv[3].split(',')}
    with Pool(4) as p:
        for r in p.imap_unordered(one, [(lib, kit, h, k) for h, k in heads.items()]): print('BLINKS', *r, flush=True)


if __name__ == '__main__': main()
