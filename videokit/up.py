"""up.py (videokit): lifts every older scene part to the Rick-look parts of rk.py. Loaded at the end of places.py. A scene that still says mats.planks or box() gets
separate boards, blocks and painted surfaces; people get the drawn costumes. Nothing stays one flat colour unless it is nearly black or glows."""
import places, sets, rig, mats, rk, math, zlib, random
from rk import Pieces, paint, Matrix, Vector
_box, _ground, _flat = sets.box, sets.ground, mats.flat
KEEP = ('rk_', 'fd_', 'wick', 'vk_dark', 'b_note', 'ink')


def flat(name, rgb, rough=.6, metal=0.0):
    if max(rgb) < .035 or name.startswith(KEEP): return _flat(name, rgb, rough, metal)
    return paint(name, tuple(rgb), 'metal' if metal else 'plaster', src='obj', rough=max(.2, rough), metal=metal, grain=.75, tone=.06, hue=.004, bump=.6)
def planks(name, rgb=(.30, .17, .08), board=.14, axis='Z', rough=.7):
    m = paint(name, tuple(min(1, c * 1.12) for c in rgb), 'wood', tone=.15); m['up'] = 'planks'; m['w'] = board; m['ax'] = axis; o = paint(name + '_o', tuple(min(1, c * 1.12) for c in rgb), 'wood', src='obj', tone=.05); m['alt'] = o.name; return m
def stone(name, rgb=(.62, .58, .50), rough=.8): m = paint(name, tuple(rgb), 'stone', tone=.18, grain=1.2); m['up'] = 'stone'; m['alt'] = paint(name + '_o', tuple(rgb), 'stone', src='obj').name; return m
def plaster(name, rgb, rough=.9, bump=.08): return paint(name, tuple(rgb), 'plaster', src='obj', grain=.9, tone=.03)
def cloth(name, rgb, rough=.95): return paint(name, tuple(rgb), 'cloth', src='obj', tone=.06)
def setts(name, c1=(.38, .35, .29), c2=(.26, .24, .19), joint=(.1, .09, .07), w=.30, h=.17, mortar=.012, bump=.4): m = paint(name, tuple((a + b) / 2 for a, b in zip(c1, c2)), 'stone', tone=.22); m['up'] = 'setts'; m['w'] = w; m['h'] = h; m['alt'] = paint(name + '_o', tuple((a + b) / 2 for a, b in zip(c1, c2)), 'stone', src='obj').name; return m
import bpy
alt = lambda m: bpy.data.materials[m['alt']] if m and m.get('alt') else m


def box(size, mat, loc=(0, 0, 0), rot=(0, 0, 0), par=None, bev=.008, name='box', base=True):
    up = mat.get('up') if hasattr(mat, 'get') else None; S = list(size); z0 = S[2] / 2 if base else 0; sd = zlib.crc32(name.encode()) % 97 + int(abs(S[0]) * 31)
    if up == 'planks':
        w = mat['w']; a = 'XYZ'.index(mat['ax']) if mat['ax'] in 'XYZ' else int(max(range(3), key=lambda i: S[i])); 
        if S[a] < .5 * max(S): a = int(max(range(3), key=lambda i: S[i]))
        c = max((i for i in range(3) if i != a), key=lambda i: S[i]); n = max(1, round(S[c] / w)); P = Pieces(sd); q = [0, 0, z0]
        for i in range(n): s = list(S); s[c] = S[c] / n - (.005 if n > 1 else 0); p = list(q); p[c] += S[c] * ((i + .5) / n - .5); P.add(s, tuple(p), bev=min(.007, min(s) * .25), axis=a, jit=.0012 if n > 1 else 0)
        o = P.make(name, [mat, rk.DARK()], par, loc, rot)
        if n > 1 and min(S) > .012: D = Pieces(1); s = [v * .985 if i == c else max(v - .008, v * .8) for i, v in enumerate(S)]; D.add(s, tuple(q), bev=.0001); D.make(name + '_in', rk.DARK(), o)
        return o
    if up == 'stone' and S[2] > .5 and max(S) > .9:
        P = Pieces(sd); R = P.R; z = -S[2] / 2 + z0; j = 0; top = z + S[2]
        while z < top - .02:
            bh = min((.24, .30, .20)[j % 3], top - z)
            for ax, c, half in ((0, -S[1] / 2, S[0] / 2), (0, S[1] / 2, S[0] / 2), (1, -S[0] / 2, S[1] / 2), (1, S[0] / 2, S[1] / 2)):
                x = -half - (R.uniform(.05, .3) if j % 2 else 0)
                while x < half - .02:
                    b = R.uniform(.34, .66); x0, x1 = max(-half, x), min(half, x + b); x += b
                    if x1 - x0 > .04: P.add((x1 - x0 - .007, .09, bh - .007) if ax == 0 else (.09, x1 - x0 - .007, bh - .007), ((x0 + x1) / 2, c * (1 - .045 / max(.05, abs(c))), z + bh / 2) if ax == 0 else (c * (1 - .045 / max(.05, abs(c))), (x0 + x1) / 2, z + bh / 2), bev=.005, axis=ax, jit=.002)
            z += bh; j += 1
        P.add((S[0], S[1], .05), (0, 0, top - .025), bev=.012); o = P.make(name, mat, par, loc, rot); D = Pieces(1); D.add((S[0] - .05, S[1] - .05, S[2] - .04), (0, 0, z0 - .02), bev=.001); D.make(name + '_in', rk.DARK(), o); return o
    if hasattr(mat, 'get') and mat.get('rick_matched') and any(l.type == 'ATTRIBUTE' for l in mat.node_tree.nodes): P = Pieces(sd); P.add(tuple(S), (0, 0, z0), bev=max(bev, .004), axis=int(max(range(3), key=lambda i: S[i]))); return P.make(name, mat, par, loc, rot)
    return _box(size, mat, loc, rot, par, bev, name, base)


