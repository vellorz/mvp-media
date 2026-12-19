# sth r31 (fresh verifier on the finished sth2 render, Dec 2): fixes on top of sth3 (fix_r30), nothing else changed.
#  1. Dotted / beaded bodies on whips and fast moves: clean the character ID masks (closing + opening) before the ink ring grows (fix_r31_comp.py).
#  2. S07 run strobed sharp/smeared every other frame: the rig moves on twos (constant keys), so object motion blur smeared only the
#     step frames. Character objects get no object motion blur (camera motion blur stays; smear cards carry the motion, Rick style).
#  3. S06: the will hung 0.5 m behind the tuggers and read as lying on the table: keyed into the plane of their joined hands
#     (y 0.295, just behind the arm cards so the mittens draw over its top edge).
#  4. Contact-shadow decals left a faint grey rectangle on bright floors (S17 snow): the spherical gradient was 7-38 % at the plane's
#     edges; remap 0.38-1 so the blob fades to 0 inside the plane.
#  5. S01 fuse spark vanished for 8 frames between the two fizzes: the second fizz starts at f22.
#  6. S06/S13 bin: open top (the crumpled will sat on a closed lid); the ball sits in the opening.
# blender -b sth3.blend -P fix_r31.py -- OUT.blend
import bpy, sys, bmesh
out=sys.argv[sys.argv.index('--')+1]; sc=bpy.context.scene
exec(open(__file__.replace('fix_r31.py','fix_r31_comp.py')).read()); apply_r31(sc)
n=0
for c in bpy.data.collections:
    if c.name.startswith('CHR_'):
        for o in c.all_objects:
            if hasattr(o,'cycles') and hasattr(o.cycles,'use_motion_blur'): o.cycles.use_motion_blur=False; n+=1
print('R31_NOMB',n)
w=bpy.data.objects['S06_will']; k=0
for fc in w.animation_data.action.fcurves:
    if fc.data_path=='location' and fc.array_index==1:
        for kp in fc.keyframe_points:
            if kp.co.x<=602.5: d=0.295-kp.co.y; kp.co.y+=d; kp.handle_left.y+=d; kp.handle_right.y+=d; k+=1
print('R31_WILL keys',k)
m=bpy.data.materials['contact_sh']; nt=m.node_tree
g=next(x for x in nt.nodes if x.type=='TEX_GRADIENT'); mt=next(x for x in nt.nodes if x.type=='MATH')
mr=nt.nodes.new('ShaderNodeMapRange'); mr.clamp=True; mr.inputs['From Min'].default_value=0.38; mr.inputs['From Max'].default_value=1.0
for l in list(nt.links):
    if l.from_node==g and l.to_node==mt: nt.links.remove(l)
nt.links.new(g.outputs['Fac'],mr.inputs['Value']); nt.links.new(mr.outputs['Result'],mt.inputs[0]); print('R31_DECAL remap')
s2=bpy.data.objects['S01_spark2']; ns=0
for ad in [s2.animation_data]+[c.animation_data for c in s2.children if c.animation_data]:
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points: kp.co.x-=8; kp.handle_left.x-=8; kp.handle_right.x-=8; ns+=1
print('R31_SPARK2 keys shifted',ns, 'shared action users', s2.animation_data.action.users if s2.animation_data and s2.animation_data.action else None)
for bn in ('S06_bin','S13_bin','S06_bin_ink','S13_bin_ink'):
    o=bpy.data.objects.get(bn)
    if not o: continue
    if o.data.users>1: o.data=o.data.copy()
    bm=bmesh.new(); bm.from_mesh(o.data); top=max(v.co.z for v in bm.verts)
    fs=[f for f in bm.faces if all(abs(v.co.z-top)<1e-4 for v in f.verts) and len(f.verts)>4]
    bmesh.ops.delete(bm,geom=fs,context='FACES_ONLY'); bm.to_mesh(o.data); bm.free(); print('R31_BIN open',bn,len(fs))
b=bpy.data.objects.get('S13_binwill')
if b: b.location.z-=0.09; print('R31_BALL z',round(b.location.z,3))
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('R31_SAVED',out)
