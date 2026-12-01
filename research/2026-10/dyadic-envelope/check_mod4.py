#!/usr/bin/env python3
"""Independent first Hensel obstruction test, with exact arithmetic modulo 4.
This does not prove that a residual point lifts to a full characteristic-zero QD.
"""
from functools import lru_cache
from itertools import product
import json,sys
from fast_census import GF
class R4:
 def __init__(self,field):
  self.f=field;self.d=field.d;self.low=[i for i in range(self.d) if (field.p>>i)&1]
  self.step=(9*self.d+1).bit_length()
 def lift(self,a):return sum(((a>>i)&1)<<(2*i) for i in range(self.d))
 def residue(self,a):return sum(((a>>(2*i))&1)<<i for i in range(self.d))
 def half(self,a):
  assert self.residue(a)==0
  return sum(((a>>(2*i+1))&1)<<i for i in range(self.d))
 def add(self,a,b):return sum(( ((a>>(2*i))+(b>>(2*i)))&3)<<(2*i) for i in range(self.d))
 def neg(self,a):return sum((-((a>>(2*i))&3)&3)<<(2*i) for i in range(self.d))
 def sub(self,a,b):return self.add(a,self.neg(b))
 @lru_cache(maxsize=500000)
 def mul(self,a,b):
  A=sum(((a>>(2*i))&3)<<(self.step*i) for i in range(self.d));B=sum(((b>>(2*i))&3)<<(self.step*i) for i in range(self.d));C=A*B
  cs=[(C>>(self.step*i))&3 for i in range(2*self.d-1)]
  for j in range(2*self.d-2,self.d-1,-1):
   z=cs[j]
   if z:
    for k in self.low:cs[j-self.d+k]=(cs[j-self.d+k]-z)&3
  return sum(cs[i]<<(2*i) for i in range(self.d))
 def pow(self,a,n):
  b=1
  while n:
   if n&1:b=self.mul(b,a)
   a=self.mul(a,a);n>>=1
  return b
 def root(self,a,m):
  z=self.lift(a);err=self.half(self.sub(self.pow(z,m),1));der=self.f.pow(a,m-1)
  corr=self.f.mul(err,self.f.inv(der))
  z=self.add(z,2*self.lift(corr));assert self.pow(z,m)==1
  return z

def check(o,v):
 mods=o['mods'];ps=list(product(*(range(x) for x in mods)));N=len(ps);ix={x:i for i,x in enumerate(ps)}
 add=[[ix[tuple((a+b)%n for a,b,n in zip(x,y,mods))] for y in ps] for x in ps]
 neg=[ix[tuple(-a%n for a,n in zip(x,mods))] for x in ps];sub=[[add[x][neg[y]] for y in range(N)] for x in range(N)]
 f=GF(o['degree']);assert f.p==o['poly'];R=R4(f);mul=R.mul
 from math import lcm
 m=lcm(*mods);q=[R.root(a,m) for a in o['q']];qi=[R.pow(a,m-1) for a in q]
 chi=[[mul(q[add[i][j]],mul(qi[i],qi[j])) for j in range(N)] for i in range(N)]
 T=[i for i in range(1,N) if i<neg[i]];U=[R.lift(a) for a in v]
 def quartic(U):
  F=[0]*N;F[0]=R.sub(R.sub(mul(U[0],U[0]),U[0]),N%4)
  for u in range(1,N):
   z=0
   for t in T:z=R.add(z,mul(q[t],mul(U[add[u][t]],U[sub[u][t]])))
   expr=R.add(mul(N%4,R.pow(U[u],4)),mul(2*(N%2),mul(mul(U[u],U[u]),z)))
   F[add[u][u]]=R.sub(U[add[u][u]],expr)
  return F
 F=quartic(U);U=[R.add(a,2*R.lift(R.half(b))) for a,b in zip(U,F)]
 assert not any(quartic(U))
 S=0
 for a in U:S=R.add(S,a)
 D=R.neg(mul(N%4,S))
 for x in range(N):
  for y in range(N):
   rhs=D
   for t in range(N):rhs=R.add(rhs,mul(q[t],mul(U[sub[x][t]],mul(U[t],U[sub[y][t]]))))
   residual=R.sub(mul(chi[x][y],mul(U[x],U[y])),rhs)
   if residual:
    return {'lifts_mod4':False,'first_failure':[x,y],'residual':residual}
 return {'lifts_mod4':True}
if __name__=='__main__':
 out=[]
 for p in sys.argv[1:]:
  for o in json.load(open(p)):
   ans=[check(o,v) for v in o['points']]
   x={'mods':o['mods'],'diag':o['diag'],'count':len(ans),'obstructions':ans};out.append(x)
   print(json.dumps({k:v for k,v in x.items() if k!='obstructions'}), 'passed',sum(a['lifts_mod4'] for a in ans),flush=True)
 json.dump(out,open('mod4_obstruction_checks.json','w'),indent=2)
