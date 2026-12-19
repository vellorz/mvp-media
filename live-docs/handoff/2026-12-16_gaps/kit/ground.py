import bpy,os
S=float(os.environ.get('GS','0.4')); K=float(os.environ.get('GK','0.5'))
cam=bpy.data.objects['cam_S04']
cands=[o for o in bpy.data.objects if o.type=='MESH' and max(o.dimensions[:2])>8 and o.dimensions[2]<1.0]
for o in cands[:12]: print('GROUNDCAND',o.name,[s.material.name for s in o.material_slots if s.material],tuple(round(d,1) for d in o.dimensions))
done=set()
for o in cands:
    for s in o.material_slots:
        m=s.material
        if not m or m in done or not m.use_nodes: continue
        done.add(m); nt=m.node_tree
        bsdf=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
        for nd in list(nt.nodes):
            if nd.type=='TEX_IMAGE':
                v=nd.inputs['Vector']; src=v.links[0].from_socket if v.is_linked else None
                if src is None:
                    tc=nt.nodes.new('ShaderNodeTexCoord'); src=tc.outputs['UV']
                mp=nt.nodes.new('ShaderNodeVectorMath'); mp.operation='SCALE'; mp.inputs['Scale'].default_value=S
                nt.links.new(src,mp.inputs[0]); nt.links.new(mp.outputs[0],v)
            if nd.type in ('BUMP','NORMAL_MAP'): nd.inputs['Strength'].default_value*=0.3
        if bsdf and bsdf.inputs['Base Color'].is_linked:
            src=bsdf.inputs['Base Color'].links[0].from_socket
            mix=nt.nodes.new('ShaderNodeMix'); mix.data_type='RGBA'; mix.inputs[0].default_value=K
            # flatten contrast toward a blurred average: mix with a constant mean colour
            nt.links.new(src,mix.inputs[6]); mix.inputs[7].default_value=(0.42,0.40,0.37,1)
            nt.links.new(mix.outputs[2],bsdf.inputs['Base Color'])
        print('GROUNDFIX',m.name,flush=True)
