# Proof correction for Theorems 6.4 and 6.8

The October 7 proof of field generation invokes Kopp's Theorem 1.1 at an imprimitive coordinate whose determinant-one stabilizer can have a totally negative generator. The maximal order at 21 gives an explicit example. Reflection and positive unit homothety give squared value one on every such coordinate. The two coset zeta sums agree term by term after multiplying by the same unit. The corrected proof uses Kopp on the complementary coordinates. [Corrected manuscript, pp. 16–18](october-7-corrected.pdf#page=16) · [Independent proof audit](proof-audit.pdf)

The audit checks the nonmaximal Mellin factors in Theorem 6.4, the local similarities and sign descent in Theorem 6.8, and the residual matching in Theorem 7.1. At 21 and 25 a shorter proof uses the ray field degrees, cyclic relabellings, and the single narrow lattice class on the elementary group. [Corrected completeness proof, p. 23](october-7-corrected.pdf#page=23) · [Reproducible census results](census-results.json)

## Reproduce the correction

The archived October 7 files and their checksums are the original recovery. The patch targets the repository root at recovery commit `c296932`. From the root of an expendable copy or worktree, run

```sh
git apply --check audits/2026-11-30-separation/october-7.patch
git apply audits/2026-11-30-separation/october-7.patch
latexmk -cd -pdf research/2026-10/october-7/manuscript/quantum_completeness_progress.tex
```

The second command edits the three manuscript sources in that copy. The third builds the corrected paper. The addendum has its own [LaTeX source](proof-audit.tex).

## Reproduce the independent computations

From the repository root, run

```sh
python3 audits/2026-11-30-separation/check_census.py
gp -q audits/2026-11-30-separation/check_ray_degrees.gp
```

The Python program builds all six scalar sectors on each of eight metrics, solves the Fourier constraints on the quartic solution space, tests the pentagon exactly, and computes the isometry orbits. It compares its point sets with the recovered lists and prints the full sector counts. The PARI/GP program certifies ordinary class number one for both fields and computes the relevant quotients of maximal-order ray groups. It returns degrees 6 and 24 for discriminant 21 and 8 and 40 for discriminant 29. [Census code](check_census.py) · [Ray group code](check_ray_degrees.gp)
