# ===== rvk4 framing (owner Dec 6 10:10Z rejection): the narrated subject is the picture =====
# Owner: "the camera ... catches the characters at their side angle and they're basically invisible"; "the narration is often unrelated to
# what's occurring in the scene"; RC review F2: a narrated character fills >= 25 % of the frame height while its words are spoken.
# Rick's camera (INFERRED from his frames until T011/T012 land): medium-wide on the people the line names, lens near chest/head height,
# slow push or drift of at most ~20 deg around them, never a wide drone over rooftops while a person is being described.
# Each key: (frame, azimuth deg (0 = straight down +Y at the group), distance scale, subjects (char inst names), extra points).
# Camera distance comes from the group: frame height FH = max(H / FRAC, group width x 16/9 / 0.8) (portrait 9:16, sensor fit to height 36 mm),
# distance = FH x lens / 36.
from mathutils import Vector as _V
def _root(inst):
    for a_ in ALL:
        if a_['inst'] == inst: return a_['root']
    raise KeyError(inst)
def _move(inst, x=None, y=None):
    r_ = _root(inst)
    if x is not None: r_.location.x = x
    if y is not None: r_.location.y = y
def _pt(p):
    if isinstance(p, str): v = _root(p).location; return (v.x, v.y, v.z)
    if hasattr(p, 'location'): v = p.matrix_world.translation; return (v.x, v.y, v.z)
    return tuple(p) + ((0.0,) if len(p) == 2 else ())
def frame_keys(keys, lens=30, frac=0.45, H=1.4, zc=1.05, zt=0.72, dz=None, ymin=None):
    out = []
    for k in keys:
        f, az, sc_, subj = k[:4]; ex = k[4] if len(k) > 4 else ()
        ps = [_pt(p) for p in list(subj) + list(ex)]
        xs = [p[0] for p in ps]; ys = [p[1] for p in ps]; zb = min(p[2] for p in ps)
        cx = (min(xs) + max(xs)) / 2; cy = (min(ys) + max(ys)) / 2; wd = max(xs) - min(xs) + 0.7
        FH = max(H / frac, wd * 16 / 9 / 0.8); d = FH * lens / 36 * sc_
        a = math.radians(az); zoff = zb if dz is None else dz
        cam_ = (cx + d * math.sin(a), cy - d * math.cos(a), zoff + zc); tgt_ = (cx, cy, zoff + zt)
        if ymin is not None and cam_[1] < ymin:   # interiors: the lens stays inside the room (G/A span y -3..3); widen the lens instead
            k_ = (cy - ymin) / max(0.3, cy - cam_[1]); cam_ = (cx + (cam_[0] - cx) * k_, ymin, cam_[2]); lens_ = lens * k_
        else: lens_ = lens
        out.append((f, cam_, tgt_, round(lens_, 1)))
    return out
def reframe(n, keys, **kw):
    PATHS[n] = frame_keys(keys, **kw); print('V4FRAME', n, [(k[0], tuple(round(v, 2) for v in k[1])) for k in PATHS[n]])

# S02 (0-128) "A Reykjavik bookseller wanted every kid in Iceland to get a gift on Christmas Eve": the bookseller stands WITH the two kids at
# the empty toy window (he was 3.8 m away at his door: the group read as three specks); slow push and drift across the group.
_move('S02_bookseller', x=_root('S02_kid').location.x + 0.8, y=0.32); _move('S02_girl', x=_root('S02_kid').location.x - 0.62)   # probe4 b1: group too wide (0.19-0.23 of frame)
_g2 = ['S02_bookseller', 'S02_girl', 'S02_kid']
reframe('S02', [(0, -16, 1.0, _g2), (60, -6, 0.85, _g2), (122, 8, 0.76, _g2), (128, 9, 0.75, _g2)])
# S04 (174-312) "You see, it was the 1940s, and strict money rules kept most gifts from coming in": the customs officer, the 1943 board on his
# hut and the gift crates he stamps fill the frame from the first frame (the ship-to-hut whip is gone).
_bd = bpy.data.objects.get('YEAR40') or YEAR40
_move('S04_customs', y=-1.25)   # v4b: he stood half behind the barrier post and the hut
_g4 = ['S04_customs', _bd]   # probe4 b1: with the sailor and crates in the group he was 0.14 of the frame
_g4x = _g4 + [bpy.data.objects['S04_x1']] if __import__('os').environ.get('VERB609') == '1' and 'S04_x1' in bpy.data.objects else _g4   # rule 609: the stamped crate in frame while he stamps (rvk6 still 262: he leaned out of frame, crates off-frame right)
reframe('S04', [(174, -14, 0.95, _g4), (240, -2, 0.68, _g4x), (290, 4, 0.68, _g4x), (306, 10, 0.8, _g4), (312, 11, 0.79, _g4)], lens=28, H=1.8, dz=0.0)
if __import__('os').environ.get('RULE629', '1') == '1' and 'S04_x2' in bpy.data.objects:   # rule 629: push in on 'gifts' (275), slow build, hard stop on the noun (G148), gifts crate in frame
    _g4g = _g4 + [bpy.data.objects['S04_x2']]
    reframe('S04', [(174, -14, 0.95, _g4), (240, -2, 0.68, _g4x), (262, 0, 0.66, _g4g), (276, 3, 0.5, _g4g), (290, 4, 0.52, _g4g), (306, 10, 0.8, _g4), (312, 11, 0.79, _g4)], lens=28, H=1.8, dz=0.0)
