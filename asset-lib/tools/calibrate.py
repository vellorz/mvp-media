"""Closed-loop Rick calibration of one asset.
python3 calibrate.py ID [ROUND]  (round 0: from raw look-dev; round 1: refine from rick look-dev)
Targets = Rick day lit medians per material class (265 patches, videos 21-25, rkpatch/*.json).
Gains pulled toward target with strength PULL (asset keeps some of its own colour identity)."""
import os as _os; W=_os.environ.get('ALIB_WORK','/home/user/alib'); RK=_os.environ.get('RICK_FRAMES','/home/user/rk')
import sys,json,os,math,numpy as np
sys.path.insert(0,W+'/tools'); import stylise, measure_asset as MA
T={'raw wood':(56.5,34.2,6.46),'painted wood':(56.1,39.8,1.66),'painted metal':(45.0,25.0,2.5),'bare metal':(47.1,9.8,2.02),
   'car paint':(58.2,32.0,.87),'fabric':(48.2,53.9,2.0),'leather':(47.1,46.0,.58),'paper':(72.5,36.7,2.64),'plastic':(70.0,35.0,2.0),
   'foliage':(56.9,40.0,8.91),'stone':(55.0,15.0,5.0),'canvas':(60.0,13.0,.6),'red paint':(55.0,75.0,3.0),'iron':(30.0,3.0,1.0),'trim':None,'rubber':(22.0,3.0,1.5),'tree trunk':(54.7,18.0,12.88),'glass':None}
# painted metal: Rick median L33.9 C7.2 is dominated by black bombs/iron (n=17); use a softer, mid target (INFERRED) and low pull.
PULL={'L':.8,'C':.75,'hf':.6}; PULLPM=.4
HUE={'raw wood':72.5,'tree trunk':72.0,'foliage':125.0}   # Rick tight-IQR hue targets (deg, LAB a*b* angle); other classes keep own hue
DCAP={'raw wood':(.35,1.0),'tree trunk':(.5,1.3),'painted wood':(.3,1.),'leather':(.3,1.),'car paint':(.2,1.),'foliage':(.5,1.4)}
SMOOTH={'raw wood':.6,'painted wood':.8,'leather':.7,'car paint':1.,'painted metal':.6,'plastic':.8,'paper':.5,'tree trunk':.3}
SEED=json.load(open(W+'/seed_classes.json'))
def Y(L): return ((L+16)/116)**3
def target(cls,raw):
    """Effective Rick target for one material given its RAW measurement (keeps colour identity where Rick would).
    painted metal: coloured (C>15) = Rick painted surfaces 56/40; dark/neutral = Rick measured dark metal 34/7 (n=17).
    neutral surfaces (raw C<12: whites, greys, blacks) keep their own chroma and pull L only halfway."""
    t=T.get(cls)
    if t is None: return None,0
    if cls=='painted metal':
        if raw['C']<=15 and raw['L']>50: return (T['painted wood'][0]*.5+raw['L']*.5, raw['C'], T['painted wood'][2]),.6  # white/cream enamel (cash register) stays light
        return (T['painted wood'],1.) if raw['C']>15 else ((33.9,7.2,3.3),1.)
    if cls in ('plastic','rubber') and raw['C']>20:   # plastic target is INFERRED; sets blind test Dec 14: red crate pulled to L70 read 'flat salmon-pink'
        return (t[0]*.3+raw['L']*.7, max(raw['C'],t[1]), t[2]),.6   # coloured plastic keeps its own colour, L nudged only 30 %
    if cls=='car paint':   # held-out Rick #35 (Dec 14): city cars are vivid, lit C IQR 32-88, L 46-94 -> keep the car's own colour,
        return (t[0]*.5+raw['L']*.5, max(raw['C'],t[1]), t[2]),.6   # chroma never below Rick median 32, L pulled halfway
    if cls=='bare metal' and raw['C']>15: return (t[0],raw['C'],t[2]),1.   # brass/copper/gold keep their hue+chroma
    if raw['C']<12 and cls not in ('foliage','tree trunk','raw wood','glass'):
        return (max(t[0]*.5+raw['L']*.5, raw['L']) if raw['L']>t[0] else t[0]*.5+raw['L']*.5, raw['C'], t[2]),.6   # whites stay white (Rick whites L95-99)
    return t,1.
def gains(meas,cls,prev=None,raw=None):
    t,pull=target(cls,raw or meas)
    if t is None: return {}
    g={k:v for k,v in (prev or {'Lgain':1,'Cgain':1,'Dgain':1}).items() if k in ('Lgain','Cgain','Dgain','hue')}
    g['Lgain']*= (Y(t[0])/max(Y(meas['L']),1e-3))**(PULL['L']*pull)
    g['Cgain']*= (max(t[1],2)/max(meas['C'],2))**(PULL['C']*pull)
    g['Dgain']*= (t[2]/max(meas['hf'],.2))**(PULL['hf']*pull)
    g['Lgain']=min(max(g['Lgain'],.3),9.); g['Cgain']=min(max(g['Cgain'],.4),3.2)   # caps raised Dec 15 (dark mahogany/black scans sat at 5/2.6)
    lo,hi=DCAP.get(cls,(.3,1.5)); g['Dgain']=min(max(g['Dgain'],lo),hi)
    g['smooth']=SMOOTH.get(cls,0)
    if cls in HUE and 'hue' in meas:
        dh=(HUE[cls]-meas['hue']+180)%360-180; g['hue']=g.get('hue',0)+.8*dh if prev else .8*dh
        g['hue']=max(-40,min(40,g['hue']))
    g['tgt']=[round(t[0],1),round(t[1],1)]
    return g
def run(aid,rnd):
    rc,dflt,over=SEED[aid]
    pf=f'{W}/params/{aid}.json'; os.makedirs(os.path.dirname(pf),exist_ok=True)
    prev=json.load(open(pf)) if (rnd>0 and os.path.exists(pf)) else {'materials':{}}
    exr=f"{W}/ld/{'raw' if rnd==0 else 'rick'}/{aid}.exr"
    meas=MA.run(exr); params={'rick_class':rc,'materials':{},'metal':{'cls':'bare metal','rough':.3,'Cgain':1.1}}
    for key,v in meas.items():
        mat,side=key.split('|')
        if side!='lit': continue
        cls=over.get(mat,dflt)
        pm=prev['materials'].get(mat,{}) if rnd>0 else {}
        raw0=pm.get('meas_r0') if rnd>0 else v
        g=gains(v,cls,pm if rnd>0 else None,raw0)
        params['materials'][mat]=dict(cls=cls,**{k:(round(x,3) if not isinstance(x,list) else x) for k,x in g.items()})
        if cls=='painted metal' and ((rnd==0 and v['C']>15) or (rnd>0 and prev['materials'].get(mat,{}).get('paint'))): params['materials'][mat]['paint']=1
        params['materials'][mat].update({k:v for k,v in prev['materials'].get(mat,{}).items() if k.startswith('meas_')} if rnd>0 else {})
        params['materials'][mat]['meas_r%d'%rnd]={k:round(v[k],2) for k in ('L','C','hf','Lsd')}
    for mat,cls in over.items():
        params['materials'].setdefault(mat,{'cls':cls})
    # materials not measured (too small) inherit the asset default class with neutral gains
    params['default']={'cls':dflt}
    json.dump(params,open(pf,'w'),indent=1)
    stylise.run(aid,params); return params
if __name__=='__main__':
    print(json.dumps(run(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 0),indent=1))
