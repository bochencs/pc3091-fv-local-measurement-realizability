# Exact readout of prescribed state changes in local Fewster–Verch measurements

PC-003091. Research draft, 26 December 2026.

## 1. Conclusions and conventions

Take the vacuum real Klein–Gordon net \(\mathcal A\) on Minkowski space with global algebra \(B(H)\). Use the massive field for definiteness. We use double-cone duality for the system. Let \(O\) be a bounded open causally convex region. Let \(I_j\) be normal completely positive maps on \(B(H)\) with unital sum \(\Phi\), which fixes observables spacelike to \(O\).

Use the represented three-axiom setting of [2, Sections II.B and II.F]. The probe and coupled nets are isotone, microcausal and satisfy time-slice. Use normal spatial tensor products and compatible normal exterior isomorphisms as in [1, (3.1)–(3.2)]. Regions can have several components. The interaction compact \(K\subset O\) can have several components too. A processing region may be any bounded open causally convex region in the out-region \(M\setminus J^-(K)\). It can be chosen entirely at times later than \(K\). The initial probe state is normal and prepared independently of the system. No bound is imposed on the size of the readout region or on the probe's internal entanglement.

**Theorem 1.** For represented probe and coupled nets satisfying isotony, microcausality, and the time-slice property (without the Haag property assumed by Fewster and Verch), using an enlarged probe that can have only scalar local algebras in some regions, the following are equivalent (with the characterization of which total channels $\Phi$ are realizable without assuming scheme data remaining open).

1. The entire prescribed instrument is induced by one FV coupling with compact \(K\subset O\) and a POVM in a bounded out-region.
2. Its sum \(\Phi\) is induced by such a coupling without a readout.
3. The Stinespring isometry of \(\Phi\) passes the unitary extension and commutation conditions of Section 5.

In the implication from 2 to 1 the coupling compact is unchanged. A single choice of enlarged probe, coupled net and bounded readout region works for **every** normal CP decomposition of the sum. Only the final POVM changes. The result also gives a direct test of proposed effects. A decomposition can have the specified effects \(F_j\) precisely when the minimal Stinespring isometry \(V\) admits a POVM \(D_j\) on its multiplicity space with \(F_j=V^*(1\otimes D_j)V\). To match *particular* updates, the same \(D_j\) must obey \(I_j(A)=V^*(A\otimes D_j)V\) for all \(A\). These latter \(D_j\) are unique for the specified updates.

**Theorem 2.** For a fixed spatial coupling to an irreducible, separably represented, split, double-cone dual probe field with type I infinite subfactors in arbitrarily distant double cones, even the original probe field and coupling can be kept. Only the preparation and the bounded processing region may need changing. The preparation on the active probe factor stays exactly the same. This covers the vacuum massive free scalar probe with normal scattering. In particular Section 4 gives a criterion on the system channel for a fixed linear coupling in terms of the classical scattering blocks. It has no unknown quantum state, auxiliary net or readout.

The first theorem does not impose a Haag property, covariance or additivity on the auxiliary nets. Section 3 explains why this matters. The second theorem preserves any such additional properties of the original model. Neither result permits arbitrary refinements with both the original preparation and an independently prescribed readout region held fixed. This is consistent with the fixed-data obstruction in PC-003091 contribution #4216.

## 2. The readout on a type I factor

