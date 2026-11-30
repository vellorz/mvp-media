# ldn r3 patch (verifier round on r2, Nov 30): applied on ldn2.blend (= ldn1 + patch_r2). Shots changed: S03 S06 S07 S08 S10 S12 S13 S15 S17 S18.
import bpy, math, sys
from mathutils import Vector, Matrix
sys.path.insert(0,'/root/ldn/r3'); import handlib as H
sc=bpy.context.scene; O=bpy.data.objects
def keyvis(o,ranges):
    if o.animation_data and o.animation_data.action:
        for fc in list(o.animation_data.action.fcurves):
            if fc.data_path=='hide_render': o.animation_data.action.fcurves.remove(fc)
    o.hide_render=True; o.keyframe_insert('hide_render',frame=-1)
    for a,b in ranges:
        o.hide_render=False; o.keyframe_insert('hide_render',frame=a); o.hide_render=True; o.keyframe_insert('hide_render',frame=b+1)
    for fc in o.animation_data.action.fcurves:
        if fc.data_path=='hide_render':
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
def clear(o,path,f0=None,f1=None):
    ad=o.animation_data
    if not(ad and ad.action): return
    for fc in list(ad.action.fcurves):
        if fc.data_path!=path: continue
        if f0 is None: ad.action.fcurves.remove(fc); continue
        for kp in [k for k in fc.keyframe_points if f0<=k.co[0]<=f1][::-1]: fc.keyframe_points.remove(kp)
def kl(o,f,loc): o.location=loc; o.keyframe_insert('location',frame=f)
def kr(o,f,rot): o.rotation_euler=rot; o.keyframe_insert('rotation_euler',frame=f)
def linear(o):
    for fc in o.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
def flatmat(n,rgb,emit=0.0):
    m=bpy.data.materials.new(n); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; c=tuple((v/255)**2.2 for v in rgb)
    p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=0.8
    if emit: p.inputs['Emission Color'].default_value=(*c,1); p.inputs['Emission Strength'].default_value=emit
    return m
def rod(n,a,b,r,m,coll):
    """thin cylinder from a to b (static)"""
    d=b-a; L_=d.length; bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=r,depth=L_,location=(a+b)/2)
    o=bpy.context.object; o.name=n; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(m)
    for c in list(o.users_collection): c.objects.unlink(o)
    coll.objects.link(o); o['noink']=1; o.visible_shadow=False; return o
def coll_of(name): return O[name].users_collection[0]
# ---------- C-2: the flat crowd card (giant faces at the lit tree's foot, S17/S18) goes ----------
keyvis(O['T_crowd'],[])
# ---------- C-1: S03 tag hangs on a string from a branch, swinging about its hole ----------
tg=O['S03_tag']; C3=coll_of('S03_tag'); clear(tg,'rotation_euler'); tg.rotation_euler=(0,0,0)
hole=Vector((tg.location.x-0.16+0.028,tg.location.y,tg.location.z+0.0))   # hole at the tag's left end (tag 0.32 x 0.2)
pv=bpy.data.objects.new('S03_tagpiv',None); C3.objects.link(pv); pv.location=hole
tg.parent=pv; tg.location=Vector((0.16-0.028,0,0))
for f,a_ in ((258,-3),(270,2.5),(282,-2),(294,1.5),(306,-1)): kr(pv,f,(0,math.radians(a_),0))
for n in ('S03_string','S03_string_ink'): keyvis(O[n],[])
br=Vector((hole.x-0.10,hole.y+0.22,hole.z+0.30))   # tied round the branch above and behind
SM=flatmat('tagstring',(170,40,48))
rod('S03_str',hole+Vector((0,-0.004,0)),br,0.0035,SM,C3)
# ---------- C-2b/M-8 S18: nothing else; ----------
# ---------- M-1: S06 the officers drag the 1942 tree by the trunk, trailing hands on it; then swing it up ----------
oA,oB=O['S06_offA'],O['S06_offB']
for o_,dy in ((oA,-0.7),(oB,0.0)):
    for fc in o_.animation_data.action.fcurves:
        if fc.data_path=='location' and fc.array_index==1:
            for kp in fc.keyframe_points: kp.co[1]+=dy; kp.handle_left[1]+=dy; kp.handle_right[1]+=dy
T42=O['T_t42_base']
for c in T42.children_recursive:
    if '_c' in c.name: c.scale=(0.5,0.5,1.0)   # slimmer 1942 tree (3.2 m): cones no longer dig into the paving while dragged
