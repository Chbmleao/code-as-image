import copy
import csv
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

import pytest
from conftest import ROOT, need

PAPER = os.path.join(ROOT, "paper")


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(PAPER, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


bn = load("build_numbers")
bld = load("build")

MINUS = bn.MINUS
EM_DASH = "\u2014"
SOURCE_FILES = [
    "analysis/gaps.json", "analysis/glmm.json", "analysis/contamination.json",
    "analysis/relative_loss.json",
    "claude/analysis/gaps.json", "claude/analysis/glmm.json", "claude/analysis/contamination.json",
    "reliability/reliability.json", "layout/layout.json", "block1/findings.md", "claude/findings.md",
    "audit/summary.md", "audit/harness_suspects.csv", "audit/hand_read.csv",
    "audit/hand_read_qwen35_27b.csv", "audit/never_passed_check.csv", "last_block/last_block.json",
]


def need_results():
    for rel in SOURCE_FILES + ["../docs/validity_audit.md"]:
        need(os.path.join(ROOT, "results", rel))


@pytest.fixture(scope="module")
def values():
    need_results()
    src = bn.Sources(ROOT)
    return {m.name: bn.FORMATS[m.fmt](src.value(m.source)) for m in bn.macros(src)}


@pytest.fixture
def tree(tmp_path):
    """A repo root with just the files build_numbers reads, free to edit."""
    need_results()
    for rel in SOURCE_FILES:
        dst = tmp_path / "results" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(os.path.join(ROOT, "results", rel), dst)
    (tmp_path / "docs").mkdir()
    shutil.copy(os.path.join(ROOT, "docs", "validity_audit.md"), tmp_path / "docs")
    shutil.copy(os.path.join(ROOT, "docs", "decisions.md"), tmp_path / "docs")
    (tmp_path / "manifests" / "excluded").mkdir(parents=True)
    shutil.copy(os.path.join(ROOT, bn.EXCLUDED_DEV), tmp_path / bn.EXCLUDED_DEV)
    (tmp_path / "configs").mkdir()
    shutil.copy(os.path.join(ROOT, bn.CONFIG), tmp_path / bn.CONFIG)
    shutil.copy(os.path.join(ROOT, "README.md"), tmp_path)
    return tmp_path


def run_script(name, *args):
    return subprocess.run(
        [sys.executable, os.path.join(PAPER, name), *args], check=False, capture_output=True, text=True
    )


# formatting

def test_pp_uses_one_decimal_decimal_comma_and_math_minus():
    assert bn.fmt_pp(-0.316585) == MINUS + "31,7"
    assert bn.fmt_pp(0.54) == "54,0"
    assert bn.fmt_pp(-0.0004) == "0,0"
    assert bn.fmt_ci(bn.fmt_pp(-0.320448), bn.fmt_pp(-0.237048)) == f"[{MINUS}32,0; {MINUS}23,7]"


def test_two_and_three_decimals():
    assert bn.FORMATS["dec2"](-4.04727) == MINUS + "4,05"
    assert bn.FORMATS["dec2"](0.46) == "0,46"
    assert bn.FORMATS["dec3"](0.997) == "0,997"
    assert bn.FORMATS["dec3"](1) == "1,000"


def test_p_values_two_significant_figures_and_scientific_below_a_thousandth():
    assert bn.fmt_p(0.00439) == "0,0044"
    assert bn.fmt_p(0.0323) == "0,032"
    assert bn.fmt_p(0.5) == "0,50"
    assert bn.fmt_p(9.14e-21) == r"$9{,}1 \times 10^{-21}$"
    assert bn.fmt_p(1.01e-05) == r"$1{,}0 \times 10^{-5}$"
    with pytest.raises(ValueError):
        bn.fmt_p(0)


def test_integers_must_be_whole():
    assert bn.FORMATS["int"](12) == "12"
    with pytest.raises(ValueError):
        bn.FORMATS["int"](12.5)


# determinism

def test_generators_are_byte_identical_across_runs(tmp_path):
    need_results()
    outs = [tmp_path / "a", tmp_path / "b"]
    for out in outs:
        for script in ("build_numbers.py", "build_figures.py"):
            res = run_script(script, "--out", str(out))
            assert res.returncode == 0, res.stderr
    files = sorted(p.relative_to(outs[0]) for p in outs[0].rglob("*") if p.is_file())
    assert [f.name for f in files if f.suffix == ".pdf"] == [
        "fig_claude.pdf", "fig_gap.pdf", "fig_item_corr.pdf", "fig_size_tokens.pdf"
    ]
    assert "numbers.tex" in [f.name for f in files]
    for f in files:
        assert (outs[0] / f).read_bytes() == (outs[1] / f).read_bytes(), f


# cross-check against the findings tables

def findings_rows(path, section, subsection, first_cell=""):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    flags = re.MULTILINE | re.DOTALL
    sec = re.search(rf"^## {re.escape(section)}\n.*?(?=^## |\Z)", text, flags).group(0)
    sub = re.search(rf"^### {re.escape(subsection)}\n.*?(?=^### |\Z)", sec, flags).group(0)
    rows, in_gap_table = [], False
    for ln in sub.splitlines():
        if not ln.startswith("|"):
            in_gap_table = False
            continue
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if cells[:4] == ["Model", "Text %", "Gap pp", "Cluster 95% CI"]:
            in_gap_table = True
        elif in_gap_table and not set(cells[0]) <= set("-") and cells[0].startswith(first_cell):
            rows.append(cells)
    return rows


def as_paper(cells):
    """Text %, gap and interval of a findings row, through the paper's formatter."""
    pct = bn.FORMATS["pp"](float(cells[1]) / 100) if cells[1] else None
    gap = bn.FORMATS["pp"](float(cells[2]) / 100)
    lo, hi = (bn.FORMATS["pp"](float(x) / 100) for x in cells[3].strip("[]").split(","))
    return pct, gap, lo, hi


def test_main_gaps_match_the_findings_table(values):
    path = os.path.join(ROOT, "results", "analysis", "findings.md")
    short = dict(bn.OPEN_MODELS)
    for bench, B in bn.BENCHES:
        rows = findings_rows(path, "Gaps", bn.BENCH_TITLE[bench])
        seen = 0
        for cells in rows:
            if cells[0] == "Mean of models":
                _, gap, lo, hi = as_paper(cells)
                assert (gap, lo, hi) == tuple(values[f"gapMean{B}{k}"] for k in ("", "Lo", "Hi"))
                continue
            if cells[0] not in short:
                continue
            M = short[cells[0]]
            pct, gap, lo, hi = as_paper(cells)
            assert pct == values[f"textRate{M}{B}"], (bench, cells[0])
            assert (gap, lo, hi) == tuple(values[f"gap{M}{B}{k}"] for k in ("", "Lo", "Hi"))
            seen += 1
        assert seen == 5


def test_claude_gaps_match_the_claude_findings(values):
    path = os.path.join(ROOT, "results", "claude", "findings.md")
    short = dict(bn.CLAUDE_MODELS)
    seen = 0
    for bench, B in bn.BENCHES:
        for cells in findings_rows(path, "Claude gaps", bn.BENCH_TITLE[bench], "Claude "):
            M = short[cells[0]]
            pct, gap, lo, hi = as_paper(cells)
            assert pct == values[f"textRate{M}{B}"]
            assert (gap, lo, hi) == tuple(values[f"gap{M}{B}{k}"] for k in ("", "Lo", "Hi"))
            seen += 1
    assert seen == 4


# derived macros, recomputed from the JSON

def test_derived_macros_are_recomputed_from_the_json(values):
    def results(rel):
        with open(os.path.join(ROOT, "results", rel), encoding="utf-8") as f:
            return json.load(f)

    gaps, contam = results(bn.OPEN_GAPS), results(bn.OPEN_CONTAM)
    glmm, claude = results(bn.OPEN_GLMM), results(bn.CLAUDE_GAPS)
    for bench, B in bn.BENCHES:
        est = [r["est"] for r in gaps["benchmarks"][bench]["main"]]
        assert values[f"gapMin{B}"] == bn.fmt_pp(min(est))
        assert values[f"gapMax{B}"] == bn.fmt_pp(max(est))
        shares = [c["share_at_or_below"] for c in contam["benchmarks"][bench]["control"].values()]
        assert values[f"controlHighModels{B}"] == str(sum(s >= 0.975 for s in shares)) == "3"
    gs = [g for b in contam["benchmarks"].values() for g in b["gaps"]]
    assert values["contamGaps"] == "40"
    assert values["contamShrinking"] == str(sum(g["est"] > g["all_items"] for g in gs)) == "39"
    folds = glmm["benchmarks"]["deveval"]["heldout"]["folds"]
    assert values["heldoutPositiveFoldsDev"] == str(sum(f["full"] > f["reduced"] for f in folds))
    rel = [
        -r["est"] / b["rates"]["text"][r["model"]]
        for b in gaps["benchmarks"].values()
        for r in b["main"]
    ]
    assert values["relLossMinAll"] == bn.plain(min(rel), 2) == "0,52"
    assert values["relLossMaxAll"] == bn.plain(max(rel), 2) == "0,81"
    lows = [r["lo"] for b in results(bn.OPEN_REL_LOSS)["benchmarks"].values() for r in b]
    assert values["relLossAboveHalf"] == str(sum(lo > 0.5 for lo in lows)) == "7"
    loss = [r["est"] for b in claude["benchmarks"].values() for r in b["main"]]
    assert values["claudeLossMinAll"] == bn.fmt_pp(-max(loss))
    assert values["claudeLossMaxAll"] == bn.fmt_pp(-min(loss))
    path = os.path.join(ROOT, "results", "audit", "harness_suspects.csv")
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    assert values["harnessUnpassable"] == str(sum(r["passed_by_none"] == "True" for r in rows))
    assert values["harnessUnpassable"] == "12"
    assert values["sizeDiffMinDev"] == "4,1" and values["sizeDiffMaxUjb"] == "8,9"


def test_macro_names_are_letters_only_and_unique():
    need_results()
    names = [m.name for m in bn.macros(bn.Sources(ROOT))]
    assert len(names) == len(set(names))
    assert all(re.fullmatch("[A-Za-z]+", n) for n in names)
    assert {"gapQwenTwentySevenDev", "gapQwenTwentySevenDevLo", "textRateGemmaTwelveUjb"} <= set(
        names
    )


# prose predicates and missing sources

def test_a_violated_predicate_stops_the_build_and_names_the_sentence(tree):
    path = tree / "results" / "analysis" / "gaps.json"
    data = json.loads(path.read_text())
    data["benchmarks"]["deveval"]["main"][0]["cluster"]["hi"] = 0.01
    path.write_text(json.dumps(data))
    res = run_script("build_numbers.py", "--root", str(tree), "--out", str(tree / "out"))
    assert res.returncode != 0
    assert "all 10 main gaps have a cluster interval entirely below 0" in res.stderr
    assert not (tree / "out" / "numbers.tex").exists()


def test_each_predicate_fails_on_its_own_violation():
    need_results()
    src = bn.Sources(ROOT)
    assert bn.generate(src)[2] == []
    gaps = copy.deepcopy(src.json(bn.OPEN_GAPS))
    glmm = copy.deepcopy(src.json(bn.OPEN_GLMM))
    contam = copy.deepcopy(src.json(bn.OPEN_CONTAM))
    rel = copy.deepcopy(src.json(bn.RELIABILITY))
    claude = copy.deepcopy(src.json(bn.CLAUDE_GAPS))
    glmm["benchmarks"]["deveval"]["heldout"]["folds"][3]["full"] = -1e9
    glmm["benchmarks"]["coderujb"]["item_flags"]["bh_flagged"] = 1
    contam["benchmarks"]["deveval"]["gaps"][0]["est"] = -9
    contam["benchmarks"]["coderujb"]["control"]["Gemma 4 12B"]["share_at_or_below"] = 0.1
    gaps["benchmarks"]["coderujb"]["size_diffs"][5]["cluster"]["lo"] = 0.01
    gaps["benchmarks"]["coderujb"]["lopo"][0]["cluster"]["hi"] = 0.02
    glmm["benchmarks"]["coderujb"]["correlation"]["pearson"]["text~image14"]["lo"] = 0.9
    glmm["benchmarks"]["deveval"]["correlation"]["pearson"]["C"]["hi"] = 0.9
    rel["benchmarks"]["deveval"]["conditions"]["text"]["g_finite"]["main"]["median"] = 0.5
    rel["benchmarks"]["coderujb"]["ranks"]["image10"]["Qwen3.5 27B"]["rank"] = 2.0
    contam["benchmarks"]["coderujb"]["flagged_only"][0]["est"] = 0.0
    claude["benchmarks"]["deveval"]["main"][1]["cluster"]["hi"] = 0.01
    glmm["benchmarks"]["coderujb"]["item_condition_sd"]["lo"] = -0.1
    claude["benchmarks"]["coderujb"]["rates"]["text"]["Claude Opus 5.5"] = 0.9
    open_gaps = gaps["benchmarks"]["coderujb"]["main"]
    top = max(open_gaps, key=lambda r: -r["est"])
    top["est"] = 0.0
    broken = bn.Sources(
        ROOT,
        {
            bn.OPEN_GAPS: gaps,
            bn.OPEN_GLMM: glmm,
            bn.OPEN_CONTAM: contam,
            bn.RELIABILITY: rel,
            bn.CLAUDE_GAPS: claude,
        },
    )
    errors = " ".join(bn.generate(broken)[2])
    for sentence in (
        "positive in all 10 folds",
        "no item survives the BH correction",
        "39 of 40 contamination gaps",
        "3 of 5 models",
        "14 px beats 12 px",
        "smallest gap and the smallest logit contrast",
        "leave-one-project-out",
        "under the reference band in 5 of 6 pairs",
        "C (Pearson) is above its reference band",
        "G (finite) is lowest at CoderUJB 12 px",
        "ranks first in every condition",
        "on flagged items all 10",
        "all 4 Claude cluster intervals",
        "item:condition SD profile interval is above 0",
        "same CoderUJB text pass rate",
    ):
        assert sentence in errors, sentence


def test_the_claude_contrast_predicate_fails_when_the_lower_limit_is_not_above_zero(tree):
    path = tree / "results" / "claude" / "findings.md"
    text = path.read_text()
    assert "| CoderUJB | 2.670 | 0.703 | [1.292, 4.048] |" in text
    path.write_text(text.replace("[1.292, 4.048]", "[-0.292, 4.048]"))
    res = run_script("build_numbers.py", "--root", str(tree), "--out", str(tree / "out"))
    assert res.returncode != 0
    assert "contrast c has a lower limit above 0" in res.stderr


def test_a_missing_source_names_the_macro_and_writes_nothing(tree):
    (tree / "results" / "audit" / "harness_suspects.csv").unlink()
    res = run_script("build_numbers.py", "--root", str(tree), "--out", str(tree / "out"))
    assert res.returncode != 0
    assert "harnessUnpassable" in res.stderr
    assert not (tree / "out").exists()


def test_a_regex_must_match_exactly_once(tree):
    md = tree / "docs" / "validity_audit.md"
    md.write_text(md.read_text().replace("Count: Yes 6 (", "Count: Yes 7 (1)\nCount: Yes 6 (", 1))
    res = run_script("build_numbers.py", "--root", str(tree), "--out", str(tree / "out"))
    assert res.returncode != 0
    assert "checklistYes" in res.stderr


def test_markdown_section_and_pattern_anchoring(tmp_path):
    (tmp_path / "results").mkdir()
    (tmp_path / "a.md").write_text("## One\n\nn = 3\n\n## Two\n\nn = 4\nn = 5\n")
    src = bn.Sources(tmp_path)
    assert src.value(bn.Md("a.md", "One", r"^n = (\d+)$")) == "3"
    with pytest.raises(bn.SourceError):
        src.value(bn.Md("a.md", "Two", r"^n = (\d+)$"))
    with pytest.raises(bn.SourceError):
        src.value(bn.Md("a.md", "Three", r"^n = (\d+)$"))


# build helpers

TEX = "intro \\todo{explain the gap}\n% \\todo{commented out}\nA word " + EM_DASH + " here\n"


def test_todos_are_listed_with_file_and_line_and_comments_are_skipped():
    assert bld.list_todos(TEX, "sections/x.tex") == [("sections/x.tex", 1, "explain the gap")]
    nested = "\\caption{\\todo{legenda com {chaves}}}\n"
    assert bld.list_todos(nested, "f.tex") == [("f.tex", 1, "legenda com {chaves}")]


def test_typography_hits_flag_dashes_ellipsis_and_curly_quotes():
    assert bld.typography_hits(TEX, "x.tex") == ["x.tex:3: em dash"]
    assert bld.typography_hits("a -- b\n", "x.tex") == ["x.tex:1: double hyphen"]
    assert bld.typography_hits("a --- b\n", "x.tex") == ["x.tex:1: triple hyphen"]
    for ch in ("\u2013", "\u2026", "\u2018", "\u2019", "\u201c", "\u201d"):
        assert bld.typography_hits(f"a{ch}b", "x.tex")
    assert bld.typography_hits("pages 3-5, 1{,}5 \\ensuremath{-}3\n", "x.tex") == []


def test_log_problems_read_undefined_references_citations_and_control_sequences():
    log = (
        "LaTeX Warning: Reference `fig:gap' on page 3 undefined on input line 12.\n"
        "Package natbib Warning: Citation `miller2024errorbars' on page 2 undefined on input line 4.\n"
        "! Undefined control sequence.\n"
    )
    refs, cites, fatal = bld.log_problems(log)
    assert refs == ["fig:gap"] and cites == ["miller2024errorbars"]
    assert fatal == ["! Undefined control sequence."]


AUX = "\\newlabel{body-end}{{7}{%d}{Conclusão e trabalhos futuros}{section.7}{}}\n"


def test_body_end_page_is_read_from_the_aux():
    assert bld.body_end_page(AUX % 9) == 9
    assert bld.body_end_page("\\newlabel{other}{{1}{2}}\n") is None


def test_final_fails_on_page_9_and_passes_on_page_8():
    assert bld.final_failures([], [], [], 9) == ["body ends on page 9, limit is 8"]
    assert bld.final_failures([], [], [], 8) == []
    assert bld.final_failures([("f", 1, "x")], ["a"], [], 8)


@pytest.mark.parametrize(("page", "code"), [(9, 1), (8, 0)])
def test_final_exit_code_follows_the_body_end_page(tmp_path, monkeypatch, page, code):
    pdf = tmp_path / "paper.pdf"
    pdf.write_bytes(b"")
    monkeypatch.setattr(bld, "run_generator", lambda script, lang: None)
    monkeypatch.setattr(bld, "compile_pdf", lambda lang: ("", AUX % page, pdf))
    monkeypatch.setattr(bld, "count_pages", lambda p: 12)
    monkeypatch.setattr(bld, "sources", lambda lang: [])
    assert bld.main(["--final"]) == code
    assert bld.main([]) == 0


def test_overleaf_dir_holds_every_file_main_tex_inputs(tmp_path):
    names = {str(p.relative_to(bld.HERE)) for p in bld.overleaf_files()}
    sources = [bld.HERE / "main.tex", *(bld.HERE / "sections").glob("*.tex")]
    text = "\n".join(p.read_text(encoding="utf-8") for p in sources)
    for target in re.findall(r"\\input\{([^}]+)\}", text):
        assert target + ".tex" in names
    for target in re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", text):
        assert target + ".pdf" in names
    for target in re.findall(r"\\(?:bibliographystyle|bibliography)\{([^}]+)\}", text):
        assert {target + ".bst", target + ".bib"} & names
    (tmp_path / "stale.tex").write_text("old")
    bld.write_overleaf_dir(tmp_path)
    copied = {str(p.relative_to(tmp_path)) for p in tmp_path.rglob("*") if p.is_file()}
    assert copied == names


def test_exclusion_predicates_fail_when_the_excluded_items_come_back(tree):
    (tree / bn.EXCLUDED_DEV).write_text("")
    res = run_script("build_numbers.py", "--root", str(tree), "--out", str(tree / "out"))
    assert res.returncode != 0
    assert "every harness suspect passed by none of the 7 is in the DevEval exclusion list" in res.stderr
    assert "both hand-read false fails are on excluded items" in res.stderr


def test_hand_read_kept_counts_the_rows_off_the_exclusion_list():
    need_results()
    src = bn.Sources(ROOT)
    out = src.ids(bn.EXCLUDED_DEV)
    rows = src.rows("audit/hand_read.csv")
    want = sum(r["id"] not in out for r in rows)
    assert src.value(bn.CsvNotIn("audit/hand_read.csv", "id", bn.EXCLUDED_DEV)) == want
    assert want < len(rows)


def test_open_hand_read_macros_count_the_csv_and_match_the_summary(values):
    src = bn.Sources(ROOT)
    rows = src.rows(bn.HAND_READ_OPEN)
    names = [r for r in rows if r["label"] == "wrong_name"]
    assert values["handReadOpenAnswers"] == str(len(rows)) == "40"
    assert values["handReadOpenWrongName"] == str(len(names)) == "12"
    assert values["handReadOpenWrongNameTen"] == "8"
    assert values["handReadOpenFalseFails"] == "1"
    line = "False fails: 1 of 40, 2.5% (exact 95% CI 0.1% to 13.2%)."
    assert line in src.text("audit/summary.md")
    assert [values[f"handReadOpen{k}"] for k in ("Pct", "CiLo", "CiHi")] == ["2,5", "0,1", "13,2"]
    assert values["handReadKeptFalseFails"] == "0"


def test_open_hand_read_predicates_fail_on_a_wrong_name_in_text(tree):
    path = tree / "results" / bn.HAND_READ_OPEN
    text = path.read_text()
    assert ",text,1,error,truncated," in text
    path.write_text(text.replace(",text,1,error,truncated,", ",text,1,error,wrong_name,", 1))
    res = run_script("build_numbers.py", "--root", str(tree), "--out", str(tree / "out"))
    assert res.returncode != 0
    assert "no wrong name in text" in res.stderr


def test_hand_read_balance_predicate_fails_on_a_moved_row(tree):
    path = tree / "results" / bn.HAND_READ_OPEN
    text = path.read_text()
    path.write_text(text.replace(",text,1,error,truncated,", ",image10,1,error,truncated,", 1))
    res = run_script("build_numbers.py", "--root", str(tree), "--out", str(tree / "out"))
    assert res.returncode != 0
    assert "both hand reads have 10 answers in each of the 4 conditions" in res.stderr


# appendix tables

@pytest.fixture(scope="module")
def tables():
    need_results()
    _, tabs, errors = bn.generate(bn.Sources(ROOT))
    assert errors == []
    return tabs


def table_row(table, first_cell):
    (row,) = [ln for ln in table.splitlines() if ln.startswith(first_cell + " &")]
    return [c.strip() for c in row.removesuffix(r"\\").split("&")]


def test_item_interval_table_matches_the_item_macros(tables, values):
    row = table_row(tables["tab_item_ci"], "Claude Opus 5.5")
    assert row[1] == f"[{values['gapItemOpusUjbLo']}; {values['gapItemOpusUjbHi']}]"
    assert len(tables["tab_item_ci"].split(r"\\")) - 2 == len(bn.OPEN_MODELS + bn.CLAUDE_MODELS)


def test_hand_read_table_counts_both_csvs(tables, values):
    row = table_row(tables["tab_hand_read"], "Nome errado")
    with open(os.path.join(ROOT, "results", "audit", "hand_read.csv"), encoding="utf-8") as f:
        sonnet = sum(r["label"] == "wrong_name" for r in csv.DictReader(f))
    assert row[5] == str(sonnet)
    assert row[10] == values["handReadOpenWrongName"]
    assert row[7] == values["handReadOpenWrongNameTen"]


def test_hand_read_table_refuses_a_label_it_does_not_list(tree):
    path = tree / "results" / bn.HAND_READ_OPEN
    path.write_text(path.read_text().replace("wrong_logic", "something_else", 1))
    with pytest.raises(bn.SourceError, match="something_else"):
        bn.tab_hand_read(bn.Sources(tree))


def test_contamination_table_matches_the_json(tables):
    src = bn.Sources(ROOT)
    B = src.json(bn.OPEN_CONTAM)["benchmarks"]["coderujb"]
    coderujb = tables["tab_contam"].split(r"\midrule")[1]
    row = table_row(coderujb, "Gemma 4 12B")
    (g,) = [x for x in B["gaps"] if x["model"] == "Gemma 4 12B" and x["gap"] == "mean"]
    assert row[1] == str(B["flagged"]["Gemma 4 12B"])
    assert row[3] == bn.fmt_pp(g["est"])


def test_secondary_table_matches_the_macros(tables, values):
    probit = table_row(tables["tab_secondary"], "Razão dos desvios-padrão, probit")
    assert probit[1:] == ["plano", values["sdRatioProbitUjb"], values["sdRatioProbitDev"]]
    lopo = table_row(tables["tab_secondary"], "Gap deixando um projeto de fora (pp)")
    assert lopo[2:] == [f"{values['lopoMinUjb']} a {values['lopoMaxUjb']}", ""]
    out = table_row(tables["tab_secondary"], "Tokens de saída, imagem sobre texto")
    assert out[1] == "fora do plano"
    assert out[3] == f"{values['outputRatioMinDev']} a {values['outputRatioMaxDev']}"


def test_secondary_table_leaves_out_and_names_a_row_with_a_missing_key(tree, capsys):
    path = tree / "results" / "analysis" / "gaps.json"
    data = json.loads(path.read_text())
    del data["benchmarks"]["coderujb"]["lopo"]
    path.write_text(json.dumps(data))
    table = bn.tab_secondary(bn.Sources(tree))
    assert "um projeto de fora" not in table
    assert "probit" in table
    assert "Gap deixando um projeto de fora" in capsys.readouterr().err


def test_repro_table_reads_the_config_and_the_readme(tables, values):
    import tomllib

    with open(os.path.join(ROOT, bn.CONFIG), "rb") as f:
        config = tomllib.load(f)
    table = tables["tab_repro"]
    for model in config["models"].values():
        assert model["repo"] in table
    assert f"{{temperature}}}} & \\texttt{{\\detokenize{{{config['sampling']['temperature']}}}}}" in table
    assert values["temperature"] == str(config["sampling"]["temperature"]).replace(".", ",")
    assert config["claude"]["anthropic_version"] in table


def test_repro_table_fails_when_the_readme_loses_a_revision(tree):
    readme = tree / "README.md"
    readme.write_text(re.sub(r"`[0-9a-f]{40}`", "`gone`", readme.read_text(), count=1))
    with pytest.raises(bn.SourceError, match="matched 0 times"):
        bn.tab_repro(bn.Sources(tree))


def test_appendix_predicates_fail_on_their_own_violations():
    need_results()
    src = bn.Sources(ROOT)
    gaps = copy.deepcopy(src.json(bn.OPEN_GAPS))
    contam = copy.deepcopy(src.json(bn.CLAUDE_CONTAM))
    gaps["benchmarks"]["coderujb"]["lopo"][0]["left_out"] = "Time"
    up = bn.size_up_pairs(bn.Sources(ROOT, {bn.OPEN_GAPS: gaps}))
    up[0]["bh"] = 0.2
    contam["benchmarks"]["deveval"]["flagged"]["Claude Opus 5.5"] = 10
    bad = bn.Sources(ROOT, {bn.OPEN_GAPS: gaps, bn.CLAUDE_CONTAM: contam})
    errors = "\n".join(bn.generate(bad)[2])
    for sentence in (
        "all 20 CoderUJB leave-one-project-out gaps",
        "keep a BH p below 0.05 in the planned family",
        "more than half of the items are flagged for both Claude models",
    ):
        assert sentence in errors, sentence


def test_size_up_bh_macro_is_the_largest_of_the_four(values):
    rows = bn.size_up_pairs(bn.Sources(ROOT))
    assert len(rows) == 4
    assert values["sizeUpMaxBh"] == bn.fmt_p(max(r["bh"] for r in rows))


# the prose holds no typed result

def test_sections_hold_no_typed_decimal_or_percentage():
    allowed = re.compile(r"95\\%")
    hits = []
    for name in sorted(os.listdir(os.path.join(PAPER, "sections"))):
        if name == "related.tex":
            continue
        with open(os.path.join(PAPER, "sections", name), encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                code = allowed.sub("", bld.uncommented(line))
                if re.search(r"\d,\d|\d+(\{\})?(~pp|\\%)", code):
                    hits.append(f"{name}:{n}")
    assert hits == []
