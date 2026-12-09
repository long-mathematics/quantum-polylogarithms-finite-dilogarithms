#!/usr/bin/env python3
"""Exact exhaustive regressions for the local norm-form similarity lemma.
The general proof is in component_classification.tex; these checks are not its substitute.
"""
from itertools import product
from pathlib import Path
import json

def unramified(p,a,u):
    n=p**a; got=set(); predicted=set()
    for r,s,t,v in product(range(n),repeat=4):
        lam=(r*r-u*t*t)%n
        if lam%p==0:continue
        if (s*s-u*v*v+u*lam)%n or (r*s-u*t*v)%n:continue
        got.add((r,s,t,v))
    for r,t in product(range(n),repeat=2):
        if (r*r-u*t*t)%p==0:continue
        predicted.add((r,u*t%n,t,r))
        predicted.add((r,-u*t%n,t,-r%n))
    assert got==predicted
    return {'type':'unramified','p':p,'a':a,'pi_squared':u,'similitudes':len(got),'exact_match':True}

def ramified(p,a,u):
    n=p**a; nx=p*n; got=set();predicted=set()
    for r in range(nx):
        if r%p==0:continue
        for s,t,v in product(range(n),repeat=3):
            lam=(r*r-u*p*t*t)%nx
            if (r*s-u*t*v)%n or (p*s*s-u*v*v+u*lam)%n:continue
            got.add((r,s,t,v))
    for r in range(nx):
        if r%p==0:continue
        for t in range(n):
            predicted.add((r,u*t%n,t,r%n))
            predicted.add((r,-u*t%n,t,-r%n))
    assert got==predicted
    return {'type':'ramified','p':p,'a':a,'pi_squared':u*p,'similitudes':len(got),'exact_match':True}

if __name__=='__main__':
    out=[]
    for args in [(3,1,1),(3,1,2),(5,1,1),(5,1,2),(3,2,1),(3,2,2),(5,2,1),(5,2,2)]:out.append(unramified(*args))
    for args in [(3,0,1),(3,1,1),(3,1,2),(3,2,1),(3,2,2),(5,1,1),(5,1,2),(7,1,1)]:out.append(ramified(*args))
    p=Path(__file__).parent/'certificates'/'local_normalizer_checks.json';p.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