for inst in ('S06_offA','S06_offB'):
    piv=O[inst+'_ap-1']; clear(piv,'rotation_euler',496,612)
    for f in (496,604): kr(piv,f,(0,math.radians(58),0))
    kr(piv,612,(0,math.radians(8),0))
    for o_ in [x for x in O if x.name.startswith(inst+'_arm-1_arm_pose_wa')]: keyvis(o_,[])
    keyvis(O[inst+'_arm-1_arm'],[(496,627)])
clear(T42,'location'); clear(T42,'rotation_euler')
TIP_L=3.2
for f in range(496,606,2):
    hb=H.hand('S06_offB',-1,f); base=Vector((hb.x,hb.y+0.08,hb.z))
    dz=base.z-0.32; dx=-math.sqrt(max(0.01,TIP_L**2-dz**2)); th=math.atan2(dx,-dz)
    kl(T42,f,base); kr(T42,f,(0,th,0))
pe=H.hand('S06_offB',-1,604); spot=Vector((pe.x-0.35,pe.y+0.75,0.0))
kl(T42,610,Vector((pe.x-0.2,pe.y+0.5,0.25))); kr(T42,610,(0,math.radians(-80),0))
kl(T42,616,spot); kr(T42,616,(0,math.radians(-40),0)); kr(T42,621,(0,math.radians(6),0)); kr(T42,625,(0,math.radians(-3),0)); kr(T42,629,(0,0,0)); kl(T42,629,spot)
# ---------- M-2: S07 spy-novel covers: pasted side by side on the plinth wall, each fading in (no pop, no overlap, clear of the caption) ----------
for k in range(3):
    b=O[f'S07_book{k}']; clear(b,'scale'); b.scale=(1,1,1); clear(b,'rotation_euler'); b.rotation_euler=(0,0,0)
    b.location=[(598.40,-1.0,2.2),(598.78,-1.0,2.2),(598.66,-1.0,1.7)][k]; b.scale=(0.62,0.62,0.62)   # three covers on the plinth face, no overlap, right of his head and above the caption band
    m0=b.data.materials[0]; m=m0.copy(); m.name=f'S07_bookfade{k}'; b.data.materials[0]=m
    N=m.node_tree.nodes; Lk=m.node_tree.links; it=next(n for n in N if n.type=='TEX_IMAGE')
    ma=next(n for n in N if n.type=='MIX_SHADER' and any(l.from_node==it and l.from_socket.name=='Alpha' for l in n.inputs['Fac'].links))
    mul=N.new('ShaderNodeMath'); mul.operation='MULTIPLY'; Lk.new(it.outputs['Alpha'],mul.inputs[0]); Lk.new(mul.outputs[0],ma.inputs['Fac'])
    f0=668+k*6
    for f,v in ((632,0.0),(f0,0.0),(f0+5,1.0)): mul.inputs[1].default_value=v; mul.inputs[1].keyframe_insert('default_value',frame=f)
# ---------- M-6: S08 no frontal row: four at staggered depths ----------
for n,(x,y) in (('S08_kidA',(-1.0,-1.4)),('S08_visW',(0.5,2.4)),('S08_visM',(1.5,0.1)),('S08_kidB',(-0.4,1.2))):
    O[n].location=(1000+x,y,0.0)
# ---------- M-3/M-4: S10 saw held at both grips through the trunk; slower fall; frontal end camera (fallen trunk lies straight back) ----------
WX=1600.0
for n in ('W_fell_base','W_stump'):
    o_=O[n]; o_.location.y=1.0 if n=='W_fell_base' else 1.0
WT=O['W_fell_base']; clear(WT,'rotation_euler')
for f,a_ in ((1036,0),(1040,-5),(1043,-16),(1046,-38),(1049,-70),(1051,-90),(1054,-85),(1057,-89)): kr(WT,f,(math.radians(a_),0,0))   # falls straight away from camera, between and behind both
for o_ in (O['S10_mayor'],O['S10_lordm']): o_.location.y=1.0
SAW=O['W_saw']; clear(SAW,'location'); clear(SAW,'rotation_euler'); clear(SAW,'scale')
for f in range(906,1049):
    a=H.hand('S10_mayor',1,f); b=H.hand('S10_lordm',-1,f); mid=(a+b)/2; d=b-a
    kl(SAW,f,Vector((mid.x,1.0,mid.z))); kr(SAW,f,(0,-math.atan2(d.z,d.x),0)); SAW.scale=(d.length/1.9,1,1); SAW.keyframe_insert('scale',frame=f)
