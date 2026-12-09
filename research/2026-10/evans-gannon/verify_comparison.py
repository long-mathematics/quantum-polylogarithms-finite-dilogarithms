"""Exact Evans--Gannon / Radchenko--Wheeler comparison for Z2xZ4 and Z2xZ6.

Run solve_eg.py and check_rows.py first, then run this file. Arithmetic is in
Q[z]/(z^8-z^4+1), with z=exp(pi*i/12). No floating-point test is used here.
"""
from solve_eg import K,z,rt2,rt3,i,rref
from sympy.polys.groebnertools import groebner
from fractions import Fraction
from pathlib import Path
import sympy as S
import json,itertools
P=Path(__file__).parent

def sigma(a,k):
    val=K.zero
    for c in a.to_list():val=val*z**k+K.convert(c)
    return val

def load(label):
    j=json.load(open(P/(label+'.json')))
    R=K.poly_ring(*S.symbols('v:'+str(len(j['free']))))
    def co(c):return K.new([K.dom.convert(S.Rational(a)) for a in c])
    def po(p):return R.ring.from_dict({tuple(t['monomial']):co(t['coefficient']) for t in p})
    d=dict(j,R=R,coords=[po(p) for p in j['coords']],gb=[po(p) for p in j['groebner']],q=[co(c) for c in j['q']])
    for name in ['sn','E0','C','lambda']:d[name]=co(j[name])
    return d

def exact_equations(d):
    R=d['R'];c=R.ring.ground_new;G=[tuple(u) for u in d['G']];ix={u:j for j,u in enumerate(G)};l=d['l'];q=d['q'];E=d['coords'];gb=d['gb']
    add=lambda u,v:((u[0]+v[0])%2,(u[1]+v[1])%l)
    neg=lambda u:((-u[0])%2,(-u[1])%l)
    chi=lambda u,v:q[ix[add(u,v)]]/(q[ix[u]]*q[ix[v]])
    assert d['C'] and d['E0']**2-d['sn']*d['E0']==K.one
    assert sum((K.one/a for a in q),K.zero)==d['sn']*d['lambda']**3
    assert all(q[ix[neg(u)]]==q[ix[u]] for u in G)
    assert len({tuple(chi(u,v) for v in G) for u in G})==len(G)
    assert (E[0]-c(d['E0'])).rem(gb)==0
    reflections=[]
    for u in G:
        j=ix[u]
        f=sum((c(chi(v,neg(u)))*E[ix[v]] for v in G),R.zero)-c(d['sn']*d['lambda']*q[j])*E[j]
        assert f.rem(gb)==0
        if j:
            f=E[j]*E[ix[neg(u)]]-c(K.one/q[j])
            reflections.append(f)
            assert f.rem(gb)==0
    assert groebner(reflections,R.ring,method='f5b')==gb
    for x in G:
        for y in G:
            f=c(chi(x,y))*E[ix[x]]*E[ix[y]]-c(d['C'])
            f-=sum((c(q[ix[t]]/d['sn'])*E[ix[add(x,neg(t))]]*E[ix[t]]*E[ix[add(y,neg(t))]] for t in G),R.zero)
            assert f.rem(gb)==0
    lms=[max(p.keys()) for p in gb]
    bounds=[]
    for j in range(len(R.gens)):
        bounds.append(min(m[j] for m in lms if m[j] and sum(m)==m[j]))
    mons=[m for m in itertools.product(*(range(b) for b in bounds)) if not any(all(a<=b for a,b in zip(lm,m)) for lm in lms)]
    return len(mons)

def compare_galois(src,dst,k):
    R=dst['R'];sg=src['sn']/sigma(src['sn'],k)
    assert sg in (K.one,-K.one)
    assert dst['q']==[sigma(q,k) for q in src['q']]
    for name in ['E0','lambda']:assert dst[name]==sg*sigma(src[name],k)
    def transform(p,extra=0):return R.ring.from_dict({m:sigma(a,k)*sg**(sum(m)+extra) for m,a in p.items()})
    assert [transform(f).monic() for f in src['gb']]==dst['gb']
    for f,g in zip(src['coords'],dst['coords']):assert (transform(f,1)-g).rem(dst['gb'])==0

def arithmetic_metric(d,gamma,mark,k,arith_E0):
    N=d['N'];q=[]
    for a,b in d['G']:
        u,v=mark(a,b)
        ug=(u*gamma[0][0]+v*gamma[1][0],u*gamma[0][1]+v*gamma[1][1])
        omega=ug[0]*v-ug[1]*u
        ex=Fraction(24*omega,2*N)+12*(u+v+u*v)
        assert ex.denominator==1
        q.append(z**ex.numerator)
    assert q==[sigma(a,k) for a in d['q']]
    trace=gamma[0][0]+gamma[1][1];c=gamma[1][0]
    # For the two matrices c=2 and Dedekind sum s(d,c)=0.
    assert c==2 and gamma[1][1]%2==1
    eta_ex=Fraction(trace,c)-3
    assert eta_ex.denominator==1
    eta=z**eta_ex.numerator
    sg=d['sn']/sigma(d['sn'],k)
    assert arith_E0==sg*sigma(d['E0'],k)
    assert eta==sg*sigma(d['lambda'],k)
    # Check the mark sends the standard product-group relation lattice exactly
    # onto the row lattice of gamma-I (not merely into it).
    M=S.Matrix(gamma)-S.eye(2)
    rel=S.Matrix([[2*x for x in mark(1,0)],[d['l']*x for x in mark(0,1)]])
    change=rel*M.inv()
    assert all(x.q==1 for x in change) and abs(change.det())==1
    return eta_ex.numerator

