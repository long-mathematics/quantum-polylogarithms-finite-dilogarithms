#!/usr/bin/env python3
"""Exact reduced-ideal cycles for the fundamental discriminants in the note.
Each cycle is an ordinary ideal class; an explicit prime congruent to 3 mod 4
in the discriminant excludes norm-minus-one units and gives h^+=2h.
"""
from math import isqrt,gcd
from pathlib import Path
import sympy as sp
import json

def cycles(D):
    assert D%4==1 and all(e==1 for e in sp.factorint(D).values())
    S=isqrt(D); reduced=set()
    for a in range(1,S+1):
        for b in range(1,S+1):
            if (b*b-D)%(4*a):continue
            c=(b*b-D)//(4*a)
            if gcd(gcd(a,b),c)==1 and (2*a+b)**2>D and (2*a-b)**2<D: reduced.add((a,b))
    remaining=set(reduced);out=[]
    while remaining:
        start=min(remaining); t=start; orb=[]
        while t not in orb:
            assert t in remaining
            remaining.remove(t);orb.append(t);a,b=t
            k=(b+S)//(2*a); bn=2*a*k-b
            t=((D-bn*bn)//(4*a),bn)
        assert t==start
        out.append(orb)
    bad=next(p for p in sp.factorint(D) if p%4==3)
    assert all(len(orb)%2==0 for orb in out)
    return {'discriminant':D,'ordinary_class_number':len(out),'narrow_class_number':2*len(out),
            'norm_minus_one_obstruction_prime':bad,'cycles':out,'reduced_ideals':len(reduced)}

if __name__=='__main__':
    out=[cycles(D) for D in [93,957,1085,1221,1365]]
    (Path(__file__).parent/'certificates'/'class_number_cycles.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
