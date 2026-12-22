"""queuecast.py: everybody in a queue gets an outfit of his own (draft fault 3: "on day three they wear one outfit").
Costumes are angle/height maps like wrapcostume.py, so they hold on every turn. OLD = 1830s Lisbon (S17-S18), NOW = today's queue (S22).
CAST: person number -> (head kind of kit_draft, costume, [legs, his left arm, his right arm]); neighbours never share a head, a colour or a stance.
usage: python3 queuecast.py BODYDIR OUTDIR JOBS.json      JOBS = [[source card name, costume, output name], ...]   (bl_queue.py calls this)
       python3 queuecast.py BODYDIR --sheet OUT.png"""
import os, sys, json
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image
import wrapcostume as WC
from wrapcostume import INK

WHITE, GOLD, DARK = (244, 241, 234), (214, 170, 62), (62, 44, 52)


def coat(w, c, shirt, vest=None, pat=None, gap=18, buttons=None, belt=None, tie=None, double=False):
    """open or closed coat: lapels in a V, shirt or waistcoat in the gap"""
    th, v = np.abs(w.th), w.v; w.fill(v > -1, c, pat)
    w.fill(th < gap * (1.0 if vest else np.clip(1.25 - v / .5, 0, 1.25)), vest or shirt, None if not vest else 'shopman')
    w.fill(th < gap * np.clip(1 - v / .30, 0, 1), shirt)
    if tie: w.bar(0, 13, .05, .34, tie); w.dot(0, .06, 10, tie)
    for k in range(4 if buttons else 0):
        for t in ((-9, 9) if double else (0,)): w.dot(t, .42 + .125 * k, 8, buttons, ink=False)
    if belt: w.fill((v > .70) & (v < .77), belt); w.dot(0, .735, 15, GOLD)
    w.bar(180, 4, .55, 1, INK, ink=False)


def dress(w, c, pat=None, apron=None, collar=None, sash=None):
    th, v = np.abs(w.th), w.v; w.fill(v > -1, c, pat)
    if apron: w.fill((th < 46) & (v > .47), apron); w.fill((v > .45) & (v < .50), apron); w.bow(.475, apron)
    if sash: w.fill((v > .50) & (v < .58), sash); w.bow(.54, sash)
    if collar: w.fill(v < .10 + .16 * np.cos(np.radians(w.th * 1.0)) ** 2, collar)


def shirt(w, c, pat=None, braces=None, scarf=None, stripes=None, trousers=None, placket=True):
    th, v = np.abs(w.th), w.v; w.fill(v > -1, c, pat)
    for k in range(5 if stripes else 0): w.fill((v > .16 + .15 * k) & (v < .235 + .15 * k), stripes)
    if placket: w.bar(0, 4, .10, .80, INK, ink=False)
    if trousers: w.fill(v > .80, trousers)
    if braces:
        for sg in (-1, 1): w.bar(sg * 28, 17, 0, .82, braces); w.bar(180 - sg * 28, 17, 0, .82, braces, slope=sg * 40)
    if scarf: w.fill(v < .075, scarf); w.fill((v < .24 - th / 34 * .17) & (th < 34), scarf)


def cape(w, c, under, clasp):
    th, v = np.abs(w.th), w.v; w.fill(v > -1, under); w.fill(v < .52 - .10 * np.cos(np.radians(w.th)), c, 'monk'); w.dot(0, .10, 13, clasp)


def hoodie(w, c, inner):
    th, v = np.abs(w.th), w.v; w.fill(v > -1, c); w.fill(v < .13 + .10 * (np.abs(w.d(180)) < 60) * np.cos(np.radians(w.d(180) * 1.5)), inner)
    w.fill((th < 34) & (v > .58) & (v < .82), inner)
    for sg in (-1, 1): w.bar(sg * 9, 5, .12, .36, WHITE)
    w.fill(v > .93, inner)


def puffer(w, c):
    v = w.v; w.fill(v > -1, c)
    for k in range(5): w.fill((v > .15 + .17 * k) & (v < .165 + .17 * k), INK, ink=False)
    w.bar(0, 7, .04, 1, DARK, ink=False); w.fill(v < .08, tuple(int(x * .8) for x in c))


def pack(w, c, strap):
    shirt(w, c, placket=False)
    for sg in (-1, 1): w.bar(sg * 32, 20, 0, .60, strap)
    w.fill((np.abs(w.d(180)) < 58) & (v_(w, .10, .80)), strap); w.fill((np.abs(w.d(180)) < 34) & v_(w, .48, .70), tuple(int(x * .82) for x in strap))


def v_(w, a, b): return (w.v > a) & (w.v < b)


