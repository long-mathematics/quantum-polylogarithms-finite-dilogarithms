#!/usr/bin/env python3
"""Exact N=5 normalization counterexample, in Q[z]/Phi_5(z)."""
import json
import sympy as s
z=s.symbols('z'); cycl=s.cyclotomic_poly(5,z)
root5=1+2*z+2*z**4
e=z+z**4-1
q=[z**((3*x*x)%5) for x in range(5)]
E=[e]+[z**((x*x)%5) for x in range(1,5)]
def red(x):return s.rem(s.expand(x),cycl,z)
checks=[]
for x in range(5):
 for y in range(5):
  chi=z**((x*y)%5)
  residual=root5*(chi*E[x]*E[y]-e)
  residual-=sum(q[t]*E[(x-t)%5]*E[t]*E[(y-t)%5] for t in range(5))
  checks.append(red(residual)==0)
assert all(checks)
assert red(e*e-root5*e-1)==0
out={'all_25_pentagon_residuals_zero':all(checks),'normalization_verified':True,
 'arithmetic_zero_minpoly':'T^2-3*T+1','counterexample_zero_minpoly':'T^2+3*T+1'}
print(json.dumps(out,indent=2))
json.dump(out,open('counterexample_check.json','w'),indent=2)
