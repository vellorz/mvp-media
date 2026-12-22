"""farend.py -- OUT.blend : the shop man's far arm has no planned move after f1341, so farhide.py may hide it once he turns at f1347."""
import bpy,sys,json
OUT=sys.argv[sys.argv.index('--')+1]; sc=bpy.context.scene; h=json.loads(sc['move_hold'])
print('MH',[r for r in h if r[0]=='S12_shopman'])
for r in h:
    if r[0]=='S12_shopman' and str(r[1])=='-1' and r[3]>1341: r[3]=1341
sc['move_hold']=json.dumps(h); bpy.ops.wm.save_as_mainfile(filepath=OUT)
