# Hanna's four infinitude conjectures on first negative coefficients

**Authors:** Haobo Ma, Wenlin Zhang

We prove the infinitude conjectures of Paul D. Hanna in the COMMENTS fields of OEIS A395835–A395838 (revisions 48, 23, 9 and 13). Each of the four sequences defined from the first negative coefficient has a term at every parameter n ≥ 2. The underlying algebraic series has infinitely many positive and infinitely many negative coefficients. We prove liminf M_n log(n)/n² ≥ 1/2 for the first negative index M_n and limsup a_n^(1/M_n) ≤ 4 for the corresponding magnitude a_n, giving one side of Hanna's growth conjecture.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25311775](https://doi.org/10.5281/zenodo.25311775)
- Concept DOI: [https://doi.org/10.5281/zenodo.25311774](https://doi.org/10.5281/zenodo.25311774)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [h3958-negcoef](https://mathesis-omega-research.apps.chrono-ai.fun/papers/h3958-negcoef?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hanna's four infinitude conjectures on first negative coefficients. Mathesis, version 2. https://doi.org/10.5281/zenodo.25311775

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/94d226ebef4ab4d8c191614dd217ffe6414776b3/D5/S3/Analytic/AlgebraicSeries/HannaA3958Infinitude.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/94d226ebef4ab4d8c191614dd217ffe6414776b3/D5/S3/Analytic/AlgebraicSeries/HannaA3958Infinitude.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/94d226ebef4ab4d8c191614dd217ffe6414776b3/D5/S3/Analytic/AlgebraicSeries/HannaA3958Infinitude.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
