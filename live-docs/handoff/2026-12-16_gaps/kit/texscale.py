# Sets research: scale set image textures up (UV x SCALE) and soften bump, keep characters/cards untouched.
import bpy,os
S=float(os.environ.get('TSCALE','0.4')); B=float(os.environ.get('BUMPK','0.5')); n_img=n_bump=0
for m in bpy.data.materials:
    if not m.use_nodes or m.name.startswith(('CHR','card','face','Card','Face','cap','ink')): continue
    nt=m.node_tree
    users=[o for o in bpy.data.objects if o.type=='MESH' and any(s.material==m for s in o.material_slots)]
    if users and all(o.name.startswith(('CHR','HELD','card')) for o in users): continue
    for nd in list(nt.nodes):
        if nd.type=='TEX_IMAGE':
            v=nd.inputs['Vector']
            if v.is_linked:
                src=v.links[0].from_socket
                mp=nt.nodes.new('ShaderNodeVectorMath'); mp.operation='SCALE'; mp.inputs['Scale'].default_value=S
                nt.links.new(src,mp.inputs[0]); nt.links.new(mp.outputs[0],v)
            else:
                tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeVectorMath'); mp.operation='SCALE'; mp.inputs['Scale'].default_value=S
                nt.links.new(tc.outputs['UV'],mp.inputs[0]); nt.links.new(mp.outputs[0],v)
            n_img+=1
        if nd.type=='BUMP': nd.inputs['Strength'].default_value*=B; n_bump+=1
        if nd.type=='NORMAL_MAP': nd.inputs['Strength'].default_value*=B; n_bump+=1
print('TEXSCALE images',n_img,'bumps',n_bump,flush=True)
