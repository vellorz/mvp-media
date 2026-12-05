import sys,os; sys.argv=['x']; sys.path.insert(0,'/root/cc/src'); os.chdir('/root/cc/src')
import cast, expressions as X
from PIL import Image, ImageDraw, ImageFont
NEW=['angry_teeth','beam_open','cheesy_grin','wince_o','eager','innocent','oh','ouch','panic_rings','queasy','sad_tilt','shout_teeth','smug_laugh','snarl','starstruck','terrified','wince','shout','sigh']
who=sys.argv[1] if len(sys.argv)>1 else 'teacher'
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
o=Image.new('RGB',(5*220,4*240),(236,232,224)); d=ImageDraw.Draw(o)
for i,k in enumerate(NEW):
    e,b,m,x=X.LIBRARY[k]; cast.C[who]['faces'][k]=[e,b,m]+([x] if x else [])
    try: im=cast.head(who,k)
    except Exception as ex: print('ERR',k,ex); continue
    im.thumbnail((210,210)); X_=(i%5)*220+5; Y=(i//5)*240+5; o.paste(im,(X_,Y),im); d.text((X_,Y+212),k,fill=(0,0,0),font=F)
o.save(f'/root/cc/faces/heads/new_{who}.jpg',quality=88); print('ok')