# S06 (306-366) "So he held up a stack of books": the bookseller and the fishwife only, books overhead in frame (H 2.1 m)
_g6 = ['S06_bookseller', 'S06_fishwife']
import os as _os634
if _os634.environ.get('RULE634', '1') == '1':   # rule 634 R5: near-hold, then an eased ~22 f push from 327 that lands tight on the raised books at 'books' (349)
    reframe('S06', [(306, -12, 0.95, _g6), (327, -8, 0.88, _g6), (349, -2, 0.5, ['S06_bookseller']), (366, 0, 0.47, ['S06_bookseller'])], H=2.1, zt=0.95, dz=0.0)
else:
    reframe('S06', [(306, -16, 0.95, _g6), (330, -6, 0.85, _g6), (366, 6, 0.8, _g6)], H=2.1, zt=0.95, dz=0.0)
# S07 (360-495) "and a fisherman laughed, 'A book? For Christmas? That's homework, not a gift!'": the fisherman alone on his deck while he
# laughs and talks (lens at deck height + 1 m), then the crowd on the quay joins in on "homework" (452+)
_fm = ['S07_fisherman']; _cr = ['S07_fisherman', 'S07_singerM', 'S07_teen']
_k7 = frame_keys([(360, -12, 1.15, _fm), (400, -4, 1.0, _fm), (440, 6, 0.92, _fm)], frac=0.5, zc=1.05, zt=0.75) + \
      frame_keys([(462, -6, 1.0, _cr), (495, 4, 0.92, _cr), (501, 5, 0.91, _cr)], frac=0.4, H=2.5, zc=1.5, zt=1.1, dz=0.0)
PATHS['S07'] = _k7; print('V4FRAME S07', [(k[0], tuple(round(v, 2) for v in k[1])) for k in _k7])
# S08 (489-546) "But he didn't budge": medium-close and a little low on the bookseller (was a giant face under a black hull)
reframe('S08', [(489, -10, 1.0, ['S08_bookseller']), (546, 6, 0.9, ['S08_bookseller'])], lens=34, frac=0.62, zc=0.85, zt=0.8)
# S09 (534-588) "Then, in 1944": the mounted 1944 calendar and the printer at his press in one frame
_g9 = ['S09_printer', CALG]
reframe('S09', [(534, -8, 1.05, _g9), (588, 4, 0.95, _g9)], H=2.6, zt=1.25, dz=0.0, ymin=-2.7)
# S10 (582-696) "a big list of the new books came out, the Journal of Books": opens on the printer lifting the fresh Journal off the press
# bed, then pushes into the hero macro on "the Journal of Books" (646, keys from shots3 kept)
_k10 = frame_keys([(582, -10, 1.0, ['S10_printer']), (626, -2, 0.85, ['S10_printer'])], frac=0.5, ymin=-2.7)
PATHS['S10'] = _k10 + [k for k in PATHS['S10'] if k[0] >= 646]
# S16 (1009-1073) "It worked. Year after year,": the bookseller behind his counter and a customer (was a blurred macro of shelves);
# the calendar keys (1048+) stay
_g16 = ['S16_bookseller', 'S16_custA']
PATHS['S16'] = frame_keys([(1009, -10, 1.05, _g16), (1032, 0, 0.95, _g16)], ymin=-2.7) + [k for k in PATHS['S16'] if k[0] >= 1048]
# S19 (1171-1267) "But here's the thing. It was not just a love of stories.": stays on the bookseller (the dive into the photo ended on its
# brown back for 1 s)
_g19 = ['S19_bookseller']
reframe('S19', [(1171, -14, 1.1, _g19), (1236, 0, 0.95, _g19), (1267, 8, 0.86, _g19)], frac=0.55, ymin=-2.7)
# S20 (1261-1346) "Back then, almost everything from abroad was held back": the officer and the sailor at the gate, not a crane shot from 6 m
_g20 = ['S20_customs', 'S20_sailor']
reframe('S20', [(1261, -12, 0.68, _g20), (1300, 0, 0.62, _g20), (1346, 10, 0.58, _g20)], H=1.7)   # v4b: 0.22 of the frame -> ~0.32
# S23 (1448-1513) "so books took over Christmas": printer and apprentice with the stacks
_g23 = ['S23_printer', 'S23_apprentice']
reframe('S23', [(1448, -10, 1.05, _g23), (1513, 6, 0.92, _g23)], H=1.7, ymin=-2.7)
# S26 (1600-1672) "and they call it the Christmas book flood": the kids and grandma in the middle of the flood (books land above them: H 2.2)
_g26 = ['S26_grandma', 'S26_girl', 'S26_kid']
reframe('S26', [(1600, -12, 0.85, _g26), (1640, 0, 0.78, _g26), (1672, 8, 0.72, _g26)], H=2.2, zt=1.0, dz=0.0)
