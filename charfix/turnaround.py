"""Turnaround sheets (owner Dec 19 23:07): every character, every 15 deg from front (0) round the right side to the back (180),
plus the left 3/4 and left profile, built ONLY from the 2D cards the shots use (rules 715/716: flat cards, no mesh yaw):
  torso  <kind>_btop_y+NNN.png (bodyturn.py)   legs <kind>_blegs.png narrowed by the door factor
  head   <kind>_h_<key>@F/@QR/@QL/@PR/@PL.png or <kind>_h_back@B.png (turncards.py, NO noses), picked by views.face_suffix
  arms   rest noodle arms (Rick: 26 px ink, mitten r 40, ~0.29 x figure height); the far arm goes BEHIND the torso past 30 deg
Head seated by seat.py (disc bottom 0.078 head widths into the torso top, same as headseat.py); the gap is measured per tile
and written to <out>/turnaround_meta.json for checks/headgap.py --sheet.
usage: python3 turnaround.py OUT FACEDIR[,FACEDIR..] BODYDIR[,BODYDIR..] kind[,kind|all] [--key neutral]"""
import os, sys, glob, json
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import views, seat

YAWS = [0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180, -45, -90]
HEAD_RATIO = (1.27 / 1024) / (2.4 / 1050)       # head px -> body px (pilot build: head 1.27 m card, body 2.4 m card)
INK = (50, 28, 42)
ARM_W, HAND_R = 26, 40
KIDS = {'kidS', 'girl', 'boyF', 'girlF', 'boyL', 'kid1', 'kid2'}   # production cast.json body class 'kid'
KIDSCALE = 0.72                                  # bean16.py: kids are the adult build scaled whole
LEG_HW = float(os.environ.get('LEG_HW', '1.25'))   # hem-to-sole in head widths; track M walkrig LEGL 1.25 (Dec 20, rule 336 1.20-1.30); 0 = card as drawn
LEGPAD = 120                                     # canvas rows added below for the longer legs
TOP = 420                                        # canvas rows added above the body card for the head


def find(dirs, name):
    for d in dirs:
        p = os.path.join(d, name)
        if os.path.exists(p): return p
    return None


def load(p): return Image.open(p).convert('RGBA')


def narrow(im, d, cx):
    a = np.array(im); H, W = a.shape[:2]
    X = np.arange(W, dtype=np.float32)
    mx = np.broadcast_to(((X - cx) / d + cx)[None, :], (H, W)).astype(np.float32)
    my = np.broadcast_to(np.arange(H, dtype=np.float32)[:, None], (H, W)).astype(np.float32)
    return Image.fromarray(cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderValue=0))


def arm_layer(torso, side, yaw):
    """rest noodle arm hanging from the shoulder on the torso edge, slightly out from the body, mitten at the end."""
    a = np.array(torso)[..., 3] > 128; H, W = a.shape
    ys = np.nonzero(a.any(1))[0]; y0, y1 = ys.min(), ys.max(); hh = y1 - y0
    ysh = int(y0 + 0.14 * hh); xs = np.nonzero(a[ysh])[0]
    ln = 0.29 * (y1 + 560 - y0)                     # ~0.29 x figure height (legs ~560 px below the torso bottom)
    if side == 'L': x0 = xs.min() + 10; sgn = -1
    else: x0 = xs.max() - 10; sgn = 1
    lay = np.zeros((H + 200, W, 4), np.uint8)
    end = (int(x0 + sgn * 0.20 * ln), int(ysh + 0.97 * ln))
    mid = (int(x0 + sgn * 0.16 * ln), int(ysh + 0.45 * ln))
    t = np.linspace(0, 1, 30)[:, None]
    pts = ((1 - t) ** 2 * np.array((x0, ysh)) + 2 * (1 - t) * t * np.array(mid) + t ** 2 * np.array(end)).astype(np.int32)
    cv2.polylines(lay, [pts], False, (*INK, 255), ARM_W, cv2.LINE_AA)
    cv2.circle(lay, end, HAND_R, (*INK, 255), -1, cv2.LINE_AA)
    return Image.fromarray(lay[:H])


