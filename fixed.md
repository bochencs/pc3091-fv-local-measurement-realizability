# Fixed preparations and bounded readout regions

This supplements Sections 2 and 4 of [the main proof](refinement.md). The fixed-preparation arguments developed in the independent review are included here to specify precisely what the freedom to reprepare changes.

Let the probe global algebra be \(B(D)\) and let \(\Theta(Z)=U^*ZU\) be fixed, with
\(U\in B(H)\bar\otimes\mathcal B(L)\) for some bounded probe double cone \(L\). Assume probe time-slice and separable Hilbert spaces. Fix a normal probe state \(\sigma\), purify it with \(\Omega\in D\otimes D'\), and let
\[
 \mathcal S=\operatorname{span}\{U_{ij}:i,j\},\qquad
 E_0=\overline{\{(b\otimes1)\Omega:b\in\mathcal S\}},
 \qquad P=P_{E_0}.
\]
Here \(U_{ij}\) are matrix entries in the system basis. We suppress identities on \(D'\) below. System matrix units isolate precisely these coefficient vectors in the Stinespring space. Thus \(H\otimes E_0\) is the minimal reducing subspace, and the minimal effect of a physical readout \(T\) is \(PT|_{E_0}\). The minimal effects determine the full branch maps by (1) of the main proof.

## 1. An arbitrary normal preparation

Use an increasing exhaustion by bounded open double cones \(L_n\) in the whole spacetime and write \(N_n=\mathcal B(L_n)\otimes1_{D'}\). A bounded processing region is contained in some \(L_n\). Conversely each \(N_n\) is available in a bounded out-region by time-slice and the construction of Section 2. The exhaustion itself need not lie in the out-region.

The following commutant criterion is related to the sharp-effect error-correction condition of C. Bény, A. Kempf and D. W. Kribs, *Quantum error correction on infinite-dimensional Hilbert spaces*, arXiv:0811.0421v1, Theorem 3.3. We give a direct proof for an arbitrary local von Neumann algebra.

For a projection \(D_0\) on \(E_0\), its binary refinement is readable in \(N_n\) exactly when
\[
                [D_0,\,P N_n'|_{E_0}]=0 .
 \tag{10}
\]
Indeed if a positive contraction \(T\in N_n\) compresses to \(D_0\), then \(T\) equals one on its range and zero on its kernel within \(E_0\), by positivity of \(T\) and \(1-T\). Thus it reduces \(E_0\), which proves necessity. For sufficiency, on the span of \(X\xi\), \(X\in N_n'\), \(\xi\in E_0\), set
\[
               \sum_i X_i\xi_i\ \longmapsto\ \sum_i X_i D_0\xi_i .
\]
Its squared-norm calculation uses the positive Gram matrix \([P X_i^*X_j|_{E_0}]\), commuting with the block diagonal projection by (10). The map is well defined and contractive, and the same calculation gives a self-adjoint projection. The closed span reduces \(N_n'\). Extend by zero on its orthogonal complement. The extension commutes with \(N_n'\) and hence belongs to \(N_n\). Its compression is \(D_0\).

**Uniform readout theorem.** The following are equivalent for the fixed preparation and scattering.

* Every rank-one projection on \(E_0\) is the minimal effect of a binary readout in some bounded processing region, which may depend on the projection.
* For some \(n\), \(P N_n'|_{E_0}\subset\mathbb C1\).
* One bounded processing region suffices for all finite CP decompositions of the total channel.

For the first implication consider the unit sphere of \(E_0\). For each \(n\) the set of vectors whose rank-one projections satisfy (10) is closed. If any tested operator is nonscalar, this set has empty interior. Indeed preservation of a line by an operator \(A\) requires
\(\|\xi\|^2 A\xi-\langle\xi,A\xi\rangle \xi=0\).
This polynomial identity on a nonempty open cone would hold identically by restriction to real lines, making every line invariant and \(A\) scalar. Baire's theorem now gives the implication. If the second assertion fails, a dense \(G_\delta\) of unit vectors give projections that fail in **every** bounded region.

When the compressed commutant is scalar, the same formula on \(\sum X_i\xi_i\) works with any \(D_0\in B(E_0)\). The Gram matrix commutes with every such block diagonal operator, giving the bound \(\|D_0\|\) and a unital representation on the closed span. Apply it to a POVM, then assign the unused orthogonal complement to one outcome. The result is a POVM in \(N_n\) giving exactly the required minimal effects. The final implication is immediate.

## 2. Locally faithful preparation

Assume additionally that \(\sigma\) is faithful on every bounded double cone. The Klein–Gordon vacuum has this property by cyclicity in a spacelike separated double cone. The preceding equivalent statements are then also equivalent to both
\[
  \Phi\text{ is a unital }*\text{-homomorphism},\qquad
              U^*(A\otimes1)U=\Phi(A)\otimes1\quad(A\in B(H)).
 \tag{11}
\]

Suppose all rank-one projections are readable. For \(b,c\in\mathcal S\) with \(b\Omega\perp c\Omega\), choose the rank-one projection onto \(b\Omega\) when nonzero. Its reading effect \(T\) satisfies \(Tb\Omega=b\Omega\) and \(Tc\Omega=0\). All three operators belong to a common bounded double-cone algebra. Faithfulness there gives \(Tb=b\), \(Tc=0\), so \(b^*c=0\). When \(b\Omega=0\), faithfulness gives \(b=0\) directly.

In any finite-dimensional subspace of \(\mathcal S\) choose an orthonormal basis for the inner product \(\langle b\Omega,c\Omega\rangle\). Distinct basis operators have zero cross products by the previous paragraph. The orthogonal sum and difference of two basis vectors have zero cross product too, so both diagonal products agree. Include one fixed unit vector in the finite subspaces considered. This gives a common positive operator \(Q\) with \(b^*c=\langle b\Omega,c\Omega\rangle Q\) for all \(b,c\). A single column of \(U\) satisfies \(\sum_i U_{ij}^*U_{ij}=1\) strongly and \(\sum_i\|U_{ij}\Omega\|^2=1\), hence \(Q=1\). For system matrix units the entries of \(U^*(e_{ik}\otimes1)U\) are now scalar. Normality gives the second formula of (11), which implies the first.

Conversely, multiplicativity makes
\[
  Z=U^*(A\otimes1)U-\Phi(A)\otimes1,\qquad
  (\mathrm{id}\otimes\sigma)(Z^*Z)=\Phi(A^*A)-\Phi(A)^*\Phi(A)=0 .
\]
Faithfulness of the slice on \(B(H)\bar\otimes\mathcal B(L)\) gives \(Z=0\) by first taking system vector slices. Thus the second formula holds, and comparing entries gives \(b^*c=\langle b\Omega,c\Omega\rangle1\) on \(\mathcal S\). For any \(X\in(\mathcal B(L)\otimes1_{D'})'\) we obtain
\[
          \langle b\Omega,X c\Omega\rangle
             =\langle b\Omega,c\Omega\rangle\langle\Omega,X\Omega\rangle .
\]
By density the compressed commutant is scalar already for \(L\). Section 1 proves uniform bounded readout.

For the linear scattering formula (5) of the main manuscript, any nonscalar \(W_p(Yf)\) belongs to \(\mathcal B(L)\) by taking a nonzero system slice. Local faithfulness gives \(|\sigma(W_p(Yf))|<1\) by strict positivity of its variance unless the unitary is scalar. This prevents \(\Phi(W_s(f))\) from being unitary. Conversely if every probe block vanishes modulo the field equation, (5) and normality give the second equality of (11). Thus universal refinement with a locally faithful preparation is decided by whether the probe block vanishes. In particular a nonzero transfer has a dense \(G_\delta\) of unreadable rank-one binary refinements at the vacuum preparation, even though all become readable with the same physical coupling after the change of preparation in Section 4.1 of the main proof.

For a pure global preparation these refinements can still be obtained as pointwise strong limits of bounded-region readouts. Extend the minimal POVM to \(B(D)\) and approximate the column of its square roots by contractive columns in the increasing local algebras, using matrix Kaplansky density with strong-star convergence. Their squared absolute values sum to at most one. Add the remainder to the last outcome. This gives POVMs converging strongly to the target, hence pointwise strong convergence of the branch maps by vector compression. Each local algebra used can be read in a bounded late region. Exact failure therefore need not give a positive distance in that topology.

## 3. A compact Klein–Gordon example

Use the two-field apparatus of #4216. In \(1+1\) dimensions take two mass-one vacuum fields and a real off-diagonal potential
\[
 \rho(t,x)=\frac1{10}\sum_{x_i=\pm3} b(16t)b(16(x-x_i)),\qquad
 b(z)= {\bf1}_{|z|<1}\exp[-1/(1-z^2)]
\]
with the bump defined to be zero outside its open interval. The support lies in \(|t|+|x|<5\). The following checks recall the facts about this apparatus needed for our application, independently of its originally specified readout.

At each time, in free interaction coordinates the potential terms have kernels proportional up to phases to
\(\widehat\rho_t(k\pm p)/\sqrt{\omega(k)\omega(p)}\), \(\omega(k)=\sqrt{1+k^2}\). They result from inserting the multiplication potential into the momentum equation and conjugating with the free annihilation coordinates \((\omega^{1/2}\phi+i\omega^{-1/2}\dot\phi)/\sqrt2\). Their Hilbert–Schmidt norms are integrable in time since \(\int (\omega(k)\omega(q-k))^{-1}dk\le\pi\) by Cauchy–Schwarz and the time dependence has compact support. The integral equation gives a bounded symplectic propagator differing from the identity by a Hilbert–Schmidt operator. Thus the scattering is spatial by the Shale criterion. The local coupled dynamics and exterior maps are the bilinear model of Fewster and Verch [1, Section 4 and Appendix D].

Take \(f=b(16(t-1))b(16(x-3))\). The two components of the advanced solution with source \((f,0)\) obey \(u=Gf-G(\rho v)\), \(v=-G(\rho u)\), with \(G\) the free advanced Green operator. The transferred test is \(h=-\rho u\) by the linear scattering formula, up to the overall convention of the coupling sign. Finite propagation excludes the left component of the potential. On the right one all separations from the source are timelike with proper time at most \(9/8\). The kernel \(J_0(s)/2\) lies between \(1/4\) and \(1/2\) there by its alternating series. Let \(F=\int f>0\) and \(a=\tfrac12\int_{\rm right}\rho<1/100\). On that component \(\|G\rho\|_{\infty\to\infty}\le a\), so
\(\|u-Gf\|_\infty\le (F/2)a^2/(1-a^2)\).
It follows that \(u>0\) there. The symplectic pairing of \(h\) with the free label \(f\) has absolute value \(\int_{\rm right}\rho u\,Gf>0\). Therefore the probe block is nonzero.

With the vacuum as fixed preparation, the preceding universal-refinement theorem now rules out a dense \(G_\delta\) of sharp minimal binary refinements in **all** bounded processing regions. It applies also to the locally faithful mixture of two coherent states used in #4216, since conjugation by a Weyl displacement preserves each local Weyl algebra up to phases on generators. This conclusion concerns a generic family of projections in the minimal environment. The [global readout analysis](global.md) separately proves impossibility for the particular pair in #4216, even on the full probe algebra. It also gives opposite approximation limits in two fixed bounded regions.

With the preparation free, take instead the purification of the given state on the active split factor from Section 4.1. The very same coupling realizes *every* prescribed decomposition of that same total, including the two half-weight coherent-state channels of #4216 when its mixture is used as the original state. A single bounded out-region suffices for all decompositions of that total. This gives both sides of the distinction in one compact Klein–Gordon apparatus.

