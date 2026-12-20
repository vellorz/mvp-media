import bpy,sys,math,os
from mathutils import Vector
argv=sys.argv[sys.argv.index('--')+1:]
F=int(argv[0]); out=argv[1]; steps=argv[2].split(',')
s=bpy.context.scene; s.frame_set(F)
def anim_off(o):
    if o.animation_data: o.animation_data.action=None
if 'legs' in steps:
    w=bpy.data.objects.get('S06_monk_wleg+1')
    if w and w.visible_get():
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
    # Rick look WITHOUT breaking the 2D rig: the character cards, noodle arms, hand cards and walk-leg curves are built to
    # read from a camera looking along +Y (the shot camera's yaw). So the camera keeps that yaw and the SET is turned
    # around the character instead; the street then recedes diagonally (Rick's 3/4 perspective) while every limb stays attached.
    import math
    monk=bpy.data.objects['S06_monk'].matrix_world.translation.copy()
    SETYAW=float(os.environ.get('SETYAW','-32'))
    piv=bpy.data.objects.new('SETPIVOT',None); s.collection.objects.link(piv); sh=bpy.data.objects['S06_shopman'].matrix_world.translation
    pv=(monk+sh)/2 if not bpy.data.objects['S06_shopman_head'].hide_render else monk
    piv.location=(pv.x,pv.y,0)
    roots=set()
    for c in ('SET_RIVER_ALL','SET_GATE_ALL'):
        for o in bpy.data.collections[c].all_objects:
            r=o
            while r.parent: r=r.parent
            if r.type!='LIGHT': roots.add(r)
    bpy.context.view_layer.update()
    for o in roots:
        o.parent=piv; o.matrix_parent_inverse=piv.matrix_world.inverted()
    print('set roots turned',[o.name for o in roots])
    piv.rotation_euler.z=math.radians(SETYAW)
    cd=bpy.data.cameras.new('rk'); c=bpy.data.objects.new('CAM_rick',cd); s.collection.objects.link(c)
    cd.lens=18; cd.sensor_fit='AUTO'
    c.location=Vector((monk.x-0.25, monk.y-float(os.environ.get('CAMDIST','2.0')), 0.40))
    c.rotation_euler=(math.radians(90+float(os.environ.get('TILT','12'))),0,0)
    s.timeline_markers.clear(); s.camera=c
if 'fg' in steps:
    cam=s.camera; q=cam.rotation_euler.to_quaternion()
    fwd=q@Vector((0,0,-1)); fwd.z=0; fwd.normalize(); right=Vector((fwd.y,-fwd.x,0))
    for name,dist,side in (('barrel',1.15,-0.78),('sack',0.95,0.55),('sack.001',1.25,0.75)):
        src=bpy.data.objects[name]; d=src.copy(); d.data=src.data; s.collection.objects.link(d); anim_off(d); d.parent=None
        d.matrix_world=src.matrix_world.copy()
        zmin=min((src.matrix_world@Vector(c)).z for c in src.bound_box)
        p=cam.location+fwd*dist+right*side
        d.location=(p.x,p.y,d.location.z-zmin); d.hide_render=False
        for ch in src.children:
            e=ch.copy(); s.collection.objects.link(e); e.parent=d
        print('fg',name,tuple(round(v,2) for v in d.location), d.dimensions[:])
if 'light' in steps:
    sun=bpy.data.objects['ST_sun']; sunc=bpy.data.objects['ST_sun_CHR']
    dvec=Vector((0.80,0.42,-0.43)).normalized()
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
s.render.resolution_x=540; s.render.resolution_y=960; s.render.resolution_percentage=100
s.cycles.samples=16; s.cycles.use_denoising=True; s.render.image_settings.file_format='JPEG'
print("CAMERA",s.camera.name, tuple(s.camera.location));s.render.filepath=out; bpy.ops.render.render(write_still=True)
