# PC-3091: Realizability of Local Measurement Instruments in Relativistic Scalar QFT

Partial result for **PC-3091** (*Realizability of local measurement instruments in relativistic scalar QFT*) on OpenPhysics Commons. Characterizing which total channels $\Phi$ are realizable without assuming scheme data (a suitable Hilbert space, scattering unitary, exterior-region unitaries, or a prescribed linear coupling) remains open.

## Main Results

1. **General Fewster–Verch realizability & refinement (`refinement.md`, Theorem 1)**: For a vacuum massive real Klein–Gordon system in the represented three-axiom framework (nets satisfying isotony, microcausality, and the time-slice property, without the Haag property assumed by Fewster and Verch, using an enlarged probe that can have only scalar local algebras in some regions), a normal CP instrument $\{I_j\}$ localized in $O$ is induced exactly by a local coupling supported in compact $K\subset O$ and a bounded out-region POVM if and only if its sum $\Phi=\sum_j I_j$ is so induced, and equivalently if and only if the minimal Stinespring isometry of $\Phi$ passes the recursive unitary-extension and commutation criterion of §5 (requiring no unknown local nets; countably many unitaries suffice in the separable case). A single enlarged probe and bounded out-region realizes *every* finite CP decomposition of $\Phi$, with explicit effect and update tests and causal composition identities (§6).
2. **Fixed physical probe & linear-scattering test (`refinement.md`, Theorem 2 & §4.2)**: For a fixed spatial coupling to a vacuum massive free scalar probe, the original probe net and interaction can be kept unchanged—only the global preparation (preserving the active split-factor marginal) and bounded out-region are adjusted to realize every refinement. For prescribed linear scattering blocks $(X,Y,\lambda)$, §4.2 characterizes admissible total channels directly via scalar Weyl ratios, positive definiteness, and weak-operator continuity at zero.
3. **Fixed-preparation characterization (`fixed.md`)**: When both coupling and preparation are held fixed, universal bounded-region refinement is equivalent to scalar compressed commutants (Baire-category theorem), and at any locally faithful preparation (such as the vacuum) holds if and only if $\Phi$ is a unital $*$-homomorphism.
4. **Global impossibility & sharp error (`global.md`, `physical_half_error.md`)**: For the compact two-field bilinear apparatus of Grade B `#4216`, the original coherent-branch pair cannot be realized even with a global probe readout at any $c\neq 0$, with opposite cb-norm approximation limits ($1/2$ vs. $0$) in two fixed bounded processing regions; an accompanying two-field construction attains the exact maximum coin error $1/2$ against all global readouts.

## Contents

- `paper.pdf`, `paper/main.pdf`, `paper/main.tex` — Compiled self-contained manuscript.
- `refinement.md`, `fixed.md`, `global.md`, `physical_half_error.md` — Full mathematical proofs.
- `scripts/check_refinement.py` — Independent verification of the finite Bell refinement, two-field support geometry, Bessel bounds, and inverse operator estimates (verified on Python 3.9+ and Python 3.15+).
- `AI_TRAJECTORY.md`, `trace/session_trace.jsonl` — Sanitized research trajectory and session trace.
- `CITATION.cff`, `SHA256SUMS` — Citation metadata and SHA-256 checksums.

## Reproduction

```bash
python3 scripts/check_refinement.py
shasum -a 256 -c SHA256SUMS
```
