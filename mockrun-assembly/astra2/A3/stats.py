from measure import *
def read(n):return list(csv.DictReader(open(n+'.csv')))
R=read('rick_measure');A=read('ours_measure')
def subset(rows,v):return [a for a in rows if a['view']==v]
def groups(v):
 a=subset(A,v)
 return [subset(R,v)]+[[r for r in a if r['kind']==k] for k in ['monk','shopman']]+[[r for r in a if 'views19' in r['card']]]
def fmt(x):return ('%.3f'%x).rstrip('0').rstrip('.')
def data(g,k):
 return [float(r[k]) if k!='cover' else float(r[k]!='no') for r in g if r[k]!='']
def table(v):
 G=groups(v)
 t=['|Measure|Rick median|p10|p90|n|Monk|Shopman|views19|Verdict M / S / 19|','|---|---:|---:|---:|---:|---:|---:|---:|---|']
 for k in 'ear dx_back dy_down ear_w ear_h shape inked ink_ratio bulge nose chin eye_shift mouth_shift eyes cover'.split():
  cats=k in ['shape','chin']
  vals=[[r[k] for r in g if r[k]!='NA'] if cats else data(g,k) for g in G]
  def stat(a):
   if not a:return '-'
   if cats:return max(set(a),key=a.count)
   return fmt(np.median(a))
  ref=vals[0];q=['-','-']
  if ref and not cats:
   lo,hi=np.percentile(ref,[10,90]);q=[fmt(lo),fmt(hi)]
  def test(a):
   if not a or not ref:return '-'
   if cats:ok=stat(a)==stat(ref)
   elif k in ['ear','nose','cover','inked']:ok=abs(np.mean(a)-np.mean(ref))<=.10
   else:ok=lo<=np.median(a)<=hi
   return 'PASS' if ok else 'DIFF'
  t.append('|'+ '|'.join([k,stat(ref),*q,str(len(ref)),*map(stat,vals[1:]),' / '.join(map(test,vals[1:]))])+'|')
 return '\n'.join(t)
if __name__=='__main__':
 for v in 'QP':print(table(v))
