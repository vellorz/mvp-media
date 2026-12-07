"""c16_fabric_v1: per G70 outfit with a finish76 entry -> G76 reference tile (Rick | G70 | G76 prev76) | ours cast.body G70 | ours FABRIC16+SHADE16+SIL16CAP"""
import os, sys, json, copy
os.environ.update(SHADE16='1', SIL16CAP='1')
for p in ['sil', 'shade', 'fabric']: sys.path.insert(0, '/home/user/mm/costumes16/' + p)
sys.path.insert(0, '/root/cc/src')
import cast, sil16, shade16, fabric16
from PIL import Image, ImageDraw
sil16.apply(cast); shade16.apply(cast)
X = cast.X
A = '/mnt/project-files/modern-vista-social/research/rick-style-spec/'
REF = Image.open(A + 'new-analysis-14-gap-audit/outfits/g76_fabric_finish_v1.jpg').convert('RGB')
O = json.load(open('/home/user/mm/gap-audit/kit/outfits70/outfits_g70.json'))
X.rick_outfit({'rick': 'office'})   # load RICKOF
for k, e in O.items(): X.RICKOF['g70_' + k] = dict(e, src=f'G70 {k} (sheet temp)')
tmpl = copy.deepcopy(cast.C['gent'])
def card(k):
    c = dict(copy.deepcopy(tmpl), rick='g70_' + k, coat=list(O[k]['base'])); cast.C['_fab'] = c
    im = cast.body('_fab'); im = im[0] if isinstance(im, tuple) else im
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
    box = bg.convert('RGB').getbbox()
    return bg.convert('RGB').crop((100, 150, 700, 1000)).resize((300, 425))
plain = {k: card(k) for k in O}
os.environ['FABRIC16'] = '1'; fabric16.apply(cast)
fab = {k: card(k) for k in O}
fin = json.load(open('/home/user/mm/gap-audit/kit/fabric76/finish76.json'))
tiles = []
for i, k in enumerate(O):
    if k not in fin: continue
    t = REF.crop(((i % 4) * 1002, (i // 4) * 440, (i % 4) * 1002 + 1002, (i // 4) * 440 + 440))
    T = Image.new('RGB', (1002 + 620, 470), 'white'); T.paste(t, (0, 0)); T.paste(plain[k], (1010, 5)); T.paste(fab[k], (1316, 5))
    d = ImageDraw.Draw(T); d.text((6, 446), f'{k}: G76 ref (Rick | G70 | G76 prev76)', fill=(0, 0, 0))
    d.text((1012, 446), 'ours: shade16+sil16 (no finish)', fill=(0, 0, 0)); d.text((1318, 446), 'ours: + FABRIC16', fill=(160, 0, 0))
    tiles.append(T)
cols = 2; S = Image.new('RGB', (cols * 1632, 480 * ((len(tiles) + 1) // 2) + 40), 'white')
ImageDraw.Draw(S).text((10, 10), 'c16_fabric_v1  G76 finish integrated in cast.body (fabric16.py). Only gent (customs70 -> captain_navy) has a finish in our 22-cast.', fill=(0, 0, 0))
for i, T in enumerate(tiles): S.paste(T, ((i % cols) * 1632, 40 + (i // cols) * 480))
S.save(sys.argv[1], quality=82); print(S.size, len(tiles))
del cast.C['_fab']