cS,tS=O['cam_S10'],O['tgt_S10']
for o_,v in ((cS,(WX-0.5,-5.6,4.6)),(tS,(WX+0.1,3.6,0.5))):   # end high: the fallen tree reads lying along the snow
    for fc in o_.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            if int(kp.co[0])==1066: kp.co[1]=v[fc.array_index]; kp.handle_left[1]=v[fc.array_index]; kp.handle_right[1]=v[fc.array_index]
# ---------- M-5: S13 the crane cable holds the tree top until it stands (1248-1296) ----------
T26=O['T_t26_base']; C13=T26.users_collection[0]; CBL=flatmat('cable',(40,40,44))
bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=0.05,depth=1.0,location=(0,0,0)); cb=bpy.context.object; cb.name='S13_cable'; cb.data.materials.append(CBL)
for c in list(cb.users_collection): c.objects.unlink(cb)
C13.objects.link(cb); cb['noink']=1; cb.visible_shadow=False
HOOKTOP=Vector((T26.location.x+4.0,T26.location.y-3.0,40.0))
for f in range(1246,1300,2):
    sc.frame_set(f); top=T26.matrix_world@Vector((0,0,18.5)); d=HOOKTOP-top
    kl(cb,f,(top+HOOKTOP)/2); kr(cb,f,d.to_track_quat('Z','Y').to_euler()); cb.scale=(1,1,d.length); cb.keyframe_insert('scale',frame=f)
keyvis(cb,[(1246,1298)])
# ---------- M-9: S12 the ship moves through the water (faster, camera follows), bow wave + wake ----------
SH_=O['P_ship']; clear(SH_,'location')
for f in range(1140,1270,10):
    SH_.location=(2000+(f-1150)*0.12,0,0.25*math.sin(f*0.07)); SH_.keyframe_insert('location',frame=f)
for o_ in (O['cam_S12'],O['tgt_S12']):
    for fc in o_.animation_data.action.fcurves:
        if fc.array_index==0:
            for kp in fc.keyframe_points:
                off=(kp.co[0]-1150)*0.12*0.55; kp.co[1]+=off; kp.handle_left[1]+=off; kp.handle_right[1]+=off
FOAM=flatmat('foam',(236,242,246),emit=0.3)
for n,loc,scl in (('P_bowwave',(13.4,0,0.05),(2.2,3.6,0.18)),('P_wake',(-17.5,0,0.03),(7.0,2.6,0.08))):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=1.0,location=loc); w_=bpy.context.object; w_.name=n; w_.scale=scl; w_.data.materials.append(FOAM)
    for c in list(w_.users_collection): c.objects.unlink(w_)
    SH_.users_collection[0].objects.link(w_); w_.parent=SH_; w_['noink']=1; w_.visible_shadow=False
# ---------- M-10: S15 slow push on the plaque ----------
for o_,v in ((O['cam_S15'],(602.4,-6.99,0.62)),(O['tgt_S15'],(602.4,-6.42,0.55))):
    for fc in o_.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            if int(kp.co[0])==1490: kp.co[1]=v[fc.array_index]; kp.handle_left[1]=v[fc.array_index]; kp.handle_right[1]=v[fc.array_index]
print('PATCH_R3_OK')
# ---------- m-5: the hotel is named (S05): SAVOY sign on the canopy front ----------
sv=bpy.data.materials.new('sign_savoy'); sv.use_nodes=True; N=sv.node_tree.nodes; Lk=sv.node_tree.links; p=N['Principled BSDF']
it=N.new('ShaderNodeTexImage'); it.image=bpy.data.images.load('/root/cc/tex/sign_savoy.png'); Lk.new(it.outputs['Color'],p.inputs['Base Color']); Lk.new(it.outputs['Color'],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=0.6
tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); Lk.new(it.outputs['Alpha'],mx.inputs['Fac']); Lk.new(tr.outputs[0],mx.inputs[1]); Lk.new(p.outputs[0],mx.inputs[2]); Lk.new(mx.outputs[0],N['Material Output'].inputs['Surface'])
sv.blend_method='HASHED' if hasattr(sv,'blend_method') else None
bpy.ops.mesh.primitive_plane_add(size=1,location=(300.0,1.08,3.42)); s_=bpy.context.object; s_.name='H_savoy'; s_.rotation_euler=(math.radians(90),0,0); s_.scale=(2.2,0.5,1); s_.data.materials.append(sv); s_['noink']=1; s_.visible_shadow=False
print('SAVOY_OK')
