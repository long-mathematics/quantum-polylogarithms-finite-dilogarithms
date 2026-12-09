#!/usr/bin/env python3
"""Supplementary exact regressions for the infinitesimal-rigidity proof.

This checks scalar reductions, normalization factors, and selected formal
Leavitt contractions. It does not formalize the universal realization theorem,
the fusion computation for arbitrary metric groups, or categorical rigidity.
No numerical tolerances are used.
"""
from __future__ import annotations

import argparse
import json
import platform
from pathlib import Path
from typing import TypeAlias

import sympy as sp

Token: TypeAlias = tuple[str, int, bool]  # family, group index, primed
Word: TypeAlias = tuple[Token, ...]


def require_zero(expression: sp.Expr, label: str) -> None:
    if sp.cancel(expression) != 0:
        raise AssertionError(f"{label}: nonzero residual {expression}")


def reduce_word(word: Word) -> Word | None:
    """Contract adjacent X'_i Y_j; None denotes the zero element.

    The sum-of-range-projections relation is not needed for these contractions.
    """
    stack: list[Token] = []
    for token in word:
        if stack and stack[-1][2] and not token[2]:
            previous = stack.pop()
            if previous[:2] != token[:2]:
                return None
        else:
            stack.append(token)
    return tuple(stack)


def check_reconstruction(order: int) -> dict[str, int]:
    """Check all three summand types in T'_0 T'_0 rho(T_g) T_0.

    Coefficients remain symbolic. These are formal tests on cyclic index sets,
    not tests of a selected complex quantum-dilogarithm solution.
    """
    s, lam, kappa = sp.symbols("s lambda kappa", nonzero=True)
    E = sp.symbols(f"E0:{order}")
    q = (sp.Integer(1),) + sp.symbols(f"q1:{order}", nonzero=True)

    def chi(a: int, b: int) -> sp.Expr:
        a, b = a % order, b % order
        return sp.Integer(1) if a == 0 or b == 0 else sp.Symbol(f"chi_{a}_{b}", nonzero=True)

    def tok(family: str, index: int, primed: bool = False) -> Token:
        return family, index % order, primed

    prefix = (tok("T", 0, True), tok("T", 0, True))
    suffix = (tok("T", 0),)
    tested = survivors = 0
    for g in range(order):
        total = sp.Integer(0)
        for h in range(order):
            for k in range(order):
                terms = (
                    (lam * chi(h-g, k) / (kappa*s),
                     (tok("S", h), tok("T", k, True))),
                    (1 / (lam*q[g]*s*chi(g+h, k)),
                     (tok("T", k), tok("S", h), tok("S", h, True))),
                    (q[h]*E[(h+g) % order] / (s*chi(g, k)),
                     (tok("T", h+k), tok("T", -h), tok("T", k, True))),
                )
                for coefficient, word in terms:
                    tested += 1
                    reduced = reduce_word(prefix + word + suffix)
                    if reduced is None:
                        continue
                    if reduced:
                        raise AssertionError(f"Uncontracted word: {reduced}")
                    survivors += 1
                    total += coefficient
        require_zero(total - E[g]/s, f"reconstruction in C_{order}, g={g}")
    if survivors != order:
        raise AssertionError("Expected precisely h=k=0 in the third summand")
    return {"order": order, "formal_summands": tested, "surviving_summands": survivors}


def run_checks() -> dict[str, object]:
    N, d, s, e = sp.symbols("N d s e", nonzero=True)
    sector = d**2 - N*(d+1)
    corrected_numerator = N*(1+d)-d**2
    require_zero(sp.rem(corrected_numerator, sector, d), "corrected completeness")
    printed_numerator = N*(N+d)-d**2
    require_zero(sp.rem(printed_numerator, sector, d)-N*(N-1), "printed coefficient discrepancy")
    require_zero((2*e-s)**2-(N+4)-4*(e**2-s*e-1)-(s**2-N), "normalization derivative")
    # Multiplying d^2-N(d+1) after d=-s/e by e^2 and setting N=s^2.
    require_zero(sp.expand((sector.subs({d: -s/e, N: s**2}))*e**2)
                 + s**2*(e**2-s*e-1), "dimension sector")
    require_zero((s/d+e).subs(d, -s/e), "mixed scalar cancellation")
    for delta in (0, 1):
        require_zero(1/d + (N*delta-N/d)/N-delta, "correlation coefficient")

    u, u0, ug, b0, bg, eps, eta, a, b = sp.symbols(
        "u u0 ug b0 bg eps eta a b", nonzero=True)
    factor = (1/u0)*(1/u0)*ug*u0
    require_zero(factor-ug/u0, "independent basis factors")
    require_zero(factor.subs({u0: u, ug: u})-1, "common basis factor")
    infinitesimal = sp.series((1+eps*bg)/(1+eps*b0), eps, 0, 2).removeO()
    require_zero(infinitesimal-(1+eps*(bg-b0)), "dual-number gauge factor")
    require_zero((a*b)/(a*b*eta)-1/eta, "normalized U independence")

    x = sp.Symbol("x")
    projector_orders = list(range(3, 9))
    for order in projector_orders:
        cyclotomic = sp.cyclotomic_poly(order, x)
        for h in range(order):
            character_sum = sum(x**((-g*h) % order) for g in range(order))
            expected = order if h == 0 else 0
            require_zero(sp.rem(character_sum-expected, cyclotomic, x),
                         f"character projector C_{order}, h={h}")

    reconstructions = [check_reconstruction(n) for n in range(3, 8)]
    return {
        "status": "passed",
        "scope": "Supplementary exact regressions, not a formal verification of the general categorical theorem.",
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
        "scalar_checks": {
            "corrected_completeness": "N*(1+d)/d^2 = 1 modulo d^2-N*(d+1)",
            "printed_coefficient_regression": "The printed coefficient minus 1 has numerator N*(N-1) modulo the sector relation.",
            "fixed_parameter_derivative": "passed",
            "dimension_sector": "passed",
            "correlation_collapse": "passed",
        },
        "gauge_checks": {
            "independent_rescaling_factor": "u_g/u_0",
            "common_unit_factor": "1",
            "dual_number_factor": "1+epsilon*(b_g-b_0)",
            "normalized_U_choice_independence": "passed",
        },
        "exact_character_projector_orders": projector_orders,
        "formal_leavitt_reconstruction": reconstructions,
        "formal_summand_count": sum(r["formal_summands"] for r in reconstructions),
        "not_checked_by_this_script": [
            "Universal fusion identity for arbitrary finite metric groups",
            "Monoidal coherence and Hom-space flatness proofs",
            "ENO first-order rigidity theorem",
            "Arithmetic specialization or Stark reciprocity",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the exact check report as JSON")
    args = parser.parse_args()
    result = run_checks()
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
