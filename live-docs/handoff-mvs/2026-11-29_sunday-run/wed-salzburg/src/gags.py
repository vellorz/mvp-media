"""Rule 430 comic gags as named FX cards (Amsterdam builder; shared with the London and Stockholm builds via
handoff/2026-11-29_sunday-run/shared-rig/). Works on the bcn rig (lib.py from mvp-media icrzj6 b03bf93).
  import gags as G
  G.hue(ch, f0, f1, 'embarrassed', 'blush', steps=5)   # face/head hue swap drawn into the head card (gag_tex.py made the textures)
  G.noodle(ch, f0, f1, sides=(-1,1))                    # rubber-limb stretch of the arms (startled / falling character)
  G.flood(f0, f1, (255,59,20), lights=[...])            # whole-room colour flood made by the LIGHTS (and world), never by the grade
  ... L.finish(ch) ...
  G.finalize(ch)                                        # after finish(): tinted blinks + neck disc, visibility rebuilt
  G.report()                                            # GAG lines for the shot list / verifier (name, char, frames, seconds)
Limits enforced (rule 430): each gag 2-4 s (60-120 f at 30 fps), at most 2 per video, never on a character with lipsync in that
range (no speaking shots), returns to normal colours/proportions at the end. Rule 310 (legs never stretch): noodle stretches ARMS only.
"""
import math, json, os
import bpy
import lib as L
GAGS=[]
MAXG=int(os.environ.get('GAG_TEST_MAX','2'))   # rule 430: 2 per video; the shared preview clip sets 3 to show all three kinds
_ls=L.lipsync
def _lipsync(ch,words,f0,f1,*a,**k):
    ch.setdefault('lips',[]).extend(range(f0,f1+1)); return _ls(ch,words,f0,f1,*a,**k)
L.lipsync=_lipsync   # records speaking frames so a gag can refuse them (rule 430: never in a speaking shot)
def _reg(kind,inst,f0,f1,shot):
    d=f1-f0
    if not (60<=d<=120): raise ValueError(f'GAG {kind} {inst} {f0}-{f1}: {d} f, rule 430 needs 2-4 s (60-120 f)')
    GAGS.append(dict(kind=kind,inst=inst,f0=f0,f1=f1,shot=shot))
    if len({(g['kind'],g['shot'],g['f0']) for g in GAGS})>MAXG: raise ValueError('rule 430: at most 2 gags per video')
# ---------------- face / head hue swap ----------------
def hue(ch,f0,f1,face,tone,steps=5,ramp=2,down=None):
    """face: the base face key shown during the gag; the head ramps to the tone one step every `ramp` frames, holds, then
    steps back down over the last steps*ramp frames (or `down` frames) to the untinted face."""
    if ch.get('lips') and any(f0<=w<=f1 for w in ch['lips']): raise ValueError('rule 430: no gag in a speaking range')
    _reg('hue_'+tone,ch['inst'],f0,f1,ch['shot'])
    base=ch['F'][face]; C=L.chr_coll(ch['shot'])
    for f in ([face,'blink'] if 'blink' in ch['F'] else [face]):
        src=ch['F'][f]
        for i in range(1,steps+1):
            k=f'{f}~{tone}{i}'
            if k in ch['F']: continue
            o=src.copy(); o.data=src.data.copy(); o.animation_data_clear(); C.objects.link(o)
            o.data.materials.clear(); o.data.materials.append(L.card_mat(f"{ch['kind']}_h_{k}",f"{ch['kind']}_h_{k}",emit=0.25))
            o.name=f"{ch['inst']}_d_{k}"; ch['F'][k]=o
    nj=json.load(open(L.TX+'gag_neck.json'))
    plan=[]   # (frame, step)
    for i in range(1,steps+1): plan.append((f0+(i-1)*ramp,i))
    dn=down or steps*ramp
    for j,i in enumerate(range(steps-1,0,-1)): plan.append((f1-dn+j*ramp,i))
    plan.append((f1,0))
    seq=[(f,(f'{face}~{tone}{i}' if i else face)) for f,i in plan]
    L.faces(ch,seq)
    ch.setdefault('hue',[]).append(dict(f0=f0,f1=f1,tone=tone,plan=plan,neck={i:nj[f"{ch['kind']}~{tone}{i}"] for i in range(1,steps+1)}))
    return plan
def _step_at(h,fr):
    s=0
    for f,i in h['plan']:
        if fr>=f: s=i
    return s if h['f0']<=fr<h['f1'] else 0
