# Exact arithmetic counts at orders 21 and 25

This note certifies the class numbers, units, periods, and finite additive groups
for the multiplier orders occurring when $N=21$ or $N=25$. All calculations
use integers. The script `arithmetic_counts_21_25.py` independently checks the
quadratic ring arithmetic, conductor unit indices, Smith forms, reduction
periods, and complete primitive reduced-ideal cycles. Its output is
`arithmetic_counts_21_25.json`.

The arithmetic calculations are unconditional. Their interpretation as lower
bounds for distinct quantum dilogarithms uses the existing arithmetic
construction and the new all-multiplier arithmetic separation theorem, with
the latter's explicitly stated preprint inputs. This note does not supply a
finite-field upper bound.

## Results

Write $K=\mathbf Q(\sqrt d)$, $\omega=(1+\sqrt d)/2$,

\[
S_c=\mathbf Z+c\mathcal O_K,\qquad
\epsilon=\frac{N+2+\sqrt{N(N+4)}}2,\qquad
\delta=\epsilon-1,\qquad
\epsilon=\eta_{S_c}^{t_c},
\]

where $\eta_{S_c}>1$ generates the totally positive unit group.
Here $N(N+4)=25d$, so the multiplier orders are exactly $S_1,S_5$.

| $N$ | $d$ | $c$ | $h(S_c)$ | $h^+(S_c)$ | Norm $-1$ unit? | $t_c$ | $S_c/\delta S_c$ |
|---:|---:|---:|---:|---:|:---:|---:|:---|
| 21 | 21 | 1 | 1 | 2 | No | 2 | $\mathbf Z/21$ |
| 21 | 21 | 5 | 2 | 4 | No | 1 | $\mathbf Z/21$ |
| 25 | 29 | 1 | 1 | 1 | Yes | 1 | $(\mathbf Z/5)^2$ |
| 25 | 29 | 5 | 2 | 4 | No | 1 | $\mathbf Z/25$ |

## 1. Fundamental units and maximal class numbers

In each field put $u=(5+\sqrt d)/2=2+\omega$. For $d=21$,

\[
\operatorname{Nm}(u)=1,\quad
\epsilon=u^2=9+5\omega,\quad \delta=8+5\omega.
\]

There is no norm $-1$ unit: the equation $a^2-21b^2=-4$ would give
$a^2=2\pmod3$. Every unit greater than one is
$(a+b\sqrt{21})/2$, with positive integers $a,b$ and
$a^2-21b^2=4$. The expression

\[
\frac{\sqrt{21b^2+4}+b\sqrt{21}}2
\]

is strictly increasing for $b\ge1$, and $b=1$ yields $a=5$.
Consequently $u$ is the smallest unit greater than one, and generates the
totally positive unit group.

For $d=29$,

\[
\operatorname{Nm}(u)=-1,\quad
\epsilon=u^2=11+5\omega,\quad \delta=10+5\omega.
\]

A unit greater than one again has $a,b>0$, and its value is at least
$(\sqrt{29b^2-4}+b\sqrt{29})/2$. This lower bound is strictly increasing
for integral $b\ge1$, with equality at $b=1,a=5$. Thus $u$ is the
fundamental unit, while $u^2=\epsilon$ generates the totally positive
units. These arguments also prove $\mathcal O_K^\times=\{\pm u^n:n\in
\mathbf Z\}$: division by powers of the least unit reduces every positive
unit to the interval $[1,u)$.

For both fields the real quadratic Minkowski bound is
$\sqrt d/2<3$. Every ordinary ideal class has an integral representative
of norm $1$ or $2$. But

\[
\omega^2-\omega-(d-1)/4=0
\]

reduces to $X^2+X+1$ modulo $2$, so $2$ is inert. No ideal has norm
$2$, and both ordinary class numbers equal one. The narrow class number is
$h$ if a norm $-1$ unit exists and $2h$ otherwise. Hence

\[
h^+(\mathcal O_{\mathbf Q(\sqrt{21})})=2,\qquad
h^+(\mathcal O_{\mathbf Q(\sqrt{29})})=1.
\]

## 2. Conductor five and the narrow class-number formula

The standard change-of-order exact sequence, with either no real places or
both real places included, gives

\[
1\longrightarrow
\mathcal O_K^{\times,\Sigma}/S_5^{\times,\Sigma}
\longrightarrow
(\mathcal O_K/5\mathcal O_K)^\times/(\mathbf Z/5)^\times
\longrightarrow \operatorname{Pic}_{\Sigma}(S_5)
\longrightarrow \operatorname{Pic}_{\Sigma}(\mathcal O_K)
\longrightarrow1.
\]

