"""c16_lib_21_24: per L1 role: Rick crop | ours cast.body (shade16 + sil16 SIL16CAP=1 + fabric16), coat = base, entry injected into RICKOF."""
import os, sys, json, copy
os.environ.update(SHADE16='1', SIL16CAP='1', FABRIC16='1')
for p in ['sil', 'shade', 'fabric']: sys.path.insert(0, '/home/user/mm/costumes16/' + p)
sys.path.insert(0, '/root/cc/src'); os.chdir('/root/cc/src')
import cast, sil16, shade16, fabric16
from PIL import Image, ImageDraw
sil16.apply(cast); shade16.apply(cast); fabric16.apply(cast)
X = cast.X; X.rick_outfit({'rick': 'office'})
L = json.load(open('/home/user/mm/costumes16/outfits/lib_21_24.json'))
for k, e in L.items(): X.RICKOF[k] = e
H = '/home/user/c16/l1/hi/'
CROP = {'scammer21': ('v21_t37.5', 300, 700, 780, 1400), 'scammer21@qR': ('v21_t39.0', 120, 760, 470, 1350), 'ranger21': ('v21_t39.0', 600, 640, 1000, 1400),
        'insurer21': ('v21_t34.0', 280, 560, 820, 1260), 'driver21': ('v21_t43.0', 560, 680, 900, 1320), 'quietdriver21': ('v21_t60.5', 540, 620, 940, 1360),
        'doctor21': ('v21_t13.0', 60, 700, 330, 1200), 'hivis24': ('v24_t13.0', 40, 1080, 300, 1560), 'visorwalker24': ('v24_t25.0', 600, 900, 860, 1450),
        'sheriff24': ('v24_t30.0', 300, 600, 860, 1400), 'sheriff24@qL': ('v24_t29.0', 440, 700, 900, 1230)}
tmpl = copy.deepcopy(cast.C['gent'])
def card(k):
    c = dict(copy.deepcopy(tmpl), rick=k, coat=list(L[k]['base']), sil=L[k.split('@')[0]].get('c16', {}).get('sil', 'capsule_r')); cast.C['_l1'] = c
    im = cast.body('_l1'); im = im[0] if isinstance(im, tuple) else im
    bg = Image.new('RGBA', (im.width, im.height + 330), (236, 232, 226, 255)); bg.alpha_composite(im, (0, 330)); d = ImageDraw.Draw(bg)
    d.ellipse([400 - 222, 330 + 150 - 430, 400 + 222, 330 + 150], fill=(250, 246, 242, 255), outline=cast.K, width=15)
    return bg.convert('RGB').resize((int(bg.width * 440 / bg.height), 440))
tiles = []
for k in L:
    f, x0, y0, x1, y1 = CROP[k]; r = Image.open(H + f + '.png').convert('RGB').crop((x0, y0, x1, y1)); r = r.resize((int(r.width * 440 / r.height), 440))
    o = card(k); T = Image.new('RGB', (r.width + o.width + 10, 470), 'white'); T.paste(r, (0, 30)); T.paste(o, (r.width + 10, 30))
    d = ImageDraw.Draw(T); d.text((4, 4), k + ': Rick | ours', fill=(0, 0, 0)); d.text((4, 16), L[k]['src'][:80], fill=(90, 90, 90)); tiles.append(T)
cw = max(t.width for t in tiles); cols = 4; S = Image.new('RGB', (cols * (cw + 10), 40 + 480 * ((len(tiles) + cols - 1) // cols)), 'white')
ImageDraw.Draw(S).text((10, 10), 'c16_lib_21_24 ' + sys.argv[2] + ': Rick #21/#24 roles, Rick crop | ours cast.body (shade16+sil16 capsule_r+fabric16)', fill=(0, 0, 0))
for i, t in enumerate(tiles): S.paste(t, ((i % cols) * (cw + 10), 40 + (i // cols) * 480))
S.save(sys.argv[1], quality=82); print(S.size); del cast.C['_l1']
