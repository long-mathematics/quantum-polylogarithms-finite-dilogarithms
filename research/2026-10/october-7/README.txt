QUANTUM COMPLETENESS: GLOBAL REDUCTION AND ARITHMETIC SEPARATION
Research working note and exact certificates — 7 October 2026

START HERE

Read manuscript/quantum_completeness_progress.pdf. Its five LaTeX source files
are in the same directory. The note distinguishes proved reductions, exact
finite computations, conditional arithmetic theorems, and the open global
completeness assertion.

The central outcomes are:

1. Conditional on the supplied 4 October reciprocity manuscript's Artin,
   period-power, and signed-homothety assertions, full-coordinate field
   generation and arithmetic separation extend to every multiplier order.
   The local zeta factors, finite-idelic unfolding, and recovery of the
   multiplier order are given explicitly in Section 6.
2. The arithmetic lower bound now matches exact residual counts at orders
   21 and 25. Thus normalized weak completeness at these orders follows
   under the same arithmetic input (Theorem 7.1).
3. The reflection envelope has a smaller tame residual normal form. A
   first divided reflection obstruction is derived and used to exclude
   the stated ternary box family in every rank at least three.
4. Global completeness for arbitrary odd order is not proved. The missing
   assertion is the upper bound on coarse components in Section 8.

The October reciprocity manuscript itself is an input, not independently
certified by this bundle. None of the new results is Lean-formalized.
The repository's formalization scope was audited, but no local Lean build
was run. Exact computations below do not establish a universal theorem
by finite extrapolation.

REQUIREMENTS AND COMMANDS

The exact checks need Python 3.10 or later and g++ with C++17 support.
No third-party Python packages are required. Run from the extracted bundle:

    python3 check_manifest.py
    python3 reproduce.py

The first command checks the delivered files against SHA256SUMS.json.
The second runs all eleven checks, compiles the enumeration engines, and
rewrites generated certificates and verification logs. Check the manifest
before reproduction: runtimes and some regenerated reports may change.

For a shorter run:

    python3 reproduce.py --quick

This skips the one-variable gcd cases 11 and 13 and the rank-three census.
It still runs the cyclic and elementary order-25 completeness censuses.
The supplied verification_report.json records the full eleven-check run,
including successful targeted reruns after certificate-output hardening.

To rebuild the PDF, use a TeX installation providing the packages listed
in the main source (a standard full TeX Live installation suffices):

    cd manuscript
    pdflatex -interaction=nonstopmode -halt-on-error quantum_completeness_progress.tex
    pdflatex -interaction=nonstopmode -halt-on-error quantum_completeness_progress.tex

DIRECTORY GUIDE AND INDIVIDUAL CHECKS

exact/torus
  python3 exact/torus/torus_gcd.py 5 7 11 13
  Computes the one-variable residual Fourier/pentagon gcd over an exact
  finite field. The final gcd is checked against all defining polynomials.
  Its degree counts distinct geometric residual points, because the
  ambient polynomial has odd order. Counts per metric at orders 5, 7,
  11, 13 are respectively 5, 4, 8, 8. These are labelled residual counts.

exact/reflection
  python3 exact/reflection/reflection_lift.py 2
  Reproduces the order-five quartic lift modulo four and its nonzero
  reflection defect. The argument 2 means arithmetic modulo 2^2.
  Of 34 residual reflection points, 24 fail reflection modulo four.
  This is not a counterexample for the full residual pentagon scheme.
  The runner compares the complete printed JSON with the saved certificate.

exact/ternary
  python3 exact/ternary/verify_box_exclusion.py
  python3 exact/ternary/verify_affine_line_incidence.py
  python3 exact/ternary/census_rank_three.py
  Checks the tensor/box identities, first divided obstruction, affine-line
  formula and inflation examples. The rank-three driver enumerates all
  reflection survivors in every Fourier/scalar sector for both metric
  types. It independently verifies Fourier, identifies every survivor as
  a box, and records a nonzero full-pentagon equation for every survivor.
  There are 16 such survivors for each metric type and no pentagon points.
  qd3.py and reflection_census.cpp return reflection survivors; they do
  not label these as pentagon solutions. The uniform rank statement rests
  on the symbolic proof, not on the largest finite rank tested.

exact/cyclic
  python3 exact/cyclic/census.py 17 19 23
  python3 exact/cyclic/census.py 21 25
  python3 exact/cyclic/verify_psi.py
  Builds the exact binary-linear Fourier sectors, enumerates every vector,
  checks reflection and the original full pentagon, and computes metric
  automorphism orbits and stabilizers. All requested metric types and all
  six scalar sectors per metric are required to be complete. Final census
  files are written atomically, so an interrupted run cannot replace a
  complete certificate by an intermediate partial one. verify_psi.py
  checks both coverage and every first divided obstruction on all 112
  saved points (56 prime-order points and 56 cyclic order-21/25 points).

  For cyclic 21 there are four metric types, each with 10 labelled points
  in orbits of sizes 2, 4, 4. Across metrics this gives 6 coarse classes
  per zero root. For cyclic 25 there are two metric types, each with 8
  points in four orbits of size 2, giving 4 classes per zero root.

exact/elementary
  python3 exact/elementary/census_5x5.py
  Reproduces the previously settled elementary group of order 25 used in
  Theorem 7.1. The split metric has 16 points: one orbit of size 8 at each
  zero root, with trivial stabilizer. The anisotropic metric has no points.
  This driver shares the dependency-free finite-field engine in exact/cyclic.

exact/arithmetic
  python3 exact/arithmetic/check_local_extension.py
  python3 exact/arithmetic/arithmetic_counts_21_25.py
  Checks concrete local normalizers, the order-77 coincidence of metrics
  for different multiplier orders, and exact reduced-form/class-number
  data at 21 and 25. The universal arithmetic arguments are in the note.

manuscript
  Complete five-file LaTeX source and the visually reviewed 24-page PDF.

verification_logs and verification_report.json
  Captured successful runs of all eleven checks. Certificate data include
  exact finite-field polynomials, sector sizes, complete point lists and
  orbit information. Integer field encodings use coefficients in a binary
  polynomial basis; consult each certificate's recorded field polynomial.

PROVENANCE.json
  Input titles, versions/URLs, and hashes of the locally inspected source
  artifacts. Input manuscripts and repository sources are not redistributed
  as part of this bundle. This file makes no claim about an unrecorded
  repository commit or about an independent proof of the reciprocity input.

INTERPRETING THE RESULT

Do not identify labelled points with coarse isomorphism classes. At order
21, the zero-root distribution is not uniform within a fixed metric.
Automorphism orders and the prescribed two-root counts matter.

The global finite-etale reduction does not lift arbitrary residual points
of an unsaturated quotient. The first divided reflection equations also
do not force small rank: the note gives nonconstant solutions in arbitrarily
large even ternary rank that fail Fourier. A global upper bound must use
the interaction of Fourier with the full pentagon.

For odd N >= 7, with N(N+4) = f_N^2 D_K and delta = epsilon - 1, the exact
remaining target is

  c_G <= sum h^+(Z + c O_K),

where the sum is over c dividing f_N for which
(Z + c O_K)/delta(Z + c O_K) is isomorphic to G. Here c_G is the number of
coarse components at either zero root. The reverse inequality now follows
from arithmetic separation under the stated reciprocity input. No proof
of this upper bound for every odd G is claimed.
