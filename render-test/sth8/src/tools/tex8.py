# r50 textures for the new sets and join devices (flat cartoon art, plum ink lines like the rest of the cast/props)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, random
T = '/root/cc/tex/'; INK = (46, 28, 54, 255); R = random.Random(50)
def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'):
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()
def paper(im, base, n=9000):
    d = ImageDraw.Draw(im); W, H = im.size
    for _ in range(n):
        x, y = R.randrange(W), R.randrange(H); k = R.randint(-10, 10); d.point((x, y), fill=tuple(max(0, min(255, c + k)) for c in base) + (255,))
# banknote: 100 KRONOR, oval portrait of the inventor (his own head card), guilloche border
W, H = 1024, 512; im = Image.new('RGBA', (W, H), (222, 214, 178, 255)); paper(im, (222, 214, 178)); d = ImageDraw.Draw(im)
d.rounded_rectangle([6, 6, W - 7, H - 7], 22, outline=INK, width=10)
for k in range(0, W, 14): d.arc([k - 40, 20, k + 40, 70], 0, 180, fill=(120, 140, 110, 255), width=2); d.arc([k - 40, H - 70, k + 40, H - 20], 180, 360, fill=(120, 140, 110, 255), width=2)
d.ellipse([360, 90, 664, 430], fill=(200, 214, 190, 255), outline=INK, width=8)
hd = Image.open(T + 'inventor_h_content.png').convert('RGBA').resize((300, 300)); im.alpha_composite(hd, (362, 112))
d.text((70, 200), '100', font=font(120), fill=(90, 110, 80, 255)); d.text((720, 200), '100', font=font(120), fill=(90, 110, 80, 255))
d.text((330, 434), 'KRONOR', font=font(54), fill=INK)
im.save(T + 'banknote.png')
# small note sprite for the money rain (alpha border)
sm = im.resize((256, 128)); sm.save(T + 'fx_note.png'); sm.transpose(Image.FLIP_LEFT_RIGHT).save(T + 'fx_note_L.png')
# parasol stripes (red / cream), seamless around
W = 1024; im = Image.new('RGBA', (W, 256)); d = ImageDraw.Draw(im)
for k in range(8): d.rectangle([k * 128, 0, k * 128 + 63, 255], fill=(196, 44, 46, 255)); d.rectangle([k * 128 + 64, 0, k * 128 + 127, 255], fill=(244, 236, 214, 255))
im.save(T + 'stripes.png')
# red folder close (J4 match): the red parasol fabric stripe = same red
im = Image.new('RGBA', (512, 512), (196, 44, 46, 255)); paper(im, (196, 44, 46), 6000); im.save(T + 'dev_redcloth.png')
# wallpapers: ministry (green stripes + laurel dots), royal study (crimson damask with gold)
def wallpaper(name, base, a, b, kind):
    W = 2048; im = Image.new('RGBA', (W, W), base + (255,)); paper(im, base, 40000); d = ImageDraw.Draw(im)
    if kind == 'stripe':
        for x in range(0, W, 128): d.rectangle([x, 0, x + 40, W], fill=a + (255,)); d.line([x + 64, 0, x + 64, W], fill=b + (255,), width=4)
    else:
        for y in range(0, W, 170):
            for x in range(0, W, 170):
                ox = 85 if (y // 170) % 2 else 0; cx, cy = x + ox, y + 85
                d.polygon([(cx, cy - 46), (cx + 26, cy), (cx, cy + 46), (cx - 26, cy)], fill=a + (255,))
                d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=b + (255,))
    d.rectangle([0, int(W * 0.84), W, W], fill=tuple(int(c * 0.55) for c in base) + (255,))
    for x in range(0, W, 200): d.rectangle([x + 16, int(W * 0.86), x + 184, W - 20], outline=INK, width=5)
    im.save(T + name + '.png')
wallpaper('wp_ministry', (66, 104, 84), (54, 88, 70), (214, 190, 120), 'stripe')
wallpaper('wp_royal', (128, 30, 40), (104, 22, 32), (226, 184, 96), 'damask')
wallpaper('wp_villa', (236, 214, 176), (226, 200, 160), (196, 140, 96), 'stripe')
# vault steel and deposit-box doors
im = Image.new('RGBA', (1024, 1024), (148, 152, 156, 255)); paper(im, (148, 152, 156), 30000); d = ImageDraw.Draw(im)
for y in range(0, 1024, 128):
    for x in range(0, 1024, 170): d.rectangle([x + 6, y + 6, x + 164, y + 122], outline=(70, 72, 78, 255), width=5); d.ellipse([x + 76, y + 54, x + 94, y + 72], fill=(196, 170, 90, 255), outline=INK, width=2)
im.save(T + 'deposit.png')
# vault door face (device for J9: the door fills the frame dark)
W = 1024; im = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.ellipse([10, 10, W - 10, W - 10], fill=(110, 114, 120, 255), outline=INK, width=14)
d.ellipse([140, 140, W - 140, W - 140], outline=(80, 82, 90, 255), width=18)
for a in range(0, 360, 30):
    x, y = W / 2 + 430 * math.cos(math.radians(a)), W / 2 + 430 * math.sin(math.radians(a)); d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(180, 160, 100, 255), outline=INK, width=4)
for a in (0, 120, 240):
    x, y = W / 2 + 260 * math.cos(math.radians(a)), W / 2 + 260 * math.sin(math.radians(a)); d.line([W / 2, W / 2, x, y], fill=(60, 60, 66, 255), width=36); d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=(70, 70, 76, 255), outline=INK, width=5)
d.ellipse([W / 2 - 80, W / 2 - 80, W / 2 + 80, W / 2 + 80], fill=(196, 170, 90, 255), outline=INK, width=8)
im.save(T + 'dev_vault.png')
# black dip (soft edge) and red velvet curtain
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse([20, 20, 492, 492], fill=(8, 6, 10, 255)); im = im.filter(ImageFilter.GaussianBlur(26)); im.save(T + 'dev_black.png')
W, H = 1024, 1024; im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
for x in range(W):
    v = 0.62 + 0.38 * math.sin(x / W * math.pi * 14); d.line([x, 0, x, H], fill=(int(150 * v), int(26 * v), int(36 * v), 255))
d.rectangle([0, 0, W, 60], fill=(200, 160, 70, 255)); d.line([0, 60, W, 60], fill=INK, width=6)
im.save(T + 'curtain.png')
# snow flurry puff (J19): white cloud with blue-grey ink edge and flakes
im = Image.open(T + 'fx_smoke.png').convert('RGBA'); px = im.load()
for y in range(im.size[1]):
    for x in range(im.size[0]):
        r, g, b, a = px[x, y]
        if a: px[x, y] = (min(255, r + 10), min(255, g + 14), min(255, b + 24), a) if r > 120 else (70, 86, 110, a)
d = ImageDraw.Draw(im)
for _ in range(40):
    x, y = R.randrange(60, 450), R.randrange(60, 450); s = R.randint(4, 9); d.ellipse([x - s, y - s, x + s, y + s], fill=(250, 252, 255, 255))
im.save(T + 'fx_snowpuff.png')
# statutes page for the king (blue print, seal space)
print('TEX8_OK')
