"""setstill.py: full-size stills of the set alone (people, their shadows, dust and steam hidden) for setmatch.  python setstill.py BLEND OUTPREFIX FRAMES..."""
import bpy, sys, re
a = sys.argv[1:]; bpy.ops.wm.open_mainfile(filepath=a[0]); sc = bpy.context.scene
rx = re.compile(r'^S\d\d_(?!private_door|tray|tart|stand|table)|_SHW$|dust|steam|smoke|fx_step', re.I); n = 0
for o in sc.objects:
    if o.type in ('MESH', 'CURVE') and rx.search(o.name):
        ac = o.animation_data and o.animation_data.action
        if ac:
            for fc in list(ac.fcurves):
                if fc.data_path == 'hide_render': ac.fcurves.remove(fc)
        o.hide_render = True; n += 1
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
sc.cycles.samples = 8; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; sc.render.use_motion_blur = False; sc.render.image_settings.file_format = 'PNG'
for f in map(int, a[2:]): sc.frame_set(f); sc.render.filepath = '%s_%d.png' % (a[1], f); bpy.ops.render.render(write_still=True); print('SET', f, n, flush=True)
