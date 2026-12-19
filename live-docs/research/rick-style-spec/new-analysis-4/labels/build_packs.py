#!/usr/bin/env python3
"""Build blind labelling packs from /root/work/labels/windows.json. PRIVATE data; never copy into a repo.

Per window w### -> /root/work/labels/packs/w###/
  sheet_full.png : all 36 frames, 6 x 6 cells, full frame (300 x 533 per cell), counter band above each cell
  sheet_crop.png : same 36 frames, zoomed crop of the region with most change, same counters
  (no video id anywhere in the pack)
Region with most change: frames downscaled to 270 x 480 gray; per consecutive pair the previous frame is
aligned to the current one with a similarity transform (LK points + RANSAC) to cancel camera motion,
abs diff > 14 counts as changed; pairs with > 30 % of pixels changed (cut/dissolve/whip) are skipped; energy = number of pairs a pixel changed in; energy >= 2, dilated;
the connected component with the largest summed energy is taken (if it is larger than ~38 % of the width, the
half-width square box with the most energy is used instead), padded by 12 % + 16 px, at least
24 % of frame width, then widened to the nearest of 9:16 / 1:1 / 16:9.
"""
import json, os, sys
import cv2
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

ROOT = "/root/work/labels"
W = 36
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_BIG = ImageFont.truetype(FONT_B, 46)
F_SMALL = ImageFont.truetype(FONT_B, 30)
F_HEAD = ImageFont.truetype(FONT_B, 40)
BAND = 62
GAP = 6


def read_frames(video, wins):
    need = {}
    for w in wins:
        for f in range(w["start"], w["end"] + 1):
            need.setdefault(f, []).append(w["window_id"])
    last = max(need)
    cap = cv2.VideoCapture(f"/root/work/src/{video}.mp4")
    frames = {w["window_id"]: [] for w in wins}
    i = 0
    while i < last:
        ok, fr = cap.read()
        if not ok:
            break
        i += 1  # 1-based frame number
        if i in need:
            for wid in need[i]:
                frames[wid].append(fr)
    cap.release()
    return frames


def similarity_align(prev, cur):
    pts = cv2.goodFeaturesToTrack(prev, 400, 0.01, 6)
    if pts is None or len(pts) < 12:
        return prev
    nxt, st, _ = cv2.calcOpticalFlowPyrLK(prev, cur, pts, None)
    good = st.ravel() == 1
    if good.sum() < 12:
        return prev
    M, inl = cv2.estimateAffinePartial2D(pts[good], nxt[good], method=cv2.RANSAC, ransacReprojThreshold=1.5)
    if M is None or inl is None or inl.sum() < 0.3 * good.sum():
        return prev
    return cv2.warpAffine(prev, M, (prev.shape[1], prev.shape[0]), borderMode=cv2.BORDER_REPLICATE)


def change_box(frames):
    H, Wd = frames[0].shape[:2]
    sw, sh = 270, 480
    g = [cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f, (sw, sh), interpolation=cv2.INTER_AREA),
                                       cv2.COLOR_BGR2GRAY), (3, 3), 0) for f in frames]
    energy = np.zeros((sh, sw), np.float32)
    bm = 6  # border margin (warp edges)
    for a, b in zip(g[:-1], g[1:]):
        al = similarity_align(a, b)
        d = cv2.absdiff(al, b) > 14
        d[:bm, :] = d[-bm:, :] = False
        d[:, :bm] = d[:, -bm:] = False
        if d.mean() > 0.30:  # cut / dissolve / whip: whole image changes, skip the pair
            continue
        energy += d
    mask = (energy >= 2).astype(np.uint8)
    full = False
    if mask.sum() < 20:
        x0, y0, x1, y1 = 0, 0, sw, sh
        full = True
    else:
        mask = cv2.dilate(mask, np.ones((9, 9), np.uint8))
        n, lab, stats, _ = cv2.connectedComponentsWithStats(mask)
        best, bs = 1, -1
        for k in range(1, n):
            s = energy[lab == k].sum()
            if s > bs:
                best, bs = k, s
        x, y, w, h = stats[best][:4]
        x0, y0, x1, y1 = x, y, x + w, y + h
        S = int(0.5 * sw)  # cap: if the region is bigger than half the width, take the S x S box with most energy
        if max(w, h) > S / 1.3:
            e = cv2.blur(energy, (3, 3))
            ii = cv2.integral(e)
            best_v, bx, by = -1, 0, 0
            for yy in range(0, sh - S + 1, 4):
                for xx in range(0, sw - S + 1, 4):
                    v = ii[yy + S, xx + S] - ii[yy, xx + S] - ii[yy + S, xx] + ii[yy, xx]
                    if v > best_v:
                        best_v, bx, by = v, xx, yy
            x0, y0, x1, y1 = bx + 0.12 * S, by + 0.12 * S, bx + 0.88 * S, by + 0.88 * S  # padding re-adds ~12 %
    sx, sy = Wd / sw, H / sh
    x0, x1, y0, y1 = x0 * sx, x1 * sx, y0 * sy, y1 * sy
    w, h = x1 - x0, y1 - y0
    px, py = 0.12 * w + 16, 0.12 * h + 16
    x0, x1, y0, y1 = x0 - px, x1 + px, y0 - py, y1 + py
    minw = 0.24 * Wd
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, h = max(x1 - x0, minw), max(y1 - y0, minw)
    a = w / h
    targets = [9 / 16, 1.0, 16 / 9]
    t = min(targets, key=lambda r: abs(np.log(a / r)))
    if a < t:
        w = h * t
    else:
        h = w / t
    if w > Wd:  # shrink to fit frame, keep aspect
        w = Wd; h = w / t
    if h > H:
        h = H; w = h * t
    x0 = int(round(min(max(cx - w / 2, 0), Wd - w))); y0 = int(round(min(max(cy - h / 2, 0), H - h)))
    full = full or (w * h > 0.8 * Wd * H)
    return (x0, y0, int(round(w)), int(round(h))), t, full


