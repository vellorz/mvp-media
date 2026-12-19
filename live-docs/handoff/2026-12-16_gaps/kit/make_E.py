import bpy,sys,os,math
sys.path.insert(0,'/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-15-rick-sets/kit')
os.environ['PH_CACHE']='/home/user/kitcache'
import phfetch as P
sc=bpy.context.scene
# A) overlay detail on existing paint (keep identity colours): add scanned diffuse as Overlay into Base Color + normal
def overlay(o,texid,tile,amt,nrm=0.5):
    t=P.tex(texid,'1k')
    for s in o.material_slots:
        m=s.material
        if not m or not m.use_nodes or m.get('ov'): continue
        N,L=m.node_tree.nodes,m.node_tree.links; b=next((n for n in N if n.type=='BSDF_PRINCIPLED'),None)
        if not b: continue
        tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/tile,)*3
        L.new(tc.outputs['Object'],mp.inputs['Vector'])
        im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(t['diff'],check_existing=True); im.projection='BOX'; im.projection_blend=.2; L.new(mp.outputs[0],im.inputs[0])
        mix=N.new('ShaderNodeMix'); mix.data_type='RGBA'; mix.blend_type='OVERLAY'; mix.inputs['Factor'].default_value=amt
        src=b.inputs['Base Color']
        if src.is_linked: L.new(src.links[0].from_socket,mix.inputs[6])
        else: mix.inputs[6].default_value=src.default_value
        L.new(im.outputs['Color'],mix.inputs[7]); L.new(mix.outputs[2],b.inputs['Base Color'])
        if 'nor' in t and not b.inputs['Normal'].is_linked:
            ni=N.new('ShaderNodeTexImage'); ni.image=bpy.data.images.load(t['nor'],check_existing=True); ni.image.colorspace_settings.name='Non-Color'; ni.projection='BOX'; L.new(mp.outputs[0],ni.inputs[0])
            nm=N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=nrm; L.new(ni.outputs['Color'],nm.inputs['Color']); L.new(nm.outputs[0],b.inputs['Normal'])
        m['ov']=1
exec(open('/tmp/make_D.py').read())
R=[('W_hut_','x',1,0),('W_hut','white_planks_clean',1.8,.45)]
n=0
for o in sc.objects:
    if o.type!='MESH' or o.name.endswith('_ink'): continue
    for k,tx,tl,a in R:
        if o.name==k or (k=='W_hut' and o.name=='W_hut'): 
            # make materials single-user so overlays don't leak to characters
            for s in o.material_slots:
                if s.material and s.material.users>1: s.material=s.material.copy()
            overlay(o,tx,tl,a); n+=1; break
print('OVERLAY',n)
# B) sky: puresky HDRI seen by camera behind the existing world lighting, sat up; hide flat sky plane
hd=P.hdri('kloofendal_48d_partly_cloudy_puresky','2k')
w=sc.world; N,L=w.node_tree.nodes,w.node_tree.links; out=next(n for n in N if n.type=='OUTPUT_WORLD')
old=out.inputs['Surface'].links[0].from_socket if out.inputs['Surface'].is_linked else None
env=N.new('ShaderNodeTexEnvironment'); env.image=bpy.data.images.load(hd,check_existing=True)
hs=N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.3; L.new(env.outputs[0],hs.inputs['Color'])
bg=N.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value=1.0; L.new(hs.outputs[0],bg.inputs[0])
lp=N.new('ShaderNodeLightPath'); mx=N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Camera Ray'],mx.inputs[0])
if old: L.new(old,mx.inputs[1])
L.new(bg.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs['Surface'])
for o in sc.objects:
    if o.name in ('W_sky','L_sky'): o.hide_render=True
# C) light haze: thin world volume
pass
bpy.ops.wm.save_as_mainfile(filepath='/tmp/day_D.blend')
