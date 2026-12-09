"""Independent characteristic-two census for the three groups at orders 21 and 25.

Run with ordinary Python 3. The search uses no archived code or point lists.
The final comparison reads the archived lists in the same polynomial bases.
"""
from functools import lru_cache, reduce
from itertools import product
from math import gcd
from operator import xor
from pathlib import Path
import json


def prime_divisors(n):
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


class Field:
    def __init__(self, polynomial, generator):
        self.degree = polynomial.bit_length() - 1
        self.mask = (1 << self.degree) - 1
        self.polynomial = polynomial
        self.generator = generator
        # Full multiplicative order also verifies that this quotient is a field.
        assert self.power(generator, self.mask) == 1
        for p in prime_divisors(self.mask):
            assert self.power(generator, self.mask // p) != 1

    @lru_cache(maxsize=65536)
    def mul(self, a, b):
        value = 0
        while b:
            bit = b & -b
            value ^= a << (bit.bit_length() - 1)
            b ^= bit
        while value.bit_length() > self.degree:
            value ^= self.polynomial << (value.bit_length() - self.degree - 1)
        return value

    def power(self, a, exponent):
        result = 1
        while exponent:
            if exponent & 1:
                result = self.mul(result, a)
            a = self.mul(a, a)
            exponent >>= 1
        return result

    def root(self, order):
        assert self.mask % order == 0
        return self.power(self.generator, self.mask // order)


def packed(vec, width):
    return sum(v << (width * i) for i, v in enumerate(vec))


def linear_system(images, target):
    """Transpose into binary equations; back-substitute each free variable."""
    rows = {}
    for column, image in enumerate(images + [target]):
        while image:
            bit = image & -image
            rows[bit] = rows.get(bit, 0) | (1 << column)
            image ^= bit
    count = len(images)
    rhs = 1 << count
    pivots = {}
    for row in rows.values():
        while row & (rhs - 1):
            first = row & -row
            if first not in pivots:
                pivots[first] = row
                break
            row ^= pivots[first]
        else:
            if row & rhs:
                return None
    ordered = sorted(pivots, reverse=True)

    def complete(known):
        for pivot in ordered:
            if (known & pivots[pivot]).bit_count() % 2:
                known |= pivot
        return known & (rhs - 1)

    return complete(rhs), [complete(1 << j) for j in range(count)
                           if (1 << j) not in pivots]


def census(modulus, diag, field):
    rank = len(diag)
    vertices = list(product(range(modulus), repeat=rank))
    size = len(vertices)
    index = {x: i for i, x in enumerate(vertices)}
    def pair(x, y, sign):
        return index[tuple((a + sign * b) % modulus for a, b in zip(x, y))]
    sub = [[pair(x, y, -1) for y in vertices] for x in vertices]
    double = [pair(x, x, 1) for x in vertices]
    negative = sub[0]
    roots = [field.power(field.root(modulus), j) for j in range(modulus)]
    def dot(x, y):
        return sum(d*a*b for d, a, b in zip(diag, x, y))
    q = [roots[dot(x, x) % modulus] for x in vertices]
    char = [[roots[2*dot(x, y) % modulus] for y in vertices] for x in vertices]
    mul = field.mul
    basis = []
    covered = set()
    for i in range(size):
        if i in covered:
            continue
        cycle = []
        while i not in covered:
            covered.add(i)
            cycle.append(i)
            i = double[i]
        # The seed is arbitrary in F_(4^length). A primitive element's
        # first 2*length powers are a binary basis of this subfield.
        dim = 2 * len(cycle)
        seed_generator = field.root((1 << dim) - 1)
        for k in range(dim):
            v = [0] * size
            seed = field.power(seed_generator, k)
            value = seed
            for j in cycle:
                v[j] = value
                value = field.power(value, 4)
            assert value == seed
            basis.append(v)
    width = field.degree
    vectors = [packed(v, width) for v in basis]
    transforms = [[reduce(xor, (mul(a,b) for a,b in zip(char[negative[i]],v)), 0)
                   for i in range(size)] for v in basis]
    def compose(mask):
        return reduce(xor, (v for j,v in enumerate(vectors) if mask >> j & 1), 0)

    points = set()
    sectors = []
    omega = field.root(3)
    for tau in (1, omega, omega ^ 1):
        images = []
        for v, ft in zip(basis, transforms):
            eq = [f ^ mul(tau, mul(g, a)) for f,g,a in zip(ft,q,v)]
            images.append(packed(eq + [v[0]], width))
        for zero in (omega, omega ^ 1):
            space = linear_system(images, zero << (width * size))
            if space is None:
                sectors.append([tau, zero, 0, 0])
                continue
            start, directions = space
            word = compose(start)
            changes = [compose(d) for d in directions]
            extent = 1 << len(changes)
            before = len(points)
            for step in range(extent):
                if step:
                    word ^= changes[(step & -step).bit_length() - 1]
                # First reflection pair rejects most vectors before decoding.
                a = (word >> width) & field.mask
                b = (word >> (width * negative[1])) & field.mask
                if mul(q[1], mul(a,b)) != 1:
                    continue
                u = tuple((word >> (width*i)) & field.mask for i in range(size))
                if any(mul(q[i], mul(u[i],u[negative[i]])) != 1
                       for i in range(1, size)):
                    continue
                constant = reduce(xor, u, 0)
                assert constant == mul(tau, zero) and constant
                weights = [mul(g,a) for g,a in zip(q,u)]
                if all(mul(char[i][j], mul(u[i],u[j])) ==
                       reduce(xor, (mul(w, mul(u[x],u[y]))
                                    for w,x,y in zip(weights,sub[i],sub[j])), constant)
                       for i in range(size) for j in range(i+1)):
                    # The defining equation is symmetric in i and j.
                    assert u not in points
                    points.add(u)
            sectors.append([tau, zero, extent, len(points)-before])

    if rank == 1:
        maps = [tuple(a*x % modulus for x in range(modulus)) for a in range(modulus)
                if gcd(a,modulus) == 1 and a*a % modulus == 1]
    else:
        maps = []
        for a,b,c,d in product(range(modulus), repeat=4):
            if (a*d-b*c) % modulus == 0:
                continue
            m = tuple(index[((a*x+b*y) % modulus, (c*x+d*y) % modulus)]
                      for x,y in vertices)
            if all(q[i] == q[j] for i,j in enumerate(m)):
                maps.append(m)
    remaining = points.copy()
    orbit_sizes = []
    while remaining:
        point = min(remaining)
        orbit = {tuple(point[j] for j in m) for m in maps}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        orbit_sizes.append([point[0], len(orbit)])
    return points, {'group': [modulus]*rank, 'metric': diag, 'labelled': len(points),
                    'isometries': len(maps), 'orbits': sorted(orbit_sizes),
                    'sectors_tau_zero_candidates_solutions': sectors}


def main():
    case_data = [(21, [a], 4105, 3) for a in (1,2,5,10)]
    case_data += [(25, [a], 1099511627833, 2) for a in (1,2)]
    case_data += [(5, [1,a], 283, 3) for a in (1,2)]
    # Use the archive only after each independent search, to compare point sets.
    exact = Path(__file__).resolve().parents[2] / 'research/2026-10/october-7/exact'
    cyclic = json.loads((exact/'cyclic/census_21_25.json').read_text())['results']
    elementary = json.loads((exact/'elementary/full_census_5x5.json').read_text())
    saved = {(row['N'], (row['metric_representative'],)): row for row in cyclic}
    saved.update({(5, tuple(row['diag'])): row for row in elementary})
    results = []
    for m,diag,poly,gen in case_data:
        points, result = census(m, diag, Field(poly, gen))
        archived = saved[m,tuple(diag)]['points']
        assert len(points) == len(archived) and points == set(map(tuple, archived))
        results.append(result)
    print(json.dumps({'all_archived_point_sets_match': True, 'results': results}, indent=2))


if __name__ == '__main__':
    main()