def ground(size, mat, loc=(0, 0, 0), sub=1):
    up = mat.get('up') if hasattr(mat, 'get') else None
    if up == 'planks': w, d = min(size[0], 14), min(size[1], 14); return rk.boards('floorboards', w, d, mat, mat['w'], .03, loc=loc, along='y' if mat['ax'] in 'YZ' else 'x', lens=1.7)
    if up == 'setts':
        w, d = min(size[0], 15), min(size[1], 17); _ground(size, alt(mat), (loc[0], loc[1], loc[2] - .02), sub); return rk.flags('paving', w, d, mat, (loc[0], loc[1] + (3.5 if size[1] > 17 else 0), loc[2]), (mat['w'] * .9, mat['w'] * 1.6), (mat['h'] * 1.0, mat['h'] * 1.5), bump=.004, gap=.018)
    return _ground(size, alt(mat), loc, sub)


def sky(zen, hor, strength=1.0, glow=None, fill=None, fill_strength=.5):
    warm = hor[0] > hor[2] * 1.4; dark = max(zen) < .10 and max(hor) < .35; z = tuple(c * (.8 if not dark else .7) for c in zen); mid = tuple(a * .55 + b * .45 for a, b in zip(zen, hor)) if warm else tuple(a * .7 + b * .3 for a, b in zip(zen, hor)); k = 'sk%08x' % zlib.crc32(repr((zen, hor)).encode())
    lit = (1.0, .72, .50) if warm else (.22, .28, .46) if dark else (1.0, .985, .96); sh = (.50, .30, .42) if warm else (.05, .07, .16) if dark else (.42, .50, .68)
    return rk.sky(k, rz=2.2 + zlib.crc32(k.encode()) % 7 * .3, strength=strength, seed=zlib.crc32(k.encode()) % 50, zen=z, mid=mid, hor=hor, lit=lit, shade=sh, cover=.55, fill=fill or (.45, .55, .85), fs=fill_strength)


def cloud(loc, size=40, seed=1, *a, **k): return None      # painted into the sky now
def crate(size, loc, rz=0.0, par=None, label=None, rgb=None): return rk.crate(size, loc, rz, par, label, seed=int(abs(loc[0]) * 10 + abs(loc[1]) * 7))
def field(col=None, hill=None, size=90, loc=(0, 30, 0), name='grassland'):
    return _field(col or ((.20, .30, .06), (.27, .34, .09)), hill, size, loc, name) if places.HILL[0] else _ground((size * 1.4, size), rk.turf('up_turf', dark=(.035, .11, .012), mid=(.10, .27, .02), light=(.26, .45, .05)), (loc[0], loc[1], loc[2]), 8)
_field = places.field
rig.Actor.OWN['sci'] = dict(happy='proud', grin='proud', fired_up='proud', open_smile='proud', eager='proud', content='neutral', stunned='deadpan', terrified='skeptical', queasy='skeptical', panic='side_eye', nervous='side_eye', surprise='side_eye', dazed='look_down', angry_teeth='stern', determined='stern', shout_teeth='stern', ouch='squeeze')      # the scientist stays calm and polite while everything explodes
WARD = {'enemy': 'pruss', 'extra3': 'janssen', 'extra2': 'sailor', 'soldier': 'guard', 'olive': 'writer', 'police': 'police2', 'oldcoat': 'beeth', 'mayor': 'mayorB', 'kaiser': 'emperorB', 'gown': 'singer', 'tails': 'tailsB', 'plum': 'shawl', 'red': 'oldsuit', 'mum': 'mumB', 'dad': 'dadB', 'kid1': 'kidB', 'boyL': 'night1', 'orange': 'gentB', 'navy': 'gentB', 'brick': 'farmwife', 'rose': 'ladyB', 'pyj0': 'night0', 'pyj1': 'night1', 'pyj2': 'night2', 'pyj3': 'night3', 'gran': 'grandB', 'crowd1': 'gentB', 'crowd2': 'ladyB', 'crowd3': 'beethfine', 'crowd4': 'grandB', 'crowd5': 'dadB', 'crowd6': 'gentB', 'extra1': 'oldsuit', 'customer': 'ladyB', 'kid2': 'kidB'}
_init = rig.Actor.__init__
def init(s, name, head, body=None, size=1.0, girth=1.0, seed=None): b = body or head; _init(s, name, head, WARD.get(b, b), size, girth, seed)
rig.Actor.__init__ = init
for n in ('flat', 'planks', 'stone', 'plaster', 'cloth', 'setts'): setattr(mats, n, globals()[n])
for n in ('box', 'ground', 'sky', 'cloud', 'crate', 'field'):
    for m in (sets, places): setattr(m, n, globals()[n])
