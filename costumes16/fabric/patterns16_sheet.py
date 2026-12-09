from PIL import Image, ImageDraw
import sys
H=420
def card(p):
    a=Image.open(p).convert('RGBA'); bb=a.getbbox(); a=a.crop((bb[0]-10,bb[1]-10,bb[2]+10,bb[3]+10))
    bg=Image.new('RGBA',a.size,(232,228,222,255)); bg.alpha_composite(a); bg=bg.convert('RGB'); return bg.resize((int(bg.width*H/bg.height),H))
def rk(p):
    r=Image.open(p).convert('RGB'); return r.resize((int(r.width*H/r.height),H))
rows=[('insurer21 pinstripe (Rick #21 t34 | ours front | ours 3/4 qL)',[rk('rk_insurer.png'),card('insurer21_f.png'),card('insurer21_q.png')]),
      ('bowlerexpert23 pinstripe (Rick #23 t35 | front | 3/4)',[rk('rk_bowler.png'),card('bowlerexpert23_f.png'),card('bowlerexpert23_q.png')]),
      ('hawaiian08 floral (Rick #08 t20 | front | 3/4)',[rk('rk_hawaii.png'),card('hawaiian08_f.png'),card('hawaiian08_q.png')]),
      ('wife10 dress_long bodice (Rick #10 t56 | before | after vmap)',[rk('rk_wife.png'),card('w_front.png'),card('w_front2.png')])]
W=max(sum(i.width+8 for i in r[1]) for r in rows)+10
S=Image.new('RGB',(W,len(rows)*(H+30)),'white'); d=ImageDraw.Draw(S); y=0
for t,ims in rows:
    d.text((8,y+8),t,fill='black'); x=8
    for i in ims: S.paste(i,(x,y+26)); x+=i.width+8
    y+=H+30
S.save(sys.argv[1],quality=88); print(S.size)
