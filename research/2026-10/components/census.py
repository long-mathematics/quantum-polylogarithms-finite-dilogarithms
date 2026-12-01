#!/usr/bin/env python3
"""Exact finite-field census; does not assert characteristic-zero lifting."""
from itertools import product
from math import lcm, gcd
import sympy as sp
import json,time,sys
from pathlib import Path
class GF:
 def __init__(self,d):
  from sympy.polys.galoistools import gf_irreducible_p
  from sympy.polys.domains import ZZ
  self.d=d; self.n=1<<d
  for t in range(3,self.n,2):
   p=self.n|t
   if gf_irreducible_p([(p>>j)&1 for j in range(d,-1,-1)],2,ZZ): self.p=p;break
  fs=list(sp.factorint(self.n-1))
  for a in range(2,self.n):
   if all(self.pow(a,(self.n-1)//p)!=1 for p in fs):self.g=a;break
  self.w=self.pow(self.g,(self.n-1)//3)
 def mul(self,a,b):
  c=0
  while b:
   if b&1:c^=a
   a<<=1;b>>=1
   if a&self.n:a^=self.p
  return c
 def pow(self,a,n):
  b=1
  while n:
   if n&1:b=self.mul(b,a)
   a=self.mul(a,a);n>>=1
  return b
 def inv(self,a):
  assert a
  return self.pow(a,self.n-2)
def ord2(m):
 r=1;v=2%m
 while v!=1:r+=1;v=v*2%m
 return r
def solve(cols,target):
 piv={};ker=[]
 for j,v in enumerate(cols):
  c=1<<j
  while v:
   p=v.bit_length()-1
   if p not in piv:piv[p]=(v,c);break
   a,b=piv[p];v^=a;c^=b
  if not v:ker.append(c)
 ans=0;v=target
 while v:
  p=v.bit_length()-1
  if p not in piv:return None,ker
  a,b=piv[p];v^=a;ans^=b
 return ans,ker
def lin(mask,B):
 v=[0]*len(B[0])
 while mask:
  b=mask&-mask;mask^=b
  v=[a^c for a,c in zip(v,B[b.bit_length()-1])]
 return v
def census(mods,diag,cap=1<<28):
 start=time.time();pts=list(product(*(range(m) for m in mods)));ix={p:i for i,p in enumerate(pts)}
 N=len(pts);m=lcm(*mods);r=ord2(m)
 if N<5 or N%2==0 or 2*r>=63:raise ValueError("This executable requires odd N>=5 and finite-field degree below 63")
 f=GF(2*r);mul=f.mul
 add=[[ix[tuple((a+b)%n for a,b,n in zip(x,y,mods))] for y in pts] for x in pts]
 neg=[ix[tuple(-a%n for a,n in zip(x,mods))] for x in pts];sub=[[add[x][neg[y]] for y in range(N)] for x in range(N)]
 dbl=[add[i][i] for i in range(N)];roots=[f.pow(f.g,(f.n-1)//n) for n in mods];q=[]
 for x in pts:
  a=1
  for t,b,n,z in zip(x,diag,mods,roots):a=mul(a,f.pow(z,b*t*t%n))
  q.append(a)
 qi=[f.inv(a) for a in q];chi=[[mul(q[add[i][j]],mul(qi[i],qi[j])) for j in range(N)] for i in range(N)]
 ft=[chi[neg[i]] for i in range(N)];B=[];seen=set()
 for i in range(N):
  if i in seen:continue
  cyc=[];j=i
  while j not in seen:seen.add(j);cyc.append(j);j=dbl[j]
  ell=len(cyc);t=f.pow(f.g,(f.n-1)//((1<<(2*ell))-1))
  for h in range(ell):
   for sc in (1,f.w):
    v=[0]*N;a=mul(sc,f.pow(t,h))
    for j in cyc:v[j]=a;a=f.pow(a,4)
    assert a==v[i]
    B.append(v)
 assert len(B)==2*N
 def enc(v):
  a=0
  for x in reversed(v):a=(a<<f.d)|x
  return a
 def four(v):
  out=[]
  for row in ft:
   a=0
   for b,c in zip(row,v):a^=mul(b,c)
   out.append(a)
  return out
 FB=[four(b) for b in B];stats=[];sols=[]
 for lam in (1,f.w,f.w^1):
  cols=[enc([a^mul(lam,mul(qx,bx)) for a,qx,bx in zip(fb,q,b)]+[b[0]]) for b,fb in zip(B,FB)]
  for e in (f.w,f.w^1):
   seed,ker=solve(cols,e<<(f.d*N))
   if seed is None:stats.append([lam,e,0,0,0]);continue
   num=1<<len(ker)
   if num>cap:stats.append([lam,e,num,'skipped','skipped']);continue
   import subprocess
   v=lin(seed,B);kb=[lin(k,B) for k in ker]
   rows=[[N,f.d,f.p,f.g,lam,e,len(ker)]]+[q,qi,neg]+sub+chi+[v]+kb
   raw="\n".join(" ".join(map(str,row)) for row in rows)
   res=subprocess.run([str(Path(__file__).resolve().with_name('census_engine'))],input=raw,text=True,capture_output=True,check=True)
   data=json.loads(res.stdout);nr=data['reflection'];ns=data['count'];sols.extend(data['points'])
   stats.append([lam,e,num,nr,ns])
 return {'mods':mods,'diag':diag,'N':N,'r':r,'degree':f.d,'poly':f.p,'gen':f.g,'w':f.w,'q':q,'stats':stats,'points':sols,'seconds':time.time()-start}
if __name__=='__main__':
 results=[]
 for arg in sys.argv[1:]:
  n=int(arg);units=[a for a in range(1,n) if gcd(a,n)==1];sq={a*a%n for a in units};seen=set()
  for a in units:
   if a in seen:continue
   seen.update(a*b%n for b in sq)
   out=census([n],[a]);results.append(out);print(json.dumps({k:v for k,v in out.items() if k!='points'}),flush=True)
 with open('census_'+'_'.join(sys.argv[1:])+'.json','w') as h:json.dump(results,h,indent=2)
