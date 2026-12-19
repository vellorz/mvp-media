"""Rick #21 dashcam HUD overlay (in-frame graphic, sets thread S27). Layout MEASURED on census stills f21_23/24 (240x427):
REC dot centre (.067 W, .066 H), 'REC' cap height ~.016 H; date+time line at .094 H from x .05 W; speed 'N MPH' right-aligned
at .94 W, .066 H, cap ~.023 H; 'FRONT 1080P' right-aligned at .094 H, cap ~.012 H. White monospace with a dark soft shadow.
Clock ticks with the frame; speed eases between keys; REC dot blinks 1 s on / 0.5 s off [INFERRED].
usage: python3 hud_dashcam.py OUT_DIR W H FPS N_FRAMES "11/07/2026 06:42:19 AM" "0:7,60:31"   -> RGBA PNG sequence"""
import sys, os, datetime
from PIL import Image, ImageDraw, ImageFont, ImageFilter
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"
if not os.path.exists(MONO): MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def font(px): return ImageFont.truetype(MONO, max(6, int(px)))
def speed_at(f, keys):
    ks = sorted(keys)
    if f <= ks[0][0]: return ks[0][1]
    for (f0, v0), (f1, v1) in zip(ks, ks[1:]):
        if f0 <= f <= f1:
            t = (f - f0) / max(1, f1 - f0); t = t * t * (3 - 2 * t); return v0 + (v1 - v0) * t
    return ks[-1][1]
def frame(W, H, t_s, start, mph):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    capk = 1.13   # font px per cap-height px (JetBrains Mono)
    when = start + datetime.timedelta(seconds=t_s)
    items = [("REC", (0.092 * W, 0.066 * H), 0.016 * H, "lm"),
             (when.strftime("%m/%d/%Y  %I:%M:%S %p"), (0.05 * W, 0.094 * H), 0.016 * H, "lm"),
             (f"{int(round(mph))} MPH", (0.94 * W, 0.066 * H), 0.023 * H, "rm"),
             ("FRONT  1080P", (0.94 * W, 0.094 * H), 0.012 * H, "rm")]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for txt, (x, y), cap, anc in items:
        f_ = font(cap * capk); off = max(1, int(cap * 0.12))
        ds.text((x + off, y + off), txt, font=f_, fill=(0, 0, 0, 170), anchor=anc); d.text((x, y), txt, font=f_, fill=(245, 245, 240, 255), anchor=anc)
    if (t_s % 1.5) < 1.0:
        r = 0.0085 * H; cx, cy = 0.067 * W, 0.066 * H
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(235, 30, 30, 255))
    sh = sh.filter(ImageFilter.GaussianBlur(max(1, H * 0.0015)))
    return Image.alpha_composite(sh, im)
if __name__ == "__main__":
    out, W, H, fps, n, start, keys = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7]
    st = datetime.datetime.strptime(start, "%m/%d/%Y %I:%M:%S %p"); ks = [tuple(map(float, k.split(":"))) for k in keys.split(",")]
    os.makedirs(out, exist_ok=True)
    for i in range(n): frame(W, H, i / fps, st, speed_at(i, ks)).save(os.path.join(out, f"hud_{i:04d}.png"))
    print("DONE", n)
