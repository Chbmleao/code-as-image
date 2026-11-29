# NeurIPS evaluation-methodology papers: structure notes

Caveats. Text read is the arXiv version unless stated (arXiv versions often drop the NeurIPS checklist and sometimes differ from the camera-ready). "Oral/spotlight" is stated only where a source said so; no paper below is confirmed as an oral. Counts in the synthesis are out of 11 and count only what I saw in the text I read; an item I could not see is counted as absent, so counts are lower bounds.

## 1. Papers

| # | Title | First author | Venue/year | URL | How confirmed |
|---|-------|--------------|-----------|-----|---------------|
| 1 | Measuring what Matters: Construct Validity in Large Language Model Benchmarks | A. M. Bean | NeurIPS 2025 D&B | https://proceedings.neurips.cc/paper_files/paper/2025/file/1967e0fc3aa6cbbace562f5cb8e3954e-Paper-Datasets_and_Benchmarks_Track.pdf | proceedings PDF read in full (page footer says NeurIPS 2025 D&B Track) |
| 2 | Fantastic Bugs and Where to Find Them in AI Benchmarks | S. T. Truong | NeurIPS 2025 D&B | https://proceedings.neurips.cc/paper_files/paper/2025/file/5b44b99d012922011f0be1031a98c4f9-Paper-Datasets_and_Benchmarks_Track.pdf | proceedings PDF read (footer says NeurIPS 2025 D&B) |
| 3 | How Benchmark Prediction from Fewer Data Misses the Mark | G. Zhang | NeurIPS 2025 (poster) | https://neurips.cc/virtual/2025/poster/116085 ; text: https://arxiv.org/html/2506.07673v1 | NeurIPS poster page in search; arXiv HTML read |
| 4 | Understanding and Mitigating Numerical Sources of Nondeterminism in LLM Inference | J. Yuan | NeurIPS 2025 (main) | https://papers.neurips.cc/paper_files/paper/2025/file/f80094a824ba5912d4a2de169c404a40-Paper-Conference.pdf ; text: https://arxiv.org/html/2506.09501 | papers.neurips.cc URL in search; arXiv HTML read |
| 5 | Efficient multi-prompt evaluation of LLMs | F. Maia Polo | NeurIPS 2024 (main) | https://arxiv.org/abs/2405.17202 ; https://neurips.cc/virtual/2024/poster/95497 | NeurIPS poster/slides pages in search; arXiv v3 PDF read |
| 6 | On the Worst Prompt Performance of Large Language Models | B. Cao | NeurIPS 2024 (main) | https://proceedings.neurips.cc/paper_files/paper/2024/hash/7fa5a377b7ffabcce43cd00231bb3f9c-Abstract.html | proceedings PDF read, with checklist |
| 7 | A Careful Examination of Large Language Model Performance on Grade School Arithmetic (GSM1k) | H. Zhang | NeurIPS 2024 D&B | https://proceedings.neurips.cc/paper_files/paper/2024/hash/53384f2090c6a5cac952c598fd67992f-Abstract.html | proceedings abstract page in search; arXiv v4 PDF read (footer says NeurIPS 2024 D&B) |
| 8 | ConStat: Performance-Based Contamination Detection in Large Language Models | J. Dekoninck | NeurIPS 2024 (poster) | https://neurips.cc/virtual/2024/poster/96266 | NeurIPS poster page in search; arXiv v1 PDF read |
| 9 | BetterBench: Assessing AI Benchmarks, Uncovering Issues, and Establishing Best Practices | A. Reuel | NeurIPS 2024 D&B (spotlight per search result) | https://proceedings.neurips.cc/paper_files/paper/2024/hash/26889e8359e7ef8a7f5d77457364ca55-Abstract.html | proceedings abstract page in search; arXiv v1 PDF read. Proceedings abstract says 40 practices/25 benchmarks, arXiv v1 says 46/24 (version drift) |
| 10 | MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark | Y. Wang | NeurIPS 2024 D&B (spotlight per search result) | https://neurips.cc/virtual/2024/poster/97435 | NeurIPS page in search; arXiv v6 PDF read (footer says NeurIPS 2024 D&B) |
| 11 | Are We on the Right Way for Evaluating Large Vision-Language Models? | L. Chen | NeurIPS 2024 (poster) | https://neurips.cc/virtual/2024/poster/94237 | NeurIPS page in search; arXiv v2 (Apr 2024) read, may predate camera-ready |

