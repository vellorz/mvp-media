"""limbw.py: baker/customer kit legs are drawn at .051 HW, limbroot sets arms to .062: take the arm tubes down so arm = leg (ratio gate 1.15)."""
import bpy, sys, json
a = sys.argv[sys.argv.index('--') + 1:]; R = json.load(open(a[0])); n = 0
for x in R['faults']:
    if x['kind'] == 'LIMBW':
        w = R['rows'][x['ch']]['limbw']; k = max(.0505, w['leg'] * 1.1) / w['arm'] if w.get('leg') else 1
        if .7 < k < 1:
            for o in bpy.data.objects:
                if o.type == 'CURVE' and o.name.startswith((x['ch'] + '_n3',)): o.data.bevel_depth *= k; n += 1
bpy.ops.wm.save_as_mainfile(filepath=a[1]); print('LIMBW_OK', n)
