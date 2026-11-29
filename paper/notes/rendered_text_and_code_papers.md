# Similar-topic paper notes (web research, read from arXiv HTML/abs pages unless marked)

Read via WebFetch, which summarises the page with a small model; numbers were taken from that summary, not re-checked against the PDF.

## 1. Papers
| # | Title | First author | Venue, year | URL | Confirmed how |
|---|---|---|---|---|---|
| 1 | DeepSeek-OCR: Contexts Optical Compression | Haoran Wei | arXiv preprint, Oct 2025 | https://arxiv.org/abs/2510.18234 | full HTML read |
| 2 | Glyph: Scaling Context Windows via Visual-Text Compression | Jiale Cheng | arXiv Oct 2025; ACL 2026 long (aclanthology 2026.acl-long.1722, seen in search listing only) | https://arxiv.org/abs/2510.17800 | full HTML read; venue from search listing, ACL page not opened |
| 3 | Text or Pixels? It Takes Half | Yanhong Li | EMNLP 2025 Findings (aclanthology 2025.findings-emnlp.558, search listing only); arXiv Oct 2025 | https://arxiv.org/abs/2510.18279 | full HTML read; venue from search listing |
| 4 | Vision-centric Token Compression in LLM (Vist) | Ling Xing | NeurIPS 2025 spotlight (nips.cc poster 117407, search listing); arXiv v5 Dec 2025 | https://arxiv.org/abs/2502.00791 | full HTML read; venue from search listing |
| 5 | VTCBench: Can VLMs Understand Long Context with Vision-Text Compression? | Hongbo Zhao | arXiv preprint, Dec 2025 | https://arxiv.org/abs/2512.15649 | HTML read (first 100k chars) |
| 6 | Reading, Not Thinking: Modality Gap When Text Becomes Pixels in MLLMs | Kaiser Sun | arXiv preprint, Mar 2026 | https://arxiv.org/abs/2603.09095 | HTML read |
| 7 | CodeOCR: On the Effectiveness of VLMs in Code Understanding | Yuling Shi | arXiv preprint, Feb 2026 | https://arxiv.org/abs/2602.01785 | HTML read (first 100k of 135k chars) |
| 8 | Can VLMs Handle Long-Context Code? An Empirical Study on Visual Compression (LongCodeOCR) | Jianping Zhong | arXiv preprint, Jan 2026 | https://arxiv.org/abs/2602.00746 | HTML read |
| 9 | Token-Efficient Multimodal Reasoning via Image Prompt Packaging | Joong Ho Choi | arXiv preprint, Apr 2026 | https://arxiv.org/abs/2604.02492 | HTML read |
| 10 | Pixels for Programs? Input-Token Accounting for Source Code as Text and Images | Ronak Bhalgami | arXiv preprint, Jul 2026 | https://arxiv.org/abs/2607.21672 | abstract page only (PDF unreadable); no section data |
| 11 | CodeShrink: Adaptive Visual Compression for Efficient Multimodal Code Understanding | Wenxin Tang | arXiv preprint, Jul 2026 | https://arxiv.org/abs/2607.29637 | abstract page only (PDF unreadable); no section data |
| 12 | RepoBench: Benchmarking Repository-Level Code Auto-Completion Systems | Tianyang Liu | ICLR 2024 (proceedings.iclr.cc listing seen in search); arXiv Jun 2023 | https://arxiv.org/abs/2306.03091 | arXiv HTML read; venue from search listing |
| 13 | EvoCodeBench: An Evolving Code Generation Benchmark with Domain-Specific Evaluations | Jia Li | NeurIPS 2024 Datasets & Benchmarks (neurips.cc poster 97531, search listing) | https://arxiv.org/abs/2410.22821 | arXiv HTML read; arXiv page itself does not name the venue |
| 14 | Can Language Models Replace Programmers for Coding? RepoCod Says "Not Yet" | Shanchao Liang | ACL 2025 ("To appear in Proceedings of ACL 2025" on arXiv v5) | https://arxiv.org/abs/2410.21647 | HTML read |
| 15 | SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains? | John Yang | ICLR 2025 (iclr.cc poster 28177, search listing); arXiv Oct 2024 | https://arxiv.org/abs/2410.03859 | HTML read (first 100k chars); venue from search listing |

