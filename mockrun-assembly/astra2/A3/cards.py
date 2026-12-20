from work import *
from PIL import Image,ImageDraw
paths=sorted(Path('ours/kit_lisbon').glob('*@*.png'))+sorted(Path('ours/views19').glob('*@?R.png'))
def card(p):
 a=Image.open(p).convert('RGBA');a=a.crop(a.getbbox());return a
if __name__=='__main__':
 out=Image.new('RGB',(960,8*162),'#acbec8');d=ImageDraw.Draw(out)
 for i,p in enumerate(paths):
  guard();a=card(p);x=i%6*160;y=i//6*162
  d.text((x,y),str(i)+' '+p.name.split('_')[0]+p.stem.split('@')[1],fill='black')
  a.thumbnail((158,145));out.paste(a,(x,y+16),a)
 out.save('cards.png')
