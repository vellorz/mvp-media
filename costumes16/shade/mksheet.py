from PIL import Image,ImageDraw,ImageFont
P=[('v13_t17.8_a','postman'),('v03_t23.3_a','gent'),('v12_t2_a','teacher'),('v23_t16_a','organbuilder'),('v24_t0_a','teen'),('v21_t13_a','girl'),('v12_t22_a','archivist'),('v07_t10_a','choirman'),('v09_t61_a','womanS')]
TH=300; cols=[]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
def fit(im,w=240):
    im=im.convert('RGBA'); bb=im.getbbox(); im=im.crop(bb) if bb else im; bg=Image.new('RGBA',im.size,(236,236,236,255)); bg.alpha_composite(im); im=bg.convert('RGB')
    s=min(w/im.width,TH/im.height); im=im.resize((int(im.width*s),int(im.height*s))); t=Image.new('RGB',(w,TH),(236,236,236)); t.paste(im,((w-im.width)//2,(TH-im.height)//2)); return t
S=Image.new('RGB',(40+len(P)*248,3*(TH+8)+30),'white'); d=ImageDraw.Draw(S)
for r,l in enumerate(['RICK','OURS now','OURS shade16']): d.text((4,30+r*(TH+8)+TH//2),l,fill='black',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11))
for i,(rk,ou) in enumerate(P):
    x=40+i*248; d.text((x,6),f'{rk.split("_a")[0]} / {ou}',fill='black',font=f)
    S.paste(fit(Image.open(f'rkcrop/{rk}.png')),(x,30)); S.paste(fit(Image.open(f'ours_now/{ou}.png')),(x,30+TH+8)); S.paste(fit(Image.open(f'ours_v3/{ou}.png')),(x,30+2*(TH+8)))
S.save('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-16-costumes/shading/c16_shade_v1_vs_rick.jpg',quality=90); print(S.size)
