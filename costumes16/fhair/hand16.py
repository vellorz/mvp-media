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
    # white_jaw_beard (Rick #17 0:42 king): white beard from just under the mouth round the jaw, blunt point ~0.3 HW below the chin
    out['white_jaw_beard'] = dict(cls='jaw', src='17:42', note='left half hidden by a shield in Rick: mirrored from the right half',
        fill=[240, 240, 244], ink=22, depth=0.24, tip=0.07, fuzz=0, top=0.02, seed=17, strands=dict(col=[190, 190, 198], w=9, xs=[-.22, 0, .2], len=.2))
    # short_jaw_beard_black (Rick #25 0:55 samurai): black jaw-wrap beard from just under the mouth, fuzzy edge ~0.2 HW below the chin
    out['short_jaw_beard_black'] = dict(cls='jaw', src='25:55', note='low-res source (head 167 px): shape by hand on the grid',
        fill=[44, 36, 40], ink=0, depth=0.2, tip=0, fuzz=0.02, top=0.03, seed=25, strands=dict(col=[78, 66, 70], w=7, xs=[-.3, -.12, .08, .26], len=.12))
    # full_hanging_beard_brown (Rick #22 0:10 soldier; ginger version 0:41): brown beard from right under the mouth line, rough
    # hanging bottom ~0.42 HW below the chin, darker comb strokes (auto trace ran into the blue armour: drawn on the grid)
    out['full_hanging_beard_brown'] = dict(cls='jaw', src='22:10', note='hand on the grid; ginger variant (22:41) = fill (176,96,44)',
        fill=[104, 72, 50], ink=16, depth=0.42, tip=0, fuzz=0.03, top=0.01, seed=22, strands=dict(col=[70, 48, 36], w=8, xs=[-.3, -.15, 0, .15, .3], len=.3))
    # grey_hatched_full_beard (Rick #03 0:12, 3/4 old man): grey full beard from the mouth line round the jaw, ~0.3 HW below the chin,
    # darker hatch strokes; source is 3/4 and covered by a prop, so drawn on the grid
    out['grey_hatched_full_beard'] = dict(cls='jaw', src='03:12', note='3/4 source partly hidden: shape on the grid, Rick colour + hatch',
        fill=[204, 200, 202], ink=16, depth=0.3, tip=0, fuzz=0.025, top=-0.01, seed=3, hatch=dict(col=[150, 146, 150], w=6, n=16))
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
