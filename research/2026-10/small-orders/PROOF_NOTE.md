# Odd-order finite quantum dilogarithms: normalization, separation, and finite cases

Date: 6 October 2026.

## Status

This note contains a proof attempt with exact computational certificates. It is not an independent referee report or a formally verified proof. Its finite-field calculations use exact arithmetic, not numerical algebraic-number recognition. The cases N=5,7,9 were checked by two different exhaustive algorithms, including both metrics on (Z/3)^2.

The literal, unadjusted Galois-conjugacy conjecture is false by a normalization issue at N=5. The corrected, sign-normalized conjecture is proved here for N=5,7,9,11,15,17,19, using the finite-field census and RW I. N=13 follows additionally from Theorem 10 and Proposition 6 of the uploaded 4 October Stark-reciprocity preprint. No all-odd-order completeness theorem is claimed. The positive-lattice bijection, all-category classification, and global integral-model conjectures are not proved.

## 1. Normalization

Write s=sqrt(N)>0. The raw equation is

\[
\chi(x,y)E_xE_y=C+s^{-1}\sum_t q(t)E_{x-t}E_tE_{y-t},\qquad C\ne0.
\]

Ordinary Galois conjugation need not preserve the fixed choice of s. The natural action is

\[
 \sigma\star(q,E,C)=\left(\sigma q,\frac{s}{\sigma(s)}\sigma E,\sigma C\right).
\]

Equivalently, set U=E/s and D=C/N. Then

\[
 \chi(x,y)U_xU_y=D+\sum_tq(t)U_{x-t}U_tU_{y-t},
\]

and ordinary Galois acts on (q,U,D). The other identities are

\[
 U_0^2-U_0=N^{-1},\qquad Nq(u)U_uU_{-u}=1\ (u\ne0),
\]

\[
 \sum_v\chi(-u,v)U_v=\tau q(u)U_u,
 \quad \tau^3=N g_q,\quad g_q=\sum_vq(v)^{-1},
 \quad D=-N^{-1}\sum_v U_v.
\]

The corrected weak conjecture asserts that every (q,U) is, up to metric isomorphism, a Galois conjugate of an arithmetic (q_I,E_I/s).

### An exact normalization counterexample

Let zeta=exp(2*pi*i/5), s=sqrt(5), e=(s-3)/2. On Z/5 set

\[
 q(x)=\zeta^{3x^2},\qquad E(0)=e,\qquad E(x)=\zeta^{x^2}\ (x\ne0),\qquad C=e.
\]

All 25 raw equations hold. `verify_counterexample.py` checks them in Q[z]/(z^4+z^3+z^2+z+1), using s=1+2z+2z^4. The zero coordinate has minimal polynomial T^2+3T+1. Every positive arithmetic zero coordinate at N=5 is (3+sqrt(5))/2 and has minimal polynomial T^2-3T+1. Isomorphisms preserve zero, so this solution is not literally an ordinary Galois conjugate of any positive arithmetic E_I.

It IS a sign-normalized conjugate: apply zeta -> zeta^2 to RW's arithmetic E_a, then negate the resulting E. This is a defect of the literal formulation, not a non-arithmetic exotic point.

More generally, N=k^2-4 for any odd k>=3 gives the same issue. Every positive arithmetic zero value (k+sqrt(N))/2 is totally positive, whereas sign-normalized conjugation produces the negative raw zero value (sqrt(N)-k)/2.

## 2. A direct separation theorem for every odd N

RW I, Theorem 10, derives the exact identity

\[
 sE(2u)=E(u)^4+E(u)^2\sum_{t\ne0}q(t)E(u+t)E(u-t),\qquad u\ne0.
\]

Choose T containing one member of each pair {t,-t} in G minus zero. Since N is odd, no nonzero t equals -t. Rescaling gives

\[
 U(2u)=N U(u)^4+2Q_u(U),\quad
 Q_u(U)=N U(u)^2\sum_{t\in T}q(t)U(u+t)U(u-t). \tag{1}
\]

All coefficients are 2-adically integral. RW's unit theorem gives integrality of all coordinates. Alternatively, the minimum-valuation argument applied to (1), together with the monic equation for U_0, proves this integrality directly for algebraic solutions.

**Theorem 1 (injective reduction).** Fix an odd-order metric group, and embed the algebraic solution coordinates into an algebraic closure of Q_2. Two normalized characteristic-zero solutions U,V with identical coordinatewise residues are equal.

