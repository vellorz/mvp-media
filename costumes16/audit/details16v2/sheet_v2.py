"""C16 DETAIL16 v2 sheet: Rick | ours before | ours after (+3/4 where it matters)."""
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/c16/d2/'; H = 420
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
def rk(p, box):
    i = Image.open(p).convert('RGB').crop(box); return i.resize((int(i.width * H / i.height), H))
def card(p):
    i = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', i.size, (232, 230, 226, 255)); bg.alpha_composite(i)
    bg = bg.convert('RGB'); return bg.resize((int(bg.width * H / bg.height), H))
ROWS = [
 ("legs: Rick #12 t54 (legs = ink lines) | teacher before (grey-purple trouser legs) | after LEGINK16 (ink)",
  [rk('/home/user/c16/gr/fresh/F_v12_t54.png', (250, 700, 830, 1900)), card(D + 'before_teacher.png'), card(D + 'after_teacher.png')]),
 ("police belt: Rick #13 t17.8 | postman before (v .73-.85, tall narrow buckle) | after (full-width band v .78-.89, square buckle) | after 3/4",
  [rk('/home/user/c16/cap/v13_t17.8_a.png', (340, 850, 800, 1350)), card(D + 'before_postman.png'), card(D + 'after_postman.png'), card(D + 'after_postman_qL.png')]),
 ("boyF red tag: Rick capboy #24 t1.0 HAS a small low tag -> kept, shrunk | before | after",
  [rk('/home/user/c16/d16/v24_t1.0.png', (110, 470, 270, 700)), card(D + 'before_boyF.png'), card(D + 'after_boyF.png')]),
 ("strap kind: Rick #19 t22 camera V-strap | new role camera19 front | 3/4 (strap follows view16)",
  [rk('/home/user/c16/gr/fresh/F_v19_t22.png', (60, 620, 520, 1500)), card(D + 'after_camera19.png'), card(D + 'after_camera19_qL.png')]),
]
W = max(sum(i.width for i in r[1]) + 10 * len(r[1]) for r in ROWS) + 10
S = Image.new('RGB', (W, len(ROWS) * (H + 34) + 40), 'white'); d = ImageDraw.Draw(S); y = 6
d.text((6, y), 'C16 DETAIL16 v2 + LEGINK16 (audit/C16_GAP_RANK.md rows 4, 7, 12, 13; row 6 collars: no change, see notes)', fill='black', font=f); y += 30
for t, ims in ROWS:
    d.text((6, y), t, fill='black', font=f); x = 6
    for i in ims: S.paste(i, (x, y + 22)); x += i.width + 10
    y += H + 34
S.save('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/audit/c16_details_v2.jpg', quality=88); print(S.size)
