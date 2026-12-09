# The normalization coordinate at order seven

The October completeness discussion tested an integral version of the Radchenko–Wheeler classification conjecture. The following obstruction concerns a model carrying the unnormalized coordinate $E(0)=\sqrt{\varepsilon}$. The characteristic-zero scheme and the normalized dyadic model have different hypotheses. See the [odd-order progress manuscript](../dyadic-envelope/all_odd_progress.tex).

At $N=7$, set $K=\mathbf Q(\sqrt{77})$ and $\varepsilon=(9+\sqrt{77})/2$. Then
$$
u=\frac{\sqrt{11}+\sqrt7}{2},\qquad
u^{-1}=\frac{\sqrt{11}-\sqrt7}{2},\qquad u^2=\varepsilon .
$$
Thus $K(u)=L=\mathbf Q(\sqrt7,\sqrt{11})$. Indeed $u+u^{-1}=\sqrt{11}$ and $u-u^{-1}=\sqrt7$. The three quadratic subfields of this biquadratic extension have fundamental discriminants $28$, $44$ and $77$. The conductor–discriminant formula gives
$$
\operatorname{disc}(L)=28\cdot44\cdot77=94{,}864,\qquad
N_{K/\mathbf Q}(\mathfrak d_{L/K})
=\frac{94{,}864}{77^2}=16 .
$$
The extension ramifies above 2. A finite étale algebra over $\mathbf Z[1/77]$ has generic field factors unramified at 2. Such a factor cannot contain $L$. Consequently a generic algebraic point whose residue field contains this required coordinate obstructs finite étaleness of that integral model over $\mathbf Z[1/77]$. Inverting 2 removes this particular obstruction. Other primes and the actual defining ideal require their own analysis.

Run `gp -q verify.gp` from this directory. PARI computes the absolute field discriminants using maximal orders and factors the prime 2 directly in each field.