def finalize(ch):
    """call after L.finish(ch): blinks inside a hue gag use the tinted blink card; neck disc follows the tone."""
    if not ch.get('hue'): return ch
    a,b=ch['rng']; out=[]
    for f,k in ch['face_seq']:
        st=max((_step_at(h,f) for h in ch['hue']),default=0)
        if st and k.startswith('blink'):
            h=next(h for h in ch['hue'] if _step_at(h,f)); kk=f"blink~{h['tone']}{st}"
            if kk in ch['F']: k=kk
        out.append((f,k))
    R={}
    for i,(f,k) in enumerate(out):
        nx=out[i+1][0] if i+1<len(out) else b+1
        R.setdefault(k,[]).append((f,nx-1))
    for k,o in ch['F'].items(): L._revis(o,R.get(k,[]))
    ch['face_seq']=out
    # neck disc: one tinted copy per step, base neck hidden while a step shows
    neck=ch['neck']; per={}
    for fr in range(a,b+1):
        st=0;tone=None
        for h in ch['hue']:
            s=_step_at(h,fr)
            if s: st,tone=s,h
        per[fr]=(tone['tone'],st,tuple(tone['neck'][st])) if st else None
    runs={}; cur=None
    for fr in range(a,b+1):
        k=per[fr]
        if k!=cur or k not in runs: runs.setdefault(k,[]).append([fr,fr])
        else: runs[k][-1][1]=fr
        cur=k
    L._revis(neck,[tuple(r) for r in runs.get(None,[])])
    for k,rr in runs.items():
        if k is None: continue
        t,st,rgb=k; o=neck.copy(); o.animation_data_clear(); L.chr_coll(ch['shot']).objects.link(o); o.name=f"{neck.name}~{t}{st}"
        o.data=neck.data.copy(); o.data.materials.clear(); o.data.materials.append(L.flat(f'skin_gag_{rgb[0]}_{rgb[1]}_{rgb[2]}',L.lin(rgb),0.9))
        L.vis(o,[tuple(r) for r in rr]); o['chr']=ch['inst']
    return ch
# ---------------- rubber-limb (noodle) stretch ----------------
def noodle(ch,f0,f1,sides=(-1,1),peak=1.85,deg=52,flail=16):
    """arms only (rule 310): arm pivot length scale 1 -> peak with overshoot and a rubbery wobble, arms thrown up and flailing,
    then snap back to 1 with a small undershoot. deg stays under 70 so the bent card is kept (lib swaps to armS above 70)."""
    if ch.get('lips') and any(f0<=w<=f1 for w in ch['lips']): raise ValueError('rule 430: no gag in a speaking range')
    _reg('noodle',ch['inst'],f0,f1,ch['shot'])
    for sx in sides:
        p=ch['A'][sx]['piv']
        def S(f,s): p.scale=(1,1,s); p.keyframe_insert('scale',frame=f)
        def Rr(f,d): L.krot(p,f,(0,math.radians(-d if d>0 else d)*sx,0))   # positive deg = thrown OUTWARD (lib's +deg swings the arm across the body)
        S(f0-1,1.0); Rr(f0-1,-8)
        S(f0+3,peak*1.12); Rr(f0+3,deg+flail)
        S(f0+6,peak*0.9); S(f0+9,peak)
        f=f0+9; k=0
        while f<f1-8:
            S(f,peak+(0.07 if k%2 else -0.07)); Rr(f,deg+(flail if (k+(sx>0))%2 else -flail)); f+=5; k+=1
        S(f1-6,peak); Rr(f1-6,deg)
        S(f1-2,0.9); Rr(f1-2,-4)
        S(f1+1,1.04); S(f1+3,1.0); Rr(f1+3,-8)
    return f1+3
# ---------------- whole-room colour flood (by the lights) ----------------
def flood(f0,f1,rgb,lights=None,mix=0.85,shot=None,world=True):
    """every light in `lights` (default: all lights in the scene) and the world background tint toward rgb (4 f in, 6 f out).
    Light colour only; energy unchanged; never a grade (rule 430 / 355 / 369 still protect every other frame)."""
    _reg('flood',shot or '-',f0,f1,shot or '-')
    tgt=[c for c in L.lin(rgb)]
    ls=lights or [o for o in bpy.data.objects if o.type=='LIGHT']
    def mixc(c): return tuple(c[i]*(1-mix)+tgt[i]*mix for i in range(3))
    for o in ls:
        c0=tuple(o.data.color)
        for f,c in ((f0-1,c0),(f0+3,mixc(c0)),(f1-6,mixc(c0)),(f1,c0)):
            o.data.color=c; o.data.keyframe_insert('color',frame=f)
        o.data.color=c0
    if world and bpy.context.scene.world and bpy.context.scene.world.use_nodes:
        bg=next((n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'),None)
        if bg and not bg.inputs['Color'].links:
            s=bg.inputs['Color']; c0=tuple(s.default_value)
            for f,c in ((f0-1,c0[:3]),(f0+3,mixc(c0)),(f1-6,mixc(c0)),(f1,c0[:3])):
                s.default_value=(*c,1); s.keyframe_insert('default_value',frame=f)
            s.default_value=c0
def report():
    for g in GAGS: print('GAG',g['kind'],g['inst'],g['shot'],g['f0'],g['f1'],round((g['f1']-g['f0'])/30,2),'s')
    print('GAGS',len({(g['kind'],g['shot'],g['f0']) for g in GAGS}))
