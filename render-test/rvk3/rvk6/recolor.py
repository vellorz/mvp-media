# G70 hat cards recoloured per kind (gap thread 11:18Z mapping); ink (38,24,30) and whites kept
from PIL import Image
INK=(38,24,30)
def rc(src,dst,fn):
    im=Image.open(src).convert('RGBA'); px=im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r,g,b,a=px[x,y]
            if a==0 or sum(abs(u-v) for u,v in zip((r,g,b),INK))<40 or min(r,g,b)>235: continue
            px[x,y]=tuple(max(0,min(255,int(v))) for v in fn(r,g,b))+(a,)
    im.save(dst)
L=lambda r,g,b: 0.3*r+0.59*g+0.11*b
def porkpie(r,g,b):
    l=L(r,g,b)
    if l>150: t,ref=(70,45,40),L(240,220,180)   # the light band -> dark band
    else: t,ref=(196,160,112),L(156,104,59)   # brown crown -> straw tan
    return [c*l/ref for c in t]
def scale(t,ref):
    lr=L(*ref); return lambda r,g,b: [c*L(r,g,b)/lr for c in t]
rc('porkpie.png','hat_gent.png',porkpie)
rc('bandana.png','hat_sailor.png',scale((40,110,205),(206,44,40)))
rc('flatcap.png','hat_organbuilder.png',scale((86,51,32),(105,78,56)))
Image.open('police.png').save('hat_postman.png')
print('RECOLOR_OK')
# out70 (Dec 7): the rvk customs officer (gent kind) wears Rick's captain_navy uniform -> police cap re-cut as a captain cap:
# ink-bounded crown ellipse -> white (242,240,234), band -> navy (28,40,104), visor and star badge kept (scipy labels; see thread log)
