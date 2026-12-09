# Infinitesimal-rigidity proof audit

**Revision date:** October 1, 2026. **Scope:** the two obligations originally isolated in Hypothesis 3.1 of the initial finite-quantum-dilogarithm manuscript. This record accompanies the revised proof; it is not an independent referee report or formal verification.

## Source version and mathematical changes

The source is Radchenko–Wheeler, *Real quadratic fields and finite quantum dilogarithms I*, [arXiv:2609.21892v2](https://arxiv.org/abs/2609.21892v2), Sections 5.4–5.5 and Appendix B. The argument uses the published first-order deformation theorem of Etingof–Nikshych–Ostrik, *On fusion categories*, Annals of Mathematics 162 (2005), Theorem 2.27 and Sections 7.1 and 7.3.

In RW's PDF, printed page 30, the displayed completeness expansion has coefficient `N(N+d)/d^2` in front of the sum of `S_h S_h'`. Direct multiplication of the generator formulas yields separate contributions `N/d^2` and `N/d`, hence the corrected coefficient `N(1+d)/d^2 = 1`. The correction concerns that intermediate expansion, not the generator formulas. The manuscript derives the full corrected completeness expression. Its notation and location are pinned to this PDF version, not inferred from HTML equation numbers.

## Proof-obligation map

| Obligation | Revised manuscript location | What is supplied |
|---|---|---|
| Fixed normalization parameters over dual numbers | Section 3, `eq:fixed-sector` and `eq:d-sector` | The simple-root identities fix `e`, `lambda`, `C`, `d`, and a chosen square root; denominators are fixed units. |
| Correlation and dual pentagon over the actual ring | `lem:ring-identities` | Invertible finite Fourier transformations of the ring-valued equations; no conjugation, radical, or argument from complex points. |
| Endomorphism, covariance, fusion, and duality | `lem:ring-realization` | All four generator formulas, corrected completeness, the key fusion coefficient reductions, and completeness-based cancellation. The conclusion concerns algebraic identities, not semisimplicity over an arbitrary ring. |
| Flat first-order tensor category | `lem:hom-flat` | Direct two-coefficient intertwiner argument and explicit split fusion maps give free Hom spaces on a fixed labelled skeleton. |
| Normalized basis over the nonreduced base | `lem:reconstruction`, `eq:intrinsic-projector` through `eq:common-rescaling` | The distinguished line is a rank-one direct summand. A generator has nonzero reduction; normalized `U_g` determine the entire basis up to a common unit. |
| Gauge invariance of the actual coordinates | `lem:reconstruction`, `eq:intrinsic-coordinate` and `eq:transported-basis` | The scalar is fully typed using the associator. Strong monoidal transport preserves its normalization, and the tensorator coherence identity proves equality in the coefficient ring. Direct contraction recovers `E_A(g)/sqrt(N)`. |
| All tangent spaces and finite étaleness | Proof of `thm:etale` | ENO's infinitesimal identity twist fixes the reconstructed coordinates. Exact small-order minors handle exceptions; Nakayama and descent finish the raw-scheme argument. |

Independent rescalings `T_g -> u_g T_g` change the coordinate expression by `u_g/u_0`. The proof does not claim arbitrary basis invariance. It first proves that the normalized family has only a common-unit ambiguity. Likewise, a nonzero element of a rank-one module over the dual numbers need not be a generator; that distinction is explicit.

## Verification boundary

`verify_rigidity_audit.py` checks the scalar sector equations, the corrected coefficient and the erroneous-coefficient residual, the normalization factors, character-projector sums for cyclic orders 3 through 8, and the three formal reconstruction summand types for cyclic orders 3 through 7. The coefficients in the reconstruction test remain symbolic. The report records the precise tested scope.

These checks do **not** establish the universal fusion theorem for arbitrary metric groups, formalize the coherence/flatness proofs, or replace ENO's theorem. The general argument is the written proof in the manuscript. The existing saturated low-order certificates and the degree bounds remain independent of this new reducedness argument.

The revision does not prove a functional-to-arithmetic specialization functor, identify an Artin action, establish Stark reciprocity, or construct the required unitary Galois conjugates. No such claim follows merely from finite étaleness.

## Historical record

The tagged `v0.1.0` paper stated the general result conditionally. The current manuscript discharges that condition; the old release is not overwritten. This note records mathematical content only and does not assert that a GitHub issue or pull request has been closed.
