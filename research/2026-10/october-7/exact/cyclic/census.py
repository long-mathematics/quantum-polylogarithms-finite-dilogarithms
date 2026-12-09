#!/usr/bin/env python3
"""Exhaustive residual QD census for all cyclic metrics at specified odd orders.

Dependency free apart from a C++17 compiler.  All arithmetic is exact.  This
counts characteristic-two points; arithmetic completeness needs the separately
proved lifting/injectivity and arithmetic lower bounds.  No skipped sector is
permitted.  Run this file without arguments for the orders 21 and 25.
"""
from collections import Counter
from math import gcd
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import time


def prime_factors(n):
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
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


def bit_mul(a, b, polynomial):
    top = 1 << (polynomial.bit_length()-1)
    c = 0
    while b:
        if b & 1:
            c ^= a
        b >>= 1
        a <<= 1
        if a & top:
            a ^= polynomial
    return c


def irreducible(polynomial, degree):
    x = 2
    tests = {degree//p for p in prime_factors(degree)}
    for j in range(1, degree+1):
        x = bit_mul(x, x, polynomial)
        if j in tests and bit_gcd(x ^ 2, polynomial) != 1:
            return False
    return x == 2


class LazyGF:
    def __init__(self, degree):
        self.d = degree
        self.size = 1 << degree
        for low in range(3, self.size, 2):
            if irreducible(self.size | low, degree):
                self.polynomial = self.size | low
                break
        factors = prime_factors(self.size-1)
        for generator in range(2, self.size):
            if all(self.pow(generator, (self.size-1)//p) != 1
                   for p in factors):
                self.generator = generator
                break
        self.omega = self.pow(self.generator, (self.size-1)//3)
        assert self.mul(self.omega, self.omega) ^ self.omega == 1

    def mul(self, a, b):
        return bit_mul(a, b, self.polynomial)

    def pow(self, a, n):
        b = 1
        while n:
            if n & 1:
                b = self.mul(b, a)
            a = self.mul(a, a)
            n >>= 1
        return b

    def inv(self, a):
        assert a
        return self.pow(a, self.size-2)


def order_two(n):
    r, x = 1, 2 % n
    while x != 1:
        x = 2*x % n
        r += 1
    return r


def metric_classes(n):
    units = [a for a in range(1, n) if gcd(a, n) == 1]
    squares = {a*a % n for a in units}
    seen, out = set(), []
    for a in units:
        if a not in seen:
            metric_class = sorted({a*b % n for b in squares})
            seen.update(metric_class)
            out.append((a, metric_class))
    assert seen == set(units)
    return out


def solve(columns, target):
    pivots, kernel = {}, []
    for j, v in enumerate(columns):
        c = 1 << j
        while v:
            p = v.bit_length()-1
            if p not in pivots:
                pivots[p] = (v, c)
                break
            a, b = pivots[p]
            v ^= a
            c ^= b
        if not v:
            kernel.append(c)
    ans, v = 0, target
    while v:
        p = v.bit_length()-1
        if p not in pivots:
            return None, kernel
        a, b = pivots[p]
        v ^= a
        ans ^= b
    return ans, kernel


def linear_combination(mask, basis):
    v = [0]*len(basis[0])
    while mask:
        bit = mask & -mask
        mask ^= bit
        v = [a ^ b for a, b in zip(v, basis[bit.bit_length()-1])]
    return v


def xor_sum(values):
    out = 0
    for v in values:
        out ^= v
    return out


def metric_census(n, a, metric_class, field, cap, engine):
    start = time.monotonic()
    f, mul = field, field.mul
    negative = [(-i) % n for i in range(n)]
    subtract = [[(i-j) % n for j in range(n)] for i in range(n)]
    zeta = f.pow(f.generator, (f.size-1)//n)
    assert f.pow(zeta, n) == 1
    assert all(f.pow(zeta, n//p) != 1 for p in prime_factors(n))
    q = [f.pow(zeta, a*x*x % n) for x in range(n)]
    qi = [f.inv(v) for v in q]
    chi = [[mul(q[(i+j) % n], mul(qi[i], qi[j]))
            for j in range(n)] for i in range(n)]
    fourier_matrix = [chi[negative[i]] for i in range(n)]

    # On a doubling orbit of length ell, the quartic equation is Frobenius^2
    # transport from F_(4^ell).  The 2*ell vectors below are a full F_2 basis.
    basis, seen, doubling_orbits = [], set(), []
    for i in range(n):
        if i in seen:
            continue
        orbit, j = [], i
        while j not in seen:
            seen.add(j)
            orbit.append(j)
            j = 2*j % n
        assert j == i
        doubling_orbits.append(orbit)
        ell = len(orbit)
        root = f.pow(f.generator, (f.size-1)//((1 << (2*ell))-1))
        for h in range(ell):
            for scalar in (1, f.omega):
                v, value = [0]*n, mul(scalar, f.pow(root, h))
                for j in orbit:
                    v[j] = value
                    value = f.pow(value, 4)
                assert value == v[i]
                basis.append(v)
    assert len(basis) == 2*n

    def encode(v):
        out = 0
        for x in reversed(v):
            out = (out << f.d) | x
        return out

    def fourier(v):
        return [xor_sum(mul(c, x) for c, x in zip(row, v))
                for row in fourier_matrix]

    images = [fourier(v) for v in basis]
    sectors, points = [], []
    for tau in (1, f.omega, f.omega ^ 1):
        columns = [encode([y ^ mul(tau, mul(qx, x))
                           for y, qx, x in zip(fv, q, v)] + [v[0]])
                   for v, fv in zip(basis, images)]
        for zero in (f.omega, f.omega ^ 1):
            seed, kernel = solve(columns, zero << (f.d*n))
            dimension = len(kernel)
            sector = {'tau': tau, 'zero': zero,
                      'affine_dimension': dimension if seed is not None else None,
                      'fourier_vectors': 0 if seed is None else 1 << dimension,
                      'reflection_points': 0, 'pentagon_points': 0,
                      'exhaustive': True}
            print(json.dumps({'N': n, 'metric': a, **sector}), flush=True)
            if seed is None:
                sectors.append(sector)
                continue
            if (1 << dimension) > cap:
                raise RuntimeError(f'N={n}, metric={a}, tau={tau}, zero={zero}: '
                                   f'{1 << dimension} vectors exceeds cap {cap}; '
                                   'no census is claimed for this sector')
            vector = linear_combination(seed, basis)
            kernel_vectors = [linear_combination(k, basis) for k in kernel]
            # Verify the affine solve and every direction in the constructed
            # vector space before handing its exhaustive traversal to C++.
            assert vector[0] == zero
            assert fourier(vector) == [mul(tau, mul(qx, x))
                                       for qx, x in zip(q, vector)]
            for v in kernel_vectors:
                assert v[0] == 0
                assert fourier(v) == [mul(tau, mul(qx, x))
                                     for qx, x in zip(q, v)]
            rows = [[n, f.d, f.polynomial, f.generator, tau, zero, dimension]]
            rows += [q, qi, negative] + subtract + chi + [vector] + kernel_vectors
            raw = '\n'.join(' '.join(map(str, row)) for row in rows)
            run = subprocess.run([str(engine)], input=raw, text=True,
                                 capture_output=True, check=True)
            result = json.loads(run.stdout)
            sector['reflection_points'] = result['reflection']
            sector['pentagon_points'] = result['count']
            sector['point_indices'] = list(range(len(points),
                                                 len(points)+result['count']))
            points.extend(result['points'])
            sectors.append(sector)
            print(json.dumps({'N': n, 'metric': a, **sector}), flush=True)

    # Cyclic metric automorphisms act by x -> b*x with b^2 = 1 modulo n.
    automorphisms = [b for b in range(1, n) if gcd(b, n) == 1 and b*b % n == 1]
    lookup = {tuple(v): j for j, v in enumerate(points)}
    assert len(lookup) == len(points)
    remaining, orbits = set(range(len(points))), []
    while remaining:
        representative = min(remaining)
        v = points[representative]
        members, stabilizer = set(), []
        for b in automorphisms:
            transformed = tuple(v[b*x % n] for x in range(n))
            assert transformed in lookup, 'Census is not closed under metric isometries'
            members.add(lookup[transformed])
            if transformed == tuple(v):
                stabilizer.append(b)
        assert len(members)*len(stabilizer) == len(automorphisms)
        assert members <= remaining
        remaining -= members
        tau = mul(xor_sum(v), f.inv(v[0]))
        assert tau in (1, f.omega, f.omega ^ 1)
        orbits.append({'representative_index': representative, 'zero': v[0],
                       'tau': tau, 'point_indices': sorted(members),
                       'size': len(members), 'stabilizer': stabilizer,
                       'stabilizer_order': len(stabilizer)})

    by_zero = []
    for zero in (f.omega, f.omega ^ 1):
        selected = [o for o in orbits if o['zero'] == zero]
        histogram = Counter(o['stabilizer_order'] for o in selected)
        by_zero.append({'zero': zero,
                        'points': sum(v[0] == zero for v in points),
                        'orbits': len(selected),
                        'orbit_stabilizer_histogram': dict(sorted(histogram.items()))})
    return {'N': n, 'metric_representative': a, 'metric_class': metric_class,
            'field_degree': f.d, 'field_polynomial': f.polynomial,
            'field_generator': f.generator, 'omega': f.omega,
            'zeta': zeta, 'q': q, 'doubling_orbits': doubling_orbits,
            'quartic_F2_dimension': len(basis), 'sectors': sectors,
            'all_sectors_exhaustive': all(s['exhaustive'] for s in sectors),
            'points': points, 'point_count': len(points),
            'metric_automorphisms': automorphisms, 'orbits': orbits,
            'orbit_count': len(orbits), 'by_zero': by_zero,
            'seconds': time.monotonic()-start}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='*', default=[21, 25])
    parser.add_argument('--cap', type=int, default=1 << 26)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    engine_source = here / 'census_engine.cpp'
    engine = here / 'census_engine'
    if not engine.exists() or engine.stat().st_mtime < engine_source.stat().st_mtime:
        subprocess.run(['g++', '-std=c++17', '-O3', '-o', str(engine),
                        str(engine_source)], check=True)
    out = {'description': 'Exact full residual cyclic pentagon census; all metric '
                          'types, both zero roots, and metric-isometry orbits.',
           'orders': args.orders, 'cap': args.cap,
           'all_requested_metrics_complete': False,
           'driver_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           'engine_source_sha256': hashlib.sha256(engine_source.read_bytes()).hexdigest(),
           'results': []}
    destination = here / ('census_' + '_'.join(map(str, args.orders)) + '.json')
    for n in args.orders:
        degree = 2*order_two(n)
        if n < 5 or n % 2 == 0 or degree >= 63:
            raise ValueError('Requires odd N >= 5 and field degree below 63')
        field = LazyGF(degree)
        for a, metric_class in metric_classes(n):
            result = metric_census(n, a, metric_class, field, args.cap, engine)
            out['results'].append(result)
            print(json.dumps({k: result[k] for k in ('N', 'metric_representative',
                              'point_count', 'orbit_count', 'by_zero', 'seconds')}),
                  flush=True)
    out['all_requested_metrics_complete'] = True
    out['summaries'] = []
    for n in args.orders:
        results = [r for r in out['results'] if r['N'] == n]
        assert len(results) == len(metric_classes(n))
        zero_values = [results[0]['omega'], results[0]['omega'] ^ 1]
        out['summaries'].append({
            'N': n, 'metric_classes': len(results),
            'exhaustive_sectors': sum(len(r['sectors']) for r in results),
            'largest_affine_sector': max(s['fourier_vectors']
                                         for r in results for s in r['sectors']),
            'fourier_vectors_total': sum(s['fourier_vectors']
                                          for r in results for s in r['sectors']),
            'labelled_points': sum(r['point_count'] for r in results),
            'coarse_orbits': sum(r['orbit_count'] for r in results),
            'by_zero': [
                {'zero': zero,
                 'labelled_points': sum(z['points'] for r in results
                                       for z in r['by_zero'] if z['zero'] == zero),
                 'coarse_orbits': sum(z['orbits'] for r in results
                                     for z in r['by_zero'] if z['zero'] == zero)}
                for zero in zero_values]})
    temporary = destination.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(out, indent=2) + '\n')
    temporary.replace(destination)
    print(str(destination), flush=True)


if __name__ == '__main__':
    main()
