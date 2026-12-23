import json,os,sys
k=sys.argv[1]; F='/mnt/project-files/mock-run-2026-12-22/farm/'; q=json.load(open(F+'queue.json')); D='/home/user/join/f%s'%k; os.makedirs(D,exist_ok=True); [os.remove(D+'/'+x) for x in os.listdir(D)]
src={}; L={}
for c in sorted((c for c in q['chunks'] if c['out'][-1]==k),key=lambda c:c['out']):
    for f in c['frames']: src[f]=c['out']; L.setdefault(f,[]).append(c['out'])
miss=[]
if os.environ.get('FALL'):
    for f in src: src[f]=next((o for o in L[f][::-1] if os.path.exists(F+f'frames/{o}/f{f:05d}.png')),src[f])
for f,o in src.items():
    p=F+f'frames/{o}/f{f:05d}.png'; os.symlink(p,D+f'/f{f:05d}.png') if os.path.exists(p) else miss.append(f)
print(k,len(src),'missing',len(miss),miss[:3])
