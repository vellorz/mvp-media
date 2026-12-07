"""C16 idle 3/4 arms sheet (arm16 idle mode + round pivots). Rick crops from /home/user/c16/idle/hr (frames of the reference videos),
ours = 2D composite at the rig geometry (same method as sheet_arm16.py). python3 sheet_idle16.py"""
import sys, os
sys.path[:0] = ['/home/user/mm/costumes16/arms']
import types
SA = types.SimpleNamespace(); _ns = {}
exec(open('/home/user/mm/costumes16/arms/sheet_arm16.py').read().split('H = 520')[0], _ns)   # helpers only (no sheet_arm16 output)
SA.__dict__.update(_ns)
_qt = _ns['view16'].q_top
_ns['view16'].q_top = lambda cast, n, v: cast.split_body(n)[0] if v == 'front' else _qt(cast, n, v)
from PIL import Image, ImageDraw, ImageFont
HR = '/home/user/c16/idle/hr/'
HIDDEN = [('v06_t9', '#06 9.0', (100, 840, 340, 1340)), ('v04_t7.5', '#04 7.5', (320, 420, 600, 1200)),
          ('v13_t25.5', '#13 25.5', (680, 740, 980, 1460)), ('v21_t39', '#21 39 near', (100, 250, 600, 1700)),
          ('v08_t10', '#08 10 near', (220, 920, 540, 1750)), ('r25_16.0', '#25 16 none', None)]
BOTH = [('v06_t30', 'woman #06 30', (300, 1050, 740, 1920)), ('v06_t30', 'man #06 30', (740, 1050, 1080, 1920)),
        ('v06_t31.5', 'kid #06 31.5', (360, 620, 620, 1400)), ('v06_t31.5', 'helmet #06 31.5', (620, 620, 880, 1400)),
        ('v04_t7.5', 'cook #04 7.5', (520, 360, 880, 1200))]
H = 380; f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
def crop(fn, box):
    if box is None: im = Image.open('/home/user/c16/arm/c_purple25.png').convert('RGB')
    else: im = Image.open(HR + fn + '.png').convert('RGB').crop(box)
    return im.resize((int(im.width * H / im.height), H))
def strip(items):
    ims = [(lab, crop(fn, b)) for fn, lab, b in items]; W = sum(i.width for _, i in ims) + 8 * len(ims)
    S = Image.new('RGB', (W, H + 24), 'white'); d = ImageDraw.Draw(S); x = 0
    for lab, i in ims:
        S.paste(i, (x, 24)); d.text((x + 2, 2), lab, fill='black', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)); x += i.width + 8
    return S
PY = SA.PY
# ours, teacher qL idle: before = both arms hanging at the shoulder edges (lib T010 idle u=1); after = far (viewer-right on qL) hidden
before = SA.char(SA.N, 'qL', [((275, PY), (262, 612), -6), ((525, PY), (538, 612), 6)], SA.FACE)
after = SA.char(SA.N, 'qL', [((275, PY), (262, 612), -6)], SA.FACE)
# round body (choirman, GEO round): pivots 400 +- 179 (before) vs 400 +- 158 (after) at row 192, front card
RN = 'choirman'; RF = list(SA.cast.C[RN]['faces'])[0]
rb = SA.char(RN, 'front', [((221, PY), (210, 612), -6), ((579, PY), (590, 612), 6)], RF)
ra = SA.char(RN, 'front', [((242, PY), (232, 612), -6), ((558, PY), (568, 612), 6)], RF)
def fit(im, h=H): return im.resize((int(im.width * h / im.height), h))
s1 = strip(HIDDEN); s2 = strip(BOTH)
ours = [fit(before), fit(after), fit(rb), fit(ra)]; OL = ['qL idle BEFORE', 'AFTER', 'round BEFORE .179', 'round AFTER .158']
W = max(s1.width, s2.width, sum(i.width for i in ours) + 40) + 260
S = Image.new('RGB', (W, 3 * (H + 24) + 3 * 34 + 50), 'white'); d = ImageDraw.Draw(S); y = 0
d.text((8, y + 6), 'RICK idle 3/4, far arm hidden: 9/15 (none 6, near only 3)', fill='black', font=f); S.paste(s1, (8, y + 32)); y += H + 24 + 34
d.text((8, y + 6), 'RICK idle 3/4, both arms visible: 5/15, thin lines ON the torso outline, hands at the hem', fill='black', font=f); S.paste(s2, (8, y + 32)); y += H + 24 + 34
d.text((8, y + 6), 'OURS: ' + ' | '.join(OL), fill='black', font=f); x = 8
for i in ours: S.paste(i, (x, y + 32)); x += i.width + 12
y += H + 34
d.text((8, y + 6), 'arm16 idle mode: far arm hidden on idle 3/4 unless raised; near arm unchanged. (#01 21 akimbo not shown)', fill='black', font=f)
out = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/views/c16_idle_arms_v1.jpg'
S.save(out, quality=88); print(S.size)