COST = {
    'mustardcoat': lambda w: coat(w, (208, 152, 44), WHITE, vest=(150, 40, 48), buttons=GOLD),
    'winedress':   lambda w: dress(w, (128, 34, 62), collar=(238, 226, 204), sash=(84, 22, 44)),
    'bluebraces':  lambda w: shirt(w, WHITE, stripes=(74, 122, 190), braces=(96, 58, 42), trousers=(96, 72, 58)),
    'apron':       lambda w: dress(w, (70, 128, 78), 'girl', apron=(240, 230, 206)),
    'greycoat':    lambda w: coat(w, (112, 116, 134), WHITE, buttons=DARK, tie=(176, 38, 42)),
    'brick':       lambda w: shirt(w, (188, 76, 46), 'postman', scarf=(242, 206, 92), trousers=(80, 62, 66)),
    'plumcape':    lambda w: cape(w, (112, 66, 150), (202, 176, 214), GOLD),
    'redcheck':    lambda w: shirt(w, (206, 58, 52), 'guestM', braces=(60, 50, 72), trousers=(60, 50, 72)),
    'navy':        lambda w: coat(w, (40, 62, 124), WHITE, gap=12, buttons=GOLD, double=True, belt=None),
    'ochrevest':   lambda w: coat(w, (226, 196, 128), WHITE, vest=(92, 112, 60), buttons=DARK),
    'redhoodie':   lambda w: hoodie(w, (208, 48, 52), (160, 30, 40)),
    'stripetee':   lambda w: shirt(w, WHITE, stripes=(34, 66, 138), placket=False, trousers=(58, 92, 146)),
    'raincoat':    lambda w: coat(w, (250, 200, 40), (250, 200, 40), gap=6, buttons=DARK),
    'denim':       lambda w: coat(w, (72, 112, 172), WHITE, vest=(246, 244, 238), pat='postman'),
    'puffer':      lambda w: puffer(w, (240, 118, 40)),
    'football':    lambda w: (shirt(w, (30, 140, 78), placket=False, trousers=(238, 238, 238)), w.bar(0, 40, .10, .80, (206, 40, 44))),
    'suit':        lambda w: coat(w, (52, 58, 84), WHITE, buttons=DARK, tie=(64, 150, 196)),
    'pinkdots':    lambda w: dress(w, (238, 128, 160), 'girl', collar=WHITE, sash=(196, 70, 112)),
    'backpack':    lambda w: pack(w, (196, 178, 128), (58, 126, 134)),
    'lilac':       lambda w: coat(w, (176, 146, 214), (250, 244, 216), vest=(250, 244, 216)),
    'leather':     lambda w: coat(w, (66, 58, 66), (226, 224, 220), gap=16, belt=(40, 34, 40)),
    'tealtee':     lambda w: (shirt(w, (40, 170, 168), placket=False, trousers=(226, 214, 184)), w.bar(-10, 9, 0, .55, DARK, slope=34), w.dot(24, .60, 26, DARK), w.dot(24, .60, 13, (150, 190, 214))),
}
CAST = {
    'OLD': [('crowd1', 'mustardcoat', ['planted', 'hip', 'hip']), ('customer', 'winedress', ['attention', 'front', 'front']),
            ('crowd3', 'bluebraces', ['hipshot', 'hip', 'down']), ('crowd4', 'apron', ['plain', 'crossed', 'crossed']),
            ('crowd5', 'greycoat', ['easy', 'behind', 'behind']), ('crowd6', 'brick', ['bowed', 'down', 'hip']),
            ('extra1', 'plumcape', ['close', 'front', 'front']), ('crowd2', 'redcheck', ['plain', 'down', 'down']),
            ('crowd3', 'navy', ['planted', 'behind', 'behind']), ('crowd4', 'ochrevest', ['tired', 'down', 'down'])],
    'NOW': [('crowd1', 'redhoodie', ['hipshot', 'front', 'front']), ('crowd4', 'raincoat', ['close', 'behind', 'behind']),
            ('crowd5', 'stripetee', ['plain', 'crossed', 'crossed']), ('customer', 'denim', ['easy', 'hip', 'down']),
            ('crowd6', 'football', ['planted', 'hip', 'hip']), ('extra1', 'suit', ['attention', 'down', 'down']),
            ('crowd3', 'puffer', ['hipshot', 'down', 'hip']), ('dad', 'backpack', ['bowed', 'front', 'front']),
            ('gran', 'pinkdots', ['tired', 'front', 'front']), ('crowd2', 'leather', ['planted', 'behind', 'behind']),
            ('extra3', 'lilac', ['plain', 'down', 'down']), ('crowd1', 'tealtee', ['easy', 'crossed', 'crossed'])],
}
WC.COSTUMES.update(COST)


def one(j):
    d, out, src, cos, name = j; yaw = WC.yaw_of(src)
    if yaw is None: return src
    Image.fromarray(WC.card(np.array(Image.open(os.path.join(d, src)).convert('RGBA')), cos, yaw)).save(os.path.join(out, name))


def main():
    d, out = sys.argv[1:3]; cv2.setNumThreads(1)
    if out == '--sheet':
        S = Image.new('RGB', (12 * 165, 2 * 640), (186, 200, 190))
        for r, q in enumerate(('OLD', 'NOW')):
            for i, (h, c, st) in enumerate(CAST[q]):
                for j, y in enumerate(('', '_y+045', '_y+180')):
                    n = f'crowd1_btop{y}.png'; im = Image.fromarray(WC.card(np.array(Image.open(os.path.join(d, n)).convert('RGBA')), c, WC.yaw_of(n)))
                    im = im.crop(im.getbbox()); im.thumbnail((150, 200)); S.paste(im, (i * 165 + 10, r * 640 + j * 210 + 5), im)
        S.save(sys.argv[3]); return
    os.makedirs(out, exist_ok=True); jobs = [(d, out, *j) for j in json.load(open(sys.argv[3]))]
    with Pool(4) as p: bad = [x for x in p.imap_unordered(one, jobs, 4) if x]
    print('QUEUECAST', len(jobs) - len(bad), 'torso cards, unreadable names', bad); sys.exit(1 if bad else 0)


if __name__ == '__main__': main()
