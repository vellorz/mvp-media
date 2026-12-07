"""G72 Rick accessory cards in the G70 hat-kit drawing language (units = head-disc diameter D, origin disc centre, y down).
Face/head items are exported as cards on the head pivot (like hats); torso items as rick_outfits details (u,v)."""
import sys, json, math; sys.path.insert(0,'/root/g61/hat/kit')
from hk import Cv, bez, arc, star, INK
from PIL import Image
GOLD=(236,196,64)
def sunglasses(c,y=-0.02,col=(28,24,30)):   # Rick #19/#12: two rounded dark lenses, thin bridge, white glint
    for sx in (-1,1):
        e=arc(sx*0.19,y,0.15,0.11,0,360,30); c.fill(e,col); c.outline(e,0.7)
        g=arc(sx*0.19-0.05,y-0.03,0.035,0.02,0,360,12); c.fill(g,(235,235,240))
    c.line([(-0.05,y-0.03),(0.05,y-0.03)],INK,0.7); c.line([(-0.34,y-0.02),(-0.47,y-0.05)],INK,0.6); c.line([(0.34,y-0.02),(0.47,y-0.05)],INK,0.6)
def shades_on_hat(c): sunglasses(c,y=-0.44)       # Rick #24 sheriff: shades resting on the hat crown / band
def shades_on_hair(c): sunglasses(c,y=-0.40)      # Rick #21 scammer: pushed up into the hair
def straw(c):   # Rick #07 cowboy: yellow straw/toothpick from the mouth corner, sloping down-out, tied loop near the end
    c.line([(0.06,0.22),(0.42,0.04)],INK,1.9); c.line([(0.06,0.22),(0.42,0.04)],(232,196,70),1.0)
def toothpick(c):
    c.line([(0.06,0.22),(0.30,0.14)],INK,0.9); c.line([(0.06,0.22),(0.30,0.14)],(222,190,130),0.35)
def headset(c):   # Rick #09 official: dark band over the head, big blue ear cup with a dotted speaker, black mic boom to the mouth
    band=arc(0,-0.02,0.53,0.55,200,340,40); c.line(band,INK,1.6); c.line(band,(60,60,70),0.8)
    cup=arc(0.48,0.02,0.17,0.24,0,360,30); c.shaded(cup,(40,90,190)); c.outline(cup,0.9)
    pad=arc(0.48,0.02,0.11,0.17,0,360,24); c.fill(pad,(220,226,236)); c.outline(pad,0.5)
    for i in range(-2,3):
        for j in range(-1,2): c.dot(0.48+j*0.03,0.02+i*0.035,0.009,(90,100,120),ink=False)
    boom=bez((0.42,0.14),(0.38,0.30),(0.20,0.34),(0.10,0.28)); c.line(boom,INK,1.0)
    m=arc(0.09,0.28,0.035,0.03,0,360,12); c.fill(m,(30,30,36))
def glasses_chain(c,y=0.0):   # Rick #11 lady: round black glasses + gold chain looping from both temples down under the chin
    for sx in (-1,1):
        e=arc(sx*0.17,y,0.12,0.11,0,360,30); c.fill(e,(250,250,252)); c.outline(e,0.8)
    c.line([(-0.05,y-0.02),(0.05,y-0.02)],INK,0.7)
    ch=bez((-0.30,y+0.02),(-0.40,0.55),(0.40,0.55),(0.30,y+0.02),40)
    for i,(x,yy) in enumerate(ch[::2]): c.dot(x,yy,0.014,GOLD,ink=False)
def monocle(c,y=-0.02):
    e=arc(0.19,y,0.12,0.12,0,360,30); c.fill(e,(236,240,246)); c.outline(e,0.8)
    ch=bez((0.30,y+0.05),(0.42,0.30),(0.30,0.45),(0.20,0.55),30)
    for x,yy in ch[::2]: c.dot(x,yy,0.012,GOLD,ink=False)
