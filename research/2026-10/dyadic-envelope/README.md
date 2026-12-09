# All-odd-order pentagon completeness: rigorous partial results

6 October 2026. This is a research proof attempt and a computational audit bundle,
not an independently refereed paper or a formal verification. **It does not
prove completeness for every odd order.**

The proof note establishes an elementary finite-etale quartic envelope at 2 for
every odd metric group, and a finite-etale saturated model of the normalized
characteristic-zero solution set. Conditional on the uploaded 4 October Stark
reciprocity preprint, it proves a full-coordinate ray-field generation theorem
for maximal-order arithmetic data and narrow-class injectivity when the
maximal-order quotient group is cyclic.

## Dependencies

Python 3.10 or later, SymPy, and a C++17 compiler (`g++`). The computations use
integer/finite-field arithmetic only. No network access is required.

## Reproduce the new exhaustive censuses

```sh
g++ -O3 -std=c++17 fast_census.cpp -o fast_census
python run_censuses.py
python check_new_orbits.py certificates/full_census_5x5.json
```

The first program enumerates all Fourier/zero-coordinate affine spaces within
the doubling-Frobenius locus and then checks reflection and every pentagon
equation. It checks its output against the archived full point sets. No sectors
are skipped. The second program enumerates all invertible 2-by-2 matrices over
F_5, retains the exact metric automorphisms, and checks their point orbits.

`full_census_3x3x3.json` completes a sector enumeration that was explicitly
incomplete in the earlier bundle. The resulting nonexistence is already reported
by Radchenko--Wheeler; this is a regression certificate, not a novelty claim.

`full_census_5x5.json` gives 16 labelled residual points on the split metric and
none on the anisotropic metric. Each fixed-zero sector is one orbit of size 8.
The proof note explains why injective reduction and arithmetic existence then
prove normalized weak completeness for the noncyclic group (Z/5)^2.

## First lifting-obstruction check

```sh
python check_mod4.py certificates/census_5_7_9.json \
  certificates/census_3x3.json certificates/full_census_5x5.json
```

This uses a separate exact implementation of the unramified coefficient ring
modulo 4. It Teichmueller-lifts the metric roots, uniquely lifts the quartic
system modulo 4, and checks all pentagon equations. All 50 input points pass.
**Passing modulo 4 is not a proof of lifting to characteristic zero.** The small
order 5,7,9 census files are included from the earlier audit bundle solely as
regression inputs; the new exhaustive runs are the two `full_census` files.

## Claims not established

No arbitrary-residue lifting theorem for the full unsaturated scheme; no
class-number upper bound for all odd N; no arbitrary-order or arbitrary-rank
arithmetic parametrization; no exhaustion of all near-group fusion categories.

The conditional arithmetic theorems use `stark-reciprocity.pdf`, supplied in the
conversation. That external preprint is not reproduced in this bundle.