Not found: a NeurIPS D&B or ICLR paper that renders repository code as images for repo-level code generation scored by unit tests. Closest is CodeOCR / LongCodeOCR (arXiv), which use EM/ES, accuracy, CompScore, not unit tests, except HumanEval in #6 and #9.

## 2. Per-paper notes
### 1 DeepSeek-OCR
Sections: Abstract; 1 Introduction (3 contributions); 2 Related Works (vision encoders, end-to-end OCR); 3 Methodology (architecture, DeepEncoder ~380M, 3B MoE decoder with 570M active, data engine, training); 4 Evaluation (Fox compression study, OmniDocBench, qualitative); 5 Discussion (forgetting-by-downsizing idea); 6 Conclusion.
Headline: Fox, 100 English pages, 600-1300 text tokens: Small mode (100 vision tokens) 96.8-98.5% precision at 6.7-9.7x; 87.1% at 12.6x; Tiny (64 tokens) 59.1% at 19.7x. OmniDocBench English overall edit distance: Small 0.221 (100 tokens), Gundam 0.127 (795), vs GOT-OCR2.0 0.287 (256), MinerU2.0 0.133 (6790).
Uncertainty: none; single values; 100-page eval.
Limits: precision drops past 10x; not a chatbot; OCR alone insufficient to validate optical compression; NIAH deferred.
Comparison: OmniDocBench table with per-model token counts; Fox has no external baseline.

### 2 Glyph
Sections: 1 Intro; 2 Related Work (long context; MLLMs/OCR); 3 Method (framework, rendering config + compression ratio, continual pretraining, LLM-driven genetic search, post-training SFT+GRPO+OCR aux); 4 Experiments (setup, LongBench/MRCR/Ruler, efficiency, MMLongBench-Doc, ablations); 5 Conclusion; Limitations; Appendix A-B.
Headline: GLM-4.1V-9B-Base backbone; LongBench avg 50.56 (GPT-4.1 56.03, Qwen3-8B 47.46, GLM-4-9B-Chat-1M 49.27) at 3.3x compression; Ruler 94.67 at dpi 120 (1.2x), 72.17 at dpi 72 (4.0x); MRCR 4-needle 25.81 vs Qwen3-8B 23.02; ~4x faster prefill/decode.
Uncertainty: none (point averages).
Limits: sensitive to rendering params; UUID OCR hard; weaker task generalisation; no agentic tasks.
Comparison: Tables 1-3 bold/underline vs text LLMs; appendix 2-needle MRCR shows Glyph behind two baselines, not said in main text.

### 3 Text or Pixels? It Takes Half
Sections: Abstract; 1 Intro; 2 Related Work; 3 Methodology (hybrid text+image input, rho = m/k); 4 Experiments (RULER S-NIAH; CNN/DailyMail); 5 Conclusion; Limitations; Appendices A-D.
Headline: GPT-4.1-mini hybrid 98-99% with 0.53-0.61 of text tokens (100 passages); Qwen2.5-VL-72B 98-99% at 0.42-0.49. CNN/DM: GPT text 693 tokens ROUGE-L 16.26 vs image 225 tokens 15.31 vs LLMLingua-2 13.75.
Uncertainty: none, temperature 0.
Limits: no contexts of tens of thousands of tokens; no coding tasks; API latency overhead.
Comparison: Table 2 vs Select-Context and LLMLingua-2 (not rate-matched for Qwen). Internal inconsistencies in latency range and pdflatex vs tectonic.

