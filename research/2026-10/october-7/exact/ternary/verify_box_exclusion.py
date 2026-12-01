#!/usr/bin/env python3
"""Exact, dependency-free checks of the ternary-box pentagon obstruction.

The proof uses a 27-term tensor contraction, so its cost is linear in rank.
This verifier also compares the contraction with the original sum over G at
small ranks. It proves no completeness/classification of arbitrary points.
"""

from itertools import product
import json
from pathlib import Path


def mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
        if a & 16:
            a ^= 19  # F_16 = F_2[T]/(T^4+T+1)
    return out


def power(a, n):
    assert n >= 0
    out = 1
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out


def inv(a):
    assert a
    return power(a, 14)


OMEGA = 6
TYPES = (0, 1, -1)
TRIPLES = list(product(TYPES, repeat=3))


def root3(n):
    return power(OMEGA, n % 3)


def metric(diag, x):
    return root3(sum(a * u * u for a, u in zip(diag, x)))


def box_v(z, signs, x):
    alpha, beta = z ^ 1, inv(z) ^ 1
    out = 1
    if all(u in (0, s % 3) for u, s in zip(x, signs)):
        out ^= alpha
    if all(u in (0, (-s) % 3) for u, s in zip(x, signs)):
        out ^= beta
    return out


def u_value(diag, z, signs, x):
    return mul(metric(diag, x), box_v(z, signs, x))


def local_sums(a, x, y):
    """L_a(x,y;i,j,k), after changing an oriented coordinate to sign +1."""
    out = {}
    for indices in TRIPLES:
        total = 0
        for t in range(3):
            vals = ((x - t) % 3, t, (y - t) % 3)
            if all(s == 0 or v in (0, s % 3)
                   for s, v in zip(indices, vals)):
                total ^= root3(a * (t*t - 2*t*(x+y)))
        out[indices] = total
    return out


def tensor_cubic(diag, z, signs, x, y):
    coefficients = {0: 1, 1: z ^ 1, -1: inv(z) ^ 1}
    factors = [local_sums(a, s*u % 3, s*v % 3)
               for a, s, u, v in zip(diag, signs, x, y)]
    result = 0
    for key in TRIPLES:
        term = 1
        for k in key:
            term = mul(term, coefficients[k])
        for local in factors:
            term = mul(term, local[key])
        result ^= term
    return mul(mul(metric(diag, x), metric(diag, y)), result)


def direct_cubic(diag, z, signs, x, y):
    result = 0
    for t in product(range(3), repeat=len(diag)):
        xt = tuple((u-v) % 3 for u, v in zip(x, t))
        yt = tuple((u-v) % 3 for u, v in zip(y, t))
        result ^= mul(metric(diag, t),
                      mul(u_value(diag, z, signs, xt),
                          mul(u_value(diag, z, signs, t),
                              u_value(diag, z, signs, yt))))
    return result


def defect(diag, z, signs, x, y):
    e = 1 ^ z ^ inv(z)
    chi = root3(sum(2*a*u*v for a, u, v in zip(diag, x, y)))
    lhs = mul(chi, mul(u_value(diag, z, signs, x),
                       u_value(diag, z, signs, y)))
    return lhs ^ e ^ tensor_cubic(diag, z, signs, x, y)


def check_fourier(diag, z, signs):
    points = list(product(range(3), repeat=len(diag)))
    values = [u_value(diag, z, signs, x) for x in points]
    passed = []
    for tau in (1, 6, 7):
        ok = True
        for x in points:
            total = 0
            for y, value in zip(points, values):
                total ^= mul(root3(-sum(2*a*u*v for a, u, v
                                         in zip(diag, x, y))), value)
            if total != mul(tau, mul(metric(diag, x),
                                    u_value(diag, z, signs, x))):
                ok = False
                break
        if ok:
            passed.append(tau)
    return passed


def coefficient_table(a):
    """Collect the 27 terms for two equal active coefficients and the tail."""
    locals_ = (local_sums(a, 1, 0), local_sums(a, 0, 2),
               local_sums(a, 0, 0))
    out = {}
    for key in TRIPLES:
        term = root3(2*a)  # q(x)q(y)
        for local in locals_:
            term = mul(term, local[key])
        monomial = (key.count(1), key.count(-1))
        out[monomial] = out.get(monomial, 0) ^ term
    return out


