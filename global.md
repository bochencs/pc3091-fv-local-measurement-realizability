# The original pair of coherent branches in #4216 cannot be read even globally

This is a supplement to [the fixed-preparation analysis](fixed.md) for PC-003091. We keep **all** the physical data in [#4216](https://github.com/OpenRSI-Foundation/physics-commons/issues/4216) including the original displacement test. We allow every effect on the global Hilbert space of that probe. No external record of its preparation is available.

## 1. Statement

Use the two equal-mass fields, positive smooth off-diagonal coupling \(\rho\), and system test \(f\) of [Section 3](fixed.md#3-a-compact-kleingordon-example). Use the same real \(f\) for the probe displacement. Write \(W_s,W_p\) for the Weyl operators, \(\Omega\) for the probe vacuum, and
\[
 \Theta(W_s(g)\otimes1)=W_s(Xg)\otimes W_p(Yg),\qquad
 e_\pm=W_p(\pm cf)\Omega,\qquad
 \sigma=\tfrac12(\omega_{e_+}+\omega_{e_-}).
\]
Here \(c\ne0\) may be any finite real number. In particular it may be the value in #4216 giving a phase \(i\) on the transferred Weyl operator. Denote by \(C_\pm\) the system channels for the respective pure preparations.

**Theorem.** The two branch maps \(C_\pm/2\) have the right total channel and both effects \(1/2\). No global probe POVM with the fixed preparation \(\sigma\) realizes these maps. For each fixed \(c\ne0\) the infimum of the operator-norm error of the first branch over all such readouts is strictly positive. This assertion gives no uniform numerical lower bound as \(c\) varies.

Thus the restricted processing region in #4216 can be removed for the impossibility assertion. The restriction to a fixed preparation is essential. The same coupling, with the same state on its active split factor but a different global preparation, realizes the prescribed pair in a bounded out-region by [the main theorem](refinement.md).

## 2. An obstruction from coherent vectors

Use the complex one-particle Hilbert space with inner product linear in the second slot. Denote the real-linear one-particle map by \(k\), normalized so that
\[
 \phi(h)\Omega=k(h),\qquad W_p(h)=e^{i\phi(h)},\qquad
 E(h,h')=2\operatorname{Im}\langle k(h),k(h')\rangle.
\]
We identify one-particle vectors with the first Fock sector. Let \(K\) be the closed real span of \(k(Yg)\) for real smooth compact tests \(g\) to the future in time of the coupling. Define
\[
                  \ell(h)=2\operatorname{Im}\langle c k(f),h\rangle
                  \qquad(h\in K).
\]
The following necessary condition holds for **any** such linear scattering. A global effect giving \(C_+/2\) requires a vector \(z\) with
\[
                     \langle z,h\rangle=\ell(h)\qquad(h\in K).
 \tag{1}
\]
In particular the left hand side must be real throughout \(K\).

Suppose \(T\) is such an effect, and write \(B=\Theta(1\otimes T)\). This positive contraction commutes with \(\Theta(A\otimes1)\) for all system observables \(A\). For a finite combination \(a=\sum_r\lambda_r W_p(Yg_r)\), fix a system unit vector \(x\) and put \(\eta_r=W_s(Xg_r)^*x\). Then
\[
 \sum_r\lambda_r\Theta(W_s(g_r)\otimes1)(\eta_r\otimes e_\pm)
                  =x\otimes a e_\pm.
\]
Evaluate the sum of the two quadratic forms of \(B\) on these vectors. Every term with indices \(r,s\) contains the sum of the two probe expectations of
\(\Theta(W_s(g_r)^*W_s(g_s)\otimes T)\).
The branch identity makes that sum the \(e_+\) expectation with \(T\) replaced by \(1\). Consequently
\[
 \|(1-B)^{1/2}(x\otimes a e_+)\|^2
       =\|B^{1/2}(x\otimes a e_-)\|^2 .
 \tag{2}
\]
The same equality holds for combinations of Weyl operators of labels in \(K\) by strong continuity. In fact it persists under any limit for which both vectors \(a e_\pm\) converge in norm.

For \(h\in K\), differentiate the Weyl group on these two coherent vectors, using difference quotients in (2). With \(\phi(h)\) now denoting the field of the one-particle label \(h\), one has
\[
        \phi(h)e_\pm=W_p(\pm cf)\big(h\pm\ell(h)\Omega\big).
\]
This follows from the Weyl relations on the vacuum. In particular (2) holds for \(a=1\pm(\phi(h)+i\phi(h'))\), with \(h,h'\in K\). No extension of the branch maps to unbounded operators is used.

If (1) fails, the rule \(h+ih'\mapsto\ell(h)+i\ell(h')\) cannot be a well-defined bounded complex-linear functional on \(K+iK\), by the Hilbert space extension and representation theorems. Hence there are \(h_n,h'_n\in K\) such that
\[
            h_n+i h'_n\longrightarrow0,\qquad
            \ell(h_n)+i\ell(h'_n)=1.
\]
Indeed the rule either has a nonzero value at zero or has unbounded ratio of absolute value to input norm. Complex rescaling of the pair is permitted by real linearity. With \(a_n=\phi(h_n)+i\phi(h'_n)\) we obtain \(a_n e_\pm\to\pm e_\pm\). Use \(1+a_n\) and \(1-a_n\) separately in (2). It follows that \(B(x\otimes e_+)=x\otimes e_+\) and \(B(x\otimes e_-)=0\). This is impossible since the vacuum overlap \(\langle e_+,e_-\rangle=\langle\Omega,W_p(-2cf)\Omega\rangle\) is nonzero. This proves the necessity of (1).

## 3. Which local labels lie in the transfer space?

We show that
\[
                k(C_c^\infty(\{\rho>0\},\mathbb R))\subset K.
 \tag{3}
\]
The strict positivity of the potential on the interiors of both rectangles is useful here. Write \(G\) for the free advanced Green operator. On \(L^2\) of the union of the rectangles put
\[
              L=\sqrt\rho\,G\sqrt\rho,\qquad d=\tfrac12\int\rho .
\]
The kernel bound \(|G|\le1/2\) on these rectangles gives \(\|L\|\le\|L\|_{\rm HS}\le d\le1/640\). The bound includes the two rectangles together. Consequently \(R=(1-L^2)^{-1}\) exists and \(\|R-1\|\le d^2/(1-d^2)<1\). For any late \(g\), eliminating the probe component in the two advanced equations gives exactly
\[
         \sqrt\rho\,u=R\sqrt\rho\,Gg,\qquad Yg=-\rho u .
 \tag{4}
\]

Let a one-particle vector \(w\) be symplectically orthogonal to \(K\). Its real distributional free solution \(v\) is defined by
\[
             \int v h=2\operatorname{Im}\langle w,k(h)\rangle
\]
for all real tests \(h\). This solution is locally square integrable and is approximable on the rectangles in \(L^2\) by smooth real free solutions. Indeed, in spatial momentum the two frequency parts have coefficients proportional to one-particle wave functions in \(L^2(dp)\) divided by \(\sqrt{\omega(p)}\), with \(\omega(p)=\sqrt{1+p^2}\). Approximation by smooth compact momentum functions gives convergence in spatial \(L^2\) uniformly on bounded time intervals.

Each approximating solution agrees there with \(Gg\) for a smooth compact late source \(g\). Cut off its Cauchy data outside a sufficiently large interval, preserving the solution on the rectangles by finite propagation. Multiply the resulting solution by a smooth time cutoff equal to one through the rectangles and zero at all sufficiently late times. Apply the free Klein–Gordon operator, producing the desired compact source in the late transition band. Advanced uniqueness gives the claim.

Symplectic orthogonality and (4) now yield
\[
                 0=\langle\sqrt\rho\,v,R\sqrt\rho\,Gg\rangle
         \quad\Longrightarrow\quad
                 0=\langle\sqrt\rho\,v,R\sqrt\rho\,v\rangle .
\]
Since \(\|R-1\|<1\), this forces \(\sqrt\rho\,v=0\). In particular \(w\) is symplectically orthogonal to all the labels in (3). Taking double symplectic complements proves (3), since the symplectic complement is the real Hilbert orthogonal complement followed by a quarter turn.

## 4. A one-sided frequency contradiction

Suppose (1) holds. By (3), for every real test \(h\) supported inside the right-hand open rectangle,
\[
                  \langle z,k(h)\rangle=c E(f,h).
 \tag{5}
\]
Fix a nonnegative nonzero real smooth spatial test \(\psi\) compactly supported inside its spatial interval. After smearing with \(\psi\), the left side as a distribution in time has a continuous representative \(F(t)\) with spectrum on one mass shell, say frequencies \(\omega(p)\ge1\) with exponential \(e^{it\omega(p)}\). Its momentum integral is absolutely convergent by Cauchy–Schwarz and rapid decay of \(\widehat\psi\). It is holomorphic in the upper half-plane and continuous up to the real axis. The opposite Fourier convention interchanges the two half-planes.

On \(|t|<1/16\) the right side is, up to the fixed overall sign,
\[
  H(t)=\frac c2\int \psi(x)f(s,y)
     J_0\left(\sqrt{(s-t)^2-(x-y)^2}\right)\,dx\,ds\,dy .
\]
All these pairs are strictly timelike and time ordered. This formula defines an **entire** function of \(t\) by the power series in \((s-t)^2-(x-y)^2\), locally uniformly under the integral. It is real on the entire real axis, and nonzero on the given open interval by the positive kernel bound in [Section 3](fixed.md#3-a-compact-kleingordon-example). Only the analytic continuation of this local formula is used outside the interval.

By (5), after fixing the sign, \(F-H\) vanishes on that open boundary interval. Schwarz reflection across the interval and the identity theorem show \(F=H\) throughout the half-plane. Thus \(F\) is real on the entire real axis. A real tempered distribution has symmetric frequency support, whereas the support here is contained in \([1,\infty)\). Hence \(F=0\), a contradiction. This excludes (1) and proves exact impossibility.

Finally the effect interval in the global probe von Neumann algebra is ultraweakly compact. The branch map depends continuously on \(T\) in the pointwise ultraweak topology by normality. If the infimum norm error were zero, a convergent subnet of effects would realize the branch exactly. Thus there is a positive error for each fixed nonzero \(c\). The coin readout still realizes the two specified effects together with the specified total.


## 5. Opposite approximation limits for two fixed processing regions

Let \(R\) be the original left-hand region in #4216. Write \(d_P(c)\) for the infimum **cb** error on the first branch over all effects in a specified probe algebra \(P\), and use \(d_{\rm all}\) for the global algebra. The error on the complementary branch is identical because the total is fixed. There is a second, fixed, bounded out-region \(S\), spacelike to both interaction components, for which
\[
 \begin{split}
       &\lim_{|c|\to\infty} d_{\mathcal B(R)}(c)=1/2,\\
       &0<d_{\rm all}(c)\ \le\ d_{\mathcal B(S)}(c)
                 \ \le\ \Pr\{N(0,1)>\gamma |c|\}
                 \qquad (0<|c|<\infty)
 \end{split}
 \tag{6}
\]
with a constant \(\gamma>0\). The limits and positivity hold also for the ordinary map norm.

For the first line, put \(h=Yf\) and use \(E(f,h)\ne0\) from [the transfer estimate](fixed.md#3-a-compact-kleingordon-example). Take a nonzero real \(\epsilon\) of magnitude \(\pi/(2|cE(f,h)|)\). For \(T\in\mathcal B(R)\) one has
\[
            [1\otimes W_p(cf),\Theta(1\otimes T)]=0.
\]
Indeed for Weyl generators in \(R\) the added sources in the inverse evolution are supported only in the left rectangle by finite propagation. Both that rectangle and \(R\) are spacelike to the support of \(f\). Normality extends the commutation to the full local algebra. For input \(W_s(\epsilon f)\) the two displaced expectations contributing to the branch therefore have opposite phases \(i,-i\) and cancel. The prescribed first branch has norm
\(\tfrac12|\langle\Omega,W_p(\epsilon h)\Omega\rangle|\)
on this input, tending to \(1/2\) as \(|c|\to\infty\). This recovers the obstruction of #4216. The coin readout has cb error \(\|C_+-C_-\|_{\rm cb}/4\le1/2\), proving the first line.

For the second line take the small open diamond
\[
                     S=\{|t-1/4|+|x-18/5|<1/200\}.
\]
It is spacelike to both interaction components. It lies strictly to the chronological past of the support of \(f\). Indeed the time gap to that support is at least \(3/4-1/16-1/200\), exceeding the maximum spatial gap \(3/5+1/16+1/200\). Choose any nonnegative nonzero real smooth test \(r\) supported in \(S\). The same strictly positive Bessel kernel gives \(E(f,r)\ne0\). The measurement of the smeared field \(\phi(r)\) in the respective coherent states has Gaussian laws with means \(\pm c E(f,r)\) and variance \(\|k(r)\|^2\), by the vacuum Weyl characteristic function. Take the effect \(T\) projecting onto the half-line containing the first mean. It belongs to \(\mathcal B(S)\) by the spectral theorem, and
\[
  \omega_{e_+}(1-T)=\omega_{e_-}(T)=q(c)
       =\Pr\{N(0,1)>\gamma |c|\},\qquad
               \gamma=|E(f,r)|/\|k(r)\|>0.
\]

Write \(L_\pm(A,T)=(\mathrm{id}\otimes\omega_{e_\pm})\Theta(A\otimes T)\). Since scattering acts trivially on \(1\otimes\mathcal B(S)\), the two CP maps \(L_+(\cdot,1-T)\) and \(L_-(\cdot,T)\) each take \(1\) to \(q(c)1\). Their cb norms equal \(q(c)\). Hence
\[
 \left\| \tfrac12\big(L_+(\cdot,T)+L_-(\cdot,T)\big)-C_+/2\right\|_{\rm cb}
 =\tfrac12\left\|L_-(\cdot,T)-L_+(\cdot,1-T)\right\|_{\rm cb}
 \le q(c).
\]
This estimate needs no assumption of independence of the two local probe algebras in either coherent state. The effects of this binary readout are **exactly** \(1/2\) each. The positive lower inequality follows from Section 4. If a late processing region is preferred, a fixed bounded late region whose development covers \(\overline S\) permits the same measurement by time-slice. The preparation varies with \(c\) throughout the comparison, as in the sharp family of #4216.