Searched but dropped (venue not confirmed as NeurIPS): DyePack (listed on neurips.cc 2025 site, but formal proceedings entry found is EMNLP 2025), "Lost in Benchmarks?" (AAAI 2026), "Reliable and Efficient Amortized Model-based Evaluation" (cited as ICML 2025), ATLAS adaptive testing (ICML 2026). No NeurIPS 2024/25 oral on IRT or generalizability theory for LLM benchmarks was found; the IRT content in this set is in #2 and #5.

## 2. Per-paper structure

### 1. Measuring what Matters (NeurIPS 2025 D&B)
- Abstract (~130 words, one paragraph): importance of evaluation, construct validity defined, method (29 reviewers, 445 benchmarks), finding, "eight recommendations".
- 1 Introduction: defines construct validity, states the gap, Figure 1 (review pipeline) on page 2, ends with what was done and that a checklist is released. No bulleted contribution list.
- 2 Background (validity types); 3 Methods (corpus, inclusion criteria, codebook, kappa 0.524 on 46 double-coded papers); 4 Results (patterns by phenomenon/task/metric/claim); 5 Recommendations (8 numbered subsections, each with checklist items); 6 Discussion (includes a "limitations of our approach" paragraph); 7 Conclusion (one paragraph).
- Uncertainty: inter-rater agreement only; checklist answers NA for error bars and compute (no experiments).
- After references: NeurIPS checklist; supplement has A checklist, B taxonomies, C codebook, D inclusion process, E inter-rater agreement. Table of contents on the appendix page.

### 2. Fantastic Bugs (NeurIPS 2025 D&B)
- Abstract (~170 words): problem, assumption (mean score sufficient), method, "nine benchmarks, up to 84% precision", LLM-judge add-on. Code/data link in footnote 1.
- 1 Introduction: concrete example (GSM8K 5% invalid, DeepSeek-R1 rank changes), then a two-bullet contribution list.
- 2 Related Work (two paragraphs: benchmark repair, then psychometrics).
- 3 Measurement-theoretic signals: response matrix notation, lemma, statistics.
- 4 Experiments: opening paragraph previews 4.1 to 4.3; metrics (Sensitivity, Precision@k) defined before results; subsection titles state the finding.
- Uncertainty: error bars = one SD over 10 random seeds (resampling of models/organisations), stated in captions.
- 5 Conclusion, Limitations, and Future Directions (single section, two limitation sentences).
- Appendix: A datasets/models, B assumptions and critiques, C example invalid questions, D LLM-judge prompt, then checklist (stat significance answered Yes, "Section 4").

### 3. How Benchmark Prediction from Fewer Data Misses the Mark (NeurIPS 2025)
- Abstract (~250 words, one paragraph): cost motivation, scope (11 methods, 19 benchmarks), baseline finding, similarity/extrapolation finding, AIPW method, closing claim.
- 1 Introduction opens with a cost figure (4,200 GPU hours), 1.1 Our Contributions uses four run-in bold claims; Figure 1 in intro.
- 2 Related Work (three dense paragraphs, ~60 refs) before 3 What is Benchmark Prediction (3.1 formulation, 3.2 methods as bullets).
- 4 Experiments: 4.1 setup (benchmarks with model counts), 4.2 interpolation, 4.3 extrapolation, 4.4 reliance on model similarity, 4.5 ablation on core-set size.
- Uncertainty: 100 random trials; averages in main text; standard errors only in appendix figures; no significance tests.
- 5 Conclusion (three prose paragraphs). Appendix A methods and equations, B setup, C more results and runtime, D "Broader impacts and limitations" (the only limitations text).