**Proof.** Normalize v(2)=1. If U differs from V, put d=min_x v(U_x-V_x)>0. The equations for the zero coordinate give

\[
 (U_0-V_0)(U_0+V_0-1)=0.
\]

The second factor is a unit, because the residues of U_0,V_0 agree and the residue characteristic is two. Thus U_0=V_0.

For integral a,b with v(a-b)>=d, binomial expansion gives

\[
 v(a^4-b^4)\ge\min(2+d,1+2d,2+3d,4d)>d.
\]

Also v(Q_u(U)-Q_u(V))>=d since Q_u is an integral polynomial. Subtracting (1) gives v(U(2u)-V(2u))>d for every u !=0. Doubling permutes G minus zero, contradicting the definition of d. QED.

This theorem does not use categorical lifting or a characteristic-two Leavitt construction. It gives uniqueness of a lift, not existence of a full-pentagon lift for every residual point.

### Intrinsic local Frobenius

Let m=exp(G), r=ord_m(2). The values q(u) have odd order dividing m. Inertia above two fixes q, and fixes the residues of U. Theorem 1 therefore shows that it fixes U itself. Thus the coordinates of U belong to the maximal unramified extension of Q_2.

Let Fr be arithmetic Frobenius on that extension. Both Fr^2(U)(u) and U(2u) solve the same normalized equations with metric q^4. By (1) they have the same reduction. Consequently

\[
 \boxed{\operatorname{Fr}^2(U(u))=U(2u).} \tag{2}
\]

Iteration shows Fr^(2r)(U)=U. In particular every U-coordinate lies in the unramified extension of Q_2 of degree 2r, and every residue lies in F_(4^r). This is local reciprocity at two for every abstract odd-order solution; it is not global Artin reciprocity or arithmetic completeness.

The Jacobian of the zero-coordinate equation and (1), at an integral solution, reduces to an invertible permutation matrix. With ring-level normalization of the raw equations, this also gives an elementary odd-order version of infinitesimal rigidity. One must still distinguish the raw integral model from its generic-fibre closure: special-fibre points alone do not imply flatness or existence of a full lift.

## 3. Exact finite-field census

Every reduction satisfies

\[
 \bar U(2u)=\bar U(u)^4,\quad
 \bar U_0^2+\bar U_0+1=0,\quad
 q(u)\bar U_u\bar U_{-u}=1\ (u\ne0),
\]

and the Fourier and full pentagon equations over F_(4^r). In characteristic two the Gauss sum g_q reduces to 1 by pairing u and -u. Thus the Fourier scalar has precisely three possible values, the cube roots of unity in F_4.

The space S of vectors satisfying U(2u)=U(u)^4 is an N-dimensional F_4-vector space. On a doubling orbit of length ell, its initial coordinate belongs to F_(4^ell), giving ell dimensions over F_4. The main program explicitly constructs this space, imposes the Fourier and zero-coordinate equations by exact binary linear algebra, enumerates the resulting finite affine space, then tests reflection and EVERY pentagon equation. No random sampling occurs.

`independent_small_check.py` instead enumerates multiplicative doubling-orbit parameters and reflection constraints directly; it does not use the linear-algebra search. The two algorithms give identical complete point sets at N=5,7,9 and both metrics on (Z/3)^2.

Counts below are LABELLED points per fixed metric representative, including both zero-coordinate sectors and all Fourier scalars. They are not lattice counts or isomorphism-class counts.

| N | G | metric representatives | points for each representative |
|---|---|---|---|
| 5 | Z/5 | q_a(x)=zeta_5^(a*x^2), a=1,2 | 5,5 |
| 7 | Z/7 | a=1,3 | 4,4 |
| 9 | Z/9 | a=1,2 | 4,4 |
| 9 | (Z/3)^2 | diag(1,1), diag(1,2) | 0,8 |
| 11 | Z/11 | a=1,2 | 8,8 |
| 13 | Z/13 | a=1,2 | 8,8 |
| 15 | Z/15 | a=1,2,7,11 | 8,8,8,8 |
| 17 | Z/17 | a=1,3 | 8,8 |
| 19 | Z/19 | a=1,2 | 4,4 |

For each case used below, `audit_orbits.py` checks transitivity under the EXACT metric automorphism group in the required scalar sectors.

