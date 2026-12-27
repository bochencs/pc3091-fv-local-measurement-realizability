# PC-003091. A sharp global readout error with two massive fields

**Result.** Keep the two fields, the bounded region and the smooth bilinear coupling of Qian and Yu [#4216](sources/proof4216.md). There is a single fixed, initially independent normal probe preparation and a prescribed binary instrument for which
\[
 \min_{0\le T\le 1}\|I_+-J_T\|
   =\min_{0\le T\le 1}\|I_+-J_T\|_{\rm cb}=\tfrac12 .
 \tag{1}
\]
Here \(T\) ranges over **all global effects of the probe**. The first norm is the operator norm of a map. The corresponding outcome probabilities and total channel are simultaneously attainable. Even one fixed system test in the measurement region witnesses the lower bound.

This changes the preparation and prescribed branches in #4216. For the original coherent pair see the separate [global obstruction](global.md). The exact half-error result here uses spectral localization. A version with locally faithful coherent mixtures approaches the same value. No preparation record or auxiliary system correlated with the initial probe is accessible. No common energy bound is imposed on the system input states.

## 1. Two transferred modes

Fix the real mass-one Klein–Gordon system and probe on \(1+1\) Minkowski space in the product vacuum representation. Let \(P=\partial_t^2-\partial_x^2+1\), and put
\[
 b(z)=\begin{cases}\exp[-1/(1-z^2)]& |z|<1,\\0& |z|\ge 1,\end{cases}
 \qquad
 \rho(t,x)=\tfrac1{10}\sum_{a=\pm3} b(16t)b(16(x-a)).
\]
Couple the fields by the symmetric off-diagonal multiplication potential \(\rho\). Its compact support \(K\) lies in \(O=\{|t|+|x|<5\}\). The right and left rectangles of \(K\) are mutually spacelike.

Use the Weyl convention \(W(g)W(h)=e^{-iE(g,h)/2}W(g+h)\), with \(E(g,h)=\int g(Eh)\). The normal scattering automorphism satisfies
\[
 \Theta(W_s(g)\otimes1)=W_s(Xg)\otimes W_p(Yg).
 \tag{2}
\]
For real compact test sources later in time than \(K\), the classical formula is
\[
 u_g=Gg-G(\rho v_g),\quad v_g=-G(\rho u_g),\quad
 Xg=g-\rho v_g,\quad Yg=-\rho u_g .
 \tag{3}
\]
Here \(G\) is the advanced Green operator. These are the bilinear equations of Fewster and Verch, arXiv:1810.06512, §4 and Appendix D, with the species interchanged. The induced map on canonical coordinates is symplectic by the conserved current. To check spatial implementation, use free interaction coordinates \((\omega^{1/2}\phi+i\omega^{-1/2}\dot\phi)/\sqrt2\), \(\omega(p)=\sqrt{1+p^2}\). The perturbation kernels are proportional, up to phases and species interchange, to
\(\widehat{\rho_t}(p\pm q)/\sqrt{\omega(p)\omega(q)}\).
Their Hilbert–Schmidt norms are integrable in time by Plancherel, compact support, and
\(\int dp/(\omega(p)\omega(k-p))\le\pi\) by Cauchy–Schwarz. The integral equation bounds the propagator by the exponential of the integrated generator norm. Inserting that bound into the same equation makes its difference from the identity Hilbert–Schmidt. The inverse has the same property. Shale's criterion gives the normal implementation of (2).

We will use real tests \(f,r\) satisfying
\[
 E(Xr,Xf)=0,\qquad E(Yr,Yf)\ne0,\qquad W_s(Xf)\text{ nonscalar}.
 \tag{4}
\]
Here is a direct construction. Set \(f(t,x)=b(16(t-1))b(16(x-3))\) and \(F=\int f>0\). Only the right rectangle contributes to \(Yf\), by finite propagation. The advanced kernel is \(J_0(\sqrt{\Delta t^2-\Delta x^2})/2\) in the backward cone and zero outside. Between the right rectangle and the source, every pair is timelike with proper time at most \(9/8\). The alternating series for \(J_0\) gives \(F/4\le Gf\le F/2\) there. On the two rectangles the absolute kernel bound is \(1/2\). Thus, with \(d=\tfrac12\int\rho\le1/640\), (3) gives
\[
 \|u_f-Gf\|_{\infty,K}\le (F/2)d^2/(1-d^2).
\]
In particular \(Yf\) is strictly negative throughout the right interior and vanishes elsewhere off that rectangle.

The smooth free solution \(q=E(Yf)\) is nonzero inside the right rectangle. Indeed at its top center \((1/16,3)\) only one time direction of the causal kernel contributes. The kernel has fixed strict sign on the timelike past in that rectangle and the integrand has strict sign on a set of positive measure. Continuity gives nonvanishing also in the interior.

Choose a smooth temporal cutoff \(\chi\) equal to one for \(t\le1/4\) and zero for \(t\ge1/2\). The source \(g=P(\chi q)\) is compact by finite propagation, and \(Gg=\chi q\) by advanced uniqueness. On \(L^2(K)\) set \(D=\sqrt\rho G\sqrt\rho\), \(S=(1-D^2)^{-1}\). The kernel bound yields \(\|D\|_{\rm HS}\le d\) and \(\|S-1\|\le d^2/(1-d^2)<1\). Equation (3) gives \(\sqrt\rho\,u_g=S\sqrt\rho\,q\). Consequently
\[
 E(Yg,Yf)=-\langle S\sqrt\rho\,q,\sqrt\rho\,q\rangle\ne0 .
\]
The functions here are real. Strict positivity of the inner product before its minus sign follows from \(\|S-1\|<1\). Self-adjointness of \(D\) is unnecessary.

Take \(k=b(32(t-1/4))b(32(x-7/2))\). It is later in time than \(K\) and spacelike to it. It is strictly timelike to the past of every point of the support of \(f\). Thus \(Xk=k,\ Yk=0\), and \(E(k,Xf)=E(k,f)\ne0\) by the fixed sign of the kernel. Set
\[
 r=g-\frac{E(Xg,Xf)}{E(k,Xf)}\,k .
\]
This proves (4). All of \(f,g,k,r\) have support in \(O\). In particular \(q\) in the transition strip is supported within distance \(1/16+(1/2+1/16)=5/8\) of \(x=3\).

## 2. A fixed test and a preparation

Let \(c=\pi/(2E(Yr,Yf))\) and use the abbreviations
\[
 L=W_s(Xf),\quad H=W_p(Yf),\quad V=W_s(cXr),\quad R=W_p(cYr).
\]
By (4), \(VL=LV\) and \(R^*HR=iH\). Equation (2) implies that for every global probe effect \(T\),
\[
 B=\Theta(1\otimes T),\qquad [B,V\otimes R]=0 .
 \tag{5}
\]

Let \(\omega_0,\sigma_0\) be normal states supported on the closed spectral arcs \(|\arg z|\le\pi/12\) of \(L,H\), respectively. Both unitaries have full circle spectrum. Indeed conjugation by Weyl unitaries of scaled symplectic partners rotates each through every phase, by (4) and the test \(k\). Therefore every nonempty open subarc has nonzero spectral projection. Define
\[
 \sigma_\pm(b)=\sigma_0(R^{\mp1} b R^{\pm1}),\quad
 \sigma=\tfrac12(\sigma_++\sigma_-),\quad
 C_\pm(A)=({\rm id}\otimes\sigma_\pm)\Theta(A\otimes1).
\]
The fixed independent preparation is \(\sigma\), and the target branches are \(I_\pm=C_\pm/2\). Their sum \(\Phi\) acts identically on the spacelike complement of \(O\) by scattering locality. Their effects are both \(1/2\) times the identity. The readout \(T=1/2\) gives these effects and this total.

The spectral preparations may even be chosen with finite mean free energy. For example take the normalized vector \(h(H)\Omega\) for a nonzero smooth function supported in the open arc and nonzero on some subarc. Its norm is positive because the vacuum spectral measure of a nonzero Weyl displacement is a wrapped nondegenerate Gaussian, as follows from its Gaussian integer moments. Its Fourier series converges in the energy form norm. Indeed \(H^n\Omega\) is a coherent vector of mean free energy \(n^2\) times that of \(H\Omega\), which is finite by smooth compact smearing. The Fourier coefficients decrease faster than every power. The extra fixed displacements \(R^{\pm1}\) preserve the estimate with \(O(1+n^2)\) by the Weyl relation. The same construction works for \(L\) and any fixed power of \(V\).

## 3. The sharp obstruction

Let \(a(z)=\max(-1,\min(1,2\operatorname{Im} z))\) on the unit circle, and take the self-adjoint contraction \(A=a(W_s(f))\in\mathcal A(O)\). Define
\[
 \omega_j(X)=\omega_0(V^{-j} X V^j),\qquad
 \bar\omega_m=\tfrac1m\sum_{j=0}^{m-1}\omega_j.
\]
All these normal states retain the same \(L\) spectral arc. On the support of \(\bar\omega_m\otimes\sigma_\pm\), the spectral measure of \(L\otimes H\) is contained in the arc of radius \(\pi/6\) about \(\pm i\). Thus \(\Theta(A\otimes1)=a(L\otimes H)\) acts as \(\pm1\) there, and \(\bar\omega_m(I_+(A))=1/2\).

For \(J_T(A)=({\rm id}\otimes\sigma)\Theta(A\otimes T)\), it follows that
\[
 \bar\omega_m(J_T(A))
 =\tfrac12[(\bar\omega_m\otimes\sigma_+)(B)
               -(\bar\omega_m\otimes\sigma_-)(B)] .
\]
By (5),
\((1\otimes R^*)B(1\otimes R)=(V\otimes1)B(V^*\otimes1)\),
and the inverse relation holds too. Writing \(b_j=(\omega_j\otimes\sigma_0)(B)\in[0,1]\), the last display equals
\[
 \frac{b_{-1}+b_0-b_{m-1}-b_m}{2m},
\]
with absolute value at most \(1/m\). Hence \(\|(I_+-J_T)(A)\|\ge 1/2\) by taking \(m\to\infty\), for every global effect. This uses a sequence of normal inputs with no energy constraint. It does not require a normal invariant state.

Finally
\[
 \|I_+-J_{1/2}\|_{\rm cb}=\tfrac14\|C_+-C_-\|_{\rm cb}\le\tfrac12
\]
because \(C_\pm\) are unital CP. This proves (1). The same minima hold in any local readout algebra since it contains the coin. They also hold if the effects must be exactly correct. The complementary branch has the same error.

## 4. Locally faithful mixtures

For this variant start \(\sigma_0\) in the probe vacuum. Use the same displacements and take \(A=W_s(f)\). Then \(L^*I_+(A)=i\sigma_0(H)1/2\). Multiplying \(J_T(A)\) on the left by \(L^*\) and moving the two displacements through \(H\) and \(B\) gives
\[
 \bar\omega_m(L^*J_T(A))=
 \frac{i}{2m}(d_{-1}+d_0-d_{m-1}-d_m),\quad
 d_j=(\omega_j\otimes\sigma_0)((1\otimes H)B).
\]
The absolute values of the \(d_j\) are at most one. Thus every global readout has error at least \(|\sigma_0(H)|/2\). Replace \(f\) by \(\epsilon f\) in this test and in \(L,H\), keeping \(r\) fixed and replacing \(c\) by \(c/\epsilon\) in \(R,V\). Vacuum regularity sends the bound to \(1/2\) as \(\epsilon\downarrow0\). Each fixed mixture is locally faithful since the vacuum is locally faithful and Weyl conjugation preserves the local algebras. These displacements use \(Yr\), whereas #4216 used the probe test \(f\). They yield different preparations.

This result concerns a fixed apparatus including its preparation. In particular it does not rule out a different independent preparation realizing the target via a bounded readout, as in [the split-factor construction](refinement.md).
