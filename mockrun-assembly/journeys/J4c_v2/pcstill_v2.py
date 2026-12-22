# pcstill.py (J4): stills through the PC render script's own cast + camera selection. bpyrun.py -- X.blend pcstill.py OUTDIR SHOT:FIRST:FRAME ...  (needs pcrender_mock.py from mvp-bridge at /tmp/pcr.py)
import bpy,sys,re,json,ast
src=open('/tmp/pcr.py').read(); t=ast.parse(src); ns={'bpy':bpy,'re':re,'json':json}
for n in t.body:
    if isinstance(n,ast.FunctionDef) and n.name in('shot_key','cast_owner','shot_camera','setup','latest_marker'): exec(compile(ast.Module([n],[]),'x','exec'),ns)
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
sc=bpy.context.scene; links=[(c,list(c.objects)) for c in bpy.data.collections if c.name in("LL_chr_cards","LL_chr_only","LL_twins")]
sc.render.resolution_percentage=25; sc.cycles.samples=6; sc.cycles.use_denoising=True; sc.render.image_settings.file_format='PNG'
print('PCS CHR',[(c.name,len(c.all_objects)) for c in bpy.data.collections if c.name.startswith(('CHR_','SHC_'))])
for q in a[1:]:
    s,first,f=q.split(':'); o=ns['cast_owner'](s,int(first)); o=o[0] if isinstance(o,tuple) else o; print('PCS',s,'owner',o); ns['setup'](o,links); sc.frame_set(int(f)); sc.camera,w=ns['shot_camera'](s,int(f))
    sc.render.filepath=f'{a[0]}/f{f}.png'; bpy.ops.render.render(write_still=True)
