import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; mode, S, A, B, out = a[0], a[1], int(a[2]), int(a[3]), a[4]
sc = bpy.context.scene; O = bpy.data.objects; r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 272, 480, 100; sc.cycles.samples = 8; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'; r.use_motion_blur = False
col = bpy.data.collections.get('CHR_' + S); chars = set(o.name for o in col.all_objects) if col else set(o.name for o in O if o.name.startswith(S + '_'))
print('VB chars', len(chars), bool(col))
sc.camera = O['cam_' + S]
if mode == 'plate':
    for o in O:
        if o.name in chars: o.hide_render = True
    sc.frame_start, sc.frame_end = A, B; r.filepath = out + '/p_'; r.image_settings.file_format = 'PNG'; bpy.ops.render.render(animation=True)
else:
    sc.frame_set(A); cd = O['cam_' + S].data.copy(); cd.animation_data_clear(); c0 = O.new('c0', cd) if False else bpy.data.objects.new('c0', cd)
    sc.collection.objects.link(c0); c0.matrix_world = O['cam_' + S].matrix_world.copy(); sc.camera = c0
    for o in O:
        if o.type not in ('LIGHT', 'CAMERA') and o.name not in chars: o.hide_render = True
    r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.filepath = out + '/layer.png'
    bpy.ops.render.render(write_still=True)
print('VB_OK')