### 4 Vist
Sections: Abstract; 1 Intro; 2 Related Work; 3 Methodology (pipeline, rendering to 224x224, frozen ViT-L/14 + Perceiver resampler 64 tokens, PVE loss); 4 Experiment (long-context LM, ICL, open-domain QA, ablation); 5 Discussion; 6 Conclusion.
Headline: 2048 text tokens to 448 visual (2.3x); 16% fewer FLOPs, 50% less memory than CEPE* at 14k; ICL 46.3 vs 44.1 (CEPE*); TriviaQA/NQ/PopQA EM 25.20/8.71/11.44 vs CEPE* 16.41/6.09/4.92. TinyLlama base, 11B RedPajama tokens.
Uncertainty: ICL averaged over 3 seeds, no SD; rest single values.
Limits: loses to 20-demo TinyLlama; not uniformly better than CEPE* on PG19/Proof/Code PPL; English only.
Comparison: tables vs Replug, StreamingLLM, CEPE*, ToMe, FastV. Abstract's 7.6% not derivable from tables.

### 5 VTCBench
Sections: Abstract; 1 Intro; 2 Related Work; 3 VTCBench (ratio r = N_T/N_I; retrieval, reasoning, memory); 4 Experiments (setup, main results, rendering config, needle position, error analysis); 5 VTCBench-Wild; 6 Conclusion; Appendix incl. limitations.
Headline: 11 open + 2 proprietary VLMs vs Qwen3-8B; at r=2.00, 896x896. Qwen3-8B retrieval 95.57 at 32k, reasoning 17.45 at 32k. Font size matters: Qwen2.5-VL-7B S-NIAH 1k 73.64 at 10pt vs 100.00 at 20pt. Wild overall: Qwen3-8B 73.55, Gemini-2.5-Pro 63.68, GPT-5 61.23.
Uncertainty: none; single runs; depths averaged over 11 positions.
Limits: English only, no code, 32k max, closed-API opacity.
Comparison: predecessors (DeepSeek-OCR, Glyph, Vist) in related work; Qwen3-8B text baseline in tables.

### 6 Reading, Not Thinking
Sections: 1 Intro; 2 Related Work; 3 Evaluation Setup (7 datasets incl. HumanEval, GSM8K; 5 input modalities; 7 MLLMs); 4 Results (gap, OCR explanation, rendering confounds); 5 Error Analysis (4,195 errors, grounded theory); 6 Self-Distillation; 7 Conclusion; appendices.
Headline: Qwen3-VL-8B GSM8K 93.56 text vs 30.71 image; self-distillation lifts image to 92.72. GPT-5.2 HumanEval 100 text, 100 image, but 71.34 instruction+image. Font alone swings accuracy up to 47 points (abstract claim).
Uncertainty: none; sample sizes only.
Limits: GPT-5.2 coded errors; one model and one train set for distillation.
Comparison: prose vs PixelWorld, REST, Li et al.; explicitly contradicts REST on font.

### 7 CodeOCR
Sections: Abstract; 1 Intro (RQ1-RQ5); 2 Background; 3 Experimental Setting (benchmarks, 7 models, rendering/compression, baselines NoCtx and Text, implementation); 4 Results (RQ1 to RQ5, each ends with a numbered finding); 5 Discussion (latency, threats); 6 CodeOCR tool; 7 Related Work; 8 Conclusion.
Setup: GPT-5-mini, GPT-5.1, Gemini-2.5-Pro, Gemini-3-Flash, Gemini-3-Pro, Qwen-3-VL 235B, GLM-4.6v; completion (EM, ES), summarisation (CompScore), clone detection (ACC, F1), code QA (ACC); 2240x2240, 40 px font, 1x/2x/4x/8x.
Headline: GPT-5-mini clone F1 33.2 text to 47.0 image; Gemini-3-Pro code QA 74.8 text, 77.2 image, 79.5 at 8x; GLM-4.6v QA 72.6 at 1x to 39.7 at 8x.
Uncertainty: 5 repeats, mean +- SD, Wilcoxon signed-rank (p<0.05, p<0.01); no CIs.
Limits: contamination (NoCtx baseline, fresh repos), mostly Python, 7 models, one theme.
Comparison: NoCtx and Text rows in Table 3; OCR models in prose only.

