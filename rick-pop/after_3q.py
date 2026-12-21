import bpy,sys,math,os
from mathutils import Vector
argv=sys.argv[sys.argv.index('--')+1:]
F=int(argv[0]); out=argv[1]; steps=argv[2].split(',')
s=bpy.context.scene; s.frame_set(F)
def anim_off(o):
    if o.animation_data: o.animation_data.action=None
if 'legs' in steps:
    w=None
    if w:
        b=bpy.data.objects['S06_monk_body']; anim_off(b); b.hide_render=True
        for n in ('S06_monk_body_SHW',):
            o=bpy.data.objects.get(n)
            if o: anim_off(o); o.hide_render=True
        t=bpy.data.objects['S06_monk_btop']; print('btop vis',t.hide_render)
        # make sure exactly one torso card renders
        tops=[o for o in s.objects if o.name.startswith('S06_monk_btop') and not o.hide_render]
        print('tops',[o.name for o in tops])
    ink=bpy.data.materials.get('walkleg_ink')
    for o in s.objects:
        if o.name.startswith('S06_monk_wleg') and o.active_material and o.active_material.name=='walkleg_far' and ink:
            o.data.materials.clear(); o.data.materials.append(ink)
if 'torso' in steps:
    for o in s.objects:
        if o.name.startswith('S06_monk_btop') or o.name=='S06_monk_body':
            o.scale.x*=1.30
if 'cam' in steps:
    # TRUE 3/4 camera, set untouched: the 2D rig faces whatever camera its LOCKED_TRACK names, so point it at the new camera and
    # re-bake the free (world-space) walk-leg/foot curve keys with the same yaw change, frame by frame. Characters keep their
    # ground positions, so the feet stay on the kerb and nobody walks into a door.
    A=math.radians(float(os.environ.get('CAMYAW','50'))); D=float(os.environ.get('CAMDIST','2.6')); TILT=float(os.environ.get('TILT','14'))
    monk=bpy.data.objects['S06_monk'].matrix_world.translation.copy(); sh=bpy.data.objects['S06_shopman'].matrix_world.translation.copy()
    pv=(monk+sh)/2 if bpy.data.objects['S06_shopman_head'].visible_get() else monk.copy()
    cd=bpy.data.cameras.new('rk'); c=bpy.data.objects.new('CAM_rick',cd); s.collection.objects.link(c); cd.lens=float(os.environ.get('LENS','18'))
    off=Vector((float(os.environ.get('CAMX','0')),-D,0)); off.rotate(__import__('mathutils').Euler((0,0,A)))
    c.location=Vector((pv.x+off.x,pv.y+off.y,float(os.environ.get('CAMZ','0.40')))); c.rotation_euler=(math.radians(90+TILT),0,A)
    s.timeline_markers.clear(); s.camera=c
    roots=[o for o in s.objects if o.type=='EMPTY' and o.name.startswith('S06_') and not o.name.endswith('_SHW') and any(k.type=='LOCKED_TRACK' for k in o.constraints)]
    curves={r:[o for o in s.objects if o.name.startswith(r.name+'_') and o.parent is None and o.type=='CURVE' and o.data.animation_data and o.data.animation_data.action] for r in roots}
    frames=sorted({int(k.co[0]) for r in roots for o in curves[r] for fc in o.data.animation_data.action.fcurves for k in fc.keyframe_points})
    old={}
    for f in frames:
        s.frame_set(f)
        for r in roots: old[(r.name,f)]=r.matrix_world.copy()
    for r in roots:
        for k in r.constraints:
            if k.type=='LOCKED_TRACK': k.target=c
    for f in frames:
        s.frame_set(f)
        for r in roots:
            T=r.matrix_world@old[(r.name,f)].inverted()
            for o in curves[r]:
                fcs=o.data.animation_data.action.fcurves
                pts={}
                for fc in fcs:
                    for kp in fc.keyframe_points:
                        if int(kp.co[0])==f: pts.setdefault(fc.data_path,{})[fc.array_index]=kp
                for dp,ks in pts.items():
                    if not all(i in ks for i in (0,1,2)): continue
                    p=T@Vector((ks[0].co[1],ks[1].co[1],ks[2].co[1]))
                    for i in range(3): ks[i].co[1]=p[i]; ks[i].handle_left[1]=p[i]; ks[i].handle_right[1]=p[i]
    for r in roots:
        for o in curves[r]:
            for fc in o.data.animation_data.action.fcurves: fc.update()
    s.frame_set(F); print('REFACED',[r.name for r in roots],'frames',len(frames),'cam',tuple(round(v,2) for v in c.location))
