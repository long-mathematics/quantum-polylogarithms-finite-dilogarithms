#!/usr/bin/env python3
"""Exact arithmetic certificates for the two multiplier orders at N=21,25.

Uses only integer arithmetic and the Python standard library.  Mathematical
justifications for the unit generators, class-number exact sequence, and
Minkowski argument are in arithmetic_counts_21_25.md.  Reduced-ideal cycles
provide a separate exact cross-check of the ordinary class numbers.
"""

from math import gcd, isqrt
from pathlib import Path
import json


def mul(x, y, d):
    """Coordinates in (1, omega), omega=(1+sqrt(d))/2."""
    m = (d - 1) // 4
    a, b = x
    c, e = y
    return (a*c + m*b*e, a*e + b*c + b*e)


def power(x, n, d):
    ans = (1, 0)
    for _ in range(n):
        ans = mul(ans, x, d)
    return ans


def norm(x, d):
    a, b = x
    return a*a + a*b - ((d-1)//4)*b*b


def multiplication_matrix(x, conductor, d):
    a, b = x
    assert b % conductor == 0
    return [[a, ((d-1)//4)*b*conductor],
            [b//conductor, a+b]]


def det(M):
    return M[0][0]*M[1][1] - M[0][1]*M[1][0]


def in_column_lattice(v, M):
    a, b = M[0]
    c, e = M[1]
    x, y = v
    delta = det(M)
    return (e*x-b*y) % delta == 0 and (-c*x+a*y) % delta == 0


def reduced_cycles(D):
    """Primitive reduced quadratic ideals, including nonfundamental D."""
    assert D % 4 == 1 and isqrt(D)**2 != D
    s = isqrt(D)
    reduced = set()
    for a in range(1, s+1):
        for b in range(1, s+1):
            if (b*b-D) % (4*a):
                continue
            c = (b*b-D)//(4*a)
            if (gcd(gcd(a, b), c) == 1 and
                    (2*a+b)**2 > D and (2*a-b)**2 < D):
                reduced.add((a, b))
    remaining = set(reduced)
    cycles = []
    while remaining:
        start = min(remaining)
        t = start
        orbit = []
        while t not in orbit:
            assert t in remaining
            remaining.remove(t)
            orbit.append(t)
            a, b = t
            k = (b+s)//(2*a)
            bn = 2*a*k-b
            t = ((D-bn*bn)//(4*a), bn)
        assert t == start
        cycles.append(orbit)
    return cycles


def check_case(N, d):
    # O has h=1: its real quadratic Minkowski bound is sqrt(d)/2<3,
    # and 2 is inert (the minimal polynomial of omega has no F_2 root).
    assert d < 36
    m = (d-1)//4
    assert all((x*x-x-m) % 2 for x in range(2))
    assert N*(N+4) == 25*d
    u = (2, 1)
    unit_norm = norm(u, d)
    assert unit_norm in (1, -1)
    eps = power(u, 2, d)
    assert eps == ((N+2-5)//2, 5)
    assert norm(eps, d) == 1
    delta = (eps[0]-1, eps[1])
    assert norm(delta, d) == -N

    # Exact conductor quotient: O/5O=F_5 x F_5; S_5/5O is diagonal.
    roots = [r for r in range(5) if (r*r-r-m) % 5 == 0]
    assert len(roots) == 2
    unit_values = [(u[0]+u[1]*r) % 5 for r in roots]
    assert all(unit_values)
    ratio = unit_values[0]*pow(unit_values[1], -1, 5) % 5
    image_order = next(k for k in range(1, 5) if pow(ratio, k, 5) == 1)
    assert image_order == 2
    assert power(u, 1, d)[1] % 5 != 0
    assert power(u, 2, d)[1] % 5 == 0

    rows = []
    for conductor in (1, 5):
        all_unit_index = 1 if conductor == 1 else image_order
        has_negative_norm_unit = unit_norm == -1 and all_unit_index % 2 == 1
        positive_power = all_unit_index
        if unit_norm == -1 and positive_power % 2:
            positive_power *= 2
        eta = power(u, positive_power, d)
        assert norm(eta, d) == 1 and eta[1] % conductor == 0
        assert 2 % positive_power == 0
        t = 2//positive_power
        assert power(eta, t, d) == eps
        local_quotient_size = 1 if conductor == 1 else 4
        assert local_quotient_size % all_unit_index == 0
        h = local_quotient_size//all_unit_index
        h_plus = h if has_negative_norm_unit else 2*h
        D = conductor*conductor*d
        cycles = reduced_cycles(D)
        assert len(cycles) == h

        M = multiplication_matrix(delta, conductor, d)
        assert det(M) == -N
        g = gcd(gcd(M[0][0], M[0][1]), gcd(M[1][0], M[1][1]))
        smith = (g, N//g)
        assert smith[1] % smith[0] == 0
        # Directly certify the positive-unit stabilizer has order t.
        for k in range(1, t+1):
            ek = power(eta, k, d)
            v = (ek[0]-1, ek[1]//conductor)
            assert in_column_lattice(v, M) == (k == t)
        maximal_positive_power = 1 if unit_norm == 1 else 2
        positive_unit_index = positive_power//maximal_positive_power
        rows.append({
            "conductor": conductor,
            "order_discriminant": D,
            "ordinary_class_number": h,
            "narrow_class_number": h_plus,
            "has_norm_minus_one_unit": has_negative_norm_unit,
            "all_unit_index_in_maximal_order": all_unit_index,
            "positive_unit_index_in_maximal_order": positive_unit_index,
            "positive_generator_in_1_omega_basis": eta,
            "epsilon_exponent_t": t,
            "positive_unit_reduction_order": t,
            "delta_multiplication_matrix_in_1_c_omega_basis": M,
            "smith_invariants": smith,
            "primitive_reduced_ideal_cycles": cycles,
        })
    return {
        "N": N,
        "field_discriminant": d,
        "smallest_unit_above_one_in_1_omega_basis": u,
        "smallest_unit_norm": unit_norm,
        "epsilon_in_1_omega_basis": eps,
        "delta_in_1_omega_basis": delta,
        "omega_roots_mod_5": roots,
        "unit_images_at_split_primes_over_5": unit_values,
        "unit_image_order_mod_diagonal_scalars": image_order,
        "orders": rows,
    }


def main():
    cases = [check_case(21, 21), check_case(25, 29)]
    arithmetic_counts = {
        "N21_cyclic": {
            "positive_unmarked_classes": 6,
            "both_zero_roots_unmarked_classes": 12,
            "metric_automorphism_order": 4,
            "labelled_points_aggregated_over_all_metrics_and_both_roots":
                2*sum(4*r["narrow_class_number"]//r["epsilon_exponent_t"]
                      for r in cases[0]["orders"]),
        },
        "N25_elementary": {
            "positive_unmarked_classes": 1,
            "both_zero_roots_unmarked_classes": 2,
        },
        "N25_cyclic": {
            "positive_unmarked_classes": 4,
            "both_zero_roots_unmarked_classes": 8,
            "metric_automorphism_order": 2,
            "labelled_points_aggregated_over_all_metrics_and_both_roots": 16,
        },
    }
    assert arithmetic_counts["N21_cyclic"][
        "labelled_points_aggregated_over_all_metrics_and_both_roots"] == 40
    result = {
        "checks_passed": True,
        "arithmetic": cases,
        "conditional_arithmetic_lower_counts": arithmetic_counts,
        "count_scope": (
            "Counts use the arithmetic existence and separation inputs. "
            "Both-root labelled totals aggregate all metric isometry types. "
            "No equal splitting by zero root at a fixed metric is asserted."
        ),
    }
    path = Path(__file__).with_name("arithmetic_counts_21_25.json")
    path.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
