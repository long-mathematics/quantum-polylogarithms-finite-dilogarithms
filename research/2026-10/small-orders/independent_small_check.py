"""Independent exhaustive check: multiplicative doubling-orbit enumeration.
Unlike the main census, this does not use any binary linear system.
"""
from itertools import product
from math import lcm
import json
from finite_field_census import GF

def brute(o):
 f=GF(o['degree']);assert f.p==o['poly'];mods=o['mods'];q=o['q'];N=o['N'];mul=f.mul
 pts=list(product(*(range(m) for m in mods)));ix={x:i for i,x in enumerate(pts)}
 add=[[ix[tuple((a+b)%n for a,b,n in zip(x,y,mods))] for y in pts] for x in pts]
 neg=[ix[tuple(-a%n for a,n in zip(x,mods))] for x in pts];dbl=[add[i][i] for i in range(N)]
 sub=[[add[x][neg[y]] for y in range(N)] for x in range(N)]
 qi=[f.inv(x) for x in q];chi=[[mul(q[add[x][y]],mul(qi[x],qi[y])) for y in range(N)] for x in range(N)]
 seen={0};blocks=[]
 for u in range(1,N):
  if u in seen:continue
  cyc=[];v=u
  while v not in cyc:cyc.append(v);v=dbl[v]
  seen.update(cyc);seen.update(neg[v] for v in cyc);vals=[]
  for a in range(1,f.n):
   if f.pow(a,4**len(cyc))!=a:continue
   arr=[None]*N;b=a;okay=True
   for v in cyc:
    if arr[v] is not None and arr[v]!=b:okay=False;break
    arr[v]=b;c=mul(qi[v],f.inv(b))
    if arr[neg[v]] is not None and arr[neg[v]]!=c:okay=False;break
    arr[neg[v]]=c;b=f.pow(b,4)
   if okay:vals.append(arr)
  blocks.append(vals)
 out=set();tested=0
 for e in (f.w,f.w^1):
  for blocks_here in product(*blocks):
   v=[0]*N;v[0]=e
   for arr in blocks_here:
    for i,a in enumerate(arr):
     if a is not None:v[i]=a
   tested+=1;C=0
   for a in v:C^=a
   lam=mul(C,f.inv(e))
   if f.pow(lam,3)!=1:continue
   okay=True
   for x in range(N):
    a=0
    for y in range(N):a^=mul(v[y],chi[neg[x]][y])
    if a!=mul(lam,mul(q[x],v[x])):okay=False;break
   if not okay:continue
   for x in range(N):
    if not okay:break
    for y in range(N):
     a=C
     for t in range(N):a^=mul(q[t],mul(v[sub[x][t]],mul(v[t],v[sub[y][t]])))
     if a!=mul(chi[x][y],mul(v[x],v[y])):okay=False;break
   if okay:out.add(tuple(v))
 assert out=={tuple(v) for v in o['points']}
 return {'mods':mods,'diag':o['diag'],'tested':tested,'points':len(out),'exact_match':True}
if __name__=='__main__':
 R=[]
 for path in ['census_5_7_9.json','census_3x3.json']:
  for o in json.load(open(path)):
   a=brute(o);R.append(a);print(a,flush=True)
 json.dump(R,open('independent_checks.json','w'),indent=2)
