"""Feet v2 (owner Dec 20 22:23, research/rick-pop section 3): Rick draws a short rounded STUB foot, 2-3 leg widths long, same ink
as the leg, pointing the way the character faces (standing front-on: out to the side). Ours were flat oval discs. Both feet are
the SAME shape mirrored (the owner: "it should be like the right foot"), and the heel cap sits inside the leg, so there is no
nub behind the ankle. The sole stays on the old ground row, so standing height and the rig's ground contact do not change.
usage: python3 feet.py BODYDIR kind[,kind|all] [--dry]   (rewrites <kind>_blegs*.png in place; *_blegsturn* point left)
       python3 feet.py BODYDIR kind[,kind|all] --facing SRC_BLEGS_DIR   (writes <kind>_blegsfaceR.png / _blegsfaceL.png from the
       ORIGINAL disc-foot <kind>_blegs.png: both feet point the way the character faces, for 3/4, profile and turn views)"""
import os, sys, glob, math
import numpy as np, cv2
from PIL import Image

STUB_LW = 2.6          # stub length in leg widths (Rick 2-3)
TOE_DROP_DEG = 5       # toe slightly lower than the heel


def _unused_legs_of(a):
    n, lab, st, _ = cv2.connectedComponentsWithStats(a.astype(np.uint8), 8)
    return [(lab == i) for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 400]


def solid_legs(rgba):
    """the walk cards draw the FAR leg as a ~45 % ghost; Rick: both legs one solid ink. Ghost interiors (alpha 80-150 that stays
    after a 7 px erosion) and their rims are scaled up to full alpha."""
    out = rgba.copy()
    al = out[..., 3].astype(np.float32)
    mid = ((al > 80) & (al < 150)).astype(np.uint8)
    core = cv2.erode(mid, np.ones((7, 7), np.uint8)) > 0
    if core.sum() < 200: return out
    peak = float(np.median(al[core]))
    zone = (cv2.dilate(core.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0) & (al < peak + 25)
    al[zone] = np.clip(al[zone] * 255.0 / peak, 0, 255)
    out[..., 3] = al.astype(np.uint8)
    return out


def disc_feet(rgba):
    """count disc-shaped feet left on a leg card: a terminal blob whose rows widen GRADUALLY from the leg (an ellipse takes
    many rows to reach its full width) - a stub meets the leg at a right angle (full width within a few rows)."""
    a = rgba[..., 3] > 128
    if not a.any(): return 0
    legw = max(run_widths(a), 8.0); H, W = a.shape
    n_disc = 0
    for x0, x1, yb in terminal_blobs(a, legw):
        ws = []
        for yy in range(yb, max(0, int(yb - 3 * legw)), -1):
            xs = np.nonzero(a[yy, x0:x1])[0]
            ws.append(len(xs))
        ws = np.array(ws); full = ws.max()
        rows = np.nonzero((ws > 1.3 * legw) & (ws < 0.9 * full))[0]
        # rows above the widest row that are wider than a leg but not yet full width
        top = np.nonzero(ws >= 0.9 * full)[0].max()
        grad = ((ws[top:] > 1.3 * legw) & (ws[top:] < 0.9 * full)).sum()
        if grad > 0.35 * legw: n_disc += 1
    return n_disc


def terminal_blobs(a, legw):
    H, W = a.shape
    wide = np.zeros((H, W), np.uint8)
    for yy in range(H):
        xs = np.nonzero(a[yy])[0]
        if not len(xs): continue
        for r in np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1):
            if len(r) > 1.7 * legw: wide[yy, r[0]:r[-1] + 1] = 1
    n, lab, st, _ = cv2.connectedComponentsWithStats(wide, 8)
    out = []
    for i in range(1, n):
        x, y, w, h, _ = st[i]
        if h > 2.6 * legw or w < 1.6 * legw or w > 5 * legw: continue
        c0, c1 = int(x + w / 4), int(x + 3 * w / 4) + 1
        yb = y + h - 1
        while yb + 1 < H and a[yb + 1, c0:c1].any(): yb += 1
        if yb - (y + h - 1) > 0.8 * legw: continue
        out.append((x, x + w, yb))
    return out


