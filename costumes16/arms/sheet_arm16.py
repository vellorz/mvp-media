"""C16 arm16 sheet: Rick 3/4 crop | ours before (lib T010 port) | ours after (arm16). 2D composite at the rig's own geometry
(card 800 px = 0.8 m, shoulder pivot row 192 / x 400+-125 for 'tall', head disc centre row -92, 550 px head card); arms drawn as one
quadratic noodle (Rick ink 38,22,30, 25 px, 38 px mitten). Run with python3 (not Blender)."""
import sys, os
sys.path[:0]=['/root/cc/src','/home/user/mm/costumes16/views','/home/user/mm/costumes16/sil','/home/user/mm/costumes16/shade']; os.chdir('/root/cc/src')
import cast, view16, sil16, shade16
from PIL import Image, ImageDraw, ImageFont
sil16.apply(cast); shade16.apply(cast, force=True); os.environ['SIL16CAP'] = '1'
INK = (38, 22, 30, 255); SHX = 125; PY = 192; OY = 420   # canvas offset: card row 0 sits at canvas y OY
def noodle(d, a, b, bow):
    (x0, y0), (x1, y1) = a, b; mx, my = (x0 + x1) / 2, (y0 + y1) / 2; dx, dy = x1 - x0, y1 - y0; L = max(1, (dx * dx + dy * dy) ** .5)
    cx, cy = mx - dy / L * bow, my + dx / L * bow
    P = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1) for t in [i / 30 for i in range(31)]]
    d.line(P, fill=INK, width=25, joint='curve'); d.ellipse([x1 - 19, y1 - 19, x1 + 19, y1 + 19], fill=INK)
    d.ellipse([x0 - 12, y0 - 12, x0 + 12, y0 + 12], fill=INK)
def char(n, view, arms, face):
    top, legs = cast.split_body(n); q = view16.q_top(cast, n, view)
    cv = Image.new('RGBA', (800, 1050 + OY), (236, 232, 226, 255))
    cv.alpha_composite(legs, (0, OY)); cv.alpha_composite(q, (0, OY))
    lay = Image.new('RGBA', cv.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for a, b, bow in arms: noodle(d, (a[0], a[1] + OY), (b[0], b[1] + OY), bow)
    cv.alpha_composite(lay)
    h = cast.head(n, face); s = 550 / 1024; h = h.resize((int(h.width * s), int(h.height * s)))
    cv.alpha_composite(h, (400 - h.width // 2, OY - 92 - int(512 * s)))
    return cv.convert('RGB').crop((0, OY - 92 - 300, 800, OY + 1050))
N = 'teacher'; FACE = list(cast.C[N]['faces'])[0]
R = '/home/user/c16/arm/'
ROWS = [('c_rail03.png', 'railman #03 20.0 3/4-R handshake', 'qR',
         [((390, PY + 50), (720, 212), -30), ((525, PY), (555, 612), 10)],
         [((480, PY), (720, 212), -30)]),
        ('c_miner23.png', 'miner #23 42.0 3/4-L hand to belly', 'qL',
         [((410, PY + 50), (380, 440), 30), ((275, PY), (245, 612), -10)],
         [((320, PY), (380, 440), 40)]),
        ('c_police02.png', 'police #02 0.5 3/4-L raise', 'qL',
         [((406, PY - 35), (120, -60), -30), ((275, PY), (245, 612), -10)],
         [((288, PY - 50), (120, -60), -20)])]
H = 520; f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
def fit(im): return im.resize((int(im.width * H / im.height), H))
rows = []
for rk, lab, v, before, after in ROWS:
    rows.append((lab, [fit(Image.open(R + rk).convert('RGB')), fit(char(N, v, before, FACE)), fit(char(N, v, after, FACE))]))
W = max(max(sum(i.width for i in r) + 40 for _, r in rows), 1260)
S = Image.new('RGB', (W, len(rows) * (H + 36) + 40), 'white'); d = ImageDraw.Draw(S); y = 0
for lab, ims in rows:
    d.text((8, y + 8), lab + ':  Rick | ours BEFORE | ours AFTER (arm16)', fill='black', font=f); x = 0
    for i in ims: S.paste(i, (x, y + 36)); x += i.width + 20
    y += H + 36
d.text((8, y + 8), 'AFTER: active root on the facing side (u .18; raise .05), far arm hidden (Rick 6/9, T010 7/12)', fill='black', font=f)
out = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/views/c16_arm_root_v1.jpg'
S.save(out, quality=88); print(S.size)
