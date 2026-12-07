# G114/G115 sleep FX helper (Rick #14 33.6-35.1 s): Z glyphs rise from the head top while a character sleeps.
# New Z every `period` f (0.2-0.3 s -> 7 f), rise `rise` m/f (~0.02 frame-W/f), +-10 deg rock, darken as it rises,
# ~3 visible at once (life = 3*period), size ~0.07 frame-W. Ink colour, no outline, no glow.
import bpy, math
def _mat(name, rgb):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value=(*rgb,1)
    nt.links.new(e.outputs[0],o.inputs[0]); return m
def emit_z(origin, f0, f1, period=7, rise=0.045, size=0.15, drift=0.012, rock=10, n_vis=3,
           c0=(0.20,0.20,0.36), c1=(0.06,0.05,0.10), face_y=-1, coll=None, font=None):
    """origin = world xyz just above the head top. Z's spawned f0..f1 (stop spawning at wake)."""
    life=period*n_vis; objs=[]
    for i,fs in enumerate(range(f0, f1, period)):
        bpy.ops.object.text_add(location=origin); z=bpy.context.object; z.name=f'zfx_{i}'
        z.data.body='Z'; z.data.size=size*(0.8+0.25*(i%2)); z.data.align_x='CENTER'; z.data.align_y='CENTER'
        z.data.extrude=0.0
        if font: z.data.font=bpy.data.fonts.load(font, check_existing=True)
        z.rotation_euler=(math.radians(90),0,0)
        # per-Z material keyframed light->dark (darkens upward, G114)
        m=_mat(f'zm{i}',c0); z.data.materials.append(m); col=m.node_tree.nodes['Emission'].inputs['Color']
        col.default_value=(*c0,1); col.keyframe_insert('default_value',frame=fs)
        col.default_value=(*c1,1); col.keyframe_insert('default_value',frame=fs+life)
        side=1 if i%2==0 else -1
        for k in range(0, life+1, 1):
            f=fs+k; z.location=(origin[0]+side*drift*k*0.5+drift*k, origin[1], origin[2]+rise*k)  # v2: Rick column = drift ~0
            z.rotation_euler=(math.radians(90), math.radians(rock*math.sin(k*2*math.pi/(period*2))*side), 0)
            z.keyframe_insert('location',frame=f); z.keyframe_insert('rotation_euler',frame=f)
        z.hide_render=True; z.keyframe_insert('hide_render',frame=fs-1)
        z.hide_render=False; z.keyframe_insert('hide_render',frame=fs)
        z.hide_render=True; z.keyframe_insert('hide_render',frame=fs+life)
        for fc in z.animation_data.action.fcurves:
            if fc.data_path=='hide_render':
                for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
        objs.append(z)
    return objs
