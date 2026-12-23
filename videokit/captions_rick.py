"""Rick caption spec (gap audit G11, measured on 24 Rick videos, Dec 6 2026). Drop-in for post_*.py caption code.
Measured: caption centre y = 0.703 H (24/24 videos); x-height 0.028-0.034 H; crisp black stroke 3.8-4.6 px @540 W
(= 0.0071-0.0085 W); hard black drop shadow down-right; white fill; no box, no blur halo; mostly ONE word per card,
two only when both are short ("No, you"). Font fit (n/o/a/d/N ratios + visual): Poppins Bold (OFL) err 0.028,
our Montserrat Black is ~10 % wider per glyph. Usage: img = draw(img, "word")  (PIL RGB/RGBA, any size)."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "Poppins-Bold.ttf")
CENTRE_Y = 0.703; XH = 0.0205; STROKE = 0.0072; SHX, SHY = 0.0, 0.0   # fill x-height 0.0205 H (20 of 24 Rick videos 0.0198-0.0208)
_cache = {}
def font_for(H):
    if H in _cache: return _cache[H]
    f = ImageFont.truetype(FONT, 100); bb = f.getbbox("x"); s = XH * H / (bb[3] - bb[1])
    f = ImageFont.truetype(FONT, max(8, int(round(100 * s)))); _cache[H] = f; return f
def chunks(words, max_chars=7):
    """words: [(w, start, end)]. One word per card; join two only when both short and no punctuation break between."""
    out, i = [], 0
    while i < len(words):
        w, s, e = words[i]
        if i + 1 < len(words) and len(w) + len(words[i + 1][0]) <= max_chars and not w.rstrip("\u201d\u2019")[-1:] in ".!?" and words[i + 1][1] - e < 0.12:
            out.append((w + " " + words[i + 1][0], s, words[i + 1][2])); i += 2
        else:
            out.append((w, s, e)); i += 1
    return out
def draw(img, text, cy=None):
    W, H = img.size; f = font_for(H); d = ImageDraw.Draw(img)
    sw = max(1, int(round(STROKE * W))); tw = d.textlength(text, font=f)
    bb = f.getbbox("x"); xh = bb[3] - bb[1]
    x = (W - tw) / 2; y = (cy or CENTRE_Y) * H - bb[1] - xh / 2   # x-height band centred on 0.703 H
    d.text((x + SHX * W, y + SHY * W), text, font=f, fill=(0, 0, 0), stroke_width=sw, stroke_fill=(0, 0, 0))
    d.text((x, y), text, font=f, fill=(255, 255, 255), stroke_width=sw, stroke_fill=(0, 0, 0))
    return img
if __name__ == "__main__":
    import sys
    im = Image.open(sys.argv[1]).convert("RGB"); draw(im, sys.argv[3] if len(sys.argv) > 3 else "grabs").save(sys.argv[2])
