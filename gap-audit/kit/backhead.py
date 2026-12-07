"""G56 probe (owner Dec 7: heads with no faces). Run inside Blender on a built blend:
  blender -b X.blend --python backhead.py
Counts frames where a back-of-head face card (*_d_back*) is visible while the character's
FRONT torso card (*_btop) is the visible torso. Rick shows a blank back of head only on a
back-drawn body (e.g. #04 f349: captain, coat seam, no front buttons). Gate: 0 frames."""
import bpy,collections,sys
sc=bpy.context.scene; STEP=2
chars=collections.defaultdict(dict)
for o in bpy.data.objects:
    if o.name.endswith('_SHW'): continue
    if '_d_back' in o.name: chars[o.name.split('_d_')[0]].setdefault('back',[]).append(o)
    elif o.name.endswith('_btop'): chars[o.name[:-5]]['front']=o
    elif '_btop_qb' in o.name or o.name.endswith('_btop_b'): chars[o.name.split('_btop_')[0]].setdefault('bk',[]).append(o)
bad=collections.Counter(); ok=collections.Counter()
for f in range(sc.frame_start,sc.frame_end+1,STEP):
    sc.frame_set(f)
    for k,d in chars.items():
        if not any(not o.hide_render for o in d.get('back',[])): continue
        fr=d.get('front'); bk=any(not o.hide_render for o in d.get('bk',[]))
        if fr is not None and not fr.hide_render and not bk: bad[k]+=STEP
        else: ok[k]+=STEP
for k,v in sorted(bad.items()): print('BACKHEAD_ON_FRONT',k,v,'frames')
for k,v in sorted(ok.items()): print('backhead ok (back/3q-back body)',k,v,'frames')
print('BACKHEAD_GATE','FAIL' if bad else 'PASS',sum(bad.values()))