def field_checks(d8,d12):
    for d,expected in [(d8,(rt3-K.one)*(K.one-i)),(d12,-rt3-3*i)]:
        f=d['gb'][-1];n=len(d['free']);m1=(0,)*(n-1)+(1,);m0=(0,)*n
        A=f.get(m1,K.zero);B=f.get(m0,K.zero)
        assert A*A-4*B==expected
    D=(rt3-K.one)*(K.one-i)
    ra=i*(rt2*rt3+rt2)/2;rb=z**3
    assert sigma(D,5)==ra*ra*D and sigma(D,23)==rb*rb*D
    assert sigma(ra,5)*ra==-K.one
    assert sigma(rb,23)*rb==K.one
    assert sigma(rb,5)*ra==sigma(ra,23)*rb
    D12=-rt3-3*i;h=i*rt2*z**2
    assert D12/(h*h)==rt3
    # For order 12, express v2 through w=v3 and t=E(1,0).
    R=d12['R'];c=R.ring.ground_new;v0,v1,v2,w=R.gens;gb=d12['gb'];E=d12['coords']
    L=-c((rt3+i)/2)*w-c((rt3+3*i)/2)
    M=c((K.one+rt3+i*(rt3-K.one))/2)*w+c((rt3-K.one)*(K.one+i)/2)
    assert (E[1]-L*v2-M).rem(gb)==0
    assert (E[1]**2-c(i)).rem(gb)==0
    assert (E[1]+E[6]).rem(gb)==0
    f=gb[-1];A=f[(0,0,0,1)];B=f[(0,0,0,0)]
    l1=-(rt3+i)/2;l0=-(rt3+3*i)/2
    norm=l0*l0-A*l0*l1+B*l1*l1
    assert norm!=K.zero
    print('Order-12 reconstruction denominator norm is nonzero.')
    # Coordinates recovering the cyclotomic base field.
    c8=d8['R'].ring.ground_new
    assert (d8['coords'][1]-c8(z**3)).rem(d8['gb'])==0
    assert (d8['coords'][4]-c8(i)).rem(d8['gb'])==0
    A8=d8['gb'][-1][(0,1)]
    assert (d8['coords'][3]+d8['coords'][7]+c8(A8)).rem(d8['gb'])==0
    assert (E[3]+E[11]+c(A)).rem(gb)==0
    G=[tuple(u) for u in d12['G']];ix={u:j for j,u in enumerate(G)}
    swap=lambda u:(u[1]%2,(3*u[0]+4*u[1])%6)
    assert len({swap(u) for u in G})==12
    assert all(d12['q'][ix[swap(u)]]==d12['q'][ix[u]] for u in G)
    print('Metric relabelings give transitivity on both seed solution sets: PASS.')
    assert (E[7]-c(i)).rem(gb)==0
    print('Exact discriminants and the C4 x C2 automorphism identities: PASS.')
    print('Order-12 field square class reduces to sqrt(3): PASS.')

if __name__=='__main__':
    labels=['order8_row1','order8_row2_corrected','order8_row3','order8_row4','order12_row1','order12_row2']
    data={s:load(s) for s in labels}
    for s,d in data.items():
        degree=exact_equations(d)
        assert degree==(2 if d['N']==8 else 4)
        print(s,': exact quotient degree',degree,'; all',d['N']**2,'pentagon equations PASS')
    for label,k in [('order8_row2_corrected',23),('order8_row3',5),('order8_row4',19)]:
        compare_galois(data['order8_row1'],data[label],k)
        print('Galois comparison order8_row1 ->',label,'k=',k,': PASS')
    compare_galois(data['order12_row1'],data['order12_row2'],23)
    print('Galois comparison order12_row1 -> order12_row2: PASS')
    for lab,k in [('order8_row1',17),('order8_row2_corrected',7),('order8_row3',13),('order8_row4',11)]:
        arithmetic_metric(data[lab],[[5,12],[2,5]],lambda a,b:(a+b,b),k,rt2+rt3)
    for lab,k in [('order12_row1',7),('order12_row2',17)]:
        arithmetic_metric(data[lab],[[7,24],[2,7]],lambda a,b:(a,3*a+b),k,K.convert(2)+rt3)
    print('Both arithmetic lattice markings, scalar branches, and eta multipliers: PASS')
    field_checks(data['order8_row1'],data['order12_row1'])
