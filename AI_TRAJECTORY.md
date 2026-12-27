# AI Research Trajectory (PC-3091)

- **Problem**: PC-3091 (*Realizability of local measurement instruments in relativistic scalar QFT*)
- **Author**: Bo Chen (University of Hong Kong, GitHub: `bochencs`)
- **AI models and settings**: GPT-6 series
- **Trace file**: `trace/session_trace.jsonl` (34 events, `2026-12-26T03:53:54.462Z` to `2026-12-26T06:23:47.007Z`)

## Summary of Workflow

1. Reviewed the official PC-3091 statement, Fewster–Verch (`arXiv:1810.06512`), Mandrysch–Simmons–Navascués (`arXiv:2607.12976`), Bény–Kempf–Kribs (`arXiv:0811.0421`), and earlier Grade B submission `#4216`.
2. Proved the general instrument-vs.-total-channel equivalence (Theorem 1), the fixed-probe purification and linear-scattering channel criterion (Theorem 2 & §4.2), the net-free recursive unitary-extension characterization (§5), and causal composition (§6) in `refinement.md`.
3. Established the fixed-preparation Baire/locally-faithful $*$-homomorphism theorem (`fixed.md`), global readout impossibility and opposite bounded-region limits for `#4216` (`global.md`), and the exact half-error two-field construction (`physical_half_error.md`).
4. Verified all finite Bell, support-geometry, Bessel, and inverse-operator checks via `scripts/check_refinement.py` on Python 3.9.6 and Python 3.15.1, performed independent proof auditing, and compiled `paper.pdf`.
