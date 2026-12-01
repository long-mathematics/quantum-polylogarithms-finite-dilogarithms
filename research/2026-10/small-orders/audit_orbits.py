"""Check automorphism transitivity in the computed finite-field census."""
import json
from itertools import product
from math import gcd
from finite_field_census import GF

def get_auts(mods,q):
 n=len(q)
 if len(mods)==1:
  return [[b*x%n for x in range(n)] for b in range(n) if gcd(b,n)==1 and b*b%n==1]
 assert mods==[3,3]
 pts=list(product(range(3),repeat=2));ix={p:i for i,p in enumerate(pts)};perms=[]
 for a,b,c,d in product(range(3),repeat=4):
  if (a*d-b*c)%3==0:continue
  perm=[ix[((a*x+b*y)%3,(c*x+d*y)%3)] for x,y in pts]
  if all(q[i]==q[perm[i]] for i in range(n)):perms.append(perm)
 return perms

def analyze(o):
 f=GF(o['degree']); assert f.p==o['poly']
 A=get_auts(o['mods'],o['q']);P=o['points'];sectors={}
 for v in P:
  val=0
  for x in v:val^=x
  lam=f.mul(val,f.inv(v[0]))
  sectors.setdefault((v[0],lam),set()).add(tuple(v))
 out=[]
 for (e,lam),S in sectors.items():
  remaining=set(S);sizes=[]
  while remaining:
   v=next(iter(remaining));orb={tuple(v[i] for i in a) for a in A}
   assert orb<=S
   sizes.append(len(orb));remaining-=orb
  out.append({'e':e,'lambda':lam,'points':len(S),'aut_orbit_sizes':sizes})
 return {'mods':o['mods'],'diag':o['diag'],'aut_order':len(A),'sectors':out}
if __name__=='__main__':
 files=['census_5_7_9.json','census_3x3.json','census_11_13_15.json','census_17_19_21.json']
 out=[]
 for p in files:
  for o in json.load(open(p)):
   a=analyze(o);out.append(a);print(json.dumps(a))
 json.dump(out,open('orbit_audit.json','w'),indent=2)
