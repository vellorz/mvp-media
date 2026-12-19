import bpy,os
K=float(os.environ.get('WK','2.0'))
w=bpy.context.scene.world; n=0
for nd in w.node_tree.nodes:
    if nd.type=='BACKGROUND': nd.inputs['Strength'].default_value*=K; n+=1
print('DAYFILL world bg nodes',n,'x',K,flush=True)
