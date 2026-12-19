#!/usr/bin/env python3
"""synth_chars.py - known-answer set of synthetic Rick-style characters.

Each character is drawn at 2x (2160x3840) with OpenCV anti-aliasing, downscaled (INTER_AREA) to
1080x1920, sharpened (unsharp mask sigma 1.2, amount 0.9 -> bright halo outside the ink and a dark
undershoot at the ink edges, as on the real frames), then encoded with libvpx-vp9 at 5.3 Mbit/s
(the sources are VP9 ~5.3 Mbit/s) and decoded.  Truth is computed from the 2x drawing masks.

Truth fields: H_px, head_aspect, torso_h_H, torso_w_H, leg_len_H, total_h_H, arm_thick_px,
leg_thick_px, hand_pct_H, foot_pct_H, eye_size_pct_H, eye_spacing_pct_H, eye_shape,
outline_lit_px, outline_shaded_px, arm_class, leg_class, head box (full res).
Definitions used for truth (same as given to the measurers):
  H = widest row of the head FILL (inside the outline); head height = fill rows; fill top = first
  visible fill row (under a hat if any).  torso = coloured fill of the body (outline excluded):
  torso_h = head fill bottom -> torso fill bottom; torso_w = widest torso fill row.
  leg_len = torso fill bottom -> lowest ink pixel of the feet (sole); total = fill top -> sole.
  outline per half: median perpendicular ink width over the left / right half of the head contour
  (chin sector excluded); lit = thinner half, shaded = thicker half.
  limb thickness = stroke width; hand = widest extent of the hand fill; foot = widest horizontal
  extent of the foot ink; eye size = eye height; spacing = centre distance; all in % of H.
"""
import os, sys, json, math, subprocess
import numpy as np
import cv2

OUT = '/root/work/scratch_characters/synth'
S = 2
W2, H2 = 1080 * S, 1920 * S
INK = (45, 35, 55)  # BGR approx #372d2d-ish


def bez(p0, p1, p2, n=60):
    t = np.linspace(0, 1, n)[:, None]
    return ((1 - t) ** 2) * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2