def sheet(imgs, cols, cell_w, cell_h, start_abs, title):
    rows = int(np.ceil(len(imgs) / cols))
    head = 64
    SW = cols * cell_w + (cols + 1) * GAP
    SH = head + rows * (cell_h + BAND) + (rows + 1) * GAP
    canvas = Image.new("RGB", (SW, SH), (40, 40, 40))
    d = ImageDraw.Draw(canvas)
    d.text((GAP + 4, 10), title, font=F_HEAD, fill=(255, 255, 255))
    for i, im in enumerate(imgs):
        r, c = divmod(i, cols)
        x = GAP + c * (cell_w + GAP)
        y = head + GAP + r * (cell_h + BAND + GAP)
        d.rectangle([x, y, x + cell_w - 1, y + BAND - 1], fill=(0, 0, 0))
        d.text((x + 8, y + 6), f"{i:02d}", font=F_BIG, fill=(255, 230, 0))
        txt = f"f{start_abs + i}"
        tw = d.textlength(txt, font=F_SMALL)
        d.text((x + cell_w - tw - 8, y + 18), txt, font=F_SMALL, fill=(170, 220, 255))
        rgb = cv2.cvtColor(cv2.resize(im, (cell_w, cell_h), interpolation=cv2.INTER_AREA
                                      if im.shape[1] > cell_w else cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB)
        canvas.paste(Image.fromarray(rgb), (x, y + BAND))
    return canvas


def do_video(args):
    video, wins = args
    os.nice(19)
    frames = read_frames(video, wins)
    meta = {}
    for w in wins:
        wid = w["window_id"]
        fr = frames[wid]
        if len(fr) != W:
            meta[wid] = {"error": f"got {len(fr)} frames"}
            continue
        out = f"{ROOT}/packs/{wid}"
        os.makedirs(out, exist_ok=True)
        s1 = sheet(fr, 6, 300, 533, w["start"], f"{wid}  full frame  (cell: window frame 00-35 | absolute frame)")
        s1.save(f"{out}/sheet_full.png", optimize=False, compress_level=6)
        (x, y, cw, ch), t, full = change_box(fr)
        crops = [f[y:y + ch, x:x + cw] for f in fr]
        if t < 0.75:
            cols, cell = 6, (300, 533)
        elif t < 1.5:
            cols, cell = 6, (400, 400)
        else:
            cols, cell = 4, (533, 300)
        s2 = sheet(crops, cols, cell[0], cell[1], w["start"],
                   f"{wid}  zoom crop x{x} y{y} {cw}x{ch}" + ("  (whole frame changes)" if full else ""))
        s2.save(f"{out}/sheet_crop.png", optimize=False, compress_level=6)
        meta[wid] = {"crop_xywh": [x, y, cw, ch], "crop_aspect": round(t, 3), "crop_is_near_full": bool(full),
                     "full_sheet_px": list(s1.size), "crop_sheet_px": list(s2.size)}
        print(wid, "done", flush=True)
    return meta


def main():
    d = json.load(open(f"{ROOT}/windows.json"))
    only = set(sys.argv[1:])
    byv = {}
    for w in d["windows"]:
        if only and w["window_id"] not in only:
            continue
        byv.setdefault(w["video"], []).append(w)
    meta = {}
    with Pool(2) as p:
        for m in p.imap_unordered(do_video, sorted(byv.items())):
            meta.update(m)
    old = {}
    pth = f"{ROOT}/pack_meta.json"
    if os.path.exists(pth):
        old = json.load(open(pth))
    old.update(meta)
    json.dump(old, open(pth, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
