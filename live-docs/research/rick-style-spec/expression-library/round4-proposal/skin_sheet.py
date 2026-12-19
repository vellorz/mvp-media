import sys, os; sys.path.insert(0,'/root/det/src')
import cast
from PIL import Image, ImageDraw, ImageFont
F=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
S=230; R='/tmp/claude-0/sp/r3/refs'
rows=[('Daylight scenes (Rick #11, #13, #22)', 'rick_neutral', [('grin',dict(hairdo='cowlick',hair=[120,72,42])),('smug',dict(hairdo='bowl',hair=[120,70,40])),('skeptical',dict(hairdo='messy',hair=[60,40,30]))], ['11_016_0','13_005_0','22_020_1']),
      ('Warm-lit scenes (Rick #07, #09, #25)', 'rick_warm', [('smug_grin',dict(hairdo='bowl',hair=[120,70,40])),('deadpan',dict(fhair='chevron',fhaircol=[34,28,30],hat3d='cowboy3d',hatcol=[205,170,110],hat_tilt=-4,hairdo='messy',hair=[96,62,38])),('grin',dict(hairdo='bangs',hair=[34,28,36]))], ['09_018_0','07_009_0','25_013_0']),
      ('Cool-lit scenes (Rick #05, #21)', 'rick_cool', [('smug',dict(hat3d='bowler3d',hatcol=[90,60,40],hat_tilt=-6,fhair='pencil',fhaircol=[40,30,30])),('skeptical',dict(hairdo='bangs',hair=[34,28,36])),('content',dict(hairdo='sidepart',hair=[32,30,36]))], ['05_011_0','21_014_0','12_018_0'])]
W=3*(3*S+40)+40; H=110+len(rows)*(2*S+120)
sh=Image.new('RGB',(W,H),(236,230,218)); d=ImageDraw.Draw(sh)
d.text((20,16),'Proposal: Rick skin tint by scene light + Rick-sized eyes (x1.4), brows (x1.6), mouth (x1.3)',fill=(40,30,40),font=F(30))
d.text((20,56),'each column: ours today (white skin, current sizes) | ours proposed | Rick frame from that kind of scene',fill=(90,80,90),font=F(18))
y=100
for title,sk,faces,refs in rows:
    d.text((20,y),title+'   skin preset: '+sk,fill=(40,30,40),font=F(22)); y+=34
    for i,((fk,cfg),ref) in enumerate(zip(faces,refs)):
        x=20+i*(3*S+40)
        for j,extra in enumerate(({}, dict(skin=sk,feat_scale='rick'))):
            b=dict(cast.C['xlib_man']); b.update(cfg); b.update(extra); cast.C['_s']=b
            import expressions as X; pt,pb=X.pads(b)
            h=cast.head('_s',fk); k=S/1024; h=h.resize((S,int(h.height*k)),Image.LANCZOS); sh.paste(h,(x+j*S,y+int(S*0.55)-int((pt+540)*k)+S//2-20),h)
            d.text((x+j*S+10,y+int(1.5*S)+10),('today' if j==0 else 'proposed'),fill=(40,30,40),font=F(16))
        im=Image.open(os.path.join(R,ref+'.png')).convert('RGB').resize((S,S)); sh.paste(im,(x+2*S+10,y+S//2-10)); d.rectangle([x+2*S+10,y+S//2-10,x+3*S+10,y+3*S//2-10],outline=(160,40,40),width=3)
        d.text((x+2*S+16,y+int(1.5*S)+10),'Rick '+ref,fill=(160,40,40),font=F(16))
    y+=int(1.75*S)+40
sh.crop((0,0,W,y)).save(sys.argv[1],quality=92); print('ok')
