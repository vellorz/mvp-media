"""limbcheck: every 2D card character must render exactly ONE torso, ONE leg set and ONE arm per side, every frame.
# J4 copy: also counts the legs of a 2nd/3rd walk (wleg+1.001), which the original reads as "legs x0"
Run inside Blender:  blender -b X.blend -P limbcheck.py -- [--step 2] [--fix]
Character roots = EMPTY objects named <SHOT>_<name> whose children include <root>_head.
Sources counted (render-visible, non-shadow-twin, non-zero size):
  torso : <root>_body (full card) , <root>_btop*      -> must be 1
  legs  : <root>_body (full card has painted legs), <root>_body_blegs*, <root>_wleg+1/-1 curves -> must be 1 source
  arms  : <root>_arm<s>_arm*, <root>_n3<s>, <root>_noodle<s> (curves with length) -> must be 1 per side s in (1,-1)
--fix keeps btop + (wleg if visible else blegs) + n3 arms, hides _body and arm cards on those frames (keyframed hide_render).
Exit code 1 on any FAIL.  Owner Dec 20: '4 legs, extra arm' must never reach a render again.
"""
import bpy,sys,re
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
STEP=int(argv[argv.index('--step')+1]) if '--step' in argv else 2
FIX='--fix' in argv
s=bpy.context.scene
def vis(o):
    if o.hide_render or o.name.endswith('_SHW'): return False
    p=o
    while p:
        if p.hide_render: return False
        p=p.parent
    for c in o.users_collection:
        if c.hide_render: return False
    if o.type=='CURVE':
        return max(o.dimensions)>1e-3
    return o.type=='MESH' and max(o.dimensions)>1e-3
roots=[o for o in s.objects if o.type=='EMPTY' and bpy.data.objects.get(o.name+'_head') and o.parent is None]
fails=0; report={}
for F in range(s.frame_start,s.frame_end+1,STEP):
    s.frame_set(F)
    for r in roots:
        R=r.name; kids=[o for o in s.objects if o.name.startswith(R+'_') and vis(o)]
        names=[o.name[len(R)+1:] for o in kids]
        if not any(n=='head' for n in names): continue   # character not on screen in this frame
        torso=[n for n in names if n=='body' or n.startswith('btop')]
        legs=[n for n in names if n=='body' or n.startswith('body_blegs') or re.fullmatch(r'wleg[+-]1(\.\d+)?',n)]
        legsrc=set('wleg' if n.startswith('wleg') else n for n in legs)
        arms={side:[n for n in names if re.fullmatch(r'(arm%s_arm\w*|n3%s|noodle%s)'%(side,side,side),n)] for side in ('1','-1')}
        bad=[]
        if len(torso)!=1: bad.append('torso x%d %s'%(len(torso),torso))
        if len(legsrc)!=1: bad.append('legs x%d %s'%(len(legsrc),sorted(legsrc)))
        for sd,a in arms.items():
            if len(a)!=1: bad.append('arm%s x%d %s'%(sd,len(a),a))
        if bad:
            fails+=1; report.setdefault(R,[]).append((F,bad))
if FIX and fails:
    # pass 2: decide the wanted state of every duplicate source on EVERY frame from the ORIGINAL animation, then key it
    plan={}
    for F in range(s.frame_start,s.frame_end+1):
        s.frame_set(F)
        for r in roots:
            R=r.name; kids={o.name[len(R)+1:]:o for o in s.objects if o.name.startswith(R+'_') and not o.name.endswith('_SHW')}
            v={n:vis(o) for n,o in kids.items()}
            if not v.get('head'): continue
            has_btop=any(v[n] for n in v if n.startswith('btop'))
            walk=any(v.get(n) for n in v if n.startswith('wleg') and 'F' not in n)
            for n,o in kids.items():
                want=None
                if n=='body' and has_btop: want=False
                elif re.fullmatch(r'arm(-?1)_arm\w*',n):
                    sd=re.fullmatch(r'arm(-?1)_arm\w*',n).group(1)
                    if v.get('n3'+sd): want=False
                elif n.startswith('body_blegs') and walk: want=False
                if want is False and v[n]: plan.setdefault(o.name,{})[F]=True   # hide_render=True
                elif v[n] and o.name in plan: plan[o.name][F]=False
                for tw in (o.name+'_SHW',):
                    pass
    for name,fr in plan.items():
        o=bpy.data.objects[name]; tw=bpy.data.objects.get(name+'_SHW')
        for F,h in sorted(fr.items()):
            for ob in (o,tw):
                if ob is None: continue
                ob.hide_render=h; ob.keyframe_insert('hide_render',frame=F)
        print('LIMBFIX keyed',name,'hidden on',sum(fr.values()),'frames')
for R,rows in report.items():
    print('LIMBCHECK FAIL',R,'%d frames, first: f%d %s'%(len(rows),rows[0][0],rows[0][1]))
print('LIMBCHECK','PASS' if not fails else 'FAIL', 'characters',len(roots),'bad character-frames',fails, '(step %d)'%STEP)
if FIX and fails:
    out=argv[argv.index('--out')+1] if '--out' in argv else bpy.data.filepath.replace('.blend','_limbfix.blend')
    bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print('saved',out)
if not FIX and fails: sys.exit(1)
