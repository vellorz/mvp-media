"""Draw a placeholder Rick-proportioned 2D character card (T008 proportions) for environment tests only."""
from PIL import Image, ImageDraw
import sys, math
def draw(out, shirt=(46, 110, 170), pants=None, H=1300):
    W = int(H * 0.55); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    hh = 0.31 * H; hw = hh / 0.93; ink = max(3, int(0.032 * hw)); cx = W / 2
    legL = 1.27 * hh * 0.98; torsoH = 1.0 * hh; feet = H - 8; hip = feet - legL; neck = hip - torsoH; top = neck - hh + 0.06 * hh
    lw = int(0.044 * hw)
    for dx in (-0.16, 0.16):  # legs, straight tubes
        d.line([(cx + dx * hw, hip - 5), (cx + dx * hw, feet - 10)], fill=(17, 17, 17), width=lw)
        d.ellipse([cx + dx * hw - lw * 1.6, feet - 18, cx + dx * hw + lw * 2.2, feet], fill=(17, 17, 17))
    tw = hw / 1.54  # torso capsule
    d.rounded_rectangle([cx - tw / 2, neck - 0.05 * hh, cx + tw / 2, hip + 0.06 * hh], radius=int(tw * 0.45), fill=shirt, outline=(17, 17, 17), width=ink)
    aw = int(0.035 * hw)  # arms: root just under the head (0.68 body H), soft bend, hand at 0.33 body H
    for s in (-1, 1):
        rx, ry = cx + s * tw * 0.46, H - 0.68 * H; hx, hy = cx + s * tw * 0.72, H - 0.33 * H
        ex, ey = (rx + hx) / 2 + s * 0.06 * hw, (ry + hy) / 2
        pts = [(rx + (1 - t) ** 2 * 0 + 0, 0) for t in [0]]
        seg = [((1 - t) ** 2 * rx + 2 * (1 - t) * t * ex + t * t * hx, (1 - t) ** 2 * ry + 2 * (1 - t) * t * ey + t * t * hy) for t in [i / 20 for i in range(21)]]
        d.line(seg, fill=(17, 17, 17), width=aw, joint="curve")
        r = 0.104 * hw / 2; d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=(250, 248, 242), outline=(17, 17, 17), width=max(2, ink - 2))
    # egg head: widest at 0.48 from top
    pts = []
    for i in range(120):
        a = 2 * math.pi * i / 120; y = math.sin(a); x = math.cos(a)
        wmul = 1.0 if y < 0 else 1.0 - 0.18 * y * y
        pts.append((cx + x * hw / 2 * wmul, top + hh / 2 + y * hh / 2))
    d.polygon(pts, fill=(250, 248, 242), outline=(17, 17, 17), width=ink)
    ey_ = top + 0.45 * hh
    for s in (-1, 1):
        d.ellipse([cx + s * 0.17 * hw - 7, ey_ - 9, cx + s * 0.17 * hw + 7, ey_ + 9], fill=(17, 17, 17))
        d.line([(cx + s * 0.17 * hw - 18, ey_ - 30 - s * 3), (cx + s * 0.17 * hw + 16, ey_ - 28 + s * 3)], fill=(17, 17, 17), width=6)
    d.arc([cx - 0.05 * hw, top + 0.6 * hh, cx + 0.22 * hw, top + 0.76 * hh], 10, 160, fill=(17, 17, 17), width=6)
    im.save(out)
if __name__ == "__main__":
    draw(sys.argv[1], tuple(int(v) for v in sys.argv[2].split(",")) if len(sys.argv) > 2 else (46, 110, 170))
