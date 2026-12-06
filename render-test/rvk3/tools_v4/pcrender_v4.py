# pcrender with the v4 camera plan applied first.   blender.exe -b rvk3d.blend --python pcrender_v4.py -- OUTDIR [shot ...]
# env STILLS="S02:20,S02:70" renders only those frames as stills (preview contact sheets); PLAN=path to plan file (default plan_v4.py next to this file)
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, '..', 'pcrender.py')).read()
PATCH = '''
exec(open(os.path.join(here, 'apply_plan.py')).read())
_pl = {}
exec(open(os.environ.get('PLAN', os.path.join(here, 'plan_v4.py'))).read(), globals(), _pl)
apply_plan(_pl['PLAN'])
EXPO = {k_: v_.get('expo', 0.0) for k_, v_ in _pl['PLAN'].items()}
'''
src = src.replace("SH=json.loads(sc['shots']); vl=bpy.context.view_layer", PATCH + "\nSH=json.loads(sc['shots']); vl=bpy.context.view_layer")
STILL = '''
    if os.environ.get('STILLS'):
        for it_ in os.environ['STILLS'].split(','):
            sn_, fr_ = it_.split(':')
            if sn_ != n: continue
            sc.frame_set(int(fr_)); sc.render.filepath = f'{out}/{n}_s{int(fr_):05d}.png'; bpy.ops.render.render(write_still=True)
        print('SHOT_DONE', n, flush=True); continue
    bpy.ops.render.render(animation=True)'''
src = src.replace("\n    bpy.ops.render.render(animation=True)", STILL)
src = src.replace("f0,f1=SH[n]; sc.camera=", "sc.view_settings.exposure=EXPO.get(n,0.0); f0,f1=SH[n]; sc.camera=")
exec(compile(src, 'pcrender_v4_inner', 'exec'))
