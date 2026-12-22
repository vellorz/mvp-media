"""bareheads.py (J1): soldier face cards without their cap, so the cap can jump by itself (cap cut-outs and masks: track C, charfix/hatlayers).
  python bareheads.py CAPPED_CARDS_DIR HATLAYERS_SOLDIER_DIR OUTDIR"""
import sys, os, glob, shutil
from PIL import Image, ImageFilter
D, H, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
for f in glob.glob(f'{H}/*_hat.png'): shutil.copy(f, OUT)
for f in glob.glob(f'{D}/soldier_h_*@*.png'):
    v = f[:-4].split('@')[1]
    if not os.path.exists(f'{H}/{v}_under.png'): continue
    m = Image.open(f'{H}/{v}_mask.png').convert('L').point(lambda x: 255 if x > 0 else 0).filter(ImageFilter.MaxFilter(7))
    Image.composite(Image.open(f'{H}/{v}_under.png').convert('RGBA'), Image.open(f).convert('RGBA'), m).save(f'{OUT}/{os.path.basename(f)}')
print('BAREHEADS_OK')
