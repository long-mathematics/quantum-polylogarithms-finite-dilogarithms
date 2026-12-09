import sympy as S
import pickle,time
from sympy.polys.domains import QQ
from pathlib import Path
X=S.Symbol('Z')
K=QQ.alg_field_from_poly(S.Poly(S.cyclotomic_poly(24,X),X),root_index=5,alias='z')
z=K.unit
assert K.ext.evalf().as_real_imag()[0]>S.Rational(9,10)
print('root',K.ext.evalf(),flush=True)
i=z**6
rt2=z**3+z**(-3)
rt3=z**2+z**(-2)

def rref(A):
 A=[r[:] for r in A];piv=[];r=0
 for j in range(len(A[0])-1):
  w=next((k for k in range(r,len(A)) if A[k][j]),None)
  if w is None:continue
  A[r],A[w]=A[w],A[r]
  inv=K.one/A[r][j]; A[r]=[x*inv for x in A[r]]
  for k in range(len(A)):
   if k!=r and A[k][j]:
    u=A[k][j];A[k]=[a-u*b for a,b in zip(A[k],A[r])]
  piv.append(j);r+=1
  if r==len(A):break
 for row in A[r:]:
  if not any(row[:-1]) and row[-1]:raise ValueError('inconsistent')
 return A,piv

def solve(l,m,s1,s2,lam_exp,label):
 t0=time.time();N=2*l;G=[(a,b) for b in range(l) for a in range(2)];idx={u:k for k,u in enumerate(G)}
 add=lambda u,v:((u[0]+v[0])%2,(u[1]+v[1])%l)
 neg=lambda u:((-u[0])%2,(-u[1])%l)
 q=[K.convert(s1**a*s2**b)*z**(-6*a*a-(12//l)*m*b*b) for a,b in G]
 chi=lambda u,v:q[idx[add(u,v)]]/(q[idx[u]]*q[idx[v]])
 lam=z**lam_exp
 sn=2*rt2 if l==4 else 2*rt3
 E0=rt2-rt3 if l==4 else rt3-K.convert(2)
 A=[]
 for u in G:
  A.append([chi(t,neg(u))-(sn*lam*q[j] if j==idx[u] else K.zero) for j,t in enumerate(G)]+[K.zero])
 A.append([K.one]+[K.zero]*(N-1)+[E0])
 A,piv=rref(A);free=[j for j in range(N) if j not in piv];vv=S.symbols('v:'+str(len(free)))
 print(label,'free',[(j,G[j]) for j in free],'sec',time.time()-t0,flush=True)
 R=K.poly_ring(*vv); gens=R.gens
 coords=[None]*N
 for j,v in zip(free,gens):coords[j]=v
 for row,j in zip(A,piv):coords[j]=R.ring.ground_new(row[-1])-sum((R.ring.ground_new(row[k])*coords[k] for k in free),R.zero)
 pol=[]
 for u in G[1:]:
  pp=coords[idx[u]]*coords[idx[neg(u)]]-R.ring.ground_new(K.one/q[idx[u]])
  if pp:pol.append(pp)
 from sympy.polys.groebnertools import groebner
 gb=groebner(pol,R.ring,method="f5b")
 print('GROEBNER',label,'len',len(gb),'sec',time.time()-t0,flush=True)
 for f in gb:print(str(f),flush=True)
 # Reduce full pentagon, C=-lambda E0
 C=-lam*E0
 def rem(poly):return poly.rem(gb)
 failures=[]
 for x in G:
  for y in G:
   pp=R.ring.ground_new(chi(x,y))*coords[idx[x]]*coords[idx[y]]-R.ring.ground_new(C)
   pp-=sum((R.ring.ground_new(q[idx[t]]/sn)*coords[idx[add(x,neg(t))]]*coords[idx[t]]*coords[idx[add(y,neg(t))]] for t in G),R.zero)
   rr=rem(pp)
   if rr!=0:failures.append((x,y,rr))
 print('pentagon failures',len(failures),'sec',time.time()-t0,flush=True)
 out={'l':l,'m':m,'s1':s1,'s2':s2,'lam_exp':lam_exp,'G':G,'q':q,'N':N,'sn':sn,'E0':E0,'C':C,'lambda':lam,'R':R,'coords':coords,'free':free,'vv':vv,'gb':gb,'failures':failures}
 import json
 def ser(c):return [str(v) for v in c.to_list()]
 def pser(p):return [{'monomial':list(mon),'coefficient':ser(co)} for mon,co in p.items()]
 jdata={key:out[key] for key in ['l','m','s1','s2','lam_exp','G','N','free']}
 jdata.update({key:ser(out[key]) for key in ['sn','E0','C','lambda']})
 jdata.update({'q':[ser(c) for c in q],'coords':[pser(c) for c in coords],'groebner':[pser(c) for c in gb],'pentagon_failures':len(failures)})
 with open(Path(__file__).parent/(label+'.json'),'w') as f:json.dump(jdata,f,indent=2)
 return out
if __name__=='__main__':
 import sys
 if len(sys.argv)==1 or sys.argv[1]=='8':solve(4,1,1,1,10,'order8_row1')
 if len(sys.argv)==1 or sys.argv[1]=='12':solve(6,-1,1,1,16,'order12_row1')
