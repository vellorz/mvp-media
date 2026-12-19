#!/usr/bin/env python3
"""Build loop-4 blind packs from /root/work/labels6/MANIFEST.json. PRIVATE output; never copy frames to a repo.

Per item -> /root/work/labels6/packs/<id>/
  sheet_full.png  all window frames, full frame, 6 columns, 300 x 533 cells
  sheet_crop.png  same frames, zoom on the most-changing region (loop-3 change_box: camera motion cancelled
                  by a per-pair similarity alignment before differencing; cut pairs skipped), region measured
                  over the logged range +-1 f only; one fixed box applied to all frames of the window.
                  Assets have no logged screen position, so the asset crop is also the most-changing region.
  sheet_diff.png  camera-compensated |frame(i) - aligned frame(i-1)| per frame (frame 0 has no predecessor)
  More than 36 frames -> split into equal halves: sheet_full_1.png, sheet_full_2.png (same for crop, diff).
Each cell: big yellow clip-relative counter 0.. (continues across split sheets), small blue absolute frame.
No video id, action or asset name anywhere in a pack.
Frames are decoded once per video, sequentially, with a 48-frame rolling buffer (1-based frame numbers).
Single process, nice 19.
"""
import json, os, sys
from collections import deque
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, "/root/work/labels")
from build_packs import change_box, similarity_align  # loop-3 camera-cancelled crop code (reused unchanged)

cv2.setNumThreads(1)
ROOT = "/root/work/labels6"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_BIG = ImageFont.truetype(FONT_B, 60)
F_SMALL = ImageFont.truetype(FONT_B, 30)
F_HEAD = ImageFont.truetype(FONT_B, 40)
BAND = 76
GAP = 6
MAXPER = 36


def sheet(imgs, cols, cell_w, cell_h, start_abs, first_idx, title, tags=None):
    """loop-3 sheet() with a bigger counter band; counters start at first_idx."""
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
        d.text((x + 8, y + 5), f"{first_idx + i}", font=F_BIG, fill=(255, 230, 0))
        txt = f"f{start_abs + i}"
        tw = d.textlength(txt, font=F_SMALL)
        d.text((x + cell_w - tw - 8, y + 6), txt, font=F_SMALL, fill=(120, 190, 255))
        if tags and tags[i]:
            tw = d.textlength(tags[i], font=F_SMALL)
            d.text((x + cell_w - tw - 8, y + 40), tags[i], font=F_SMALL, fill=(255, 120, 120))
        rgb = cv2.cvtColor(cv2.resize(im, (cell_w, cell_h), interpolation=cv2.INTER_AREA
                                      if im.shape[1] > cell_w else cv2.INTER_CUBIC), cv2.COLOR_BGR2RGB)
        canvas.paste(Image.fromarray(rgb), (x, y + BAND))
    return canvas


def diff_frames(frames):
    """Camera-compensated abs difference at 540 x 960: previous frame aligned to current (loop-3 alignment),
    shown white-hot ((diff - 10) x 3, noise floor 10) over the current frame dimmed to 25 %. Tag 'cut?' when > 30 % of pixels change."""
    sw, sh = 540, 960
    g = [cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f, (sw, sh), interpolation=cv2.INTER_AREA),
                                       cv2.COLOR_BGR2GRAY), (3, 3), 0) for f in frames]
    out, tags = [], []
    for i, b in enumerate(g):
        base = (b.astype(np.float32) * 0.25)
        if i == 0:
            img = base
            tags.append("no prev")
        else:
            al = similarity_align(g[i - 1], b)
            dd = cv2.absdiff(al, b).astype(np.float32)
            bm = 6
            dd[:bm, :] = dd[-bm:, :] = 0
            dd[:, :bm] = dd[:, -bm:] = 0
            img = np.clip(base + np.maximum(dd - 10.0, 0) * 3.0, 0, 255)
            tags.append("cut?" if (dd > 14).mean() > 0.30 else "")
        img = img.astype(np.uint8)
        out.append(cv2.cvtColor(img, cv2.COLOR_GRAY2BGR))
    return out, tags