### 4. Numerical Sources of Nondeterminism in LLM Inference (NeurIPS 2025)
- Abstract (~250 words): reproducibility problem, quantified swing under BF16 greedy decoding, cause (floating-point non-associativity), "first systematic investigation", LayerCast, code link.
- 1 Introduction: two evaluation practices, why reasoning models are affected, three-bullet contributions, Figure 1.
- 2 Preliminary and Analysis (practices; precision and GPU kernels with worked examples).
- 3 Reproducibility issues: 3.1 setup (4 models, 5 benchmarks, vLLM, temperature 0.7, top-p 0.95, 12 runtime configs, metrics defined), 3.2 to 3.4 results with finding-as-title headings ("Greedy Decoding != Deterministic Output").
- 4 LayerCast (method, Figure 7 workflow, results). 5 Related Works placed after results. 6 Conclusion (one paragraph).
- Uncertainty: sample SD across system configurations, explicit that it is not repeated-seed variance; no CIs. No limitations section; caveats inline (small AIME).
- Appendix A to F: prompt formats, extra figure, supplementary greedy results, ablations, full Pass@1 tables, LayerCast tables (26 tables total).

### 5. Efficient multi-prompt evaluation of LLMs (NeurIPS 2024)
- Abstract (~190 words): prompt sensitivity problem, PromptEval, consistency proof, three benchmarks, headline budget number (100 templates for the cost of 2 single-prompt evaluations), extra uses. Footnote with code.
- 1 Introduction with Figure 1 (error vs budget), IRT framing, four-bullet contributions with section pointers; 1.1 Related work inside the intro.
- 2 Problem statement; 3 Method (IRT correctness model, algorithm boxes); 4 theory (consistency); 5 Assessing strategies (metric defined: Wasserstein-1, quantile error; budgets x1 to x4); 6 Further applications; 7 Prompt sensitivity study of 15 LLMs; 8 Conclusion with future work; 9 Acknowledgements.
- Uncertainty: estimation error against ground truth over budgets and repeated draws; no separate CIs found in what I read.
- Appendix A Limitations (pointer from conclusion), B to G (bounded outputs, complexity, compute resources, per-task errors, number of prompts, judge plots), K template preferences.

### 6. On the Worst Prompt Performance of LLMs (NeurIPS 2024)
- Abstract (~190 words): problem, limits of prior setup, RobustAlpacaEval, numbers (45.48 point gap, worst 9.38%), analysis, limited fix, code link.
- 1 Introduction: motivation, detailed result paragraph, three-bullet contributions. 2 Related Work. 3 Benchmarking (3.1 construction: 10 paraphrases per query, GPT-4 then manual review; 3.2 results). 4 Analysis (4.1 model-agnostic, 4.2 model-dependent). 5 Improving worst prompt performance. 6 Conclusion containing a two-sentence limitations statement.
- Uncertainty: none; checklist item 7 answered No with a justification; compute answered No with justification.
- Appendix A benchmark construction, B identifying worst prompts; checklist at the end.

### 7. GSM1k (NeurIPS 2024 D&B)
- Abstract (~190 words): contamination concern, GSM1k design, 8% drop, Spearman r2 = 0.36, balanced closing sentence ("many models show minimal signs").
- 1 Introduction (contamination, benchmark list, release policy); no contribution bullets. 2 Related Work (2.1 Data Contamination), 3 GSM1k (3.1 quality checks, 3.2 difficulty matching by human solve rates and LLM solve rates), 4 Results (harness fork, 5-shot, temperature 0, API query dates, ablations pointers), 5 Analysis as four "Lesson" subsections, 6 Discussion (single paragraph, serves as conclusion).
- Uncertainty: standard errors and significance in Appendix F per the (old-style) checklist.
- Appendix: annotator UI and prompts (C, D), alternative prompting (E), full tables (F), 50 examples (G), n-shot ablations (K). Dataset withheld with a stated release criterion.

