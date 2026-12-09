#!/usr/bin/env python3
"""Enumerate reduced primitive real quadratic irrational cycles.
For the fundamental discriminants used here, the cycles count ordinary
ideal classes. The output is an exact reduced-ideal certificate.
"""
from math import isqrt,gcd
import json
out=[]
for D in [77,165,221,357,437]:
 R=[];S=isqrt(D)
 for a in range(1,S+1):
  for b in range(1,S+1):
   if (b*b-D)%(4*a):continue
   c=(b*b-D)//(4*a)
   if gcd(gcd(a,b),c)==1 and (2*a+b)**2>D and (2*a-b)**2<D:R.append((a,b))
 rem=set(R);cycles=[]
 while rem:
  t=min(rem);cyc=[]
  while t not in cyc:
   assert t in rem
   rem.remove(t);cyc.append(t);a,b=t;k=(b+S)//(2*a);bn=2*a*k-b
   t=((D-bn*bn)//(4*a),bn)
  assert t==cyc[0]
  cycles.append(cyc)
 out.append({'D':D,'ordinary_class_number':len(cycles),'cycles':cycles})
print(json.dumps(out,indent=2));json.dump(out,open('reduced_ideal_cycles.json','w'),indent=2)