For a primary reference, specialize Kopp, *The Shintani–Faddeev modular
cocycle*, [arXiv:2411.06763v3, Theorem 3.3](https://arxiv.org/html/2411.06763v3),
with the two moduli equal to the respective unit ideals and the auxiliary
ideal $5\mathcal O_K$. The same set of real places is used for both
orders. Thus no extra sign factor occurs in this change-of-order sequence.

The prime $5$ splits in both fields. The local quotient in the middle is

\[
(\mathbf F_5^\times\times\mathbf F_5^\times)
/\operatorname{diag}(\mathbf F_5^\times),
\]

of order $4$. Membership in $S_5$ means precisely that the two residue
coordinates are equal.

For $d=21$, the two values of $\sqrt{21}$ modulo $5$ are $1,-1$,
so the values of $u=(5+\sqrt{21})/2$ are $3,2$. Their ratio is $-1$,
of order two. Therefore the all-unit and positive-unit indices are both
two, and

\[
S_5^\times=\{\pm u^{2n}\},\qquad
S_5^{\times,+}=\langle u^2\rangle=\langle\epsilon\rangle.
\]

It follows that $h(S_5)=4/2=2$ and $h^+(S_5)=2\cdot4/2=4$.

For $d=29$, the two values of $\sqrt{29}$ are $2,-2$, and the
values of $u$ are $1,-1$. The all-unit index is again two. But $u$
has norm $-1$; its square already generates the full maximal totally
positive unit group. Hence the positive-unit index is one, and

\[
S_5^\times=\{\pm u^{2n}\},\qquad
S_5^{\times,+}=\mathcal O_K^{\times,+}=\langle\epsilon\rangle.
\]

In particular $S_5$ has no norm $-1$ units, although the maximal order
does. Therefore $h(S_5)=4/2=2$ and $h^+(S_5)=1\cdot4/1=4$.
The distinction between the two unit indices is essential here.

## 3. Finite groups and exact stabilizer periods

Since $\omega^2=\omega+m$, $m=(d-1)/4$, multiplication by
$a+b\omega\in S_c$ in the basis $(1,c\omega)$ is

\[
\begin{pmatrix}a&m b c\\b/c&a+b\end{pmatrix}.
\]

Consequently the four matrices for $\delta$ are

\[
\begin{array}{c|c|c}
N&c&M_\delta\\\hline
21&1&\begin{pmatrix}8&25\\5&13\end{pmatrix}\\
21&5&\begin{pmatrix}8&125\\1&13\end{pmatrix}\\
25&1&\begin{pmatrix}10&35\\5&15\end{pmatrix}\\
25&5&\begin{pmatrix}10&175\\1&15\end{pmatrix}.
\end{array}
\]

All have determinant $-N$. The gcd of their entries is, respectively,
$1,1,5,1$, giving Smith invariants
$(1,21),(1,21),(5,5),(1,25)$.

The periods $t_c$ follow from the fundamental units above. To also check
their reduction interpretation directly, at $N=21,c=1$ the unit $u$
reduces to $13\pmod{21}$: the relation $8+5\omega=0$ gives
$\omega=11\pmod{21}$. Thus $u\ne1$ modulo $\delta$, whereas
$u^2=\epsilon=1$. Its reduction order is exactly two. In each of the
other three cases the positive generator is $\epsilon$, and its reduction
order is one. The script checks these assertions by exact membership in the
integer column lattice of $M_\delta$.

## 4. Independent reduced-ideal cycle cross-check

For each order discriminant $D=c^2d$, enumerate all pairs $a,b>0$ with

\[
0<b<\sqrt D,\quad b^2\equiv D\pmod{4a},\quad
\gcd\left(a,b,\frac{b^2-D}{4a}\right)=1,\quad
|2a-b|<\sqrt D<2a+b.
\]

These are the primitive reduced ideals, represented by
$[a,(b+\sqrt D)/2]$. Reduction has the exact integer formula

\[
k=\left\lfloor\frac{b+\sqrt D}{2a}\right\rfloor,
\qquad b'=2ak-b,\qquad a'=\frac{D-(b')^2}{4a}.
\]

Since $D$ is nonsquare, replacing $\sqrt D$ by $\lfloor\sqrt D\rfloor$
inside this floor is exact. All inequalities are checked by squaring. The
cycles, one per ordinary ideal class, are:

| $D$ | Complete primitive reduced-ideal cycles |
|---:|:---|
| 21 | $[(1,3),(3,3)]$ |
| 29 | $[(1,5)]$ |
| 525 | $[(1,21),(21,21)]$; $[(3,21),(7,21)]$ |
| 725 | $[(1,25),(25,25)]$; $[(7,19),(7,23),(13,19),(13,7)]$ |

These agree with the independent Minkowski and change-of-order calculations.

## 5. How these enter the completeness comparison

Under the arithmetic construction and separation inputs, each positive narrow
class gives one unmarked positive arithmetic solution, with stabilizer order
$t_c$. The second normalized zero root gives a disjoint conjugate family.
Therefore the arithmetic lower counts are:

| Additive group | Positive unmarked classes | Unmarked classes, both zero roots | Labelled points, all metrics and both roots |
|:---|---:|---:|---:|
| $\mathbf Z/21$ | $2+4=6$ | $12$ | $2(2\cdot4/2+4\cdot4)=40$ |
| $(\mathbf Z/5)^2$ | $1$ | $2$ | Match to its existing split-metric census |
| $\mathbf Z/25$ | $4$ | $8$ | $2\cdot4\cdot2=16$ |

The cyclic metric automorphism orders used here are $4$ at $21$ and
$2$ at $25$. Indeed, for a nondegenerate cyclic quadratic form an
automorphism is multiplication by $r$ with $r^2\equiv1\pmod N$. There are
four such residues modulo $21$ and two modulo $25$.

The labelled totals in this table are aggregated over all metric isometry
types. In particular, no equality of the two zero-root counts at a fixed
metric is inferred. For $N=21$, the quadratic field is contained in the
cyclotomic field; conjugating the zero root can also change the metric type.
The total across all additive groups of order $25$ is $5$ positive
unmarked classes, or $10$ including both zero roots.