### 8. ConStat (NeurIPS 2024)
- Abstract (~170 words): problem, why existing methods fail, new definition, method, large evaluation, named models found contaminated. Footnote with code.
- 1 Introduction with Figure 1 overview and a four-bullet "Key Contributions" list with section pointers. 2 Defining Contamination (2.1 formal definition). 3 ConStat (bootstrap over reference models and samples, pivotal intervals, p-value). 4 Evaluation (4.1 setup, control study with baselines, 4.3 to 4.5 real models). 5 Related Work after the results. 6 Discussion with run-in "Limitations" and "Impact" paragraphs. 7 Conclusion.
- Uncertainty: p-values, 95% lower bounds, multiple-testing correction stated in text.
- Appendix: A extra results, B simulation, E all test results.

### 9. BetterBench (NeurIPS 2024 D&B)
- Abstract (~170 words): stakes, framework (46 practices, 24 benchmarks), findings (quality varies, no significance reporting), checklist, living repository URL.
- 1 Introduction defines "benchmark", prior work; no bulleted contributions. 2 Related Work (AI benchmarking; practices in other fields). 3 Methodology. 4 Assessment criteria (design, implementation, documentation, maintenance). 6 Quantitative results (95% bootstrap in sensitivity analysis, Appendix D). 7 Discussion, 8 Open challenges, 9 Limitations (own section), 10 Impact statement. No conclusion heading.
- Appendix: criteria with scoring rubrics, lifecycle, list of assessed benchmarks, sensitivity analysis, per-stage scores, flow diagram, checklist.

### 10. MMLU-Pro (NeurIPS 2024 D&B)
- Abstract (~190 words): saturation problem, what MMLU-Pro is, 16 to 33% drop, prompt sensitivity 4-5% vs 2% over 24 prompts, CoT finding.
- 1 Introduction with Figure 1 and numbered list of design differences and findings. 2 Related Work (LLMs; evaluation benchmarks). 3 Benchmark (3.1 overview, 3.2 construction pipeline, Figures 2 and 3). 4 Experimental Setup. 5 Results and Analysis (5.1 overall, 5.3 error analysis of 120 GPT-4o errors). 6 Comparison with MMLU (difficulty, reasoning level, stability degree: 24 prompts, ranges and maxima, no CIs). 7 Limitations (own short section, two sentences). 8 Conclusion.
- Appendix A.1 construction details, A.4 compute, A.5 dataset licensing.

### 11. MMStar (NeurIPS 2024, arXiv v2)
- Abstract (~230 words): two enumerated issues with numbers (GeminiPro 42.9% on MMMU without images; Sphinx-X-MoE 43.6%), MMStar, two new metrics (multi-modal gain, leakage), 16 models.
- 1 Introduction with a three-bullet contribution list. 2 Related Work. 3 Two overlooked issues (evidence for each). 4 MMStar (pipeline, 4.3 gain/leakage metrics). 5 Experiments (5.1 setup, 5.2 results, 5.3 gain/leakage analysis). 6 Conclusion with future work. Appendix A onward: example cases. No limitations section and no uncertainty reporting in the arXiv text.

## 3. Synthesis checklists (counts out of 11, lower bounds)

Title
- Names the object measured or the problem, not the method alone: 11/11
- 15 words or fewer: 11/11
- Colon subtitle: 4/11 (not required)
- Names a method or benchmark in the title: 3/11
- No full-sentence claims or questions as title except one question title: 10/11 plain noun phrase or short claim

Abstract
- One paragraph, no citations, no bullets: 11/11 (required by style file for paragraph form)
- 130 to 250 words: 11/11
- Opens with why evaluation matters or the failure being addressed: 11/11
- States what was done in the first person plural or passive ("we introduce", "we conduct"): 11/11
- Gives at least one concrete number from the results: 10/11
- Names the scale of the study (models, benchmarks, items, reviewers): 10/11
- Ends with an implication or recommendation, not a limitation: 11/11
- Code, data or repository link in abstract or first-page footnote: 7/11

