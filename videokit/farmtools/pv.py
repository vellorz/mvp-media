import bpy,sys,json,os
k,p,st=sys.argv[1],sys.argv[2],int(sys.argv[3]); a,b=json.load(open(f'/tmp/w/k{k}/parts.json'))[p]
bpy.ops.wm.open_mainfile(filepath=f'/mnt/project-files/mock-run-2026-12-22/rebuild/blends/{k}/{p}.blend'); sc=bpy.context.scene; r=sc.render
r.use_persistent_data=True; r.resolution_x,r.resolution_y,r.resolution_percentage=432,768,100; sc.cycles.samples=2; r.image_settings.file_format='JPEG'; r.threads_mode='FIXED'; r.threads=1
for f in range(a,b,st):
    q=f'/tmp/w/pv/{k}/f{f:05d}.jpg'; sc.frame_set(f); r.filepath=q; bpy.ops.render.render(write_still=True)
