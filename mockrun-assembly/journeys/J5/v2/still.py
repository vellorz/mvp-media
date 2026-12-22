import bpy,sys
from PIL import Image
src,out,fr,pct,spp=sys.argv[1:6]; cols=int(sys.argv[6]) if len(sys.argv)>6 else 12
bpy.ops.wm.open_mainfile(filepath=src); sc=bpy.context.scene; sc.render.resolution_percentage=int(pct); sc.cycles.samples=int(spp); sc.render.use_motion_blur=False; sc.cycles.use_light_tree=False; sc.render.image_settings.file_format='JPEG'; sc.render.use_persistent_data=True
F=[]
for t in fr.split(','):
    a=t.split('-'); F+=list(range(int(a[0]),int(a[1])+1,int(a[2]) if len(a)>2 else 1)) if len(a)>1 else [int(a[0])]
I=[]
for f in F:
    sc.frame_set(f); sc.render.filepath='/tmp/%s_%04d.jpg'%(out.split('/')[-1],f); bpy.ops.render.render(write_still=True); I.append(Image.open(sc.render.filepath).convert('RGB'))
w,h=I[0].size; r=-(-len(I)//cols); s=Image.new('RGB',(w*min(cols,len(I)),h*r))
for i,m in enumerate(I): s.paste(m,(i%cols*w,i//cols*h))
s.save(out)
