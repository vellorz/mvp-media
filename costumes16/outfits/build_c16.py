import json
def rib(us,col,w=0.008): return [{'line':[[u,0.0],[u,1.0]],'w':w,'col':col,'ink':False} for u in us]
O={}
cat=[{'poly':[[0.34,0],[0.66,0],[0.5,0.32]],'fill':[232,230,236]}]
cat+=[{'line':[[0.05,v],[0.95,v]],'w':0.012,'col':[36,118,110],'ink':False} for v in (0.40,0.49,0.58,0.68,0.77,0.86,0.95)]
for v in (0.38,0.54,0.70,0.86):
    cat+=[{'dot':[0.5,v],'r':0.045,'fill':[232,224,196],'ink':3},{'dot':[0.5,v],'r':0.016,'fill':[40,30,35],'ink':1}]
O['cateye']={'src':'#06 t63.0 FRONT close (fishwife): teal ribbed cardigan, light V, 4 cream buttons with dark centres','base':[56,154,141],'details':cat}
O['greyglasses']={'src':'#06 t63.0/t64.5 near-front, defocused background - INFERRED: light-blue knit cardigan, vertical ribs, placket + 2 buttons kept','base':[140,170,215],
 'details':rib((0.12,0.24,0.36,0.64,0.76,0.88),[122,150,196])+[{'line':[[0.5,0.0],[0.5,1.0]],'w':0.012,'col':[60,100,160],'ink':False},{'dot':[0.5,0.3],'r':0.025,'fill':[235,235,240],'ink':3},{'dot':[0.5,0.55],'r':0.025,'fill':[235,235,240],'ink':3}]}
O['lavkid']={'src':'#06 t63.0 near-front, defocused background - INFERRED: lavender knit dress, faint vertical ribs','base':[196,168,210],'details':rib((0.15,0.29,0.43,0.57,0.71,0.85),[180,152,196])}
O['bunmum']={'src':'#13 t52.8 FRONT (family shot) + t30.0: plain pink dress, no details (current entry confirmed, base re-sampled)','base':[254,161,174],'details':[]}
O['pigtails']={'src':'#13 t52.8 FRONT, torso mostly behind SOLD sign - INFERRED: plain yellow dress','base':[244,196,35],'details':[]}
O['blondbun']={'src':'#09 t9.4/t60.4 side + cut-off, no front view found - INFERRED: plain teal-green top','base':[71,144,132],'details':[]}
hb=[{'line':[[0.0,0.73],[1.0,0.69]],'w':0.09,'col':[34,138,128],'ink':False},
    {'line':[[0.5,0.0],[0.5,1.0]],'w':0.012,'col':[25,105,100],'ink':False},
    {'line':[[0.24,0.0],[0.33,0.40]],'w':0.008,'col':[190,195,205],'ink':False},
    {'line':[[0.42,0.0],[0.33,0.40]],'w':0.008,'col':[190,195,205],'ink':False},
    {'dot':[0.33,0.45],'r':0.07,'fill':[225,228,235],'ink':5},{'dot':[0.33,0.45],'r':0.025,'fill':[40,40,50],'ink':1},
    {'poly':[[0.36,0.72],[0.25,0.64],[0.20,0.72],[0.25,0.80]],'fill':[240,200,50],'ink':6},
    {'poly':[[0.36,0.72],[0.47,0.64],[0.52,0.72],[0.47,0.80]],'fill':[240,200,50],'ink':6},
    {'dot':[0.36,0.72],'r':0.022,'fill':[40,30,35],'ink':2}]
O['headband']={'src':'#05 t52.2 FRONT close (lower torso; gold figure-8 bow on darker teal band) + t5.2 near-front full torso (pendant on cord, placket)','base':[45,163,150],'details':hb}
O['glassesguy']={'src':'#13 t48.6 near-front + t52.8 FRONT (colour): plain teal top, white collar button, short placket','base':[48,179,161],
 'details':[{'line':[[0.5,0.0],[0.5,0.09]],'w':0.012,'col':[36,40,44],'ink':False},{'dot':[0.5,0.12],'r':0.035,'fill':[250,250,250],'ink':4}]}
json.dump(O,open('outfits_c16.json','w'),indent=1); print(len(O))
