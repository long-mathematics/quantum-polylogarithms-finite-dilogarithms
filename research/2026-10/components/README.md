# Odd-order pentagon components — 6 October 2026

This bundle accompanies `component_classification.pdf` and its LaTeX source.
It contains research proofs and exact computations, not a referee report or a
formally verified proof. It does **not** prove all-odd-order completeness.

## Mathematical claims and dependencies

The local results concern the explicitly normalized pentagon locus inside the
quartic envelope, and its saturation at 2. The coarse moduli scheme is split
finite etale over the unramified quadratic 2-adic ring. This is not a universal
flatness assertion for the unsaturated raw equations, nor a statement that all
coordinate fields are quadratic.

The arithmetic normalizer, separation, and automorphism theorems are uniform
for maximal-order arithmetic lattices at odd orders N >= 7, including noncyclic
groups. They use the full-coordinate ray-field generation argument from the
previous note and, explicitly, the asserted arithmetic theorems in the uploaded
4 October `stark-reciprocity.pdf`. They are therefore conditional on that input.
They do not extend without further proof to nonmaximal multiplier orders.

The completed new residual censuses cover all metrics on Z/3 x Z/9 and on
Z/N for N = 29, 31, 33, 35. No sectors are skipped. They prove weak completeness
on Z/3 x Z/9 using only the first Radchenko-Wheeler paper, and completeness at
the other four full orders conditional on the arithmetic input. The latter
four discriminants are fundamental, so only the maximal order occurs there.

## Files

- `component_classification.tex` / `.pdf`: statements, full arguments, limits.
- `census.py`: exact GF(2^d) arithmetic, doubling/Frobenius basis, Fourier
  elimination, and invocation of the exhaustive filtering engine.
- `census_engine.cpp`: exact Gray-code enumeration, reflection and all pentagons.
- `run_new.py`: all new groups and metric representatives.
- `check_orbits.py`: separate Python verification of every point, every equation,
  all metric automorphisms, orbit sizes, and stabilizers.
- `check_local_normalizers.py`: 16 exhaustive small-ring regressions for the
  local similarity lemma. The general proof is in the note.
- `class_numbers.py`: exact complete reduced-ideal cycles and norm-minus-one
  obstruction primes; h^+ = 2h for these fields.
- `regression.py`: new-engine comparison with the previous small point lists.
- `baseline/`: the two previous exact point-list files used for that comparison.
- `certificates/`: fields, complete points, sectors, orbits, class-number cycles.
- `SUMMARY.json`: concise result totals and dependency labels.
- `SHA256SUMS.json`: hashes of all other delivered files.

## Reproduction

Requires a C++17 compiler and Python with SymPy. This run used Python 3.13.5
and SymPy 1.14.0. The engine intentionally rejects field degrees >= 63;
this affects its range, not the completeness of any recorded census.

```sh
python -m pip install -r requirements.txt
g++ -O3 -std=c++17 -Wall -Wextra census_engine.cpp -o census_engine
python run_new.py
python check_orbits.py 3x9 29 31
python check_orbits.py 33 35
python check_local_normalizers.py
python class_numbers.py
python regression.py
pdflatex -interaction=nonstopmode -halt-on-error component_classification.tex
pdflatex -interaction=nonstopmode -halt-on-error component_classification.tex
```

Runtime entries are descriptive only and may change on reproduction. Re-running
`run_new.py` overwrites the census JSON files. Compare their algebraic data and
point sets, not elapsed seconds. A successful point checker alone verifies
membership, not exhaustive enumeration; exhaustiveness is supplied by the
complete affine-sector enumeration in `census.py` and `census_engine.cpp`.

The files in this bundle are new research artifacts. No repository was modified.
