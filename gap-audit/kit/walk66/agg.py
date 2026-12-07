import re,collections,statistics as st
G=collections.defaultdict(list)
for l in open('/root/g61/walk/batch2.log'):
    if '|' not in l: continue
    typ=l.split('|')[0].strip()
    m=re.search(r'good (\d+) .*bob p2p ([\d.]+) HW .*period (\d+) f \(ac ([\d.]+)\).*squash q min ([\d.]+) max ([\d.]+) std ([\d.]+)',l)
    if not m or int(m.group(1))<15: continue
    G[typ].append(tuple(float(x) for x in m.groups()))
print(f"{'type':28s} n  bobp2p(HW) med  period(f,ac>.6) med  squash std med")
for t,v in sorted(G.items(),key=lambda x:-len(x[1])):
    per=[x[2] for x in v if x[3]>0.6 and x[2]>4]
    print(f"{t:28s} {len(v):2d}  {st.median(x[1] for x in v):.3f}  [{min(x[1] for x in v):.2f}-{max(x[1] for x in v):.2f}]  {st.median(per) if per else '-':>5}  ({len(per)})  {st.median(x[6] for x in v):.3f}")
