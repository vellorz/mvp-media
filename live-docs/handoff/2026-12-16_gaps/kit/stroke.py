import sys,subprocess,numpy as np
def frame(p,t):
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',p,'-frames:v','1','-vf','scale=1080:1920','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(o,np.uint8).reshape(1920,1080)
def runs(g):
    b=g[1250:1450]  # caption band ~0.65-0.75 H
    out=[]
    for row in b:
        w=row>215; d=row<60
        i=0;n=len(row)
        while i<n-1:
            if w[i] and d[i+1]:
                j=i+1
                while j<n and d[j]: j+=1
                if j<n and not w[j] and row[j]>90 and j-i-1<30: out.append(j-i-1)  # dark run bounded by non-dark, non-white bg
                i=j
            else: i+=1
    return out
p=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]
allr=[]
for t in ts: allr+=runs(frame(p,t))
a=np.array(allr); print(p.split('/')[-1][:18], 'n',len(a),'median %.1f px@1080  p25 %.1f p75 %.1f  -> %.4f W'%(np.median(a),np.percentile(a,25),np.percentile(a,75),np.median(a)/1080))
