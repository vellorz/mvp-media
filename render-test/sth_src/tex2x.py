# r14 (row 8 detail): set textures magnified past 1:1 on close shots read soft; 2x Lanczos + light unsharp, no new lines (ink coverage unchanged at 360 px)
import os, sys, shutil
from PIL import Image, ImageFilter
T = '/root/cc/tex/'; B = '/root/cc/tex_pre2x/'; os.makedirs(B, exist_ok=True)
for n in ['facP0','facP1','facP2','cobbles_sth','wp_parlour','wood_sth','wp_club','wp_talks','wood_dark','wp_hall','lab_wall']:
    p = T + n + '.png'
    if not os.path.exists(B + n + '.png'): shutil.copy(p, B + n + '.png')
    im = Image.open(B + n + '.png'); im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    im.save(p); print(n, im.size)
