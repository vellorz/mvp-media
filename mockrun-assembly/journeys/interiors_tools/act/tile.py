import sys, glob
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/f*.jpg')); n = int(sys.argv[3]); w = int(sys.argv[4]); I = [Image.open(f) for f in fs]; h = int(I[0].height * w / I[0].width)
o = Image.new('RGB', (n * (w + 2), -(-len(I) // n) * (h + 2)))
for i, (f, im) in enumerate(zip(fs, I)): im = im.resize((w, h)); ImageDraw.Draw(im).text((4, 4), f[-8:-4], fill='red'); o.paste(im, (i % n * (w + 2), i // n * (h + 2)))
o.save(sys.argv[2])
