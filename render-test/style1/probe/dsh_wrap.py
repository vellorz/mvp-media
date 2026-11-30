# exec style_v1 (twins + per-shot lighting), register a frame handler that applies shot_setup, then run dshadowcheck render
import bpy, os, sys, json
prefs=bpy.context.preferences.addons['cycles'].preferences
for t in ('OPTIX','CUDA'):
    try:
        prefs.compute_device_type=t; prefs.get_devices(); [setattr(d,'use',True) for d in prefs.devices]; break
    except Exception: pass
bpy.context.scene.cycles.device='GPU'
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.environ['NXST']=HERE
exec(open(os.path.join(HERE,'style_v1.py')).read())
SH={'S01':(0,166),'S02':(156,266),'S03':(258,306),'S04':(298,430),'S05':(420,506),'S06':(496,642),'S07':(632,708),'S08':(698,800),'S09':(800,916),'S10':(906,1066),'S11':(1056,1150),'S12':(1150,1258),'S13':(1248,1322),'S14':(1322,1395),'S15':(1395,1490),'S16':(1480,1665),'S17':(1665,1735),'S18':(1735,1866)}
sc['shots']=json.dumps(SH)
_last=[None]
def _h(scene,*a):
    f=scene.frame_current
    for n,(a0,b0) in SH.items():
        if a0+4<=f<=b0-3:
            if _last[0]!=n: _last[0]=n
            shot_setup(n); break
bpy.app.handlers.frame_change_post.append(_h)
sys.argv=['blender','--']+sys.argv[sys.argv.index('--')+1:]
exec(open(os.path.join(HERE,'probe','dshadowcheck.py')).read())
