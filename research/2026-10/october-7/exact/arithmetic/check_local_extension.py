"""Small exact checks for the nonmaximal-order metric normalizer formula."""
from math import gcd
import json
from pathlib import Path

def check(p, n, h, u):
    lo, hi = p**n, p**(n+h)
    count = 0
    for r in range(hi):
        if r % p == 0:
            continue
        for t in range(lo):
            lam = (r*r-u*p**h*t*t) % hi
            for s in range(lo):
                for v in range(lo):
                    if v % p == 0:
                        continue
                    if (r*s-u*t*v) % lo:
                        continue
                    if (p**h*s*s-u*v*v+u*lam) % lo:
                        continue
                    assert ((v-r) % lo == 0 and (s-u*t) % lo == 0) or (
                        (v+r) % lo == 0 and (s+u*t) % lo == 0)
                    count += 1
    expected = 2*(hi-hi//p)*lo
    assert count == expected
    return dict(p=p,n=n,h=h,u=u,similarities=count,expected=expected)

def metric_example():
    N=77
    rows=[]
    for c in (1,9):
        B=9//c
        A=35
        gamma=((A+B*c,B*c*c*19),(B,A))
        assert gamma[0][0]*gamma[1][1]-gamma[0][1]*gamma[1][0]==1
        assert gamma[0][0]+gamma[1][1]==N+2
        # e1 has exact order N: its coefficient in the inverse of gamma-I
        # has a numerator prime to N. B is itself prime to N.
        assert gcd(B,N)==1
        qexp=((N-gamma[0][1])//2)%N
        rows.append(dict(c=c,gamma=gamma,q_exponent=qexp))
    assert rows[1]['q_exponent']==9*rows[0]['q_exponent']%N
    return dict(N=N,orders=rows,isometry_multiplier=3)

out=dict(local_checks=[check(*args) for args in (
    (3,1,2,1),(3,1,2,2),(3,1,3,1),(3,1,3,2),
    (3,2,2,1),(3,2,2,2),(5,1,2,1),(5,1,2,2))],
    same_metric_different_orders=metric_example())
path=Path(__file__).with_name('local_extension_checks.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
