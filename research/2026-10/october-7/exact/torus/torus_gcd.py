#!/usr/bin/env python3
"""Exact residual pentagon dimensions through a one-variable tame torus.

No third-party dependencies. This computes characteristic-two solution counts,
not characteristic-zero lifting or arithmetic completeness.
"""
from math import gcd, lcm
from pathlib import Path
import json
import sys
import time


def prime_factors(n):
    out = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def bit_rem(a, b):
    while a and a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def bit_gcd(a, b):
    while b:
        a, b = b, bit_rem(a, b)
    return a


def bit_mul_mod(a, b, p):
    top = 1 << (p.bit_length() - 1)
    c = 0
    while b:
        if b & 1:
            c ^= a
        b >>= 1
        a <<= 1
        if a & top:
            a ^= p
    return c


def irreducible(p, d):
    x = 2
    tests = {d // r for r in prime_factors(d)}
    for j in range(1, d+1):
        x = bit_mul_mod(x, x, p)
        if j in tests and bit_gcd(x ^ 2, p) != 1:
            return False
    return x == 2


class GF:
    def __init__(self, d):
        assert d >= 2
        self.d = d
        self.n = 1 << d
        for low in range(3, self.n, 2):
            if irreducible(self.n | low, d):
                self.p = self.n | low
                break
        factors = prime_factors(self.n-1)
        for g in range(2, self.n):
            if all(self.slow_pow(g, (self.n-1)//r) != 1 for r in factors):
                self.g = g
                break
        self.exp = [0] * (2*(self.n-1))
        self.log = [-1] * self.n
        a = 1
        for j in range(self.n-1):
            assert self.log[a] == -1
            self.exp[j] = a
            self.log[a] = j
            a = bit_mul_mod(a, self.g, self.p)
        assert a == 1
        self.exp[self.n-1:] = self.exp[:self.n-1]
        self.w = self.pow(self.g, (self.n-1)//3)
        assert self.w ^ self.mul(self.w,self.w) == 1

    def slow_pow(self,a,n):
        c = 1
        while n:
            if n & 1:
                c = bit_mul_mod(c,a,self.p)
            a = bit_mul_mod(a,a,self.p)
            n >>= 1
        return c

    def mul(self,a,b):
        return self.exp[self.log[a]+self.log[b]] if a and b else 0

    def inv(self,a):
        assert a
        return self.exp[(self.n-1)-self.log[a]]

    def pow(self,a,n):
        if not n:
            return 1
        return self.exp[(self.log[a]*n) % (self.n-1)] if a else 0


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def p_rem(a,b,f):
    a = a.copy()
    ib = f.inv(b[-1])
    nonzero = [(j,x) for j,x in enumerate(b[:-1]) if x]
    while len(a) >= len(b):
        c = f.mul(a[-1],ib)
        offset = len(a)-len(b)
        if c:
            for j,x in nonzero:
                a[offset+j] ^= f.mul(c,x)
        a.pop()
        trim(a)
    return a


def p_gcd(a,b,f):
    while b:
        a,b = b,p_rem(a,b,f)
    if not a:
        return []
    inv = f.inv(a[-1])
    return [f.mul(x,inv) for x in a]


def sparse_dense(terms, M):
    out = [0]*M
    for a,c in terms:
        out[a % M] ^= c
    return trim(out)


def order_two(p):
    a,r = 2 % p,1
    while a != 1:
        a = a*2 % p
        r += 1
    return r


def torus_exponents(p):
    assert len(prime_factors(p)) == 1 and prime_factors(p)[0] == p
    r = order_two(p)
    if r % 2 == 0 and r == p-1:
        M = 4**(r//2)+1
    elif r % 2 == 1 and 2*r == p-1:
        M = 4**r-1
    else:
        raise ValueError('The nonzero doubling/sign action is not transitive')
    powers = [None]*p
    u,a = 1,1
    for j in range(r):
        for t,b in ((u,a),((-u) % p,(-a) % M)):
            if powers[t] is not None:
                assert powers[t] == b
            powers[t] = b
        u,a = (2*u) % p,(4*a) % M
    assert all(x is not None for x in powers[1:])
    return r,M,powers


def sector(p, metric, e, tau, f, M, powers):
    zeta = f.pow(f.g,(f.n-1)//p)
    q = [f.pow(zeta,metric*u*u % p) for u in range(p)]
    coeff = [e]+[f.pow(q[u],-(p+1)//2) for u in range(1,p)]
    exp = [0]+powers[1:]
    chi = [[f.pow(zeta,2*metric*x*y % p) for y in range(p)] for x in range(p)]
    def fourier(u):
        terms = [(exp[v],f.mul(chi[-u % p][v],coeff[v])) for v in range(p)]
        terms.append((exp[u],f.mul(tau,f.mul(q[u],coeff[u]))))
        return sparse_dense(terms,M)
    def pentagon(x,y):
        terms = [(exp[x]+exp[y],f.mul(chi[x][y],f.mul(coeff[x],coeff[y]))),(0,f.mul(tau,e))]
        for t in range(p):
            a,b = (x-t)%p,(y-t)%p
            c = f.mul(q[t],f.mul(coeff[a],f.mul(coeff[t],coeff[b])))
            terms.append((exp[a]+exp[t]+exp[b],c))
        return sparse_dense(terms,M)
    original = [1]+[0]*(M-1)+[1]
    g = original
    drops = []
    for name, index, fn in [('fourier',range(p),fourier),('pentagon',[(x,y) for x in range(p) for y in range(x,p)],None)]:
        for ix in index:
            h = fn(ix) if fn else pentagon(*ix)
            newg = p_gcd(g,h,f)
            if len(newg) != len(g):
                drops.append({'equation':[name,ix],'old_degree':len(g)-1,'new_degree':len(newg)-1})
                g = newg
            if len(g) == 1:
                break
        if len(g) == 1:
            break
    # Independent final ideal-containment direction: every original equation
    # and the initial torus relation is divisible by the computed polynomial.
    assert not p_rem(original,g,f)
    assert all(not p_rem(fourier(u),g,f) for u in range(p))
    assert all(not p_rem(pentagon(x,y),g,f) for x in range(p) for y in range(p))
    # All roots are simple because the final polynomial divides z^M+1, M odd.
    derivative = trim([g[i] if i % 2 else 0 for i in range(1,len(g))])
    assert p_gcd(g,derivative,f) == [1]
    return {'zero':e,'tau':tau,'degree':len(g)-1,'polynomial':g,'dimension_drops':drops}


def run(p):
    r,M,powers = torus_exponents(p)
    if M > 10000:
        raise ValueError('Demonstration resource cap: torus order exceeds 10000')
    f = GF(lcm(r,2))
    squares = {x*x%p for x in range(1,p)}
    non_square = next(x for x in range(1,p) if x not in squares)
    result = {'N':p,'coefficient_degree':f.d,'field_polynomial':f.p,'field_generator':f.g,'omega':f.w,'torus_order':M,'exponents':powers,'metrics':[]}
    for metric in (1,non_square):
        out = {'metric':metric,'sectors':[]}
        for e in (f.w,f.w^1):
            for tau in (1,f.w,f.w^1):
                out['sectors'].append(sector(p,metric,e,tau,f,M,powers))
        out['total_degree'] = sum(x['degree'] for x in out['sectors'])
        result['metrics'].append(out)
    return result


if __name__ == '__main__':
    results = []
    for arg in sys.argv[1:]:
        start = time.time()
        result = run(int(arg))
        results.append(result)
        print(json.dumps({'N':result['N'],'torus_order':result['torus_order'],'metrics':[{'metric':x['metric'],'degrees':[s['degree'] for s in x['sectors']],'total':x['total_degree']} for x in result['metrics']],'seconds':time.time()-start}),flush=True)
    output = Path(__file__).with_name('torus_gcd_'+'_'.join(sys.argv[1:])+'.json')
    output.write_text(json.dumps(results,indent=2)+'\n')
