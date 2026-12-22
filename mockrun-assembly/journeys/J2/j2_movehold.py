import bpy, json
sc=bpy.context.scene; m=[x for x in json.loads(sc.get('move_hold','[]')) if not (x[0]=='S06_shopman' and x[1]=='-1')]
sc['move_hold']=json.dumps(m+[['S06_shopman','-1',606,706]]); print('MH',sc['move_hold']); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
