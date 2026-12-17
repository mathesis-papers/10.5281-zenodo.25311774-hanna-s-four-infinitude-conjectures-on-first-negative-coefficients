# Hanna's four infinitude conjectures on first negative coefficients

Haobo Ma and Wenlin Zhang. Licensed under CC BY 4.0.

## Build and coefficient check

Run `tectonic note.tex` with Tectonic 0.17.0, or `pdflatex note.tex` twice
with Latin Modern, AMS-LaTeX, geometry, booktabs, hyperref and xurl installed.
The bibliography is included in `note.tex`; there is no separate BibTeX step.

Run `python3 check_coefficients.py` (Python 3, no extra dependencies) to compare
two exact integer methods on the stated finite range and to check rows 2–12
of the four OEIS tables. The checker also verifies the first-ratio positivity
condition on the stated finite range. The infinite assertions follow from
the proofs in the note.

## Proof coverage

In the [Lean file](https://github.com/the-omega-institute/trureturing/blob/94d226ebef4ab4d8c191614dd217ffe6414776b3/D5/S3/Analytic/AlgebraicSeries/HannaA3958Infinitude.lean),
`A395835.result`, `A395836.result836`, `A395837.result837` and
`A395838.result838` establish the corresponding infinite-domain statements.
The fourth statement concerns the forward differences; the OEIS table
prepends the initial index and shifts those differences by one display row.
The written proofs establish infinitely many coefficients of both signs for
each parameter, the exact coefficient formula, the Catalan stabilization,
the lower bound on the first negative index and the upper root-growth estimate.
