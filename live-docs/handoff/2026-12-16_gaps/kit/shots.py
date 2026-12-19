import sys,subprocess,re,numpy as np,json
def cuts(v,th=0.30):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-vf',f"scale=270:480,select='gt(scene,{th})',showinfo",'-an','-f','null','-'],capture_output=True,text=True).stderr
    t=[float(x) for x in re.findall(r'pts_time:([\d.]+)',o)]
    d=float(subprocess.run(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
    return t,d
out={}
for v in sys.argv[1:]:
    t,d=cuts(v); b=[0]+t+[d]; L=np.diff(b); L=L[L>0.1]
    out[v.split('/')[-1]]=dict(dur=round(d,1),shots=len(L),per10s=round(len(t)/d*10,2),p10=round(np.percentile(L,10),2),med=round(np.median(L),2),p90=round(np.percentile(L,90),2),cuts=[round(x,2) for x in t])
    r=out[v.split('/')[-1]]; print(f"{v.split('/')[-1][:40]:40s} dur {r['dur']} shots {r['shots']} cuts/10s {r['per10s']} len p10/med/p90 {r['p10']}/{r['med']}/{r['p90']}")
json.dump(out,open('shots_out.json','w'))
