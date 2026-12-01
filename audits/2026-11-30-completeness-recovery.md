# October completeness work and the deposited reciprocity theorem

**Finding, November 30, 2026.** The October 10 deposit supplies the arbitrary-pseudolattice Artin law, the period-power identity, and the signed-homothety formulas assumed in §6 of the October 7 working note. The note's Theorems 6.4, 6.8, and 7.1 can cite those results in the deposited preprint. The working note supplies its own arguments for field generation and separation. The finite checks reproduced at orders 21 and 25 give the upper bounds used in Theorem 7.1. A uniform upper bound at arbitrary odd order remains open. [October 7 note](../research/2026-10/october-7/manuscript/quantum_completeness_progress.pdf) · [October 10 deposit](https://hexagonmath.org/2610.00186v1)

## Subsequent proof correction

The independent audit of Theorems 6.4 and 6.8 found a missing sign case in the use of Kopp's limit formula. At an order-seven coordinate for the maximal order at 21, the determinant-one stabilizer has a totally negative generator. Positive homothety and reflection settle every such coordinate directly. With this correction the field-generation and separation arguments give the lower bounds needed at 21 and 25. A separate exact enumeration reconstructed all 72 labelled residual points, and a PARI/GP check verified all four ray degrees. [Corrected manuscript, proof audit and reproducible checks](2026-11-30-separation/README.md)

## Which version was used?