if 'fg' in steps:
    cam=s.camera; q=cam.rotation_euler.to_quaternion()
    fwd=q@Vector((0,0,-1)); fwd.z=0; fwd.normalize(); right=Vector((fwd.y,-fwd.x,0))
    dg=bpy.context.evaluated_depsgraph_get()
    for name,dist,side in (('barrel',1.05,-0.98),('sack',0.95,0.55),('sack.001',1.25,0.75)):
        src=bpy.data.objects[name]; p=cam.location+fwd*dist+right*side
        hit,loc,nrm,idx,ho,mx=s.ray_cast(dg,Vector((p.x,p.y,3.0)),Vector((0,0,-1)))
        gz=loc.z if hit else 0.0
        d=src.copy(); d.data=src.data; s.collection.objects.link(d); anim_off(d); d.parent=None
        d.matrix_world=src.matrix_world.copy()
        zmin=min((src.matrix_world@Vector(cc)).z for cc in src.bound_box)
        d.location=(p.x,p.y,gz+(src.matrix_world.translation.z-zmin)); d.hide_render=False
        for ch in src.children:
            e=ch.copy(); s.collection.objects.link(e); e.parent=d
        print('fg',name,'ground',ho.name if hit else None,round(gz,3),tuple(round(v,2) for v in d.location))
if 'save' in steps:
    bpy.ops.wm.save_as_mainfile(filepath=out.replace('.jpg','.blend'),compress=True); print('saved blend')
if 'light' in steps:
    sun=bpy.data.objects['ST_sun']; sunc=bpy.data.objects['ST_sun_CHR']
    dvec=Vector(tuple(float(v) for v in os.environ.get('SUNDIR','0.80,0.42,-0.43').split(','))).normalized()
    for o in (sun,sunc):
        anim_off(o); o.rotation_euler=dvec.to_track_quat('-Z','Y').to_euler(); o.data.energy=10.0; o.data.color=(1.0,0.84,0.62); o.data.angle=math.radians(1.5)
    f=bpy.data.objects['ST_fill']; anim_off(f); f.data.energy=120; f.data.color=(0.62,0.74,1.0)
if 'sky' in steps:
    w=s.world.node_tree
    bg=[n for n in w.nodes if n.type=='BACKGROUND'][0]
    sk=w.nodes.new('ShaderNodeTexSky'); sk.sky_type='NISHITA'; sk.sun_elevation=math.radians(28); sk.sun_rotation=math.radians(200); sk.air_density=1.0; sk.dust_density=0.3; sk.sun_disc=False
    # clouds: keep HDR clouds as white over the blue: mix by HDR luminance
    env=[n for n in w.nodes if n.type=='TEX_ENVIRONMENT'][0]
    mx=w.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='SCREEN'
    mp=w.nodes.new('ShaderNodeMapRange'); mp.inputs['From Min'].default_value=0.55; mp.inputs['From Max'].default_value=1.0
    bw=w.nodes.new('ShaderNodeRGBToBW'); w.links.new(env.outputs['Color'],bw.inputs['Color']); w.links.new(bw.outputs['Val'],mp.inputs['Value'])
    w.links.new(mp.outputs['Result'],mx.inputs['Factor']); w.links.new(sk.outputs['Color'],mx.inputs[6]); mx.inputs[7].default_value=(0.9,0.9,0.9,1)
    w.links.new(mx.outputs[2],bg.inputs['Color']); bg.inputs['Strength'].default_value=0.45
    mx=w.nodes['Mix.001']; print('mix', mx.data_type, [i.name for i in mx.inputs])
