# style-aware dshadowcheck render: exec the restyle layer, then run shared-rig dshadowcheck render with shot_setup per frame
import bpy, sys, os, json
exec(open('/root/ldn/style/style_v1.py').read())
sc=bpy.context.scene; _SH=json.loads(sc['shots'])
def _shot(f):
    for n,(a,b) in _SH.items():
        if a<=f<=b: return n
_last=[None]
def _h(scene,*a):
    n=_shot(scene.frame_current)
    if n and n!=_last[0]:
        _last[0]=n; shot_setup(n)
bpy.app.handlers.frame_change_post.append(_h)
_orig=sc.frame_set
exec(open('/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/shared-rig/dshadow/dshadowcheck.py').read())
