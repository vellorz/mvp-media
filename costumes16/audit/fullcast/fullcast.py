"""C16 full-cast integration: every rvk kind with ALL C16 switches on, front + qL + qR (body + head; arms come from the rig).
python3 fullcast.py <outdir> [names,..]   -> <outdir>/<name>_{F,qL,qR}.png"""
import sys, os, json
K = '/home/user/mm/costumes16'
for k, v in dict(SHADE16='1', SIL16CAP='1', SIL16W='shoulder', RULE674='1', VIEW16='1', FABRIC16='1', HUE16='1', DETAIL16='1',
                 LEGINK16='1', GLASSES16='1', HAIR16='1').items(): os.environ[k] = v
sys.path[:0] = ['/root/cc/src'] + [K + '/' + d for d in ('sil', 'shade', 'fabric', 'views', 'outfits', 'limbs', 'hue', 'glasses', 'hair')]
os.chdir('/root/cc/src')
import cast, expressions as X, sil16, shade16, fabric16, view16, details16, legink16, hue16, glasses16, hair16
from PIL import Image
RO = json.load(open(K + '/outfits/rick_outfits_c16.json'))
for f in ('lib_21_24.json', 'lib_22_25.json', 'lib_23_old.json'): RO.update(json.load(open(K + '/outfits/' + f)))
X.RICKOF = RO
for k in cast.HEMY: cast.HEMY[k] = 480          # rule 674 hem (Reykjavik plan: HEMY 480 / HIP_ROW 455)
cast.HIP_ROW = 455
details16.apply(X); legink16.apply(cast); hue16.apply(cast)
sil16.apply(cast); shade16.apply(cast); view16.apply(cast); fabric16.apply(cast)
glasses16.apply(cast); hair16.apply(cast)
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
names = sys.argv[2].split(',') if len(sys.argv) > 2 else list(cast.C)
HWPX = 444   # head width on the 800-px body card (capsheet convention)

def face(n, v):
    ks = cast.C[n]['faces']; base = 'deadpan' if any(k.startswith('deadpan') for k in ks) else 'neutral'
    want = {'F': base + '@F', 'qL': base + '@L2', 'qR': base + '@R2'}[v]
    if want in ks: return want
    alt = [k for k in ks if k.startswith(base)] or list(ks); return alt[0]

def figure(n, v):
    b = cast.body(n) if v == 'F' else view16.q_top(cast, n, v)
    if v != 'F':   # q_top is the top only: put it over the front legs card
        legs = cast.body(n); base = Image.new('RGBA', legs.size, (0, 0, 0, 0))
        lw = legs.crop((0, 430, legs.width, legs.height)); base.alpha_composite(lw, (0, 430))
        top = b if b.size == legs.size else b.resize(legs.size)
        base.alpha_composite(top); b = base
    c = cast.C[n]; h = cast.head(n, face(n, v)); PT, PB = X.pads(c)
    if h.size[1] == 1024: PT = 0
    s = HWPX / cast.RHW; h = h.resize((int(h.width * s), int(h.height * s)), Image.LANCZOS)
    pad = int((PT + 931) * s) - 150 + 20
    W, H = b.width, b.height + pad
    im = Image.new('RGBA', (W, H), (232, 228, 222, 255)); im.alpha_composite(b, (0, pad))
    im.alpha_composite(h, (int(400 - 512 * s), int(pad + 150 - (PT + 931) * s)))
    return im

for n in names:
    for v in ('F', 'qL', 'qR'):
        try: figure(n, v).convert('RGB').save(f'{OUT}/{n}_{v}.png')
        except Exception as e: print('FAIL', n, v, repr(e)[:200])
print('done', len(names))
