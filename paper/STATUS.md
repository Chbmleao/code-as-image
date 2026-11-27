# Paper status (UFM-14)

Final block, 2026-11-27. Every section and the appendix are written. Spec:
`~/.claude/specs/paper-final.md`. Deadline 2026-11-30, body at most 8 pages (references and
appendix excluded), Portuguese, NeurIPS 2025 style with the `final` option.

## Build (2026-11-27)

`uv run python paper/build.py --final --overleaf` exits 0: the body ends on page 8, 15 pages in
all, 0 todos, 0 undefined references or citations, 0 overfull lines. Two builds in a row give the
same `numbers.tex`, tables and figures byte for byte. `uv run pytest`: 331 passed, 19 skipped.

The body is full. Any sentence added needs a cut elsewhere.

Cut for space, in the spec's order: the literature comparison in the discussion (D8), the reason
for temperature 0.7 (M10), the second-construct sentence (M11), the common slope and probit
sentences (R4, now rows of the secondary table), the token ratio definition in methods (M8, kept
in the caption of the main table), the 12 df sentence (L5). Fig. 1 is 2.0 in tall and Fig. 2 is at
80% width.

## Review (2026-11-27, four fresh-context reviewers, one lens each)

| Lens | Rows | Fixed | Left, with the reason |
|---|---|---|---|
| Claims against sources | 9 fail, 3 unverified, 14 pass | Indentation row marked outside the plan; never-passed sample reworded (drawn before the exclusions, floor not attributed to items); hand-read caption says the 2 Sonnet false fails are on excluded items; control count per benchmark; length sentence tied to the first block; CodeOCR QA score named; the two predictions are "recorded here", not fixed earlier | Hand-read labels "conferidos pelo autor": the author reports having checked them; `results/audit/summary.md` and `docs/decisions.md` still say not checked by a person. Exercise numbers and the literature numbers rest on the notes, not on the PDFs |
| Rubric | every required item and every must row pass | none needed | D8, M10, M11, M8, R4, L5 are the space cuts above |
| Writing | 22 fail, 2 pass | Tabela and Figura spelled out everywhere; desvio-padrão hyphenated; "os outros seis modelos" explained; "Por isso" before the repository sentence removed | Term renames (gap, penalidade, bloco), abbreviation glosses, paragraph splits and the exercise tags stay: no room in 8 pages, and the exercise tags are required content |
| Formatting | 8 fail, 8 pass | Appendix headings stay with their floats; `fig:claude` and `tab:sizes` referenced in the text; narrow appendix tables no longer scaled up; link boxes hidden | Figure fonts of 6 to 7 pt; the book entry has no publisher and glmmTMB has no pages (not invented); two arXiv ids not rechecked online |

No second review round was run: the fixes after the review are the ones listed here.

## Overleaf

`uv run python paper/build.py --overleaf` also fills `paper/out/overleaf/` (not versioned): the
sources plus the generated `numbers.tex`, `tables/` and `figures/`. Drag the folder's contents into
a new Overleaf project and set the compiler to XeLaTeX (Menu > Compiler): the folder compiles with
tectonic, which is XeTeX. pdfLaTeX has a branch in the preamble but was not tested, since no
pdfLaTeX is installed here. Overleaf cannot run the scripts: when results change, rerun the build
here and upload `numbers.tex`, `tables/` and `figures/` again.

## Open questions

- The four exercise statements are not in the repo; sections follow the UFM-14 description.
- `results/audit/summary.md` and `docs/decisions.md` say the hand-read labels were not checked by
  a person; the paper says the author checked them. The docs need the same update.
- `docs/validity_audit.md` carries figures from before the exclusions; the paper uses the current
  JSON values.
- The appendix follows the references (NeurIPS convention); the body stands without it.
