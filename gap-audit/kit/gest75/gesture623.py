"""Rule 361 / proposed 623 patch for lib (opt-in, apply ONLY after the owner approves 623).
lib.gesture draws one in-between (_m) for 1 f, so arms rise in 2 f; rule 361 (median 3 f, 2-4 f) and G75 (3 f energetic, 5-6 f calm)
need longer rises. Patch: the _m drawing is held for `inb_frames` frames (2 -> 3 f rise, 4 -> 5 f calm rise).
Also: combo_hold(ch, f, name, next_phrase_f, ...) runs lib.combo but moves each arm's final return-to-'hang' to the next phrase start
(or drops it when next_phrase_f is None: the cut takes the pose), with a 2 f return (one _m frame).
Usage (builder):  import gesture623 as G; G.apply(L)   then  L.gesture(ch,sx,f,'shrug',inb_frames=2)  /  G.combo_hold(L,ch,f,'tilt_talk',next_f)
Evidence: research/rick-style-spec/new-analysis-14-gap-audit/motion/G75_GESTURES.md."""
def apply(L):
    if getattr(L,'_g623',False): return
    _orig=L.gesture
    def gesture(ch,sx,f,pose,inb=True,settle=0,anticip=0,inb_frames=1):
        A=ch['A'][sx]
        if pose in (None,'hang') or not inb or inb_frames<=1:
            return _orig(ch,sx,f,pose,inb,settle,anticip)
        g=f; seq=[]
        if anticip: seq.append((g,'arm_pose_dip')); g+=anticip
        import os
        if inb_frames==2 and os.path.exists(f"{L.TX}{ch['kind']}_arm_pose_{pose}_m1.png"):   # two drawn in-betweens (mix .33/.67) when the cards exist
            seq+=[(g,f'arm_pose_{pose}_m1'),(g+1,f'arm_pose_{pose}_m2')]; g+=2
        else:
            seq.append((g,f'arm_pose_{pose}_m')); g+=inb_frames
        if settle: seq.append((g,f'arm_pose_{pose}_o')); g+=settle
        seq.append((g,f'arm_pose_{pose}')); A['pose']=pose
        for g_,k in seq:
            L._pose_card(ch,sx,k); A['sched']=[s_ for s_ in A['sched'] if s_[0]!=g_]+[(g_,k)]; L._piv_hold(ch,sx,g_,0)
        return seq[-1][0]
    L.gesture=gesture; L._g623=True
def combo_hold(L,ch,f,name,next_phrase_f,**kw):
    """lib.combo, then re-time the arms' final return to 'hang' to next_phrase_f (2 f return) or remove it (None = cut takes the pose)."""
    last=L.combo(ch,f,name,**kw)
    for sx in (-1,1):
        A=ch['A'][sx]; S=sorted(A['sched'])
        late=[s for s in S if s[0]>=f and s[1]=='arm']
        if not late: continue
        g0=late[-1][0]; prev=[s for s in S if s[0]<g0 and s[1]!='arm']
        A['sched']=[s for s in S if s!=late[-1]]
        if next_phrase_f is not None and next_phrase_f>g0 and prev:
            k=prev[-1][1]; base=k[:-2] if k.endswith(('_m','_o')) else k
            L._pose_card(ch,sx,base+'_m')
            A['sched']+= [(next_phrase_f,base+'_m'),(next_phrase_f+1,'arm')]
            L._piv_hold(ch,sx,next_phrase_f+1,-8)
    return last
