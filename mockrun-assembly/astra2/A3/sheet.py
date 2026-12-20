from stats import *
from PIL import ImageFont
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
bold=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',17)
def tile(a):
 if 'crop' in a:
  im=Image.open(a['crop'])
  label=a['video'][:2]+' / '+a['time_s']+'s'
  # Head disc excluding hat, measured top to chin on review grid
  i=[s[0] for s in selections()].index(Path(a['crop']).stem)
  top,end={0:(13,154),1:(12,151),2:(11,154),3:(12,153),4:(12,153),6:(16,161),7:(18,157),8:(10,161),9:(16,160),10:(31,163),13:(21,154),15:(22,151),17:(13,155),18:(13,150),19:(13,150),20:(13,149),21:(15,154),22:(38,169),23:(11,158),24:(16,154),26:(14,156),27:(17,158),28:(20,150),30:(25,155),31:(20,166),34:(18,154),35:(36,170),36:(15,161),37:(17,154),38:(9,150),39:(37,165)}.get(i,(15,155))
  scale=128*200/(im.height*(end-top));cy=(top+end)*im.height/400
 else:
  im=card(Path(a['card']));scale=128/im.height;cy=im.height/2
  label=a['kind']+' @'+a['view']+a['facing']
 im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS)
 cell=Image.new('RGB',(190,166),'#c8d3dc')
 cell.paste(im,((190-im.width)//2,83-round(cy*scale)),im if im.mode=='RGBA' else None)
 return cell,label
rows=[]
for v in ['QR','QL','PR','PL']:
 refs=[a for a in R if a['view']+a['facing']==v]
 ours=[a for a in A if a['kind'] in ['monk','shopman'] and a['view']+a['facing']==v]
 for i in range(0,max(1,len(refs)),4):rows.append((v,refs[i:i+4],ours))
out=Image.new('RGB',(1240,64+len(rows)*208),'#142331');d=ImageDraw.Draw(out)
d.text((20,18),'A3    /    INTERNAL MEASUREMENT ONLY                 RICK    /    VIDEO + SECONDS                                          LISBON    /    128 PX HEADS',font=bold)
for j,(v,refs,ours) in enumerate(rows):
 y=60+j*208;d.text((12,y+73),v,font=bold,fill='#76e4d4')
 if not refs:d.text((70,y+73),'No verified reference',font=font)
 for k,a in enumerate(refs+[None]*(4-len(refs))+ours):
  if not a:continue
  x=53+k*196+(10 if k>=4 else 0)
  im,label=tile(a);out.paste(im,(x,y));d.text((x+4,y+170),label,font=font,fill='#76e4d4' if k>=4 else 'white')
out.save('contact_sheet.jpg',quality=94)
out.thumbnail((860,1500));out.save('check.jpg')