def tile(kind, yaw, fdirs, bdirs, key):
    st = views.state(yaw)
    bt = find(bdirs, views.body_card(kind, yaw)) if st['body_yaw'] != 0 else find(bdirs, f'{kind}_btop.png')
    if bt is None: raise FileNotFoundError('missing turned torso %s (run bodyturn.py)' % views.body_card(kind, yaw))   # C-A2: never fall back silently
    torso = load(bt); W, H = torso.size
    # feet point the way the character faces (Rick, feet v2): 3/4 and profile views use the facing leg card
    lname = f'{kind}_blegs.png'
    if 30 < yaw < 150: lname = f'{kind}_blegsfaceR.png'
    elif -150 < yaw < -30: lname = f'{kind}_blegsfaceL.png'
    lp = find(bdirs, lname) or find(bdirs, f'{kind}_blegs.png')
    legs = narrow(load(lp), st['door'], W / 2)
    if LEG_HW > 0:   # stretch the leg card below the torso hem (hip stays on the hem, like track M legstretch.py)
        la = np.array(legs); ta0 = np.array(torso)[..., 3] > 128
        hem = int(np.nonzero(ta0.any(1))[0].max()); sole = int(np.nonzero(la[..., 3].any(1))[0].max())
        k = LEG_HW * seat.DISC_W_PX * HEAD_RATIO / max(sole - hem, 1)
        Y = np.arange(H + LEGPAD, dtype=np.float32)
        srcy = np.where(Y > hem, hem + (Y - hem) / k, Y)
        my = np.broadcast_to(srcy[:, None], (H + LEGPAD, W)).astype(np.float32)
        mx = np.broadcast_to(np.arange(W, dtype=np.float32)[None, :], (H + LEGPAD, W)).astype(np.float32)
        legs = Image.fromarray(cv2.remap(la, mx, my, cv2.INTER_LINEAR, borderValue=0))
    fs = st['face']
    hp = find(fdirs, f'{kind}_h_back@B.png') if fs == '@B' else find(fdirs, f'{kind}_h_{key}{fs}.png')
    head = load(hp)
    back = np.array(load(find(fdirs, f'{kind}_h_back.png')))[..., 3]
    cy = float(np.nonzero(back[:, 500:524].max(1) > 128)[0].max()) - seat.DISC_RY_PX
    hw_px, hh_px = int(head.width * HEAD_RATIO), int(head.height * HEAD_RATIO)
    head_s = head.resize((hw_px, hh_px), Image.LANCZOS)
    ta = np.array(torso)[..., 3] > 128
    ttop = int(np.nonzero(ta[:, int(W / 2) - 20:int(W / 2) + 20].any(1))[0].min())
    hrow = seat.head_paste_row(ttop, 1.0, HEAD_RATIO, cy)
    cv = Image.new('RGBA', (W, H + TOP + LEGPAD), (0, 0, 0, 0))
    fa, behind = views.far_arm(yaw)
    arms = {s: arm_layer(torso, s, yaw) for s in ('L', 'R')}
    # far arm behind the torso, near arm in front (front/back views: both in front)
    def put(im, y=TOP):
        if im.height > cv.height - y: im = im.crop((0, 0, im.width, cv.height - y))
        cv.alpha_composite(im, (0, y))
    if behind: put(arms['R' if fa == 'R' else 'L'])
    put(legs); put(torso)
    for s in ('L', 'R'):
        if not (behind and s == fa): put(arms[s])
    cv.alpha_composite(head_s, (int(W / 2 - hw_px / 2), int(TOP + hrow)))
    # measured seat gap (head widths): head disc bottom row vs torso top row, centre columns
    ca = np.array(cv)[..., 3] > 128
    hb = TOP + hrow + (cy + seat.DISC_RY_PX) * HEAD_RATIO
    gap = (TOP + ttop - hb) / (seat.DISC_W_PX * HEAD_RATIO)
    # positive gap = head disc bottom ABOVE the torso top (a float); the seat target gives -0.078
    cont = ca[int(TOP + ttop) - 40:int(TOP + ttop) + 10, int(W / 2)].all()
    return cv, dict(kind=kind, yaw=yaw, view=st['view'], body=os.path.basename(bt), head=os.path.basename(hp), leg_hw=LEG_HW,
                    gap_hw=round(float(gap), 4), neck_solid=bool(cont))


def sheet(kind, fdirs, bdirs, key, out):
    tiles, metas = [], []
    for y in YAWS:
        im, m = tile(kind, y, fdirs, bdirs, key); tiles.append(im); metas.append(m)
    tw, th = 230, int(230 * tiles[0].height / tiles[0].width)
    sc = KIDSCALE if kind in KIDS else 1.0        # same ground line, kids drawn at production scale
    S = Image.new('RGB', (tw * len(tiles), th + 54), (214, 226, 220))
    d = ImageDraw.Draw(S)
    d.text((6, 4), f'{kind}  turnaround (2D cards only, no noses, head seated, legs %.2f HW)  key={key}' % LEG_HW + ('  KID scale %.2f' % sc if sc != 1 else ''), fill=(20, 20, 20))
    for i, (im, m) in enumerate(zip(tiles, metas)):
        w2, h2 = int(tw * sc), int(th * sc)
        t = im.resize((w2, h2), Image.LANCZOS); S.paste(t, (i * tw + (tw - w2) // 2, 40 + th - h2), t)
        d.text((i * tw + 6, 22), f"{m['yaw']:+d} deg  {m['view']}", fill=(150, 20, 20))
    S.save(os.path.join(out, f'turnaround_{kind}.jpg'), quality=90)
    return metas


if __name__ == '__main__':
    out, fd, bd, ks = sys.argv[1:5]
    key = sys.argv[sys.argv.index('--key') + 1] if '--key' in sys.argv else 'neutral'
    fdirs, bdirs = fd.split(','), bd.split(',')
    if ks == 'all':
        ks = sorted({os.path.basename(p).split('_btop')[0] for d in bdirs for p in glob.glob(os.path.join(d, '*_btop.png'))})
    else: ks = ks.split(',')
    os.makedirs(out, exist_ok=True)
    allm = []
    for k in ks:
        try:
            allm += sheet(k, fdirs, bdirs, key, out); print('turnaround', k, flush=True)
        except Exception as e:
            print('turnaround', k, 'SKIP', repr(e), flush=True)
    json.dump({'tiles': allm}, open(os.path.join(out, 'turnaround_meta.json'), 'w'), indent=1)