### 8 LongCodeOCR
Sections: Abstract; Intro; 2 Limitations of Selective Filtering; 3 Framework; 4 Study Design (datasets, baselines, metrics, implementation); 5 Results (RQ1 summarisation, RQ2 tasks x lengths, RQ3 ratio and rendering sensitivity); 6 Discussion and Threats; 7 Related Work; 8 Conclusion.
Headline: summarisation CompScore 87.25 (Qwen3-VL-8B, ~1.7x) vs LongCodeZip 50.40, LLMLingua-2 58.18, no compression 47.55. RepoBench-P XF-F ES at ~2x: LongCodeOCR 50.22, Glyph 60.68, LongCodeZip 39.48. LongCodeQA at 1M: LongCodeOCR 72.00 at 8.1x.
Uncertainty: none (no repeats, seeds, CIs, tests); n per bin given.
Limits: coverage-fidelity tradeoff, visual crowding, VLM vs LLM model confound. Abstract says ~4x but Table 8 implies ~2.7x.
Comparison: Tables 3-9 incl. GPT-4o/Gemini numbers of unstated source.

### 9 Image Prompt Packaging
Sections: Abstract; Intro; Related Work; 3 Design (cost profiling, pipeline); 4 Tasks; 5 Results (VQA, code gen, rendering ablation); Conclusion; Future Directions; Responsible innovation.
Headline: HumanEval GPT-4.1 95.7 to 85.4, GPT-4o 91.5 to 82.3, Claude 3.5 Sonnet 94.0 to 53.0 with cost savings 11.5%, 2.6%, 29.4%. 125 render configs, 20 samples each, 10-30 point spread.
Uncertainty: none. Limits: 20-sample ablation, proprietary code, text/table inconsistencies. Comparison: prose vs DeepSeek-OCR and Text or Pixels.

### 10 Pixels for Programs (abstract only)
675 text/image pairs, 5 languages, 20-2000 lines, 15 aliases (3 providers, ~5 accounting signatures). Image/text token ratios 0.135, 0.194, 0.242 (86.5%, 80.6%, 75.8% reduction). Gemini images need 6.95x tokens at 20 lines, break even near 200 lines. States it does not measure accuracy. Sections, uncertainty, limits: not read.

### 11 CodeShrink (abstract only)
Compact layout + RL agent choosing compression + instruction-aware visual token pruning; up to 71.2% fewer visual tokens, matches or beats uncompressed text on code QA, clone detection, completion. Sections and numbers beyond abstract: not read.

### 12 RepoBench
Sections: Abstract; 1 Intro; 2 Related Work; 3 Dataset (sources, processing, task construction); 4 Experiments (R retrieval, C completion, P pipeline); 5 Conclusion; Appendix A-E (ablations, settings).
Headline: RepoBench-C 2k Python EM/ES Codex 31.31/72.22, StarCoder 31.67/71.28; RepoBench-P Codex Python Gold-Only 35.79/73.59, UniXcoder 37.11/74.32, baseline no cross-file 33.15/72.20. Temp 0.2, 64 tokens. Metrics EM, ES (no tests).
Uncertainty: random retrieval averaged over 100 runs; Codex run once ("indicative"); no CIs.
Limits: quantised models, rate limits, gold settings unrealistic. Comparison: prose vs CoCoMIC, RepoEval.

