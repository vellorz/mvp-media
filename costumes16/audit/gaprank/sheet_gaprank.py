"""C16 gap rank sheet (Dec 7 2026, costume thread). Rows: Rick close crops | ours rvk6v crops | Rick fresh frames | ours C16 cards."""
from PIL import Image, ImageDraw, ImageFont
G='/home/user/c16/gr/'; OUT='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/audit/c16_gap_rank_v1.jpg'
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
rows=[("RICK #13 17.8 police | #23 37 tophat | #12 54 suit   ||   OURS rvk6v customs | flatcap | police (hands = hollow violet rings, violet halo)",G+'z2.jpg'),
      ("RICK #13 17.8 | #07 32 | #23 37 | #02 32: arms and legs = plain plum-black ink lines, solid dark mitten hands, small dark feet, no sleeve colour or cuffs",G+'z1.jpg'),
      ("RICK fresh: #12 54 suit + striped tie | #14 22 emperor sash | #06 30 grandma cardigan + kid | #19 22 tourist camera strap + clerk bowtie",G+'f1.jpg'),
      ("RICK fresh: #12 14 woman neck scarf bow | #19 14 tourist | #10 54 wife | #06 22 kid plain tee",G+'f2.jpg'),
      ("OURS cast.py cards, all C16 switches: kidS girlF grandma fishwife gent teacher singerW boyF (plain torsos; teacher legs take trouser grey)",G+'ours_cards.jpg')]
W=2000; ims=[]
for t,p in rows:
    im=Image.open(p).convert('RGB'); im=im.resize((W,int(im.height*W/im.width))); ims.append((t,im))
S=Image.new('RGB',(W,sum(i.height+44 for _,i in ims)),'white'); d=ImageDraw.Draw(S); y=0
for t,im in ims:
    d.text((8,y+8),t,fill='black',font=f); S.paste(im,(0,y+44)); y+=im.height+44
S.save(OUT,quality=86); print(S.size)