Introduction
- Explicit contribution list (bullets, headed paragraphs or numbered findings): 8/11
- Concrete motivating example or number before the contribution list: 8/11
- Defines the key term used for measurement (benchmark, construct validity, contamination, prompt sensitivity): 7/11
- Figure 1 on page 1 or 2 showing the main result or pipeline: 7/11
- Contributions point to later sections by number: 2/11
- Intro does not report limitations: 11/11

Related work
- Separate section directly after the intro: 8/11; inside the intro 1/11; after results 2/11
- Closes by stating how this work differs: 4/11 (Bugs, HowBM, Worst, ConStat)
- Cites psychometrics or a named prior measurement study: 4/11

Methods / setup
- Models, benchmarks and metrics named with counts before results: 11/11
- Metrics defined by formula or sentence before use: 9/11
- Decoding and prompt settings stated (temperature, shots, harness, dates): 3/11 seen (GSM1k, Numerical, MMLU-Pro partly)
- Baselines named: 5/11
- Dataset construction or review procedure described with counts and agreement: 4/11 (MWM kappa, GSM1k, MMLU-Pro, MMStar)
- Compute and licence statements in main text or appendix: 4/11 for compute (PromptEval, MMLU-Pro, GSM1k, Bugs), 1/11 for licences

Results
- Subsection titles say what was measured; 3/11 state the finding as a sentence (Bugs, Numerical, GSM1k lessons)
- Numbers repeated in text and in figure or table captions: 9/11
- Some form of variability reported in main text (SD, SE, bootstrap CI, p-value): 4/11 (ConStat, Bugs, Numerical, BetterBench); anywhere including appendix: 6/11
- States what the variability covers (seeds, configs, bootstrap units): 3/11
- Ablation or sensitivity analysis: 8/11
- Error analysis or qualitative examples: 5/11
- Claims without any uncertainty and no stated reason: 4/11 (MMStar, MMLU-Pro, PromptEval main text, HowBM main text)

Discussion
- Separate Discussion section: 4/11
- States what the result means for how benchmarks are built or used: 7/11

Limitations
- Dedicated heading in main text or appendix: 6/11 (MMLU-Pro, BetterBench, Bugs combined, ConStat run-in, HowBM appendix, PromptEval appendix)
- Limitation sits in Discussion or Conclusion paragraph: 2/11
- No visible limitations text in what I read: 3/11
- Limitations name scope (few models, one format, one benchmark family): 8/8 of those that have one
- Checklist Limitations answer points to a section: not verifiable in most arXiv copies

Conclusion
- Section titled Conclusion: 9/11 (GSM1k ends with Discussion, BetterBench with Open Challenges/Impact)
- One to three paragraphs: 9/9
- Restates the main finding with the key number: 7/9
- Mentions future work: 4/11
- Introduces no new results: 11/11

References
- Single consistent style within the paper: 11/11 (numeric 7, author-year 4)
- Include preprints and blog posts with URL: 6/11 seen
- Placed before appendix and checklist: 11/11

Appendix
- Present: 11/11
- Extra tables, per-benchmark or per-model results: 8/11
- Prompt templates or annotation instructions: 5/11
- Derivations, assumptions or critiques of the method: 3/11
- Full checklist after the appendix in the proceedings PDFs: 5/5 of those with the checklist visible

Figures and tables
- Caption states variables, units and direction of "better": 6/11
- Figure or table numbered in order, caption below figures and above tables: 11/11
- Tables use horizontal rules only: 11/11
- Caption defines the metric and n each time (HowBM style): 1/11 seen explicitly
- Legible in grayscale: not checked

## 4. Official NeurIPS 2025 requirements

