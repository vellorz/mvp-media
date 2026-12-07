import bpy
sc=bpy.context.scene
for inst,fs in (('S06_bookseller',(316,331,345,360)),('S15_girl',(955,978,990)),('S23_apprentice',(1462,1500)),('S04_customs',(238,244))):
    for f in fs:
        sc.frame_set(f); hp=bpy.data.objects[inst+'_hp']
        out=[]
        for sx in (-1,1):
            ap=bpy.data.objects.get(f'{inst}_ap{sx}'); out.append(round(ap.matrix_world.translation.z-hp.matrix_world.translation.z,3) if ap else None)
        print('RH',inst,f,'hpz',round(hp.matrix_world.translation.z,2),'ap-hp',out)