### 13 EvoCodeBench
Sections: Abstract; Intro; 2 EvoCodeBench (overview, task and metrics, pipeline, 2403 stats); 3 Experiments (LLMs, leakage, repo-level performance, domains); Discussion (human check of annotations, limitations); Related Work; Conclusion; Appendices (datasheet, pipeline, experimental details); NeurIPS checklist.
Headline: 275 samples, 25 repos; Pass@1 gpt-4 7.27 no context, 17.45 local file completion, 20.73 infilling; DeepSeek Coder 33B 19.64 infilling; leak rate HumanEval 41.47% vs 0.73-2.18%. Greedy for k=1, T=0.4 nucleus, 20 samples for k>1.
Uncertainty: none (checklist N/A). Limits: Python only, small, unbalanced domains, auto requirements (Kappa 0.9 human check). Abstract 20.74 vs table 20.73.
Comparison: Table 2 of benchmark statistics vs CoderEval, DevEval, ClassEval, HumanEval etc.

### 14 RepoCod
Sections: Abstract; 1 Intro; 2 Benchmark (pipeline, structure, statistics); 3 Experiment Setup (retrieval settings, task, models); 4 Result (Pass@1, complexity, recall, context type, failures); 5 Related Work; 6 Conclusion; Limitation; Appendix A.1-A.12.
Headline: 980 tasks, 11 Python repos, ~314 tests each; best GPT-4o Pass@1 27.4 (BM25), 27.0 (dense), 26.8 (current file); oracle dense 28.6; repo-level subset GPT-4o 18.7 vs self-contained 39.3. Greedy, one sample.
Uncertainty: none; notes small bins. Limits: 11 repos, 10 models, oracle unrealistic. Comparison: Table 1 statistics vs CoderEval, DevEval, RepoEval, RepoBench, CrossCodeEval.

### 15 SWE-bench Multimodal
Sections: Abstract; 1 Intro; 2 SWE-bench M (preliminaries, pipeline, features); 3 Evaluating; 4 Results; 5 Related Work; 6 Conclusion; Appendices A-E (E limitations).
Headline: test 517 instances; SWE-agent M GPT-4o 12.2%, Claude 3.5 Sonnet 11.4%; RAG 6.0/5.0; Agentless JS 3.1/6.2. Without images SWE-agent JS 11.0 to 8.0 (GPT-4o dev split). Instance count discrepancy 617/619 across abstract/body.
Uncertainty: none. Limits: two models, adapted baselines, author-validated. Comparison: Table 3 with cost per instance vs SWE-agent variants, Agentless, RAG.