Write a normal Stinespring isometry of the sum as \(V:H\to H\otimes E\), with \(\Phi(A)=V^*(A\otimes1)V\). On the span of \((A\otimes1)Vx\) define the forms
\[
 \left\langle (A\otimes1)Vx,\ D'_j(B\otimes1)Vy\right\rangle
          =\langle x,I_j(A^*B)y\rangle .
 \tag{1}
\]
Positivity of \(I_j\) and \(\Phi-I_j\) at every matrix level bounds each form between zero and the squared norm on the diagonal. Thus it is well defined and gives a positive contraction on the closed span. This span reduces \(B(H)\otimes1\) and has the form \(H\otimes E_0\). Moving a left factor between the two slots shows that \(D'_j=1\otimes D_j\) on this span. Summation gives \(\sum_j D_j=1\) on \(E_0\). This proves uniqueness for the minimal isometry and gives the effects assertion. In a nonminimal realization extend by any POVM on \(E_0^\perp\).

Consequently it suffices to arrange that the scattering produces the desired column \(Vx=U(x\otimes\zeta)\) and that \(B(E)\) is available as a bounded late probe algebra. The branch maps are then
\[
      (\mathrm{id}\otimes\omega_\zeta)\bigl(U^*(A\otimes D_j)U\bigr)
                       =I_j(A)
 \tag{2}
\]
simultaneously for all system observables. The conditional normal state for a nonzero probability is therefore \(\omega(I_j(A))/\omega(I_j(1))\).

We use a simple geometric observation throughout. For any bounded compact set \(L\), a bounded late region \(P\) can be chosen with \(L\subset D(P)\). At a time \(T\) strictly above \(L\cup K\), take an open spatial ball containing every causal crossing at \(T\) from \(L\), with a positive margin. Take the intersection of its open diamond with a sufficiently thin open band about \(T\). This bounded causally convex region is above \(K\) and contains that spatial ball at \(T\). All the required crossings belong to it. The argument does not require that every point of \(P\) be timelike related to \(K\).

## 3. Extending the readable probe while keeping the same coupling compact

Let \(\mathcal B,\mathcal C\) be any probe and coupled theory for the sum. Write \(N=\mathcal B(M)\). For an exterior region \(R\), meaning \(R\cap(J^+(K)\cap J^-(K))=\varnothing\), denote the compatible exterior isomorphism by
\[
  \chi_R:\mathcal A(R)\bar\otimes\mathcal B(R)\longrightarrow\mathcal C(R).
\]
Use the incoming identification to represent the coupled global algebra as \(B(H)\bar\otimes N\). Thus \(\chi_R\) is the identity in \(M^-=M\setminus J^+(K)\) and is the scattering automorphism \(\Theta\) in \(M^+=M\setminus J^-(K)\), restricted to the corresponding local algebras.

### 3.1 Intermediate Cauchy surfaces

Fix an open double cone \(L_0\) containing \(K\), with compact closure \(L\). It need not fit inside \(O\). It controls the size of the new readout. The support of the interaction remains inside \(K\). For every partition \(P=(K_p,K_f)\) of \(K\) into two disjoint compact sets spacelike to each other, allowing empty parts, put
\[
       U_P=M\setminus\big(J^-(K_p)\cup J^+(K_f)\big).
\]
This is causally convex and exterior. In fact a point of the causal hull of \(K\) not in the two removed sets would give a causal path from \(K_p\) to \(K_f\). The region contains a Cauchy surface lying above \(K_p\) and below \(K_f\).

For the last assertion with both parts nonempty, compact spacelike separation gives a number \(0<c<1\) such that \(|t_p-t_f|<c|x_p-x_f|\) for all cross pairs. The function \(\sup_{p\in K_p}(t_p-c|x-x_p|)\) is \(c\)-Lipschitz. Shift it up by a small positive constant. Its graph stays below \(K_f\) at the respective spatial coordinates and is above \(K_p\). Truncate below a sufficiently low constant and smooth it by convolution with a small mollifier, preserving the strict margins. The bounded graph is Cauchy and its slope bound places it inside \(U_P\). With an empty part a constant graph suffices. Time-slice now makes \(\chi_{U_P}\) a global normal automorphism \(\alpha_P\).

Every exterior \(R\) with \(L\subset D(R)\) is contained in a \(U_P\) of this kind. Each \(k\in K\) belongs to exactly one of \(J^-(R)\) and \(J^+(R)\). Existence follows from \(k\in D(R)\), and membership in both contradicts causal convexity and disjointness. These two sets are open since \(R\) is open, so the two parts cut out of \(K\) are compact. Call them \(K_p,K_f\), respectively. A causal path from \(K_f\) to \(K_p\) would extend at both ends to \(R\), contradicting causal convexity. A path from \(K_p\) to \(K_f\) can be extended to an inextendible causal curve, which must meet \(R\). A meeting before or after the path contradicts the unique classification of the corresponding endpoint. A meeting on the path violates exteriority. Thus the parts are spacelike and \(R\subset U_P\). For two nested such exterior regions the partition is the same by uniqueness. This handles disconnected compacts without increasing \(K\).

### 3.2 The enlarged nets

Represent the global algebra in standard form on \(H\otimes E\), taking \(E=\overline H\otimes L^2(N)\) with the standard left action of \(N\) on its last factor. A normal probe state is represented by a unit vector \(\zeta\) in \(E\), using the positive cone and a fixed unit vector on \(\overline H\). Every normal automorphism of a von Neumann algebra in standard form is spatial. Write \(\alpha_P(Z)=V_P^* Z V_P\), taking the incoming unitary to be the identity. Each automorphism fixes \(\mathcal A(L_0^\perp)\otimes1\) by compatibility with the incoming identification, since that spacelike complement lies in both relevant exterior regions. Double-cone duality gives
\[
                   V_P\in\mathcal A(L_0)\bar\otimes B(E).
 \tag{3}
\]

Make the following changes for every region \(R\).
\[
 \begin{array}{c|cc}
   &\mathcal B^\#(R)&\mathcal C^\#(R)\\ \hline
 R\perp L & \mathbb C1 & \mathcal A(R)\otimes 1\\
 L\subset D(R) & B(E)&
   \mathcal C(R)\vee(\mathcal A(L_0)\bar\otimes B(E))\\
 \text{otherwise}& \mathcal B(R)&\mathcal C(R)
 \end{array}
 \tag{4}
\]
The middle row applies to the whole spacetime. On the first row \(\mathcal A(R)\otimes1\subset\mathcal C(R)\) by the incoming identification. These observations and monotonicity of the two geometric conditions give isotony. Time-slice follows because \(R\perp L\) is equivalent to \(D(R)\perp L\), and \(D(D(R))=D(R)\). For locality, spacelike separated regions have spacelike separated developments by the inextendible-curve definition. If one region uses the middle row, the other must use the first row. Its observables commute with the new generators by system locality. In the other cases locality is inherited.

These formulas agree with generation on unbounded regions by bounded subregions. In particular when \(L\subset D(R)\), some bounded causally convex \(R_0\subset R\) already satisfies \(L\subset D(R_0)\). Otherwise exhaust \(R\) by its intersections with increasing open diamonds and choose inextendible curves through \(L\) missing the corresponding intersections. Parameterization by Minkowski time gives a common spatial Lipschitz bound one. Compactness of \(L\) and a locally uniform subsequential limit give an inextendible curve through \(L\) missing \(R\), a contradiction. If \(R\) is not spacelike to \(L\), all sufficiently large members of the exhaustion also fail that condition.

For exterior \(R\) using the first row of (4), use the restricted old identification. On the last row use the original identification. In the middle row use \(\operatorname{Ad}_{V_P^*}\) on \(\mathcal A(R)\bar\otimes B(E)\) for the partition just constructed. To check its range, note that \(\mathcal A(L_0)\subset\mathcal A(R)\) by time-slice and \(L\subset D(R)\). Thus (3) normalizes both \(\mathcal A(L_0)\bar\otimes B(E)\) and \(\mathcal A(R)\bar\otimes B(E)\). The new coupled algebra is precisely
\[
 \begin{split}
 \mathcal C(R)\vee(\mathcal A(L_0)\bar\otimes B(E))
   &=\operatorname{Ad}_{V_P^*}
      \left((\mathcal A(R)\bar\otimes\mathcal B(R))
          \vee(\mathcal A(L_0)\bar\otimes B(E))\right)\\
   &=\operatorname{Ad}_{V_P^*}(\mathcal A(R)\bar\otimes B(E)).
 \end{split}
\]
Compatibility on nested exterior regions follows from equality of the partition when both cover \(L\), and from agreement with every old identification on its old domain otherwise. In particular the new incoming and outgoing identifications give the same scattering on the old global algebra, now extended by conjugation with the outgoing \(V_P\).

The new probe state \(\omega_\zeta\) restricts to the original state. The entire original system channel is preserved. Section 2 gives a bounded processing region with \(L\subset D(P)\), where all of \(B(E)\) is available. Equations (1)–(2) prove the arbitrary-refinement assertion of Theorem 1.

This construction can have scalar local probe algebras. It uses the three net axioms of [2] and the compatible exterior maps of [1]. It makes no claim to preserve the additional Haag assumption for the auxiliary nets of [1, Section 2]. The next construction avoids alterations of the net in a physical class of models.


## 4. Fixed physical coupling and a criterion for linear scattering

### 4.1 The same probe and interaction

Suppose the original probe acts irreducibly on a separable Hilbert space \(D\), is double-cone dual and split, and contains an infinite-dimensional type I subfactor in any nonempty double cone. These assumptions hold for the vacuum massive Klein–Gordon probe. The last property follows already from a pair of compactly supported real smearings with nonzero symplectic pairing. Regularity and finite-dimensional CCR uniqueness give a unital copy of \(B(L^2(\mathbb R))\). One may use the split inclusion of two smaller double cones instead.

A normal scattering automorphism of \(B(H\otimes D)\) is implemented by a unitary \(U\). For a double cone \(L_1\supset K\), spacelike locality and duality put it in \(\mathcal A(L_1)\bar\otimes\mathcal B(L_1)\). Choose a larger double cone \(L_2\) containing the closure of \(L_1\). Take a split factor
\[
             \mathcal B(L_1)\subset F\subset\mathcal B(L_2),
             \qquad F\simeq B(D_1).
\]
Choose another double cone \(L_3\) spacelike to \(L_2\) with an infinite type I factor \(G\simeq B(D_2)\) inside \(\mathcal B(L_3)\). The commuting type I factors give a Hilbert-space decomposition
\[
 D=D_1\otimes D_2\otimes D_3,\qquad
 F\vee G=B(D_1\otimes D_2)\otimes1,\qquad
 U=U_1\otimes1_{D_2\otimes D_3}.
\]
Indeed first split off the matrix units of \(F\), then those of \(G\) in the multiplicity space. There is no statistical independence assumption on a vacuum state.

For any original preparation \(\sigma\), purify its density operator on \(F\) by a unit vector \(\zeta\) of \(D_1\otimes D_2\). Prepare this vector tensored with any unit vector of \(D_3\). The new preparation is normal and independent of the system. The unchanged coupling \(U\) gives the same system channel, since it only uses \(F\). More strongly, the induced joint expectations on \(B(H)\bar\otimes F\) are unchanged for every initial system state. Apply (1)–(2) with environment \(D_1\otimes D_2\). The POVM belongs to \(F\vee G\) and is measurable in a single bounded late region whose development contains \(\overline L_2\cup\overline L_3\), by time-slice. The construction changes neither the probe net nor the interaction, and uses no additional probe field. This proves Theorem 2.

One can fix the readout region and the preparation in this construction before specifying any refinement. They need only work for the total channel. A new refinement then selects a POVM inside the same factor. A restriction to Gaussian preparations, an externally mandated original full state, or a smaller processing region is a genuinely different problem.

### 4.2 A system-channel test for a prescribed linear coupling

Fix an actual local free-field coupling satisfying the hypotheses of Section 4.1. Suppose the system part of its scattering is given by known real linear blocks \(X,Y\), possibly with a known classical phase \(\lambda\),
\[
       \Theta(W_s(f)\otimes1)=
               e^{i\lambda(f)}W_s(Xf)\otimes W_p(Yf).
 \tag{5}
\]
This includes the usual symplectic scattering of a bilinear coupling whenever it is spatial in the chosen representation. The tests below concern that given coupling, with a freely chosen normal probe preparation and out-region. They do not assume every abstract symplectic block pair comes from a compactly supported field interaction.

The following conditions on \(\Phi=\sum_j I_j\) are necessary and sufficient for all the specified branches.

* For every real label \(f\), \(e^{-i\lambda(f)}W_s(Xf)^*\Phi(W_s(f))\) is scalar. Denote the scalar by \(c_f\).
* The assignment \(W_p(Yf)\mapsto c_f\) is normalized and positive on the algebraic Weyl span of the image. Explicitly, with \(W_p(y)W_p(z)=e^{-iE_p(y,z)/2}W_p(y+z)\), require \(c_0=1\), agreement for identical image labels, and
\[
        [\,e^{i E_p(Yf_i,Yf_j)/2}\ c_{f_j-f_i}\,]_{i,j}\succeq0
 \tag{6}
\]
for every finite list. If a label space has a kernel use the actual Weyl operators, requiring the assignment to respect all linear relations.
* For every sequence of finite Weyl polynomials
\[
       B_n=\sum_\ell a_{n\ell}W_p(Yf_{n\ell}),\qquad
       \|B_n\|\le1,\qquad B_n\longrightarrow0
                    \ \text{in the weak operator topology on the probe},
 \tag{7}
\]
one has \(\sum_\ell a_{n\ell} c_{f_{n\ell}}\to0\).

All norms and matrix elements in these tests are in the given free representation. In particular the test at zero in (7) makes no unknown state part of the data. It tests normality, which an algebraic positive-definiteness condition by itself could miss.

Necessity follows by a normal slice of (5). Conversely let \(\varphi\) be the indicated functional on the unital algebraic span. The image of \(Y\) is a real subspace, so this span is closed under products and adjoints. Equation (6) is positivity on squares. By (7), \(\varphi\) is norm bounded. Otherwise there would be polynomials of norm tending to zero whose values have modulus one. Extend by norm continuity to the generated C*-algebra. This gives a state since positive elements are norm limits of squares.

Let \(N_Y=\{W_p(Yf):f\}''\). On bounded subsets of \(B(D)\) the weak operator topology is metrizable by separability. On the unit ball of the algebraic span the functional is uniformly continuous in this topology. Indeed, if two sequences there approach each other in the weak operator topology, half their difference satisfies (7). The algebraic unit ball is weakly dense in the unit ball of \(N_Y\), by Kaplansky density and norm approximation with rescaling. Extend continuously on each bounded ball. By approximating two elements simultaneously, using the ball of twice their bound for sums, these extensions agree and are linear. Positivity follows by bounded strong-star approximation of square roots, and normalization is retained. Continuity on the unit ball gives normality, for instance by testing bounded increasing positive nets. This yields a normal state of \(N_Y\).

Every normal positive functional on a concrete von Neumann algebra is a sum of vector functionals on its representation space, with summable squared norms. Applying the same sum on \(B(D)\) gives a normal state extension. Slicing (5) with this extension recovers \(\Phi\) on every Weyl generator and then by normality on all of \(B(H)\). Section 4.1 realizes every prescribed branch with this coupling. Only the active restriction of the chosen extension must be retained during purification.

For a specified family of spatially implemented compact linear couplings one may take the union of these tests over the actual classical scattering data of that family. For a fixed choice, the system data appear only through the sum, including the scalar identities and continuity at zero above.


## 5. A criterion without unknown local nets

Here is one general characterization for part 3 of Theorem 1. It uses an extension of a given Stinespring column by unitaries and explicit tests on recursively generated operators. It leaves no local probe or coupled net to be chosen. The unitary extensions can be hard to find. This is not asserted to be a finite decision procedure. Section 4.2 has a different purpose and removes even the unitary-extension choices for known linear scattering data.

Let \(V:H\to H\otimes E_0\) be the minimal normal Stinespring isometry of \(\Phi\). Take the following data.

* Choose a compact \(K\subset O\) and \(L=\overline{L_0}\) as in Section 3. A nonempty \(K\) may be used whenever \(O\ne\varnothing\) by enlarging an empty coupling compact to a point.
* Choose a Hilbert space \(E\), a unit vector \(\zeta\), an isometric embedding \(J:E_0\to E\), and a unitary \(U\) on \(H\otimes E\) with
\[
                    U(x\otimes\zeta)=(1\otimes J)Vx .
 \tag{8}
\]
* For each exterior region \(R\) choose a unitary \(U_R\) on this same space. Use \(U_{M^-}=1\), \(U_{M^+}=U\). Write \(T_R(Z)=U_R^*ZU_R\). The two distinguished regions are open, causally convex and exterior.

All choices can be made separable when the original theories have separable representations. If separability is required for the resulting scheme, require \(E\) separable in this test as well.

On every region, including unbounded regions, initialize \(B_0(R)\) to \(B(E)\) if \(L\subset D(R)\), and to the scalars otherwise. Initialize \(C_0(R)\) to the scalars on \(H\otimes E\). Perform the following instructions simultaneously at each stage, retaining all prior elements and closing each set under generation of a von Neumann algebra.

1. Whenever \(S\subset D(R)\), include \(B_n(S)\) in \(B_{n+1}(R)\) and \(C_n(S)\) in \(C_{n+1}(R)\).
2. For exterior \(R\), include \(T_R(\mathcal A(R)\bar\otimes B_n(R))\) in \(C_{n+1}(R)\).
3. For exterior \(R\), include in \(B_{n+1}(R)\) all system matrix entries of \(T_R^{-1}(Z)\) for \(Z\in C_n(R)\). Use a fixed basis of \(H\).

Denote the generated unions by \(B_*(R),C_*(R)\). Require these three tests.

* For \(R\perp S\), every generated element on the probe side at \(R\) commutes with every generated probe element at \(S\). Impose the analogous condition on the coupled side.
* For exterior \(R\), \(T_R^{-1}(C_*(R))\) commutes with \(\mathcal A(R)'\otimes 1\). Here the prime denotes the algebraic commutant in \(B(H)\), with no geometric interpretation needed.
* For nested exterior \(R\subset S\), \(T_R,T_S\) agree on \(A\otimes b\) for \(A\in\mathcal A(R)\) and \(b\in B_*(R)\).

The tests can be imposed on the finite-stage generators by separate normality. Thus no independent region-to-algebra assignment is quantified over.

### Sufficiency

The first step of the recursion gives isotony and equality on equal developments. The first test gives locality. At the limit step 2 gives
\[
       T_R(\mathcal A(R)\bar\otimes B_*(R))\subset C_*(R).
\]
For the reverse inclusion, the second test places \(T_R^{-1}(C_*(R))\) in \(\mathcal A(R)\bar\otimes B(E)\). Step 3 places its system matrix entries in \(B_*(R)\) by normality of the slices. Thus this algebra also lies in \(B(H)\bar\otimes B_*(R)\). The commutant characterization of spatial products puts it in \(\mathcal A(R)\bar\otimes B_*(R)\). The third test now gives compatible exterior identifications.

To ensure generation by bounded subregions even for irregular unbounded regions, replace both assignments by
\[
 B^\circ(R)=\bigvee_{S\Subset R} B_*(S),\qquad
 C^\circ(R)=\bigvee_{S\Subset R} C_*(S),
 \tag{9}
\]
where \(S\) is open, causally convex with compact closure inside \(R\). These subregions form a directed family. Indeed a finite union of their closures has a compact causal hull inside \(R\). Small open neighborhoods still have compact causal hull inside \(R\), by closedness of the causal relation and compact causal diamonds. The open causal hull of such neighborhoods supplies the desired larger subregion. The free field satisfies this same inner generation by compact support of its tests. Consequently the exterior equalities and compatibility descend to (9).

The time-slice property also descends. If a compact set lies in \(D(R)\), it lies in \(D(S)\) for some \(S\Subset R\). Use an increasing exhaustion by such \(S\) and the same limit-curve proof as in Section 3.2. Apply this fact to the closure of each bounded subregion used in (9) for \(D(R)\). Locality and isotony are immediate. The seed \(B(E)\) is retained in any bounded open region \(P\) with \(L\subset D(P)\), by the same compactness argument. In particular \(B^\circ(M)=B(E)\). Both \(M^\pm\) have development \(M\), and their exterior isomorphisms thus give the full coupled global algebra \(B(H\otimes E)\) and scattering \(U^*(\cdot)U\). Equation (8) recovers \(\Phi\). The late seed and Section 2 give the specified instrument.

### Necessity

Use Section 3. Place the original global nets in standard form with an additional infinite multiplicity if needed. In this representation every original normal exterior isomorphism between its two represented local algebras may be implemented by a unitary on the common Hilbert space. Here is the relevant amplification argument. Any faithful normal representation of a von Neumann algebra embeds in an amplification of any other faithful normal representation. Decompose the first into cyclic subrepresentations. Each vector functional is normal in the second and is a sum of vector functionals there, giving an intertwining isometry for the cyclic subspace into a sum of copies. Applying the same argument in reverse and using Schröder–Bernstein for reducing subrepresentations gives unitary equivalence after sufficiently large common infinite amplification. Equivalently one applies Schröder–Bernstein to the two projections in the commutant of the direct sum representation. A common multiplicity works for all exterior regions because the two original representation spaces are fixed. Countable multiplicity suffices for separable spaces.

Make this amplification *before* the enlargement (4), absorbing the multiplicity into \(E\). Use the old incoming identity and outgoing implementer amplified by the identity, and similarly the partition implementers of Section 3.1. In (4) the full \(B(E)\) now includes the added multiplicity. For exterior regions covering \(L\) use the partition implementers, for regions spacelike to \(L\) the identity, and elsewhere the spatial implementations just obtained. No equality of implementing unitaries is required on overlaps. Their conjugations agree on the specified local algebras. Equation (8) holds by the uniqueness of the minimal Stinespring isometry inside any realization of the sum.

The enlarged nets contain the two initial assignments. By induction they contain all generated algebras. The forward step uses the exterior identifications. The inverse step uses the fact that all system slices of \(\mathcal A(R)\bar\otimes\mathcal B^\#(R)\) lie in \(\mathcal B^\#(R)\). The three tests therefore hold by restriction. This proves necessity and completes Theorem 1.


### A countable choice of unitary extensions in the separable case

The free choice of \(U_R\) in Section 5 may be restricted to countably many exterior regions, at the cost of an additional continuity test. Take a countable family \(\mathcal Q\) of bounded causally convex open sets formed as open causal hulls of finite unions of rational boxes. For each open causally convex \(R\), its members with closure in \(R\) cover it and are directed. This follows from the compact causal hull argument for (9), choosing finite rational covers with closures in \(R\). Add \(M^\pm\) to the working list. Run the recursion and the three tests only on this list. Form (9) for general regions using the relatively compact members of \(\mathcal Q\).

For an exterior \(R\) the maps on its bounded basis regions agree on overlaps inside their directed union. Thus they define a single isometric algebra isomorphism on
\[
     \bigcup_{\substack{S\in\mathcal Q\\S\Subset R}}
          \mathcal A(S)\bar\otimes B_*(S)
       \longrightarrow
     \bigcup_{\substack{S\in\mathcal Q\\S\Subset R}} C_*(S).
\]
For each such \(R\) require this determined map and its inverse to take bounded weak-operator null sequences to weak-operator null sequences. No unitary for \(R\) is chosen at this step. The condition is necessary by normality of the original exterior identifications. It is sufficient by the bounded-ball extension argument of (7), applied to the map and inverse. Here one can see multiplicativity by taking weak limits in one factor of a product at a time. The extensions have the required ranges by (9), are mutual inverses, and agree by normality on nested exterior regions. On \(M^\pm\) these extensions agree with the prescribed \(1,U\) identifications by the tests. The proof of time-slice for (9) still applies since every compact subset of a development lies in the development of a relatively compact basis member. Thus in the separable case countably many unitary choices suffice. There is no claim that the continuity tests or the search over these choices terminate effectively.

## 6. Causal composition, restrictions and an example

Let \(K_2\cap J^-(K_1)=\varnothing\) and use two independent probes in a product state. Assume a combined coupling exists whose scattering factors in Heisenberg order as
\[
              \widehat\Theta=\widehat\Theta_1\circ\widehat\Theta_2 .
\]
Here each hat on a single coupling extends it by the identity of the other probe. This hypothesis concerns the combined interaction. It does not follow solely from the existence of the two individual schemes. For the bilinear free-field model [1, Appendix D] establishes causal factorization at the level of the scattering formulas. Use normal realizations of these formulas when working with the von Neumann algebras here.

Reading the two POVMs on the two separate probes gives
\[
     I^{12}_{j,k}(A)=I^1_j\bigl(I^2_k(A)\bigr),\qquad
     F^{12}_{j,k}=I^1_j(F^2_k).
\]
These identities follow by taking the second probe expectation first, since the first interaction does not act on the second probe. The total is \(\Phi_1\circ\Phi_2\). Thus the complete joint probabilities and conditional states agree with the causally ordered sequential experiment. If causal factorization holds in both orders at spacelike separation then the branch maps commute. In the dual free-field representation the effects localized in spacelike separated enclosing double cones commute. More generally \(I_j(B)=F_j B= B F_j\) for system observables spacelike to the coupling compact, by the multiplicative domain of the total channel. Indeed \((B\otimes1)V=VB\) for such \(B\) follows by expanding the squared norm using the identity action on \(B,B^*B\) and \(B^*\). Equation (1) then gives the claim. These conclusions agree with [1, Theorem 3.5]. Actual adaptive use of an observed result still requires enough time to collect it and send it to the later coupling.

For a simple illustration of the preparation issue let the system and active probe be qubits with \(U=P_0\otimes1+P_1\otimes Z\), where \(P_j=|j\rangle\langle j|\). Prepare the active probe in the maximally mixed state. The total channel is \(\Phi(A)=P_0AP_0+P_1AP_1\). On either basis input the final probe state is maximally mixed, so no POVM on this probe can yield the two projective branches \(P_j A P_j\). Now purify that same active marginal with a second qubit. The initial Bell vector \((|00\rangle+|11\rangle)/\sqrt2\) goes to the two orthogonal Bell vectors with respective signs \(+,-\) on the two system basis inputs. Measuring the two projections on these vectors, and assigning the unused complement arbitrarily, realizes precisely those two updates. The example illustrates the type I step. It makes no claim that this finite controlled unitary is itself a compact relativistic field coupling.

The [fixed-preparation supplement](fixed.md) gives an exact criterion for universal refinement at a locally faithful state and proves generic failure for a nonzero transfer block. It applies both conclusions to the compact two-field coupling of #4216. For its original pair of branches, [a second supplement](global.md) proves exact failure even for a global readout at the fixed preparation. It also compares approximation in two bounded regions in the same apparatus. With a different fixed preparation and prescribed pair, [the sharp-error construction](physical_half_error.md) attains the maximum binary coin error of 1/2 even against global readouts on the same probe field.

The obstruction in #4216 fixes a coupling, preparation and accessible readout algebra. The reconstruction in Section 4 keeps the first item and deliberately permits changes of the other two. The conclusion does not compare one prescribed restricted apparatus against a different prescribed restricted apparatus. It characterizes existence when the preparation and processing region are free to choose. The more general construction in Section 3 may also change the probe net. The earlier finite-mode random-displacement result concerns a particular class of total channels. Here the refinement theorem applies to *every* admissible total channel in the indicated FV model.

## References

1. C. J. Fewster and R. Verch, *Quantum fields and local measurements*, arXiv:1810.06512. See Sections 2 and 3, Proposition 3.1, Theorem 3.5, Eq. (4.11) and Appendix D.
2. J. Mandrysch, R. Simmons and M. Navascués, *Causality and realizability of local operations in quantum field theory*, arXiv:2607.12976. See Sections II.B, II.F and V for the represented framework, availability of readout, and separation of causality from realizability.
3. Physics Commons PC-003091 contribution #4216, on the local readout obstruction for a fixed bilinear apparatus.

