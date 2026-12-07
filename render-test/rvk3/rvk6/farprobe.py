import bpy
sc=bpy.context.scene; sc.frame_set(716)
for sx in (-1,1):
    for nm in (f'S11_postman_ap{sx}', f'S11_postman_h3{sx}_hand', f'S11_postman_btop'):
        o=bpy.data.objects.get(nm)
        if o: print('FAR', nm, [round(v,3) for v in o.matrix_world.translation])
print('FAR objs', [o.name for o in bpy.data.objects if o.name.startswith('S11_postman') and ('3' in o.name or 'arm' in o.name)][:30])
