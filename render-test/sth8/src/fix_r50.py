# sth8 post-build fixes (generic parts of r31/r32/r41, no shot-specific keys): character ID-mask closing 8 / opening 0, no object
# motion blur on character cards, contact-decal remap, ink-fringe erode 2 px (owner Dec 4 item 3). blender -b X.blend -P fix_r50.py -- OUT.blend
import bpy, sys, os
out = sys.argv[sys.argv.index('--') + 1]; sc = bpy.context.scene
os.environ.setdefault('R31_CLOSE', '8'); os.environ.setdefault('R31_OPEN', '0')
exec(open('/root/cc/src/fix_r31_comp.py').read()); apply_r31(sc)
n = 0
for c in bpy.data.collections:
    if c.name.startswith('CHR_'):
        for o in c.all_objects:
            if hasattr(o, 'cycles') and hasattr(o.cycles, 'use_motion_blur') and not o.get('device'): o.cycles.use_motion_blur = False; n += 1
print('R50_NOMB', n)
m = bpy.data.materials.get('contact_sh')
if m:
    nt = m.node_tree; g = next(x for x in nt.nodes if x.type == 'TEX_GRADIENT'); mt = next(x for x in nt.nodes if x.type == 'MATH')
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.clamp = True; mr.inputs['From Min'].default_value = 0.38; mr.inputs['From Max'].default_value = 1.0
    for l in list(nt.links):
        if l.from_node == g and l.to_node == mt: nt.links.remove(l)
    nt.links.new(g.outputs['Fac'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], mt.inputs[0]); print('R50_DECAL remap')
os.environ['R41'] = '2'; os.environ.pop('SAVE', None)
exec(open('/root/cc/r40/fix_r41.py').read())
bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); print('R50_SAVED', out)