Sources: CFP = https://neurips.cc/Conferences/2025/CallForPapers ; STY = https://media.neurips.cc/Conferences/NeurIPS2025/Styles.zip (neurips_2025.pdf and neurips_2025.tex inside, read locally) ; CHK = https://neurips.cc/public/guides/PaperChecklist (page read was labelled NeurIPS 2026, 16 questions; the 2025 template STY lists the same 16 questions) ; LLM = https://neurips.cc/Conferences/2025/LLM. Pages https://neurips.cc/Conferences/2025/PaperInformation/PaperChecklist, .../StyleFiles and .../FormattingInstructions returned 404.

Structure and length
- [ ] Main text at most 9 content pages including figures and tables (CFP, STY). Camera-ready gets 1 extra page (CFP).
- [ ] References, checklist and technical appendices do not count toward pages (CFP, STY).
- [ ] Single PDF, suggested order: paper, references, (optional appendix), checklist (CFP; the STY checklist text says the checklist follows references and supplemental material). Max 50 MB main file (CFP).
- [ ] Appendix has no page limit; may be in the PDF or as a separate PDF in the supplementary ZIP; appendix plus supplement 100 MB total; appendices in the PDF cannot change after the full-paper deadline (CFP).
- [ ] Use neurips_2025.sty unmodified; no changes to margins, fonts or spacing; violations can lead to rejection without review (CFP, STY).
- [ ] Submission omits `final` and `preprint` options (anonymous, line numbers); `preprint` for arXiv versions, which must not say where it was submitted (STY, CFP). Do not cite line numbers.
- [ ] US Letter, Type 1 or embedded TrueType fonts, pdflatex, pages numbered (STY).

Form of sections
- [ ] Abstract is one paragraph, "Abstract" centered bold 12 pt, 10 pt text indented 0.5 in each side (STY). Title and abstract must carry real information; placeholder abstracts risk removal (CFP).
- [ ] Title 17 pt bold centered between rules; headings bold, flush left, lower case except first word and proper nouns; level 1 is 12 pt (STY).
- [ ] Figures: caption below, sentence case, numbered consecutively, legible in black and white (STY). Tables: title above, no vertical rules, booktabs recommended (STY).
- [ ] Footnotes sparingly; natbib citations, author-year or numeric but consistent (STY).
- [ ] Self-citations in third person; no acknowledgments at submission; anonymized supplement and links (CFP, STY).

Checklist content (CHK, STY)
- [ ] Checklist included (missing checklist is desk reject); each answer Yes/No/NA with a justification that points to sections; No or NA is not grounds for rejection if justified.
- [ ] Claims: abstract and introduction match contributions and scope.
- [ ] Limitations: encouraged as a separate section; cover assumptions, scope (few datasets or runs), factors affecting performance; honesty is not to be penalized.
- [ ] Error bars or significance: report for main claims; say what variability they capture, how computed, SD vs SE, assumptions; 2-sigma preferred if normality unverified; no out-of-range symmetric bars.
- [ ] Compute resources: hardware type, memory, storage, compute per run, total compute including failed and preliminary runs.
- [ ] Reproducibility and setting: data splits, hyperparameters and how chosen; key details in main paper; code optional but route to verification expected; instructions with exact commands if code is released (anonymized at submission).
- [ ] Licenses: cite creators, give version, URL and licence name for each existing asset; new assets documented with licence, limitations, consent.
- [ ] Broader impacts: discuss positive and negative societal impact, or justify NA. Safeguards for high-risk releases. Code of Ethics conformity.
- [ ] Human subjects: instructions, compensation, IRB or equivalent.
- [ ] LLM usage (Q16): describe if an LLM is an important, original or non-standard part of the method (CHK, LLM). Writing-only use needs no declaration in the paper; authors remain responsible for all content and references (LLM).

Process
- [ ] All authors have OpenReview profiles; no dual submission; D&B papers go to a separate portal and cannot be in both tracks (CFP).
- [ ] Camera-ready needs a funding disclosure (CFP).
