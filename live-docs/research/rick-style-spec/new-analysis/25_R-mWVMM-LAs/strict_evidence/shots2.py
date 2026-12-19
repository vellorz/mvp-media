import csv,sys,json
R='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis/'
NF={'21_e9NoHjAXYIY':1867,'23_TRUkQ1wbV2E':1832,'25_R-mWVMM-LAs':1772,'24_aD73kaL_PtY':1783,'22_i4hYq1oSXTg':2005}
def shots(v):
    J=[r for r in csv.DictReader(open(R+v+'/joins.verified.csv'))]
    out=[];s=1
    for j in J:
        a=int(j['start_frame']);l=int(j['len_f'])
        out.append([s,a-1]); s=a+l
    out.append([s,NF[v]])
    return out
if __name__=='__main__':
    for v in sys.argv[1:]:
        sh=shots(v); print(v,len(sh),[(i+1,a,b,(a+b)//2) for i,(a,b) in enumerate(sh)])