ACC={'sunglasses':sunglasses,'shades_on_hat':shades_on_hat,'shades_on_hair':shades_on_hair,'straw':straw,'toothpick':toothpick,
     'headset':headset,'glasses_chain':glasses_chain,'monocle':monocle}
# torso details in rick_outfits u,v (v=0 collar): add with {"acc":[...]} merge in a builder, or append to an outfit's details
TORSO={
 'name_badge':[{'poly':[[0.58,0.18],[0.86,0.18],[0.86,0.30],[0.58,0.30]],'fill':[250,250,250],'ink':4},{'line':[[0.62,0.24],[0.82,0.24]],'w':0.02,'col':[40,40,48],'ink':False}],   # #11 KYLE
 'star_badge':[{'poly':[[0.70+0.07*math.sin(math.pi*i/5)*(1 if i%2==0 else 0.45),0.25-0.07*math.cos(math.pi*i/5)*(1 if i%2==0 else 0.45)] for i in range(10)],'fill':list(GOLD),'ink':4}],   # police/sheriff chest star
 'watch_chain':[{'line':[[0.30+0.40*t,0.55+0.10*math.sin(math.pi*t)] for t in [i/12 for i in range(13)]],'w':0.018,'col':list(GOLD),'ink':False},{'dot':[0.70,0.55],'r':0.035,'fill':list(GOLD),'ink':4}],   # #03 boss
 'rose':[{'dot':[0.28,0.22],'r':0.05,'fill':[210,30,40],'ink':4},{'line':[[0.28,0.27],[0.30,0.36]],'w':0.015,'col':[40,140,60],'ink':False}],   # #23 rich man
 'frog_pin':[{'dot':[0.30,0.24],'r':0.045,'fill':[90,190,80],'ink':4},{'dot':[0.27,0.20],'r':0.016,'fill':[250,250,250],'ink':2},{'dot':[0.33,0.20],'r':0.016,'fill':[250,250,250],'ink':2}],   # #08 boy
 'holster':[{'poly':[[0.78,0.78],[0.96,0.78],[0.94,1.0],[0.80,1.0]],'fill':[110,64,34],'ink':5},{'poly':[[0.80,0.70],[0.90,0.66],[0.94,0.80],[0.84,0.82]],'fill':[244,240,228],'ink':4}],   # #07 cowboy: leather holster, white grip
}
if __name__=='__main__':
    D=400; meta={}; ims=[]
    for n,fn in ACC.items():
        c=Cv(D=D,x0=-0.75,x1=0.75,y0=-0.85,y1=0.75); c.head(); fn(c); ims.append(c.out().resize((300,320)))
        c=Cv(D=D,x0=-0.75,x1=0.75,y0=-0.85,y1=0.75); fn(c); im=c.out()
        bb=im.split()[3].point(lambda v:255 if v>8 else 0).getbbox(); pad=6; bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(im.size[0],bb[2]+pad),min(im.size[1],bb[3]+pad))
        im.crop(bb).save(f'/root/g61/acc/cards/{n}.png'); x0,y0=c.x0+bb[0]/D,c.y0+bb[1]/D; x1,y1=c.x0+bb[2]/D,c.y0+bb[3]/D
        meta[n]=dict(w_D=round(x1-x0,4),h_D=round(y1-y0,4),cx_D=round((x0+x1)/2,4),cy_D=round(-(y0+y1)/2,4),anchor='head')
    json.dump(meta,open('/root/g61/acc/cards/acc_meta.json','w'),indent=1); json.dump(TORSO,open('/root/g61/acc/cards/acc_torso.json','w'),indent=1)
    S=Image.new('RGBA',(305*len(ims),320),(120,160,200,255))
    for k,i in enumerate(ims): S.alpha_composite(i,(k*305,0))
    S.convert('RGB').save('/root/g61/acc/acc_sheet.jpg'); print(list(meta))
