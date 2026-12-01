#!/usr/bin/env python3
"""Independent exact point verification and full metric-automorphism orbit census."""
import json
from itertools import product
from math import gcd, lcm
from pathlib import Path
from functools import lru_cache
from census import GF

def run(data):
    mods=data['mods']; N=data['N']; f=GF(data['degree']); assert (f.p,f.g)==(data['poly'],data['gen'])
    f.mul=lru_cache(maxsize=262144)(f.mul); mul=f.mul; pts=list(product(*(range(m) for m in mods))); ix={x:i for i,x in enumerate(pts)}
    add=lambda x,y:tuple((a+b)%n for a,b,n in zip(x,y,mods))
    neg=[ix[tuple(-a%n for a,n in zip(x,mods))] for x in pts]
    summ=[[ix[add(x,y)] for y in pts] for x in pts]; sub=[[summ[x][neg[y]] for y in range(N)] for x in range(N)]
    q=data['q']
    roots=[f.pow(f.g,(f.n-1)//n) for n in mods]
    expected=[]
    for x in pts:
        v=1
        for a,b,n,z in zip(x,data['diag'],mods,roots): v=mul(v,f.pow(z,b*a*a%n))
        expected.append(v)
    assert q==expected
    qi=[f.inv(x) for x in q]
    chi=[[mul(q[summ[x][y]],mul(qi[x],qi[y])) for y in range(N)] for x in range(N)]
    # An endomorphism is determined by images of generators with the appropriate orders.
    possible=[]
    for n in mods:
        possible.append([x for x in pts if all(n*a%m==0 for a,m in zip(x,mods))])
    perms=[]
    for images in product(*possible):
        perm=[]
        for x in pts:
            y=tuple(sum(x[j]*images[j][k] for j in range(len(mods)))%mods[k] for k in range(len(mods)))
            perm.append(ix[y])
        if len(set(perm))==N and all(q[i]==q[perm[i]] for i in range(N)):perms.append(perm)
    sectors={}; all_points={tuple(v) for v in data['points']}
    assert len(all_points)==len(data['points'])
    checks=0
    for v in data['points']:
        assert f.pow(v[0],2)^v[0]^1==0
        assert all(v[summ[i][i]]==f.pow(v[i],4) for i in range(N))
        assert all(mul(v[i],v[neg[i]])==qi[i] for i in range(1,N))
        total=0
        for z in v:total ^=z
        lam=mul(total,f.inv(v[0])); assert f.pow(lam,3)==1
        for x in range(N):
            value=0
            for y in range(N):value^=mul(chi[neg[x]][y],v[y])
            assert value==mul(lam,mul(q[x],v[x]))
        for x in range(N):
            for y in range(N):
                value=total
                for t in range(N):value^=mul(q[t],mul(v[sub[x][t]],mul(v[t],v[sub[y][t]])))
                assert value==mul(chi[x][y],mul(v[x],v[y]));checks+=1
        sectors.setdefault((v[0],lam),set()).add(tuple(v))
    details=[]
    for (e,lam),S in sorted(sectors.items()):
        remaining=set(S); orbs=[]
        while remaining:
            v=min(remaining); orb={tuple(v[i] for i in perm) for perm in perms}
            assert orb<=S
            stabilizer=sum(tuple(v[i] for i in perm)==v for perm in perms)
            assert len(orb)*stabilizer==len(perms)
            orbs.append({'size':len(orb),'stabilizer':stabilizer,'representative':list(v)})
            remaining-=orb
        details.append({'zero':e,'lambda':lam,'orbits':orbs})
    assert all('skipped' not in s for s in data['stats'])
    return {'mods':mods,'diag':data['diag'],'aut_order':len(perms),'labelled_points':len(all_points),
            'isomorphism_classes':sum(len(s['orbits']) for s in details),'independent_pentagon_checks':checks,'sectors':details}

if __name__=='__main__':
    out=[]
    import sys
    names=sys.argv[1:] or ['3x9','29','31','33','35']
    for name in names:
        rows=json.loads((Path(__file__).parent/'certificates'/f'census_{name}.json').read_text())
        for row in rows:
            v=run(row);out.append(v); print(v['mods'],v['diag'],v['aut_order'],v['labelled_points'],v['isomorphism_classes'],flush=True)
    (Path(__file__).parent/'certificates'/('orbits_and_verification_'+'_'.join(names)+'.json')).write_text(json.dumps(out,indent=2)+'\n')
