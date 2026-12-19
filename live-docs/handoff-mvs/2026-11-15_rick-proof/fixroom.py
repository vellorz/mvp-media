import bpy
O=bpy.data.objects
for n in ['pot']+[f'leaf{i}' for i in range(9)]: O[n].location.x-=0.85
for i in range(4): O[f'book{i}'].location.x+=2.0
bpy.ops.wm.save_mainfile()
print('FIX_OK')