def run_widths(a):
    w = []
    for y in range(0, a.shape[0], 7):
        xs = np.nonzero(a[y])[0]
        if len(xs): w += [len(r) for r in np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1)]
    return float(np.median(w)) if w else 22.0


def refoot(rgba, facing=None):
    rgba = solid_legs(rgba)
    a = rgba[..., 3] > 128
    out = rgba.copy()
    H, W = a.shape
    if not a.any(): return out, []
    ink = np.median(rgba[a][:, :3], axis=0).astype(np.uint8)
    legw = max(run_widths(a), 8.0)
    # the disc feet: horizontal runs much wider than the leg stroke that END a shape (nothing below them)
    wide = np.zeros((H, W), np.uint8)
    for yy in range(H):
        xs = np.nonzero(a[yy])[0]
        if not len(xs): continue
        for r in np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1):
            if len(r) > 1.7 * legw: wide[yy, r[0]:r[-1] + 1] = 1
    n, lab, st, _ = cv2.connectedComponentsWithStats(wide, 8)
    mask = np.zeros((H, W), np.uint8)
    report = []
    al0 = rgba[..., 3] > 0
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if h > 2.6 * legw or w < 1.6 * legw or w > 9 * legw: continue
        c0, c1 = int(x + w / 4), int(x + 3 * w / 4) + 1
        # the shape must END here: contiguous ink below the wide rows (centre half of the span) stops within 0.8 leg widths
        yb = y + h - 1
        while yb + 1 < H and a[yb + 1, c0:c1].any(): yb += 1
        if yb - (y + h - 1) > 0.8 * legw:
            # crossing-feet frame: another leg may run straight THROUGH this foot. It is still a foot if, below the wide rows,
            # only one leg-wide stroke carries on (no wider shape) for 1.5 leg widths.
            yb = y + h - 1
            while yb + 1 < H and np.count_nonzero(a[yb + 1, c0:c1]) > 1.3 * legw: yb += 1
            nxt = [np.count_nonzero(a[r, x:x + w]) for r in range(yb + 1, int(min(H, yb + 1 + 1.5 * legw)))]
            if yb - (y + h - 1) > 0.8 * legw or not nxt or max(nxt) > 1.5 * legw or min(nxt) == 0: continue  # hips, knees
            yb = int(yb + 0.3 * legw)                            # the disc's tapered bottom rows
        else:
            for _ in range(4):                                 # soft rim (a few rows; never run into another foot)
                if yb + 1 < H and al0[yb + 1, c0:c1].any(): yb += 1
        lo = int(max(0, x - legw)); hi = int(min(W, x + w + legw))
        def runs_at(row):   # whole runs (never clipped at the window edge) that overlap the foot's window
            xs = np.nonzero(a[row])[0]
            if not len(xs): return []
            return [r for r in np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1) if r[-1] >= lo and r[0] < hi]
        # the leg(s) that END in this disc: narrow runs above it whose line does not carry on below the disc
        legs, crossing, yk = [], [], int(max(0, y - 1.2 * legw))
        for yk in range(int(max(0, y - 1.2 * legw)), int(max(0, y - 5 * legw)), -4):
            yu = int(max(0, yk - 2.5 * legw)); ups = [float(r.mean()) for r in np.split(np.nonzero(a[yu])[0], np.nonzero(np.diff(np.nonzero(a[yu])[0]) > 1)[0] + 1) if len(r)]   # whole row: the leg may lean out of the window
            for r in runs_at(yk):
                if len(r) >= 1.7 * legw: continue
                xk = float(r.mean())
                xu = min(ups, key=lambda v: abs(v - xk)) if ups else xk
                if abs(xu - xk) > 1.5 * max(yk - yu, 1): xu = xk   # up to ~56 deg lean (running legs)
                sl = (xk - xu) / max(yk - yu, 1)
                rows = range(int(yb + 2), int(min(H, yb + 0.8 * legw + 1)), 3)
                def hit(yy):
                    xx = int(round(xk + sl * (yy - yk))); return a[yy, max(0, xx - 4):xx + 5].any()
                if len(rows) and all(hit(yy) for yy in rows):     # carries on below without a gap: only crosses
                    crossing.append((xk, sl)); continue
                if not (x - legw <= xk + sl * (y - yk) <= x + w + legw): continue
                legs.append((xk, xu))
            if legs: break
        if not legs: report.append(('keep', int(yb))); continue
        # clear the disc(s) and the leg ends below yk, only near this foot
        cut = np.zeros((H, W), bool)
        cut[yk + 1:yb + 3, max(0, x - 10):min(W, x + w + 10)] = True
        # never cut a leg that only crosses this foot (crossing-feet walk frames)
        keep = np.zeros((H, W), np.uint8)
        for xc_, sl_ in crossing:
            cv2.line(keep, (int(round(xc_ + sl_ * (yk - 40 - yk))), yk - 40), (int(round(xc_ + sl_ * (yb + 40 - yk))), yb + 40),
                     1, int(legw + 6))
        cut &= keep == 0
        out[cut & al0, 3] = 0
        for xk, xu in legs:
            slope = (xk - xu) / max(yk - yu, 1)
            lw = legw * math.cos(math.atan(slope))
            yc = yb - lw / 2.0
            xa = xk + slope * (yc - yk)
            d = facing if facing else (1 if xa >= W / 2 else -1)
            L = STUB_LW * lw
            xt = xa + d * L; yt = yc + L * math.tan(math.radians(TOE_DROP_DEG))
            S = 4
            big = np.zeros((H * S, W * S), np.uint8)
            t = int(round(lw * S))
            p = lambda X, Y: (int(round(X * S)), int(round(Y * S)))
            cv2.line(big, p(xk - slope * 0.6 * lw, yk - 0.6 * lw), p(xa, yc), 255, t, cv2.LINE_8)
            cv2.line(big, p(xa, yc), p(xt, yt), 255, t, cv2.LINE_8)
            cv2.circle(big, p(xt, yt), t // 2, 255, -1)
            cv2.circle(big, p(xa, yc), t // 2, 255, -1)     # heel cap on the leg line -> no nub behind the ankle
            mask = np.maximum(mask, cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA))
            report.append(('stub', int(round(xa)), int(yb), d, round(lw, 1)))
    on = mask > 0
    out[(out[..., 3] > 0) | on, :3] = ink       # Rick: both legs one flat ink
    out[..., 3] = np.maximum(out[..., 3], mask)
    return out, report


if __name__ == '__main__':
    d, ks = sys.argv[1], sys.argv[2]
    dry = '--dry' in sys.argv
    if ks == 'all':
        ks = sorted({os.path.basename(p).split('_blegs')[0] for p in glob.glob(os.path.join(d, '*_blegs.png'))})
    else: ks = ks.split(',')
    if '--facing' in sys.argv:
        src = sys.argv[sys.argv.index('--facing') + 1]
        for k in ks:
            sp = os.path.join(src, f'{k}_blegs.png')
            if not os.path.exists(sp): print('FACING', k, 'SKIP no source'); continue
            rgba = np.array(Image.open(sp).convert('RGBA'))
            for tag, f in (('R', 1), ('L', -1)):
                out, rep = refoot(rgba, f)
                if not dry: Image.fromarray(out).save(os.path.join(d, f'{k}_blegsface{tag}.png'))
                print('FACING', k, tag, rep, flush=True)
        sys.exit(0)
    for k in ks:
        for p in sorted(glob.glob(os.path.join(d, f'{k}_blegs*.png'))):
            if 'blegsface' in p: continue
            rgba = np.array(Image.open(p).convert('RGBA'))
            b = os.path.basename(p)[len(k) + 1:]
            # side cards: feet point the way the character faces/walks; front cards: out to the side
            facing = -1 if ('turnL' in b or 'wkL' in b) else (1 if ('turnR' in b or 'wkR' in b) else None)
            out, rep = refoot(rgba, facing)
            if not dry: Image.fromarray(out).save(p)
            print('FEET', os.path.basename(p), rep, flush=True)
