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

## Guidelines pass (2026-11-28)

Checked against `Final Project Guidelines.pdf` (sections 3.1 and 3.2) and against two surveys of
published papers, saved in `paper/notes/`.

Added to the body: the two research questions and the four course concepts in the introduction;
a discussion subsection comparing the gap with prior work and saying what worked, what did not
and what was learned; a conclusion with the contributions, the implications and three next steps;
the abstract now ends on the implication.

Moved to the appendix to pay for it: the data licenses, the leave-one-project-out check, the
last-block sensitivity, the likelihood-ratio line, the C statistic, the 1-run and 3-run
reliabilities and the MCMC convergence note, the contamination control and flag overlap, the
Claude Holm family and ceiling, and the first-block name errors and length association. The
appendix also gained the fixed notice sentence and the recorded GPU hours.

The hand-read labels are now described only as checked by hand by the author, in the paper and in
the README.

Code: docstrings on the public functions of `src/codeimg/` (13 functions in the graders and
answer extractors stay bare, because `tests/test_grade.py::test_moved_code_is_unchanged` compares
them with the originals in `benchmarks/`), `paper/build.py` finds tectonic on `PATH`, and the
README maps each table and figure to its function and source file.

Not done: no example of a rendered page in the paper (the images are not distributed); the survey
notes were read through a fetch tool and their numbers were not checked against the PDFs, so none
of them was added to the paper; no fresh review round after these edits.

## Readability pass (2026-11-28 to 2026-11-30)

The body now explains each statistic in one plain sentence and keeps test statistics, degrees of
freedom, the mixed-model specification, the Wald test, the Pearson check, the Spearman-Brown
reliabilities, the likelihood-ratio test and the Claude logit difference in the appendix. The
deviations subsection moved to Appendix A and the paper lists two contributions. No number changed.

Three read-only reviews ran on 2026-11-30 (Portuguese, sentence clarity, reading rhythm against
NeurIPS evaluation papers) and their fixes are applied. Left as is on purpose: the three short
discussion subsections that answer course exercises, and the worked / did not work / learned
paragraph that the course guidelines ask for.

`paper/notes/conceitos_basicos.md` is a study guide in Portuguese for the statistics in the paper.
Some sentences it quotes from the body now sit in the appendix.

Not done: the PDF was not reread end to end after the last edits; only the build, the references,
the page limit and the tests were checked.

## Banner alignment (2026-12-03)

The body now follows the three results of the banner: every open model loses (4.1), the token
saving comes with a large loss (4.2, with the new relative loss, gap over text rate, as
`relLoss*` macros) and the image changes which items are hard (4.3, with the item correlation
figure moved from the appendix to the body). The mixed-model equation is back in the methods, and
the abstract, the contributions and the conclusion list the three results.

Paid for with: the last-block pointer in 4.1, the variance-ratio sentence (kept in the secondary
table), the Claude copy-flag paragraph (now in Appendix E), the gap sentence at the end of the
first introduction paragraph, and Figures 2 and 3 at 62% width.

Five read-only reviews ran on 2026-12-06 (claims against sources, statistics, writing, layout and
guidelines, code and banner). Every recomputed number matched. Applied: Holm described as a
correction of p-values, not of intervals; the CoderUJB out-of-sample comparison called
inconclusive in every section; the relative loss stated as a fraction, a point estimate with no
interval; the text-run correlation given as a reference, not a ceiling; floor and unequal
discrimination named as other causes of a low item correlation; the penalty defined on the mean
of the three sizes; a predicate for the relative loss sentences; Figures 2 and 3 drawn at 72% of
the text width so their type is not scaled down.

Left open: the introduction still has two questions (P1, P2) for three results; the title of
result 3 is stronger than the CoderUJB evidence; the relative loss has no interval (that needs a
new analysis); the conclusion does not mention Claude.

`uv run python paper/build.py --final`: body ends on page 8, 16 pages, 0 todos, 0 undefined
references. `uv run pytest tests/test_paper.py`: 39 passed. The full test suite was not rerun.

## Relative loss interval and appendix removal (2026-12-06)

- Result 3 is now titled "a penalidade da imagem varia entre itens", in the heading, abstract,
  introduction and conclusion.
- `scripts/analysis.py relative-loss` writes `results/analysis/relative_loss.json`: the relative
  loss of each open model with a 95% percentile interval over the 2000 joint cluster draws of the
  pooled gap. 7 of the 10 lower bounds are above 0.5; the three below are Qwen2.5-VL 7B in both
  benchmarks and Qwen3.5 27B in DevEval. Gemma's interval overlaps Mistral's in both.
- The appendix is out of `main.tex` and every pointer to it is gone from the body. The PDF has 10
  pages, with the body ending on page 8. `sections/appendix.tex`, the appendix tables and their
  generators are still in the tree, unused by the PDF.
- Not done: the conclusion still does not mention Claude, and the introduction keeps P1 and P2.