## 3. Synthesis checklist (counts: visual-input papers n=9 fully read = #1-9; repo benchmarks n=4 = #12-15; all-read n=13)
Abstract
- States the concrete headline number with its unit and compression ratio (8/9 visual, 4/4 benchmarks).
- Names the models or model families evaluated (6/13).
- Says what is released (code/data/leaderboard) (9/13).
- Abstract number matches the tables (only 7/13 checked clean; mismatches in #3 latency, #4 7.6%, #8 4x, #9 range, #13 20.74, #15 617/619; avoid).
Introduction
- Motivates with a cost fact (token count, quadratic attention, billing) (9/9 visual).
- Lists numbered contributions or RQs (10/13).
- Contrasts with prior benchmarks' gap (4/4 benchmarks).
Related work
- Cites DeepSeek-OCR and/or Glyph (7/8 visual papers after #1,#2 themselves; #6,#7,#8,#9,#5,#3 yes).
- Separates text-token compression (LLMLingua, LongCodeZip) from visual compression (4/9).
- Benchmark papers compare dataset statistics against HumanEval/CoderEval/DevEval-style benchmarks in a table (2/4: #13, #14).
Methods/setup
- Defines compression ratio explicitly (rho = text tokens / visual tokens) (6/9).
- Gives rendering parameters: resolution, font, DPI (9/9).
- Includes a same-model text-only baseline (6/9; #8 uses sibling models, #1 none).
- Lists model names, sizes, versions (13/13); API versions/dates (5/13).
- Defines metric (EM/ES, Pass@k, CompScore) (all code papers).
- Decoding settings stated (temperature or greedy) (7/13).
Results
- Headline table with text baseline row plus visual rows at several ratios (7/9).
- Rendering-sensitivity analysis (font, DPI, resolution, layout) (6/9).
- Per-ratio degradation curve (DeepSeek-OCR, Glyph, VTCBench, CodeOCR, LongCodeOCR) (5/9).
- Latency or cost reported (6/9).
- Context-condition ablation: none / retrieved / oracle (3/4 benchmarks).
- Error or failure analysis (6/13).
Discussion
- Says where visual input loses to text (exact match, reasoning, math) (8/9).
- Threats to validity subsection (2/13: #7, #8).
Limitations
- Dedicated section or appendix (8/13).
- States language/domain scope (Python only, English only) (9/13).
- Admits no uncertainty quantification (0/13 did explicitly; 0/13 report CIs; only #7 reports SD and a significance test).
Conclusion
- Restates the number and the caveat (all).
- Names future work (11/13).
Appendix
- Prompts or rendering config tables (8/13).
- Extra model results (5/13).
Figures and tables
- Bold/underline best, units in headers (all tables).
- A figure showing accuracy vs compression ratio (5/9).
- An example of a rendered input image (6/9).
- Dataset-statistics table for benchmarks (3/4).

## 4. Published numbers to compare against
- CodeOCR (#7), https://arxiv.org/abs/2602.01785: image vs text code QA, Gemini-3-Pro 77.2 vs 74.8, 79.5 at 8x; GPT-5-mini clone F1 47.0 vs 33.2; 2240x2240, 40 px font, 5 runs.
- LongCodeOCR (#8), https://arxiv.org/abs/2602.00746: RepoBench-P XF-F ES at ~2x: Qwen3-VL-8B pipeline 50.22, Glyph 60.68, LongCodeZip 39.48; LCC ES 42.21 / 45.90 / 36.93.
- Image Prompt Packaging (#9), https://arxiv.org/abs/2604.02492: HumanEval pass@1 text vs image GPT-4.1 95.7 vs 85.4, GPT-4o 91.5 vs 82.3, Claude 3.5 Sonnet 94.0 vs 53.0; savings 11.5%, 2.6%, 29.4%.
- Reading, Not Thinking (#6), https://arxiv.org/abs/2603.09095: HumanEval text vs image, GPT-5.2 100.00 vs 100.00 (71.34 instruction+image); Qwen2.5-VL-32B 31.10 vs 85.98 (authors suspect miscalibration).
- Pixels for Programs (#10), https://arxiv.org/abs/2607.21672: code image/text input-token ratio 0.135-0.242 (75.8-86.5% fewer), Gemini 6.95x more at 20 lines. Abstract only.
- Text or Pixels (#3), https://arxiv.org/abs/2510.18279: 0.42-0.61 of text tokens at ~98-99% accuracy on RULER S-NIAH.
- Glyph (#2), https://arxiv.org/abs/2510.17800: 3.3x compression, LongBench 50.56 vs Qwen3-8B 47.46.
- DeepSeek-OCR (#1), https://arxiv.org/abs/2510.18234: 96.8-98.5% OCR precision at 6.7-9.7x; ~60% at ~20x.
- VTCBench (#5), https://arxiv.org/abs/2512.15649: at r=2, font 10pt vs 20pt S-NIAH 73.64 vs 100.00 (Qwen2.5-VL-7B).
- Text-side repo baselines scored by tests: REPOCOD (#14) https://arxiv.org/abs/2410.21647 GPT-4o Pass@1 27.4 (BM25), 26.8 current file, 28.6 oracle; EvoCodeBench (#13) https://arxiv.org/abs/2410.22821 gpt-4 Pass@1 7.27 none, 17.45 local completion, 20.73 infilling; RepoBench (#12) https://arxiv.org/abs/2306.03091 Codex EM/ES (no tests); SWE-bench M (#15) https://arxiv.org/abs/2410.03859 12.2% resolved best.