def background(rng):
    img = np.zeros((H2, W2, 3), np.float32)
    c1 = rng.uniform(60, 230, 3); c2 = rng.uniform(40, 200, 3)
    g = np.linspace(0, 1, H2)[:, None, None]
    img[:] = c1 * (1 - g) + c2 * g
    small = rng.normal(0, 1, (H2 // 64, W2 // 64, 3)).astype(np.float32)
    img += cv2.resize(small, (W2, H2), interpolation=cv2.INTER_CUBIC) * rng.uniform(3, 10)
    img += rng.normal(0, rng.uniform(0.5, 2.5), img.shape).astype(np.float32)
    img = np.clip(img, 0, 255).astype(np.uint8)
    for _ in range(rng.integers(3, 9)):  # painted world ink lines and blocks
        p = rng.integers(0, [W2, H2], 2); q = p + rng.integers(-900, 900, 2)
        cv2.line(img, tuple(int(v) for v in p), tuple(int(v) for v in q), INK, int(rng.integers(4, 12)), cv2.LINE_AA)
    for _ in range(rng.integers(1, 4)):
        p = rng.integers(0, [W2, H2], 2); s = rng.integers(100, 500, 2)
        col = tuple(int(v) for v in rng.uniform(40, 220, 3))
        cv2.rectangle(img, tuple(int(v) for v in p), tuple(int(v) for v in p + s), col, -1)
    return img


def make(i, rng):
    img = background(rng)
    Hh = rng.uniform(110, 400)  # head fill width at 1x
    asp = rng.uniform(0.72, 0.95)
    a, b = Hh / 2 * S, Hh * asp / 2 * S
    wl = rng.uniform(3.5, 9.0); ws = wl * rng.uniform(1.4, 3.0)  # outline px at 1x
    lit_left = bool(rng.random() < 0.5)
    total_guess = Hh * (asp + rng.uniform(0.7, 1.2) + rng.uniform(0.9, 1.8)) + 20
    cx = rng.uniform(0.3, 0.7) * W2
    top = rng.uniform(0.08, 0.95) * (H2 - total_guess * S - 80) + 40
    cy = top + b
    # --- masks at 2x
    fill = np.zeros((H2, W2), np.uint8); outer = np.zeros((H2, W2), np.uint8)
    wL = (wl if lit_left else ws) * S; wR = (ws if lit_left else wl) * S; wV = 0.5 * (wl + ws) * S
    ocx = cx + (wR - wL) / 2.0
    cv2.ellipse(outer, (int(round(ocx * 4)), int(round(cy * 4))), (int(round((a + (wL + wR) / 2) * 4)), int(round((b + wV) * 4))), 0, 0, 360, 255, -1, cv2.LINE_8, 2)
    cv2.ellipse(fill, (int(round(cx * 4)), int(round(cy * 4))), (int(round(a * 4)), int(round(b * 4))), 0, 0, 360, 255, -1, cv2.LINE_8, 2)
    hat = bool(rng.random() < 0.4)
    headcol = np.array([245, 247, 252]) - rng.uniform(0, 50) * np.array([1, 0.8, 0.5])
    skin_tint = rng.random() < 0.2
    if skin_tint:
        headcol = np.array([150, 200, 235])
    # --- torso
    th = rng.uniform(0.7, 1.25) * Hh * S; tw = rng.uniform(0.5, 0.9) * Hh * S
    ty0 = cy + b  # neck = head fill bottom
    tcol = rng.uniform(30, 220, 3)
    tmask = np.zeros((H2, W2), np.uint8)
    rr = int(min(tw, th) * 0.35)
    x0, x1 = int(cx - tw / 2), int(cx + tw / 2); y0, y1 = int(ty0 - 0.15 * Hh * S), int(ty0 + th)
    cv2.rectangle(tmask, (x0 + rr, y0), (x1 - rr, y1), 255, -1)
    cv2.rectangle(tmask, (x0, y0 + rr), (x1, y1 - rr), 255, -1)
    for (px, py) in [(x0 + rr, y0 + rr), (x1 - rr, y0 + rr), (x0 + rr, y1 - rr), (x1 - rr, y1 - rr)]:
        cv2.circle(tmask, (px, py), rr, 255, -1)
    tow = wl * S
    touter = cv2.dilate(tmask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * tow) | 1, int(2 * tow) | 1)))
    # --- legs
    legL = rng.uniform(0.9, 1.8) * Hh * S
    lt = rng.uniform(0.035, 0.08) * Hh * S
    leg_kind = rng.choice(['curved noodle', 'jointed 2-segment', 'rigid card'], p=[0.5, 0.25, 0.25])
    legs = np.zeros((H2, W2), np.uint8); feet = np.zeros((H2, W2), np.uint8)
    foot_len = rng.uniform(0.12, 0.25) * Hh * S
    sole = None
    for side in (-1, 1):
        p0 = np.array([cx + side * tw * 0.22, ty0 + th - 5 * S])
        p2 = p0 + np.array([side * rng.uniform(0, 0.25) * Hh * S, legL - lt / 2])
        if leg_kind == 'curved noodle':
            p1 = (p0 + p2) / 2 + np.array([side * rng.uniform(0.12, 0.3) * Hh * S, 0])
            pts = bez(p0, p1, p2)
        elif leg_kind == 'jointed 2-segment':
            k = (p0 + p2) / 2 + np.array([side * rng.uniform(0.15, 0.3) * Hh * S, 0])
            pts = np.vstack([np.linspace(p0, k, 30), np.linspace(k, p2, 30)])
        else:
            pts = np.linspace(p0, p2, 60)
        cv2.polylines(legs, [np.round(pts * 4).astype(np.int32)], False, 255, int(round(lt)), cv2.LINE_8, 2)
        fx = p2[0] + side * foot_len * 0.25
        fh = foot_len * 0.45
        cv2.ellipse(feet, (int(fx * 4), int((p2[1] + lt / 2 - fh / 2) * 4)), (int(foot_len / 2 * 4), int(fh / 2 * 4)), 0, 0, 360, 255, -1, cv2.LINE_8, 2)
    ys = np.nonzero(legs | feet)[0]; sole_y = ys.max()
    # --- arms
    at = rng.uniform(0.03, 0.065) * Hh * S
    arm_kind = rng.choice(['curved noodle', 'jointed 2-segment', 'rigid card'], p=[0.5, 0.25, 0.25])
    armL = rng.uniform(0.7, 1.1) * Hh * S
    hand_d = rng.uniform(0.08, 0.16) * Hh * S
    arms = np.zeros((H2, W2), np.uint8); hands = np.zeros((H2, W2), np.uint8)
    hand_pts = []
    for side in (-1, 1):
        p0 = np.array([cx + side * (tw / 2 - 2 * S), ty0 + 0.25 * th])
        ang = math.radians(rng.uniform(20, 70))
        p2 = p0 + armL * np.array([side * math.sin(ang), math.cos(ang)])
        if arm_kind == 'curved noodle':
            p1 = (p0 + p2) / 2 + np.array([side * 0.25 * armL, -0.1 * armL])
            pts = bez(p0, p1, p2)
        elif arm_kind == 'jointed 2-segment':
            k = (p0 + p2) / 2 + np.array([side * 0.28 * armL, -0.05 * armL])
            pts = np.vstack([np.linspace(p0, k, 30), np.linspace(k, p2, 30)])
        else:
            pts = np.linspace(p0, p2, 60)
        cv2.polylines(arms, [np.round(pts * 4).astype(np.int32)], False, 255, int(round(at)), cv2.LINE_8, 2)
        cv2.circle(hands, (int(p2[0] * 4), int(p2[1] * 4)), int(hand_d / 2 * 4), 255, -1, cv2.LINE_8, 2)
        hand_pts.append(p2)
    # --- eyes
    eh = rng.uniform(0.07, 0.16) * Hh * S
    eshape = rng.choice(['round', 'tall oval', 'wide oval'])
    ew = eh * {'round': 1.0, 'tall oval': rng.uniform(0.5, 0.7), 'wide oval': rng.uniform(1.4, 1.8)}[eshape]
    if eshape == 'wide oval':
        eh, ew = eh * 0.6, eh * 0.6 * 1.6
    esp = rng.uniform(0.22, 0.34) * Hh * S
    ey = cy - b + rng.uniform(0.45, 0.6) * 2 * b
    ecx = cx + rng.uniform(-0.08, 0.08) * Hh * S
    eyes = np.zeros((H2, W2), np.uint8)
    for side in (-1, 1):
        cv2.ellipse(eyes, (int((ecx + side * esp / 2) * 4), int(ey * 4)), (int(ew / 2 * 4), int(eh / 2 * 4)), 0, 0, 360, 255, -1, cv2.LINE_8, 2)
    mouth = np.zeros((H2, W2), np.uint8)
    cv2.ellipse(mouth, (int(ecx * 4), int((ey + 0.22 * Hh * S) * 4)), (int(0.08 * Hh * S * 4), int(0.04 * Hh * S * 4)), 0, 0, 180, 255, int(3 * S), cv2.LINE_8, 2)
    # --- hat
    hatm = np.zeros((H2, W2), np.uint8)
    if hat:
        hy = cy - b + rng.uniform(0.15, 0.3) * 2 * b
        cv2.rectangle(hatm, (int(cx - a - 25 * S), int(cy - 2.0 * b)), (int(cx + a + 25 * S), int(hy)), 255, -1)
    # ---- compose (back to front): legs+feet, torso outline, torso fill, arms, hands, head outline, head fill, eyes, mouth, hat
    def paint(m, col):
        al = (m.astype(np.float32) / 255.0)[..., None]
        img[:] = (img * (1 - al) + np.array(col, np.float32) * al).astype(np.uint8)
    paint(legs, INK); paint(feet, INK)
    paint(touter, INK); paint(tmask, tcol)
    paint(arms, INK)
    hand_out = cv2.dilate(hands, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * wl * S * 0.8) | 1,) * 2))
    paint(hand_out, INK); paint(hands, headcol)
    paint(outer, INK); paint(fill, headcol)
    paint(eyes, INK); paint(mouth, INK)
    if hat:
        hc = rng.uniform(30, 200, 3)
        paint(hatm, hc)
    # ---- truth (from masks at 2x; thresholds at 128)
    F = fill > 127
    if hat:
        F &= ~(hatm > 127)
    F &= ~(eyes > 127)
    rows = np.nonzero(F.any(1))[0]
    widths = F.sum(1)
    # widest row of the filled fill (eyes filled back) at 2x
    Ff = (fill > 127) & ~(hatm > 127)
    Hf = Ff.sum(1).max() / S
    ftop = np.nonzero(Ff.any(1))[0].min(); fbot = np.nonzero(Ff.any(1))[0].max()
    Hpx = Hf
    T = tmask > 127
    T_vis = T & ~(outer > 127) & ~(arms > 127)
    trows = np.nonzero(T_vis.any(1))[0]
    torso_bot = trows.max()
    torso_w = T_vis.sum(1).max() / S
    neck = fbot
    # outline widths: true perpendicular width = distance from fill edge through ink to outside of `outer`
    O = (outer > 127) & ~(fill > 127)
    dist_out = cv2.distanceTransform((~(outer > 127)).astype(np.uint8), cv2.DIST_L2, 5)  # 0 inside outer
    cnt = cv2.findContours((fill > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0][0][:, 0, :]
    distI = cv2.distanceTransform((outer > 127).astype(np.uint8), cv2.DIST_L2, 5)  # distance to outside of outer
    wv = []
    for (x, y) in cnt[::4]:
        nx, ny = (x - cx) / a ** 2, (y - cy) / b ** 2
        n = math.hypot(nx, ny); nx, ny = nx / n, ny / n
        if ny > 0.766:
            continue
        if hat and y < hy + 4 * S:
            continue
        wv.append((x, distI[y, x] / S))
    wv = np.array(wv)
    left = np.median(wv[wv[:, 0] < cx, 1]); right = np.median(wv[wv[:, 0] >= cx, 1])
    lit, shaded = min(left, right), max(left, right)
    truth = dict(H_px=round(Hpx, 2), head_aspect=round((fbot - ftop + 1) / S / Hpx, 4),
                 torso_h_H=round((torso_bot - neck) / S / Hpx, 4), torso_w_H=round(torso_w / Hpx, 4),
                 leg_len_H=round((sole_y - torso_bot) / S / Hpx, 4), total_h_H=round((sole_y - ftop) / S / Hpx, 4),
                 arm_thick_px=round(at / S, 2), leg_thick_px=round(lt / S, 2),
                 hand_pct_H=round(100 * hand_d / S / Hpx, 2), foot_pct_H=round(100 * (foot_len) / S / Hpx, 2),
                 eye_size_pct_H=round(100 * eh / S / Hpx, 2), eye_spacing_pct_H=round(100 * esp / S / Hpx, 2), eye_shape=str(eshape),
                 outline_lit_px=round(float(lit), 2), outline_shaded_px=round(float(shaded), 2),
                 arm_class=str(arm_kind), leg_class=str(leg_kind), hat=hat, lit_left=lit_left,
                 head_box=[int((cx - a) / S) - 6, int(ftop / S) - 6, int((cx + a) / S) + 6, int(fbot / S) + 6])
    return img, truth


def degrade(img2x, path_png, path_dec):
    im = cv2.resize(img2x, (1080, 1920), interpolation=cv2.INTER_AREA)
    bl = cv2.GaussianBlur(im.astype(np.float32), (0, 0), 1.2)
    sh = np.clip(im.astype(np.float32) * 1.9 - bl * 0.9, 0, 255).astype(np.uint8)
    cv2.imwrite(path_png, sh)
    return sh


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    seed = 2026112003
    rng = np.random.default_rng(seed)
    os.makedirs(OUT, exist_ok=True)
    truths = []
    for i in range(n):
        img, t = make(i, rng)
        degrade(img, os.path.join(OUT, 'pre_%03d.png' % i), None)
        t['id'] = i
        truths.append(t)
    # encode all as one VP9 clip at 5.3 Mbit/s, 30 fps (each frame repeated 3x so the encoder sees a static shot)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '10', '-i', os.path.join(OUT, 'pre_%03d.png'),
                    '-vf', 'fps=30', '-c:v', 'libvpx-vp9', '-b:v', '5300k', '-deadline', 'good', '-cpu-used', '4', '-row-mt', '1',
                    '-pix_fmt', 'yuv420p', os.path.join(OUT, 'synth.webm')], check=True)
    # decode the middle copy of each
    for i in range(n):
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', os.path.join(OUT, 'synth.webm'), '-vf', 'select=eq(n\\,%d)' % (3 * i + 1),
                        '-vsync', '0', '-frames:v', '1', os.path.join(OUT, 'dec_%03d.png' % i)], check=True)
    json.dump(dict(seed=seed, doc=__doc__, truth=truths), open(os.path.join(OUT, 'truth.json'), 'w'), indent=1)
    print('ok', n)
