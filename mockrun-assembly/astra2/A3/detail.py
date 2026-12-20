from cards import *
out=Image.new('RGB',(1000,600),'grey')
for j,i in enumerate([8,9,13,21,25,31,33,39,44,45]):
 a=card(paths[i]);a.thumbnail((310,290));out.paste(a.crop((0,0,200,290)),(j%5*200,j//5*300),a.crop((0,0,200,290)))
out.save('detail.png')
