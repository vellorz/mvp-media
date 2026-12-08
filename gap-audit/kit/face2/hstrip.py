import sys, os, json
sys.path[:0]=['/root/fq','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154']; os.chdir('/root/cc/src')
import cast, hair16, glasses16, faces152, face2
from PIL import Image, ImageDraw, ImageFont
faces152.apply(cast, chars=tuple(cast.C)); hair16.apply(cast); glasses16.apply(cast); face2.apply(cast)
log=json.load(open(sys.argv[1])); who=sys.argv[2]; a,b=int(sys.argv[3]),int(sys.argv[4]); out=sys.argv[5]
rows=[r for r in log if r[1]==who and a<=r[0]<=b]
T=200; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
S=Image.new('RGB',(12*T,((len(rows)+11)//12)*(T+34)),'white'); d=ImageDraw.Draw(S)
for i,(fr,n,k,P) in enumerate(rows):
    im=cast.head(n,k+'@F',P=json.loads(P)); bg=Image.new('RGBA',im.size,(205,214,228,255)); bg.alpha_composite(im)
    t=bg.convert('RGB').crop((150,250,874,874)).resize((T,int(T*624/724)))
    x=(i%12)*T; y=(i//12)*(T+34); S.paste(t,(x,y+34)); p=json.loads(P)
    d.text((x+2,y+1),f'f{fr} {k}',fill='black',font=f); d.text((x+2,y+16),' '.join(f'{kk}={vv}' if not isinstance(vv,float) else f'{kk}={vv:.1f}' for kk,vv in p.items())[:30],fill=(150,0,0),font=f)
S.save(out,quality=88)