Exploratory output for cyclic 21,23,25,27 is also included. The separate (Z/3)^3 output explicitly marks skipped large sectors; it is NOT an exhaustive nonexistence certificate and is not used in any theorem here.

## 4. Why the census proves small-order arithmetic completeness

A useful criterion is the following. Suppose every residual scalar sector contains a single orbit under metric automorphisms. If Galois conjugates of known arithmetic points reach every such scalar sector and metric type, then every characteristic-zero solution is arithmetic in the normalized sense. Indeed, reduce an arbitrary solution, match it to an arithmetic conjugate by a metric automorphism, and apply Theorem 1. This argument does NOT assume that arbitrary residual points lift.

For a cyclic odd-order group, let delta=(-1)^((N-1)/2). The quadratic Gauss sum satisfies g_q^2=delta*N. Hence

\[
 \kappa=\delta\tau/g_q\in\mu_3.
\]

Its residue is exactly the Fourier scalar used in the census. Let B=Q(zeta_N) and K=Q(sqrt(N(N+4))). The normalized zero coordinate is one of the two roots of T^2-T-1/N in K.

* At N=7 and 19, only kappa=1 occurs. Each fixed-zero sector has two points interchanged by x -> -x. K is not contained in B; the two zero-coordinate roots can therefore be exchanged while fixing the metric.
* At N=9 (cyclic), exactly one nontrivial kappa occurs for each fixed metric. It belongs to B. The same two-point argument applies, with K=Q(sqrt(13)) disjoint from B.
* At N=15, exactly one kappa occurs for each fixed metric, again in B. Each zero-coordinate sector is one four-point orbit under x -> b*x with b^2=1 mod 15. K=Q(sqrt(285)) is not contained in B.
* At N=11 and 17, kappa runs over both primitive cube roots. Each fixed (zero,kappa) sector is one two-point automorphism orbit. K is not contained in B(zeta_3): it ramifies at 5 for N=11 and at 7 for N=17, whereas B(zeta_3) does not. Thus zero-coordinate conjugation and kappa conjugation are independently available over B.
* At N=9 on (Z/3)^2, the anisotropic metric is empty. The split metric has one four-point orthogonal-group orbit at each zero coordinate. K=Q(sqrt(13)) is disjoint from Q(zeta_3), so both zero sectors are reached.

For cyclic groups, Galois automorphisms of Q(zeta_N) are transitive on the possible coefficients a in q_a(x)=zeta_N^(a*x^2), up to metric isomorphism. RW I supplies an arithmetic solution on every two-generator underlying group. Therefore these observations prove normalized weak completeness for N=7,9,11,15,17,19, including ALL abelian groups of those orders.

For N=5, use RW's two explicit arithmetic examples E_a and E_b in Section 4.3. Their metrics are respectively zeta_5^(4x^2) and zeta_5^(3x^2). The first has kappa=1; the second has primitive kappa (the eta multiplier of T^7 S is exp(pi*i/3)). The kappa=1 sector is a singleton for each fixed metric. The primitive-kappa sectors each contain two points interchanged by reversal. Galois conjugation of zeta_3, independently of Q(zeta_5), exchanges the two primitive-kappa sectors. Galois conjugation on Q(zeta_5) reaches both metric types, with the appropriate zero coordinate. The same separation argument proves normalized completeness at N=5.

These conclusions use RW I, not the October reciprocity preprint, and do not assert a lattice bijection or categorical exhaustion.

## 5. A class-field lower bound and the N=13 case

This section additionally assumes Theorem 10 and Proposition 6 of *Stark units for real quadratic fields and reciprocity laws*, dated 4 October 2026. It should retain that dependency until that preprint has received independent scrutiny.

Here is a uniform criterion for prime orders. Let p>=7 be prime and suppose p+4 is squarefree. Put D=p(p+4), K=Q(sqrt(D)), and epsilon=(p+2+sqrt(D))/2. Then O_K=Z[epsilon]. The unit epsilon is the least totally positive unit >1: a smaller such unit would solve a^2-D*b^2=4 with 0<a<p+2 and a positive integer b, which is impossible. There is no norm-minus-one unit, since otherwise epsilon would be its square, forcing p to be a square. Thus O_K^*= {+/- epsilon^j}.

