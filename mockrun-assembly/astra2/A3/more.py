from cards import *
out=Image.new('RGB',(1200,1080))
for i,p in enumerate(sorted(Path('frames').glob('07_??.jpg'))):
 a=Image.open(p).resize((150,267));out.paste(a,(150*(i%8),267*(i//8)))
out.save('more.jpg')