def first_reflection_obstruction(z, signs, u):
    """Parent derivation's necessary mod-4 reflection obstruction Psi_u."""
    d = len(signs)
    e = 1 ^ z ^ inv(z)
    vu = box_v(z, signs, u)
    nu = ((3**d - 1) // 2) % 2
    out = nu ^ mul(e, power(vu, 2) ^ power(inv(vu), 2))
    negative_u = tuple(-a % 3 for a in u)
    for t in product(range(3), repeat=d):
        negative_t = tuple(-a % 3 for a in t)
        if not any(t) or t >= negative_t or t in (tuple(u), negative_u):
            continue
        up = tuple((a+b) % 3 for a, b in zip(u, t))
        um = tuple((a-b) % 3 for a, b in zip(u, t))
        value = mul(mul(box_v(z, signs, up), box_v(z, signs, um)),
                    power(inv(vu), 2))
        out ^= value ^ inv(value)
    return out


def count_reflection_obstruction(d, support, z):
    """Same obstruction via integer counts, no enumeration in G."""
    assert support in (1, 2) and d >= support
    r = d - support
    b, mixed = 2**r - 1, 3**r - 2**(r+1) + 1
    if support == 1:
        n1, n2 = 2*b, 4*b + 3*mixed
    else:
        n1, n2 = 6*b + 6, 12*b + 9*mixed
    assert n1 % 2 == n2 % 2 == 0
    assert n1 + n2 == 3**d - 3
    e = 1 ^ z ^ inv(z)
    out = d % 2 ^ mul(e, e)
    if n1 // 2 % 2:
        out ^= mul(e, e)
    if n2 // 2 % 2:
        out ^= e
    return out


def main():
    assert power(OMEGA, 3) == 1 and OMEGA != 1
    for z in (8, 15, 12, 10):
        e = 1 ^ z ^ inv(z)
        alpha, beta = z ^ 1, inv(z) ^ 1
        assert power(z, 5) == 1 and z != 1
        assert e in (6, 7)
        assert mul(e, e) ^ e == 1
        assert alpha ^ beta == mul(alpha, beta) == mul(e, e)

    # Symbolic coefficient table over F_4, with both possible t roots.
    tables = []
    for a in (1, 2):
        table = coefficient_table(a)
        desired = {(0, 0): 1, (1, 0): 1, (0, 1): 1,
                   (1, 1): 1, (2, 0): root3(2*a),
                   (0, 2): root3(2*a)}
        assert {k: v for k, v in table.items() if v} == desired
        tables.append({"a": a, "nonzero_coefficients":
                       {str(k): v for k, v in desired.items()}})

    examples = [
        (1, 1, 1), (2, 2, 2),
        (1, 1, 2, 2),
        (1, 1, 1, 1, 2), (1, 2, 2, 2, 2),
        (1,)*6,
        (1, 2)*100,
    ]
    witnesses = []
    for diag in examples:
        assert sum(diag) % 3 == 0
        d = len(diag)
        signs = tuple(1 if i % 2 == 0 else -1 for i in range(d))
        i, j = next((i, j) for i in range(d) for j in range(i+1, d)
                    if diag[i] == diag[j])
        x, y = [0]*d, [0]*d
        x[i], y[j] = signs[i] % 3, -signs[j] % 3
        for z in (8, 15, 12, 10):
            e = 1 ^ z ^ inv(z)
            result = defect(diag, z, signs, x, y)
            predicted = mul(mul(e, e), root3(diag[i]))
            assert result == predicted != 0
            if d <= 6:
                assert tensor_cubic(diag, z, signs, x, y) == \
                       direct_cubic(diag, z, signs, x, y)
            if d <= 4:
                assert check_fourier(diag, z, signs) == [1]
            witnesses.append({"rank": d, "diag": list(diag) if d <= 6 else
                              "100 copies of (1,2)", "z": z, "e": e,
                              "active_indices": [i, j], "defect": result})

    # The d=2 split boxes solve the complete residual system.
    split_checks = 0
    for diag in ((1, 2), (2, 1)):
        for signs in product((1, -1), repeat=2):
            for z in (8, 15, 12, 10):
                assert check_fourier(diag, z, signs) == [1]
                for x, y in product(list(product(range(3), repeat=2)), repeat=2):
                    assert tensor_cubic(diag, z, signs, x, y) == \
                           direct_cubic(diag, z, signs, x, y)
                    assert defect(diag, z, signs, x, y) == 0
                    split_checks += 1

    # The box extension is not the normalized d=1 solution family.
    one_dimensional = []
    for a in (1, 2):
        for z in (8, 15, 12, 10):
            assert check_fourier((a,), z, (1,)) == []
            one_dimensional.append({"a": a, "z": z, "fourier_sectors": []})

    # Check the 1D tensor eigenvectors, which prove Fourier equivalence.
    for a in (1, 2):
        q = (1, root3(a), root3(a))
        for vector, eigenvalue in ((q, 1),
                                   ((1, root3(a), 0), root3(-a)),
                                   ((1, 0, root3(a)), root3(-a))):
            for x in range(3):
                value = 0
                for y in range(3):
                    value ^= mul(root3(-2*a*x*y), vector[y])
                assert value == mul(eigenvalue, mul(q[x], vector[x]))

    reflection_checks = 0
    for d in range(2, 201):
        for z in (8, 15, 12, 10):
            e = 1 ^ z ^ inv(z)
            axis = count_reflection_obstruction(d, 1, z)
            pair = count_reflection_obstruction(d, 2, z)
            assert axis == (mul(e, e) if d % 2 else 0)
            assert pair == (0 if d == 2 else e if d % 2 else 1)
            if d <= 6:
                signs = tuple(1 if i % 2 == 0 else -1 for i in range(d))
                u = [0]*d
                u[0] = signs[0] % 3
                assert first_reflection_obstruction(z, signs, u) == axis
                u[1] = signs[1] % 3
                assert first_reflection_obstruction(z, signs, u) == pair
            reflection_checks += 2

    report = {"field_polynomial": "T^4+T+1", "omega": OMEGA,
              "coefficient_tables": tables, "witnesses": witnesses,
              "split_rank_two_pair_checks": split_checks,
              "reflection_obstruction_count_checks": reflection_checks,
              "rank_one_box_fourier_failures": one_dimensional,
              "status": "all exact checks passed; no arbitrary-point classification"}
    destination = Path(__file__).with_name("box_exclusion_report.json")
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "witnesses": len(witnesses),
                      "split_pair_checks": split_checks,
                      "reflection_obstruction_checks": reflection_checks,
                      "largest_tensor_rank": 200}))


if __name__ == "__main__":
    main()