The SHA-256 recorded in the October 7 provenance for the October 4 reciprocity manuscript matches the attachment from the earlier chat and the PDF on Radchenko's website. The predecessor's TeX source also matches the hash in the October 7 provenance. The deposited PDF has different bytes. Its first page identifies the mathematical content with the October 4 version. Comparison of the two texts confirms the statements below at the same theorem and equation numbers. The deposit revises some proof exposition, including the index computation at the beginning of §8. [Recovered provenance](../research/2026-10/october-7/PROVENANCE.json) · [File hashes](../verification/october-recovery/recovery.json) · [October 4 manuscript](https://www.danrad.net/papers/stark-reciprocity.pdf) · [Deposited PDF](https://hexagonmath.org/pdf/2610.00186v1)

## External assumptions and their uses

| Use in the recovered notes | Source in the deposit | Applicability |
|---|---|---|
| Artin action on all coordinates for every multiplier order | Theorem 2, Theorem 9 and Corollary 1, with §8 and Lemma 8 for the common marking and Gaussian | Take an integral invertible ideal coprime to the conductor and the chosen common auxiliary level. Arithmetic Artin sends the marked lattice to its inverse-ideal translate. The formula acts on the ratio to the value at zero. It applies to nonmaximal orders. |
| Replace a primitive fixing period by a power | Proposition 2, equation (8) | The identity is on the subgroup fixed by the original period and holds for every positive integral power. In §6.3 the unit chosen at the individual coordinate fixes its class. The same identity applies on its translated lattice. |
| Compare lattices related by scaling at either real embedding | Equation (1) and Appendix B, Proposition 8. Proposition 1, equation (4), supplies reflection. | Positive scaling preserves the marked function. With signs positive/negative it inverts the value at a nonzero coordinate. With signs negative/positive it inverts the value at the negative argument. The zero coordinate has its own fixed convention. |
| Distribution, unit status and positivity used by the October 6 maximal-order and small-order arguments | Proposition 3 and Appendix A, Theorems 1/5 and 3/10, §9 and Proposition 6 | The distribution factor has absolute value one. The Stark assertions in §9 concern ideals of the maximal order. Proposition 6 describes a fixed field in terms of odd characters with nonvanishing derivative. The older proof supplies the required nonvanishing at exact conductor. |

[Deposited paper, §§2–3](https://hexagonmath.org/pdf/2610.00186v1#page=2) · [§§8–9](https://hexagonmath.org/pdf/2610.00186v1#page=13) · [Appendix B](https://hexagonmath.org/pdf/2610.00186v1#page=20)

## Normalization and descent

Write $S$ for the multiplier order, $I=\delta S$, $\delta=\epsilon-1$, and $A_I(x)=E_I(x)/E_I(0)$. The arithmetic choice is $E_I(0)=\sqrt{\epsilon}>0$. For a common abelian extension of $K$ containing the values, complex conjugation fixes the selected real embedding of $K$ and commutes with its Artin action. Hence, with $W_I(x)=|E_I(x)|^2$, one has

$$
 W_I(x)=\epsilon A_I(x)\overline{A_I(x)},\qquad
 \operatorname{Art}(\mathfrak a)W_I(x)=W_{\mathfrak a^{-1}I}(x).
$$

The possible sign on $\sqrt{\epsilon}$ has disappeared. Theorem 2 initially bounds the field of an individual normalized value by a narrow order-ray field at its **integer** additive order. The October 7 field $H_S$ uses the **ideal** $\delta S$ and only the second real place. For descent, take a principal ray generator congruent to one at that level, locally a unit at the other conductor primes, and positive at the second embedding. It fixes the marked residue classes. If it is negative at the first place, Proposition 8 and reflection give $|E_I(-x)^{-1}|^2=W_I(x)$ for $x\ne0$. Positive homothety deals with the other sign. Thus the action on $W$ factors through this smaller ray group. This gives containment and the stated action. Equality with $H_S$ needs the character-detection argument in the working note. [Recovered §6](../research/2026-10/october-7/manuscript/arithmetic_separation.tex)

The external analytic input to equality is Kopp's Theorem 1.1 for quadratic orders and Proposition 6.5 for partial zeta functions. The working note supplies the local nonvanishing choices and the passage from the marked tuple to unmarked lattice classes. One citation needs updating when preparing a new edition. The opening of §6 attributes the invertibility of a quadratic lattice over its multiplier order to a fact used in §8 of the October 4 PDF. The deposit now uses a local proof of the required index there. Kopp's Proposition 3.13 states exactly the general lattice fact. The recovery audit checked the external inputs and the descent above. The subsequent independent proof audit gives the stabilizer correction and checks the remaining steps in the uniform separation argument. [Kopp, §§1.4, 3.3 and 6.3](https://arxiv.org/html/2411.06763v3)

## Reconciliation with the two manuscripts

The October 1 finite paper fixes $(G,q)$ and a number field containing $s=\sqrt N$ and the values of $q$. Its Theorem 3.1 gives finite étaleness of the actual localized raw ideal in characteristic zero. In the recovered work the change of variables is $U=E/s$, $D=C/N$. Ordinary Galois conjugation acts on $(q,U,D)$. In raw coordinates the action on $E$ includes $s/\sigma(s)$. On the arithmetic branch $U_0=\epsilon/(\epsilon-1)$, whereas $A_I(0)=1$. Confusing these normalizations changes the Galois-orbit question. For $N\ge5$ the raw complex solutions satisfy the standard normalization by the October 1 finite paper's normalization alternative. Its exceptional raw points at orders 3 and 4 are outside the later odd-order argument. [Finite manuscript](../papers/finite_quantum_dilogarithms.tex) · [Recovered normalization](../research/2026-10/october-7/manuscript/quantum_completeness_progress.tex)

The later integral argument uses a finite étale quartic envelope $B$ at 2 and its saturated full-pentagon quotient $B/(J:2^\infty)$. Saturation retains components that survive in characteristic zero. A solution modulo 2 of the unsaturated equations can require a separate lifting argument. At orders 21 and 25, the census and arithmetic coverage give the stronger conclusion for the unsaturated normalized quotient inside the envelope. Neither degree nor multiplicity at a fixed labelled metric can be read off from the narrow class number alone. The counts below quotient by metric isometries and combine all metric types on the specified group. [Proof and census interpretation](../research/2026-10/october-7/manuscript/certificates_and_target.tex)

| Group | Labelled residual points, both zero roots | Classes per zero root | Positive arithmetic classes by multiplier conductor |
|---|---:|---:|---|
| $\mathbb Z/21$ | 40 | 6 | 2 at conductor 1 and 4 at conductor 5 |
| $\mathbb Z/25$ | 16 | 4 | 4 at conductor 5 |
| $(\mathbb Z/5)^2$ | 16 | 1 | 1 at conductor 1 |

The lower bound follows from the corrected separation argument. The exhaustive residual counts give a matching upper bound because genuine classes reduce injectively. The elementary order-25 weak-completeness argument already works using the original arithmetic existence theorem and the census. The October 6 component note similarly treats $\mathbb Z/3\times\mathbb Z/9$ without the October reciprocity input and treats orders 29, 31, 33, 35 using maximal-order separation. The small-order audit singles out order 13 for a separate application of Theorem 10 and Proposition 6. The even-order companion checks six specified rows, four at order 8 and two at order 12. [Component note](../research/2026-10/components/component_classification.pdf) · [Small-order proof](../research/2026-10/small-orders/PROOF_NOTE.md) · [Even-order comparison](../research/2026-10/evans-gannon/PROOF_NOTE.md)

For general odd $N\ge7$, the remaining statement is $c_G\le h_G^{\rm arith}$, where $c_G$ counts genuine coarse classes per zero root and the right side sums narrow class numbers over multiplier orders giving the specified group. The October 7 argument gives the reverse inequality using the now-identified reciprocity input. The functional manuscript addresses functional relations at a fixed irrational parameter. Its specialization problem, including identifying the kernel of a proposed arithmetic specialization, remains separate. [October 7, §8](../research/2026-10/october-7/manuscript/certificates_and_target.tex) · [Functional manuscript](../papers/quantum_polylogarithms.tex)

## Recovery and reproduction

All five recovered ZIPs passed CRC checks. All 121 SHA-256 entries in their original manifests matched. The separately downloaded October 7 PDF differs in bytes from the PDF packaged in the ZIP. Both yield identical text with layout-preserving Poppler extraction. The imported trees preserve the archive contents, including their historical reports. Reruns used separate working copies. The October 7 and predecessor bundles originated in the October 6–7 research chats. A separate Claude archive mentioned in a pasted message was unavailable and supplies no evidence for this audit. [October 7 chat](https://chatgpt.com/c/6ac5a470-5f60-83ea-8049-48ad202051f4) · [October 6 odd-order chat](https://chatgpt.com/c/6ac4fa4b-799c-83e9-9063-2214bbe6ec81) · [October 6 even-order chat](https://chatgpt.com/c/6ac533d1-cea8-83ea-9266-f8fb7141e1da)

| Material | Checks run in this recovery |
|---|---|
| October 7 | Full 11-job runner, including the gcds, cyclic and elementary censuses, rank-three census, divided obstruction and arithmetic counts. The regenerated certificate data agree with the originals after excluding elapsed times. [Run](../verification/october-recovery/oct7-rerun.txt) |
| October 6 component classification | Full enumeration on 16 metrics, point and orbit checkers, local normalizers, class numbers and baseline regressions. [Run](../verification/october-recovery/oct6-components.txt) |
| Earlier odd-order work | Both new full censuses, orbit check and mod-4 check in the dyadic bundle. In the initial small-order audit, the counterexample, independent small check, reduced ideals and saved-point orbit checks were rerun. Its exploratory partially skipped sectors are identified in its README. [Dyadic run](../verification/october-recovery/oct6-early.txt) · [Small-order checks](../verification/october-recovery/oct6-first.txt) |
| Evans–Gannon | Full six-row driver, including the inconsistent printed row, corrected row, exact equations, Galois comparisons and numerical phase check. [Run](../verification/october-recovery/oct6-eg.txt) |
| October 1 repository | Its existing `make verify-exact` target passed. The sole generated tracked difference was the recorded mpmath version. [Run](../verification/october-recovery/repo-exact.txt) |

To reproduce the October 7 checks, copy `research/2026-10/october-7` to a writable working directory and run `python3 check_manifest.py` followed by `python3 reproduce.py` there. The runner rewrites the generated certificates and reports. The other four directories retain their own reproduction instructions. [Original instructions](../research/2026-10/october-7/README.txt)
