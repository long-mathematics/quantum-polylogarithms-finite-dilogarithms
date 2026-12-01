#!/usr/bin/env python3
"""Exact metric-automorphism orbits for the newly computed (Z/5)^2 census."""
import json
from itertools import product
from pathlib import Path
from fast_census import GF

def run(path):
    answer=[]
    for data in json.loads(Path(path).read_text()):
        mods=data['mods']; assert mods==[5,5]
        p=5; pts=list(product(range(p),repeat=2)); ix={v:i for i,v in enumerate(pts)}
        q=data['q']; perms=[]
        for a,b,c,d in product(range(p),repeat=4):
            if (a*d-b*c)%p==0: continue
            perm=[ix[((a*x+b*y)%p,(c*x+d*y)%p)] for x,y in pts]
            if all(q[i]==q[perm[i]] for i in range(p*p)): perms.append(perm)
        f=GF(data['degree']); assert f.p==data['poly']
        sectors={}
        for v in data['points']:
            total=0
            for x in v: total ^= x
            lam=f.mul(total,f.inv(v[0]))
            sectors.setdefault((v[0],lam),set()).add(tuple(v))
        details=[]
        for (e,lam),S in sorted(sectors.items()):
            remaining=set(S); orbit_sizes=[]
            while remaining:
                v=next(iter(remaining)); orb={tuple(v[i] for i in a) for a in perms}
                assert orb<=S
                orbit_sizes.append(len(orb));remaining-=orb
            details.append({'zero':e,'lambda':lam,'orbit_sizes':sorted(orbit_sizes),'points':len(S)})
        answer.append({'mods':mods,'diag':data['diag'],'aut_order':len(perms),'sectors':details})
    return answer
if __name__=='__main__':
    import sys
    path=sys.argv[1] if len(sys.argv)>1 else 'certificates/full_census_5x5.json'
    data=run(path)
    print(json.dumps(data,indent=2))
    Path('new_orbit_checks.json').write_text(json.dumps(data,indent=2)+'\n')
