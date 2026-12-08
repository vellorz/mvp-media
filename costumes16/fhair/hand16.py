"""Hand-built layers for the three Rick beards the auto trace cannot read (occluded or over a dark costume). Head space: HW 811,
disc centre (512,527), chin 932. Anchors: 'chin' = absolute head space, 'under_mouth' = (0,0) is the mouth bottom centre."""
import math, random
HW = 811.0
def _P(pts, ox=0, oy=0): return [[round(ox + x * HW, 1), round(oy + y * HW, 1)] for x, y in pts]
def _fuzzy(a, b, n, amp, seed):
    r = random.Random(seed); out = []
    for i in range(1, n):
        t = i / n; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
        out.append((x + r.uniform(-amp, amp) * 0.3, y + (amp if i % 2 else -amp * 0.4) + r.uniform(-amp, amp) * 0.3))
    return out
def jaw(depth, tip, seed, a0=40, a1=140, r=0.475):
    """beard whose top edge rides the head disc (covers the chin outline) from angle a0 to a1 (deg below +x), hanging `depth` HW
    below the chin at the centre; tip = extra point depth (0 = rounded)"""
    top = [(r * math.cos(math.radians(a)), (527 - 932) / HW + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 5)]
    L, R_ = top[-1], top[0]
    bot = [(R_[0] - 0.03, R_[1] + 0.06), (0.34, depth * 0.45), (0.18, depth * 0.85), (0.0, depth + tip), (-0.18, depth * 0.85), (-0.34, depth * 0.45), (L[0] + 0.03, L[1] + 0.06)]
    return top[::-1], bot
def build():
    out = {}
    # long_pointed_white_beard (Rick #17 0:07 sage): starts right under the mouth, full mouth width, long point swept to the left
    sage = [(-.37, 0), (.29, 0), (.25, .11), (.15, .30), (.03, .47), (-.08, .61), (-.15, .54), (-.26, .37), (-.32, .17)]
    out['long_pointed_white_beard'] = dict(cls='under_mouth', src='17:7', note='beard top = mouth bottom; traced by hand on the grid (hand.jpg)',
        layers=[dict(fill=[240, 240, 244], ink=22, polys=[dict(pts=_P(sage), hole=False)])],
        lines=[dict(col=[190, 190, 198], w=9, pts=_P([(-.2, .08), (-.2, .41)])), dict(col=[190, 190, 198], w=9, pts=_P([(.18, .04), (.18, .26)])),
               dict(col=[190, 190, 198], w=9, pts=_P([(-.05, .12), (-.06, .36)]))])
    # white_jaw_beard (Rick #17 0:42 king): white jaw beard, blunt point ~0.3 HW below the chin (left half hidden by a shield: mirrored)
    t, b = jaw(0.24, 0.07, 17)
    out['white_jaw_beard'] = dict(cls='chin', src='17:42', note='left half hidden by a shield in Rick: mirrored from the right half',
        layers=[dict(fill=[240, 240, 244], ink=22, polys=[dict(pts=_P(t + b, 512, 932), hole=False)])],
        lines=[dict(col=[190, 190, 198], w=9, pts=_P([(x, -.02), (x * 0.8, .16)], 512, 932)) for x in (-.22, .0, .2)])
    # short_jaw_beard_black (Rick #25 0:55 samurai): black jaw-wrap beard from the sideburns, fuzzy lower edge ~0.2 HW below the chin
    t, _ = jaw(0.2, 0, 25)
    bot = [(.48, -.04)] + _fuzzy((.48, -.04), (0, .21), 6, .02, 25) + [(0, .21)] + _fuzzy((0, .21), (-.48, -.04), 6, .02, 26) + [(-.48, -.04)]
    out['short_jaw_beard_black'] = dict(cls='chin', src='25:55', note='low-res source (head 167 px): shape by hand on the grid',
        layers=[dict(fill=[44, 36, 40], ink=0, polys=[dict(pts=_P(t + bot, 512, 932), hole=False)])],
        lines=[dict(col=[78, 66, 70], w=7, pts=_P([(x, .0), (x * 0.9, .1)], 512, 932)) for x in (-.3, -.12, .08, .26)])
    # full_hanging_beard_brown (Rick #22 0:10 soldier; ginger version 0:41): brown beard from ear to ear under the mouth line, rough
    # hanging bottom ~0.42 HW below the chin, darker comb strokes; the auto trace ran into the blue armour, so it is drawn on the grid
    t, _ = jaw(0.42, 0, 22, a0=28, a1=152, r=0.47)
    bot = [(.46, .0)] + _fuzzy((.46, .0), (0, .42), 7, .03, 22) + [(0, .42)] + _fuzzy((0, .42), (-.46, .0), 7, .03, 23) + [(-.46, .0)]
    out['full_hanging_beard_brown'] = dict(cls='chin', src='22:10', note='hand on the grid; ginger variant (22:41) = fill (176,96,44)',
        layers=[dict(fill=[104, 72, 50], ink=16, polys=[dict(pts=_P(t + bot, 512, 932), hole=False)])],
        lines=[dict(col=[70, 48, 36], w=8, pts=_P([(x, -.04), (x * 0.85, .26)], 512, 932)) for x in (-.3, -.15, .0, .15, .3)])
    # grey_hatched_full_beard (Rick #03 0:12, 3/4 old man): grey full beard from the cheeks (up to the mouth line) round the jaw,
    # hanging ~0.3 HW below the chin, darker hatch strokes; source is 3/4 and covered by a prop, so drawn on the grid
    t, _ = jaw(0.3, 0, 3, a0=18, a1=162, r=0.47)
    bot = [(.47, -.08)] + _fuzzy((.47, -.08), (0, .3), 6, .025, 3) + [(0, .3)] + _fuzzy((0, .3), (-.47, -.08), 6, .025, 4) + [(-.47, -.08)]
    r_ = random.Random(31)
    out['grey_hatched_full_beard'] = dict(cls='chin', src='03:12', note='3/4 source partly hidden: shape on the grid, Rick colour + hatch',
        layers=[dict(fill=[204, 200, 202], ink=16, polys=[dict(pts=_P(t + bot, 512, 932), hole=False)])],
        lines=[dict(col=[150, 146, 150], w=6, pts=_P([(x, y), (x + .02, y + .07)], 512, 932)) for x, y in
               [(r_.uniform(-.4, .4), r_.uniform(-.12, .16)) for _ in range(16)]])
    # stubble_dots (Rick #25 0:38 pirate): ~32 small square grey-brown dots over the jaw, below the mouth, inside the outline
    r_ = random.Random(25); dots = []
    while len(dots) < 32:
        x, y = r_.uniform(-.4, .4), r_.uniform(-.26, -.04)
        if math.hypot(x, y + (932 - 527) / HW) > .44 or any(abs(x - a) < .045 and abs(y - b) < .035 for a, b in dots): continue
        dots.append((x, y))
    sq = lambda x, y, s: [(x - s, y - s), (x + s, y - s * .8), (x + s * .9, y + s), (x - s * .9, y + s * .9)]
    out['stubble_dots'] = dict(cls='chin', src='25:38', note='dot size/colour from Rick; placement random on our jaw band',
        layers=[dict(fill=[139, 118, 111], polys=[dict(pts=_P(sq(x, y, .011), 512, 932), hole=False) for x, y in dots])])
    return out
