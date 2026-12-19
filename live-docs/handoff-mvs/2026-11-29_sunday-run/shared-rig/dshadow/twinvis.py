# twins of a shot must be render-hidden outside that shot's frames (else they cast into other shots on a shared set)
import bpy, json
sc=bpy.context.scene; SH=json.loads(sc['shots']); bad=0
tw=[o for o in bpy.data.objects if o.get('chr_shw') and o.type=='MESH']
for n,(s,e) in SH.items():
    f=int((s+e)/2); sc.frame_set(f)
    for o in tw:
        sh=[c.name[4:] for c in o.users_collection if c.name.startswith('SHC_')][0]
        if sh!=n and not o.hide_render:
            a,b=SH[sh]
            if not (a<=f<=b): bad+=1
    print('TWINVIS',n,f,'leaks so far',bad)
print('TWINVIS_LEAKS',bad)