def chunks(n):
    k = int(np.ceil(n / MAXPER))
    per = int(np.ceil(n / k))
    return [(i, min(i + per, n)) for i in range(0, n, per)]


def save_set(out, name, imgs, cols, cell, start_abs, iid, label, tags=None):
    parts = chunks(len(imgs))
    files, sizes = [], []
    for k, (a, b) in enumerate(parts, 1):
        fn = f"{name}.png" if len(parts) == 1 else f"{name}_{k}.png"
        part = f"" if len(parts) == 1 else f"  part {k}/{len(parts)}"
        s = sheet(imgs[a:b], cols, cell[0], cell[1], start_abs + a, a,
                  f"{iid}  {label}  (cells {a}-{b - 1}){part}", tags[a:b] if tags else None)
        s.save(f"{out}/{fn}", optimize=False, compress_level=6)
        files.append(fn); sizes.append(list(s.size))
    return files, sizes


def build(it, fr):
    iid = it["item"]
    out = f"{ROOT}/packs/{iid}"
    os.makedirs(out, exist_ok=True)
    ws = it["window_start_f"]
    f1, z1 = save_set(out, "sheet_full", fr, 6, (300, 533), ws, iid, "full frame")
    # crop region from the pairs inside the logged range (+-1 f), so padding frames do not steer it
    a0 = max(0, it["pad_before"] - 1)
    a1 = min(len(fr), it["pad_before"] + (it["logged_end_f"] - it["logged_start_f"] + 1) + 1)
    (x, y, cw, ch), t, full = change_box(fr[a0:a1] if a1 - a0 >= 2 else fr)
    crops = [f[y:y + ch, x:x + cw] for f in fr]
    if t < 0.75:
        cols, cell = 6, (300, 533)
    elif t < 1.5:
        cols, cell = 6, (400, 400)
    else:
        cols, cell = 4, (533, 300)
    f2, z2 = save_set(out, "sheet_crop", crops, cols, cell, ws, iid,
                      "zoom crop" + ("  (whole frame changes)" if full else ""))
    dfr, tags = diff_frames(fr)
    f3, z3 = save_set(out, "sheet_diff", dfr, 6, (300, 533), ws, iid, "camera-compensated difference", tags)
    return {"crop_xywh": [x, y, cw, ch], "crop_aspect": round(t, 3), "crop_is_near_full": bool(full),
            "files": f1 + f2 + f3, "sheet_px": {"full": z1, "crop": z2, "diff": z3},
            "cut_tags": [i for i, tg in enumerate(tags) if tg == "cut?"]}


def do_video(video, items, meta):
    by_end = {}
    for it in items:
        by_end.setdefault(it["window_end_f"], []).append(it)
    last = max(by_end)
    buf = deque(maxlen=48)
    cap = cv2.VideoCapture(f"/root/work/src/{video}.mp4")
    i = 0
    while i < last:
        ok, f = cap.read()
        if not ok:
            break
        i += 1
        buf.append((i, f))
        for it in by_end.get(i, []):
            fr = [x for n, x in buf if it["window_start_f"] <= n <= it["window_end_f"]]
            if len(fr) != it["window_frames"]:
                meta[it["item"]] = {"error": f"got {len(fr)} frames"}
                continue
            meta[it["item"]] = build(it, fr)
            print(it["item"], "done", flush=True)
    cap.release()
    for it in items:
        meta.setdefault(it["item"], {"error": f"video ended at frame {i}"})


def main():
    os.nice(19)
    man = json.load(open(f"{ROOT}/MANIFEST.json"))
    only = set(sys.argv[1:])
    byv = {}
    for it in man["items"]:
        if only and it["item"] not in only:
            continue
        byv.setdefault(it["video"], []).append(it)
    pth = f"{ROOT}/pack_meta.json"
    meta = json.load(open(pth)) if os.path.exists(pth) else {}
    for v in sorted(byv):
        do_video(v, byv[v], meta)
        json.dump(meta, open(pth, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
