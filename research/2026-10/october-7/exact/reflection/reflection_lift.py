import sys,json

class GF:
 def __init__(self,d):
  assert d==8
  self.d=d;self.n=256;self.p=0x11b;self.g=3
  assert all(self.pow(a,255)==1 for a in range(1,256))
  assert all(self.pow(3,255//p)!=1 for p in (3,5,17))
  self.w=self.pow(3,85)
 def mul(self,a,b):
  c=0
  while b:
   if b&1:c^=a
   a<<=1;b>>=1
   if a&256:a^=self.p
  return c
 def pow(self,a,n):
  b=1
  while n:
   if n&1:b=self.mul(b,a)
   a=self.mul(a,a);n>>=1
  return b
 def inv(self,a):
  assert a
  return self.pow(a,254)

class Ring:
 def __init__(self,d,p,K):
  self.d=d;self.p=p;self.K=K;self.mod=1<<K
  self.zero=(0,)*d;self.one=(1,)+(0,)*(d-1)
 def integer(self,a):return (a%self.mod,)+(0,)*(self.d-1)
 def binary(self,a):return tuple((a>>i)&1 for i in range(self.d))
 def res(self,a):return sum((c&1)<<i for i,c in enumerate(a))
 def add(self,a,b):return tuple((x+y)%self.mod for x,y in zip(a,b))
 def neg(self,a):return tuple(-x%self.mod for x in a)
 def sub(self,a,b):return self.add(a,self.neg(b))
 def scale(self,a,s):return tuple(x*s%self.mod for x in a)
 def mul(self,a,b):
  v=[0]*(2*self.d-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):v[i+j]+=x*y
  for i in range(2*self.d-2,self.d-1,-1):
   x=v[i]
   for j in range(self.d):
    if (self.p>>j)&1:v[i-self.d+j]-=x
  return tuple(x%self.mod for x in v[:self.d])
 def pow(self,a,n):
  b=self.one
  while n:
   if n&1:b=self.mul(b,a)
   a=self.mul(a,a);n>>=1
  return b
 def inv(self,a):return self.pow(a,((1<<self.d)-1)*(1<<(self.K-1))-1)
 def teich(self,a):return self.pow(self.binary(a),1<<(self.d*self.K))

def test(N=5,prec=4):
 # This direct experiment uses N=5, with one doubling orbit and self-reflection.
 assert N==5
 f=GF(8);O=Ring(8,f.p,prec);qbar=f.pow(f.g,51)
 qb=[f.pow(qbar,u*u) for u in range(N)]
 q=[O.teich(a) for a in qb]
 for a in q:assert O.pow(a,5)==O.one
 root=f.pow(f.g,15)
 invN=O.integer(pow(N,-1,O.mod));twoN=2*N
 out=[]
 def equations(x):
  fs=[O.sub(O.sub(O.mul(x[0],x[0]),x[0]),invN)]+[None]*(N-1)
  for u in range(1,N):
   Su=O.zero
   for t in range(N):Su=O.add(Su,O.mul(q[t],O.mul(x[(u+t)%N],x[(u-t)%N])))
   fs[u]=O.sub(x[2*u%N],O.scale(O.mul(O.mul(x[u],x[u]),Su),N))
  return fs
 for e in [f.w,f.w^1]:
  for h in range(17):
   z=f.pow(root,h);v=[0]*N;u=1;a=z
   for i in range(4):v[u]=a;u=2*u%N;a=f.pow(a,4)
   xb=[e]+[f.mul(v[u],f.inv(f.pow(qb[u],128))) for u in range(1,N)]
   assert all(f.mul(qb[u],f.mul(xb[u],xb[-u%N]))==1 for u in range(1,N))
   x=[O.binary(a) for a in xb]
   for s in range(1,prec):
    fs=equations(x);new=list(x)
    for u,Fu in enumerate(fs):
     assert all(c%(1<<s)==0 for c in Fu)
     delta=tuple((c>>s)&1 for c in Fu)
     ind=2*u%N
     new[ind]=O.sub(new[ind],O.scale(delta,1<<s))
    x=new
   assert all(Fu==O.zero for Fu in equations(x))
   errors=[O.sub(O.scale(O.mul(q[u],O.mul(x[u],x[-u%N])),N),O.one) for u in range(1,N)]
   first=min([min(prec,(c&-c).bit_length()-1) for E in errors for c in E if c]+[prec])
   out.append(dict(e=e,h=h,reflection_valuation=first,xbar=xb,lift=[list(a) for a in x],errors=[list(a) for a in errors]))
 print(json.dumps(dict(N=N,precision=prec,field_polynomial=f.p,field_generator=f.g,qbar=qb,q_lifts=q,statistics={str(s):sum(r['reflection_valuation']==s for r in out) for s in range(1,prec+1)},example=next((r for r in out if r['reflection_valuation']<prec),None)),indent=2))

if __name__=='__main__':test(prec=int(sys.argv[1]) if len(sys.argv)>1 else 4)
