import json, subprocess, os, glob
O='/root/cc/faces'; rows=json.load(open(O+'/faces.json')); I={x['c']:x for x in json.load(open(O+'/an/clusters.json'))}
SEL={'wince_teeth':0,'deadpan_sweat':4,'laugh_open':25,'cheesy_grin':122,'panic_rings':34,'grimace':41,'startled':57,'shout_teeth':83,
'sad_tilt':85,'angry_teeth':98,'blank_sweat':124,'beam_open':131,'cocky_grin':155,'smug_laugh':165,'snarl':174,'simple_smile':209,
'ouch':245,'sigh_closed':256,'queasy':265,'terrified':274,'innocent':284,'starstruck':309,'eager':310,'oh':308,'beam':66,'snore':42,'yell':177}
V={os.path.basename(v)[:2]:v for v in glob.glob('/mnt/project-files/modern-vista-social/research/rick-style-spec/videos/*.mp4')}
B={}
for name,c in SEL.items():
    r=rows[I[c]['rep']]; vid=r['f'].split('/')[-2]; n=int(os.path.basename(r['f'])[:4]); t=(n-1)/3+1/6
    fr=f'{O}/tr/fr_{vid}_{n}.png'
    if not os.path.exists(fr): subprocess.run(f'ffmpeg -loglevel error -ss {t:.3f} -i {V[vid]} -frames:v 1 {fr}',shell=True)
    import cv2; H,W=cv2.imread(fr).shape[:2]; k=W/540
    s=int(max(r['w'],r['h'])*1.15*k); cx=(r['x']+r['w']/2)*k; cy=(r['y']+r['h']/2)*k
    B[f'{name}_{vid}_{n}']=dict(score=0.95,x=int(cx-s/2),y=int(cy-s/2),side=s,frame=fr,name=name)
    print(name,vid,n,W,H)
json.dump(B,open(O+'/tr/boxes.json','w'),indent=0)