if 'grade' in steps:
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Punchy'
    except Exception as e: print('look',e)
    s.use_nodes=True; nt=s.node_tree
    rl=[n for n in nt.nodes if n.type=='R_LAYERS']; comp=[n for n in nt.nodes if n.type=='COMPOSITE']
    if rl and comp:
        g=nt.nodes.new('CompositorNodeGlare'); g.glare_type='FOG_GLOW'; g.threshold=0.85; g.mix=-0.75; g.size=8
        hs=nt.nodes.new('CompositorNodeHueSat'); hs.inputs['Saturation'].default_value=1.3
        nt.links.new(rl[0].outputs['Image'],g.inputs['Image']); nt.links.new(g.outputs['Image'],hs.inputs['Image']); nt.links.new(hs.outputs['Image'],comp[0].inputs['Image'])
    else: print('no comp nodes', [n.type for n in nt.nodes])
if 'pop' in steps:
    E=os.environ
    if E.get('POPVT'): s.view_settings.view_transform=E['POPVT']; s.view_settings.look='None' if E['POPVT']!='AgX' else s.view_settings.look
    if E.get('POPLOOK'): s.view_settings.look=E['POPLOOK']
    if E.get('POPEXP'): s.view_settings.exposure=float(E['POPEXP'])
    hk=float(E.get('POPHEAD','0')); ck=float(E.get('POPCARD','1')); 
    for o in s.objects:
        if not o.name.startswith('S06_') or o.type!='MESH' or not o.active_material: continue
        m=o.active_material; nt=m.node_tree; p=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED']
        if not p: continue
        p=p[0]
        if o.name.endswith('_head') and hk>0:
            src=p.inputs['Base Color'].links[0].from_socket if p.inputs['Base Color'].is_linked else None
            if src: nt.links.new(src,p.inputs['Emission Color'])
            p.inputs['Emission Strength'].default_value=hk
        elif ck!=1 and p.inputs['Emission Strength'].default_value>0.3:
            p.inputs['Emission Strength'].default_value*=ck
    if E.get('POPWIN'):
        # Rick's windows read as sky reflections (lavender/blue panes 0.45-0.7), never black holes
        gm=bpy.data.materials.new('rick_glass'); gm.use_nodes=True; pb=gm.node_tree.nodes['Principled BSDF']
        pb.inputs['Base Color'].default_value=(0.10,0.12,0.18,1); pb.inputs['Roughness'].default_value=0.06; pb.inputs['Metallic'].default_value=0.0
        pb.inputs['Specular IOR Level'].default_value=1.0; pb.inputs['Coat Weight'].default_value=1.0; pb.inputs['Coat Roughness'].default_value=0.03
        n=0
        for o in s.objects:
            if o.type=='MESH' and (o.name.startswith('win_hole') or 'glass' in o.name.lower()):
                o.data.materials.clear(); o.data.materials.append(gm); n+=1
        print('POPWIN glass',n)
    if E.get('POPSAT') and s.node_tree:
        for n in s.node_tree.nodes:
            if n.type=='HUE_SAT': n.inputs['Saturation'].default_value=float(E['POPSAT'])
    if E.get('POPBORDER'):
        x0,y0,x1,y1=[float(v) for v in E['POPBORDER'].split(',')]; s.render.use_border=True; s.render.use_crop_to_border=False
        s.render.border_min_x,s.render.border_min_y,s.render.border_max_x,s.render.border_max_y=x0,y0,x1,y1
s.render.resolution_x=540; s.render.resolution_y=960; s.render.resolution_percentage=100
s.cycles.samples=16; s.cycles.use_denoising=True; s.render.image_settings.file_format='JPEG'
print("CAMERA",s.camera.name, tuple(s.camera.location));s.render.filepath=out; bpy.ops.render.render(write_still=True)
