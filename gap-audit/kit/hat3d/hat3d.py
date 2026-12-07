"""G147 3D hats (owner Dec 7 17:23Z: "hats still look really, really cheaply done"; Rick's hats are real 3D models:
satin material with a soft sheen, metallic band/binding, curled brims, thin dark ink outline, tumbling in 3D when they fly).
tophat(name, D) / cowboy(name, D) / cap(name, D) -> object whose origin is the head seat (band bottom centre); D = head diameter in m.
All built by lathing a profile (screw modifier applied), so they are real meshes that light, shade and tumble like Rick's."""
import bpy, bmesh, math
def _mat(name, rgb, rough=0.38, metal=0.0, spec=0.5, coat=0.0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough
    b.inputs['Metallic'].default_value=metal
    for k in ('Specular IOR Level','Specular'):
        if k in b.inputs: b.inputs[k].default_value=spec; break
    if 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value=coat
    return m
def _ink():
    m=bpy.data.materials.get('hat_ink')
    if m: return m
    m=bpy.data.materials.new('hat_ink'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; N.clear()
    o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs['Color'].default_value=(0.035,0.03,0.06,1)
    t=N.new('ShaderNodeBsdfTransparent'); g=N.new('ShaderNodeNewGeometry'); mx=N.new('ShaderNodeMixShader')
    # inverted hull: show the hull only where we see its BACK faces (the rim around the silhouette)
    nt.links.new(g.outputs['Backfacing'],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2])
    nt.links.new(mx.outputs[0],o.inputs['Surface']); m.shadow_method='NONE' if hasattr(m,'shadow_method') else None
    return m
def _lathe(name, prof, segs=48, mats=None, matidx=None):
    """prof: list of (r, z) from the inner/top to the outer edge; returns a closed-ish lathed mesh object"""
    me=bpy.data.meshes.new(name); bm=bmesh.new(); rings=[]
    for i,(r,z) in enumerate(prof):
        ring=[bm.verts.new((r*math.cos(2*math.pi*k/segs), r*math.sin(2*math.pi*k/segs), z)) for k in range(segs)]; rings.append(ring)
    for i in range(len(rings)-1):
        for k in range(segs):
            f=bm.faces.new((rings[i][k],rings[i][(k+1)%segs],rings[i+1][(k+1)%segs],rings[i+1][k]))
            if matidx: f.material_index=matidx(i)
    if prof[0][0]<1e-4: pass
    bm.normal_update(); bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    for m in (mats or []): me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    return ob
def _outline(ob, w):
    sm=ob.modifiers.new('ink','SOLIDIFY'); sm.thickness=w; sm.offset=1; sm.use_flip_normals=True; sm.material_offset=len(ob.data.materials)
    ob.data.materials.append(_ink()); return ob
def _seal(ob):
    """close the crown top hole with a cap (lathe starts at r=0 so it is already closed)"""
    return ob
def tophat(name='tophat', D=0.55, felt=(0.012,0.012,0.016), band=(0.85,0.62,0.18)):
    """Rick #03 top hat: crown 0.80 D wide at the band, 0.86 D at the top, 0.78 D tall; brim 1.30 D wide, curled up at the sides;
    satin black with a soft vertical sheen; gold band 0.09 D and gold brim binding"""
    cw,ct,ch,bw=0.40*D,0.43*D,0.78*D,0.65*D
    prof=[(0.0,ch),(ct*0.97,ch),(ct,ch-0.01*D),(ct*0.995,ch*0.6),(cw,0.09*D),(cw,0.0),(cw+0.02*D,-0.005*D),(bw*0.92,0.0),(bw,0.04*D),(bw*0.99,0.055*D),(bw*0.9,0.02*D),(cw,0.015*D)]
    F=_mat(name+'_felt',felt,rough=0.32,spec=0.6,coat=0.3); G=_mat(name+'_gold',band,rough=0.25,metal=1.0)
    def mi(i):
        return 1 if i in (4,) else (1 if i in (8,9) else 0)
    ob=_lathe(name,prof,mats=[F,G],matidx=mi)
    # brim curl: lift the sides (x) more than front/back (Rick's curled brim)
    for v in ob.data.vertices:
        r=math.hypot(v.co.x,v.co.y)
        if r>cw*1.05: v.co.z+=0.10*D*((r-cw)/(bw-cw))**2*(v.co.x/r)**2
    return _outline(ob,0.012*D)
def cowboy(name='cowboy', D=0.55, felt=(0.05,0.05,0.07), band=(0.55,0.42,0.28)):
    """Rick #07 cowboy hat: crown 0.70 D wide, 0.45 D tall with a centre dent; brim 1.6 D wide, curled hard up at the sides, dipped front/back"""
    cw,ch,bw=0.35*D,0.48*D,0.80*D
    prof=[(0.0,ch-0.08*D),(0.10*D,ch-0.05*D),(0.22*D,ch),(cw*0.97,ch-0.03*D),(cw,0.08*D),(cw,0.0),(bw*0.95,-0.01*D),(bw,0.01*D),(bw*0.97,0.03*D),(cw,0.012*D)]
    F=_mat(name+'_felt',felt,rough=0.55,spec=0.35); B=_mat(name+'_band',band,rough=0.5)
    ob=_lathe(name,prof,mats=[F,B],matidx=lambda i: 1 if i==4 else 0)
    for v in ob.data.vertices:
        r=math.hypot(v.co.x,v.co.y)
        if r>cw*1.05:
            t=((r-cw)/(bw-cw))**1.6; s=(v.co.x/r)**2
            v.co.z+=0.30*D*t*s-0.06*D*t*(1-s)
        if r<cw*0.9 and v.co.z>ch*0.8: v.co.z-=0.06*D*(1-abs(v.co.x)/(cw))   # front-to-back crease
    return _outline(ob,0.012*D)
