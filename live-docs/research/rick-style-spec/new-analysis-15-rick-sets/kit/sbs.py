import sys
from PIL import Image
a=Image.open(sys.argv[1]).convert('RGB').resize((540,960)); b=Image.open(sys.argv[2]).convert('RGB').resize((540,960))
s=Image.new('RGB',(1080,960)); s.paste(a,(0,0)); s.paste(b,(540,0)); s.save(sys.argv[3])