The principal ideal f=(epsilon-1) has norm p and f^2=(p). Let H be the ray class field of modulus f*infinity_2. If h=h(K) is the ordinary class number, the ray class formula gives

\[
 [H:K]=h(p-1),
\]

because epsilon is 1 modulo f and the unit index for the ray conditions is two.

Every character odd at infinity_2 has nontrivial finite conductor: trivial finite conductor would violate the principal-unit relation at -1. Since f is prime, that finite conductor is exactly f. Consequently no extra Euler factor occurs, and the functional equation and nonvanishing at 1 give nonzero rank-one derivatives at 0. Proposition 6 of the reciprocity paper therefore makes the corresponding Stark unit a generator of H.

Take I=f and x=1. This is an arithmetic finite QD on O_K/f, a cyclic group of order p. There is no norm-minus-one unit, so the parameter t in the Stark formula is two. The Stark generator is

\[
 u=q(1)^{-1}E_I(1)^{-2}=\frac{q(1)^{-1}}{p U_I(1)^2}.
\]

Let F=K(zeta_p). It follows that F(U_I(1)) contains FH. Since H is real in the selected embedding, H intersect F is contained in F^+=K(zeta_p+zeta_p^{-1}). Therefore

\[
 [F(U_I(1)):F]\ge [FH:F]
 =\frac{[H:K]}{[H\cap F:K]}\ge 2h. \tag{3}
\]

All conjugates over F have the same metric and normalized zero coordinate. Theorem 1 says their reductions are distinct. Thus an exhaustive upper bound of 2h on the residual locus at fixed metric and zero coordinate proves equality and normalized arithmetic completeness.

For p=13, h(Q(sqrt(221)))=2. `reduced_ideals.py` enumerates the two ordinary reduced-ideal cycles:

\[
 [(1,13),(13,13)],\qquad [(5,9),(5,11),(7,9),(7,5)].
\]

The census gives exactly four points for each fixed metric and zero coordinate. Equation (3) supplies four distinct arithmetic conjugates. Hence all four points are arithmetic reductions, and separation proves normalized completeness at N=13. The other metric and zero sector follow by Galois conjugation, since K is disjoint from Q(zeta_13).

For comparison, the same criterion matches the prime-order census at p=7,11,17,19, whose ordinary class numbers are 1,2,2,1. Those cases also have the reciprocity-independent scalar-orbit proofs of Section 4.

## 6. The remaining uniform obstruction

For a fixed odd group and metric, the entire problem is reduced to an explicit finite locus over F_(4^r). What is NOT proved is a uniform identification of all those points with reductions of real-quadratic arithmetic points. At N=13 the scalar-orbit method alone leaves two automorphism orbits; the class-field lower bound supplies the extra global information. For nonmaximal orders and higher odd ranks, that global comparison has not been established here.

Theorem 1 proves injectivity, not universal surjectivity of reduction. ENO lifting of an unmarked category also does not, without additional work, prove that every reduced normalized coordinate presentation lifts to a full finite-QD presentation. These assertions must not be used to replace the missing classification.

Likewise, exact Frobenius at the single inert prime two does not prove global abelianity, an Artin law at all primes, or class-number completeness. The strong lattice parametrization and its precise quotient by orientations/automorphisms require separate work.

## Sources and dependencies

1. D. Radchenko and C. Wheeler, *Real quadratic fields and finite quantum dilogarithms I*, arXiv:2609.21892v2. Theorem 5 (normalization), Section 4.3 (arithmetic construction and N=5 examples), Theorem 10 and Corollary 5 (odd-order 2-adic identity and integrality).
2. Christopher D. Long, *Finite quantum dilogarithms*, repository draft, `long-mathematics/quantum-polylogarithms-finite-dilogarithms`, file `papers/finite_quantum_dilogarithms.tex`, blob `4a3cd84f156485193be7cddf98cf1cfcf9cd7df6`. Ring-level normalization informs the scheme interpretation; its general categorical rigidity theorem is not needed for the point-separation argument.
3. *Stark units for real quadratic fields and reciprocity laws*, 4 October 2026, uploaded `stark-reciprocity.pdf`, Theorem 10 and Proposition 6. Used only for Section 5 and the additional N=13 conclusion.
4. Standard finite-field arithmetic, quadratic Gauss sums, the ray class exact sequence, reduced real-quadratic ideals, and the functional equation/nonvanishing at 1 for nontrivial finite-order Hecke characters.
