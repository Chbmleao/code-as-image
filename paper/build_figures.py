"""Write the figures of the paper (UFM-14) to paper/figures/ as vector PDFs.

    uv run python paper/build_figures.py [--out DIR] [--lang en]

The plotting helpers are copied and adapted from deliverables/banner/build.py (which is not
imported): Portuguese labels, decimal comma, true minus sign, DejaVu Sans, widths for a NeurIPS
column (5.5 in). --lang en writes the three figures of the body as fig_*_en.pdf, with English
labels and a decimal point. A run changes no byte of the PDFs unless the results change.
"""

from __future__ import annotations

import argparse
import io
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

BENCHES = ("coderujb", "deveval")
CLAUDE_MODELS = ("Claude Sonnet 5.5", "Claude Opus 5.5")
BENCH_LABEL = {"coderujb": "CoderUJB (Java)", "deveval": "DevEval (Python)"}
COLOR = {"coderujb": "#2468c8", "deveval": "#e0662e"}
MODEL_COLORS = ("#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00")
GRID = "#dde3ea"
INK = "#2b3440"
SIZES_PX = (10, 12, 14)
WIDTH = 5.5

MINUS = "−"

TEXT_PT = {
    "decimal": ",",
    "mean": "Média dos modelos",
    "gap": f"Diferença imagem {MINUS} texto (pp)",
    "gap_bars": "; barras: IC 95% agrupado por projeto ou repositório",
    "ratio": "Razão de tokens (imagem / texto)",
    "text": "texto",
    "corr": "Correlação da dificuldade dos itens (logit) entre texto e imagem",
    "band": "faixa com penalidade igual em todo item",
}
TEXT_EN = {
    "decimal": ".",
    "mean": "Mean of models",
    "gap": f"Image {MINUS} text gap (pp)",
    "gap_bars": "; bars: 95% CI clustered by project or repository",
    "ratio": "Token ratio (image / text)",
    "text": "text",
    "corr": "Correlation of item difficulty (logit) between text and image",
    "band": "band with the same penalty on every item",
}
TEXT = TEXT_PT


def num(x: float, d: int = 1) -> str:
    return f"{x:.{d}f}".replace("-", MINUS).replace(".", TEXT["decimal"])


def pp(frac: float) -> float:
    return 100 * frac


comma = FuncFormatter(lambda v, _: num(v, 0) if float(v).is_integer() else num(v, 1))


def load(root: Path, rel: str) -> dict:
    return json.loads((root / "results" / rel).read_text(encoding="utf-8"))


def setup_matplotlib() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 7,
            "axes.edgecolor": "#8a96a6",
            "axes.linewidth": 0.6,
            "axes.labelcolor": INK,
            "xtick.color": INK,
            "ytick.color": INK,
            "xtick.major.width": 0.6,
            "ytick.major.size": 0,
            "pdf.fonttype": 42,
        }
    )


def save(fig, path: Path) -> None:
    buf = io.BytesIO()
    fig.savefig(
        buf, format="pdf", metadata={"CreationDate": None}, bbox_inches="tight", pad_inches=0.02
    )
    plt.close(fig)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(buf.getvalue())


def main_row(gaps: dict, bench: str, model: str) -> dict:
    (r,) = [r for r in gaps["benchmarks"][bench]["main"] if r["model"] == model]
    return r


def fig_gap(gaps: dict, names=None, mean=True, xlim=(-46, 4), step=10, height=2.0):
    """Gap per model and, for the open models, their mean; both benchmarks, cluster interval."""
    names = names or list(gaps["settings"]["models"])
    rows = [
        (
            n,
            {
                b: main_row(gaps, b, n)["cluster"] | {"est": main_row(gaps, b, n)["est"]}
                for b in BENCHES
            },
        )
        for n in names
    ]
    if mean:
        rows.append((TEXT["mean"], {b: gaps["benchmarks"][b]["pooled"] for b in BENCHES}))
    off = {"coderujb": -0.17, "deveval": 0.17}
    fig, ax = plt.subplots(figsize=(WIDTH, height))
    for y, (_, by_bench) in enumerate(rows):
        for b, r in by_bench.items():
            lo, est, hi = (pp(r[k]) for k in ("lo", "est", "hi"))
            assert xlim[0] < lo and hi < xlim[1], (b, y)
            ax.plot([lo, hi], [y + off[b]] * 2, color=COLOR[b], lw=1.8, solid_capstyle="round")
            ax.plot(est, y + off[b], "o", color=COLOR[b], ms=4.6, mec="white", mew=0.6)
    ax.set_yticks(range(len(rows)), [label for label, _ in rows])
    if mean:
        ax.get_yticklabels()[-1].set_fontweight("bold")
        ax.axhline(len(rows) - 1.5, color=GRID, lw=0.8)
    ax.set_ylim(len(rows) - 0.45, -0.55)
    ax.set_xlim(*xlim)
    ax.axvline(0, color="#4a5563", lw=0.8)
    ax.xaxis.set_major_locator(MultipleLocator(step))
    ax.xaxis.set_major_formatter(comma)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(TEXT["gap"] + TEXT["gap_bars"])
    handles = [
        plt.Line2D([], [], color=COLOR[b], marker="o", lw=1.8, ms=4.6, mec="white", mew=0.6)
        for b in BENCHES
    ]
    ax.legend(
        handles,
        [BENCH_LABEL[b] for b in BENCHES],
        frameon=False,
        ncol=2,
        loc="lower center",
        bbox_to_anchor=(0.45, 1.0),
        handlelength=1.6,
        columnspacing=1.4,
    )
    return fig


# Figures set at this share of the text width are drawn at that size, so their type is not scaled.
NARROW = 0.72


def fig_size_tokens(gaps: dict):
    """Per-size gap against per-size token ratio, one line per model, one panel per benchmark."""
    names = list(gaps["settings"]["models"])
    markers = dict(zip(names, ("o", "s", "D", "^", "v")))
    colors = dict(zip(names, MODEL_COLORS))
    fig, axes = plt.subplots(1, 2, figsize=(NARROW * WIDTH, 1.7), sharey=True)
    for ax, b in zip(axes, BENCHES):
        B = gaps["benchmarks"][b]
        for n in names:
            xs = [B["token_ratio"][n][f"image{px}"] for px in SIZES_PX]
            by_size = {r["size"]: r for r in B["sizes"] if r["model"] == n}
            ys = [pp(by_size[f"image{px}"]["est"]) for px in SIZES_PX]
            ax.plot(xs, ys, "-", color=colors[n], lw=0.9, alpha=0.6)
            ax.plot(xs, ys, markers[n], color=colors[n], ms=4.6, mec="white", mew=0.5)
        ax.set_title(BENCH_LABEL[b], fontsize=7.5, color=INK, loc="left")
        ax.set_xlim(0.1, 0.95)
        ax.set_ylim(-46, 0)
        ax.axhline(0, color="#4a5563", lw=0.8)
        ax.xaxis.set_major_locator(MultipleLocator(0.2))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, 1)))
        ax.yaxis.set_major_locator(MultipleLocator(10))
        ax.yaxis.set_major_formatter(comma)
        ax.tick_params(axis="y", length=2.5, width=0.6)
        ax.grid(color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.set_xlabel(TEXT["ratio"])
    axes[0].set_ylabel(TEXT["gap"])
    handles = [
        plt.Line2D([], [], color=colors[n], marker=markers[n], lw=0.9, ms=4.6, mec="white", mew=0.5)
        for n in names
    ]
    fig.legend(
        handles,
        names,
        frameon=False,
        ncol=3,
        loc="lower center",
        bbox_to_anchor=(0.5, 1.0),
        columnspacing=1.2,
        handletextpad=0.3,
    )
    fig.tight_layout()
    return fig


def fig_item_corr(glmm: dict):
    """Item-logit correlation of text with each image size, against the one-ability reference."""
    xlim = (0.5, 0.9)
    off = {"coderujb": -0.17, "deveval": 0.17}
    fig, ax = plt.subplots(figsize=(NARROW * WIDTH, 1.1))
    for y, px in enumerate(SIZES_PX):
        for b in BENCHES:
            c = glmm["benchmarks"][b]["correlation"]["pearson"][f"text~image{px}"]
            assert xlim[0] < min(c["observed"], c["lo"]) and c["hi"] < xlim[1], (b, px)
            ax.plot(
                [c["lo"], c["hi"]],
                [y + off[b]] * 2,
                color=COLOR[b],
                alpha=0.28,
                lw=4.6,
                solid_capstyle="butt",
            )
            ax.plot(c["observed"], y + off[b], "o", color=COLOR[b], ms=4.6, mec="white", mew=0.6)
    ax.set_yticks(range(len(SIZES_PX)), [f"{TEXT['text']} × {px} px" for px in SIZES_PX])
    ax.set_ylim(len(SIZES_PX) - 0.45, -0.55)
    ax.set_xlim(*xlim)
    ax.xaxis.set_major_locator(MultipleLocator(0.1))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, 1)))
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.set_xlabel(TEXT["corr"])
    handles = [
        plt.Line2D([], [], color=COLOR[b], marker="o", lw=0, ms=4.6, mec="white", mew=0.6)
        for b in BENCHES
    ] + [plt.Line2D([], [], color="#c3cad4", lw=4.6, solid_capstyle="butt")]
    ax.legend(
        handles,
        [BENCH_LABEL[b] for b in BENCHES] + [TEXT["band"]],
        frameon=False,
        ncol=3,
        loc="lower center",
        bbox_to_anchor=(0.4, 1.0),
        handlelength=1.6,
        columnspacing=1.4,
        fontsize=6.4,
    )
    return fig


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=HERE)
    ap.add_argument("--root", type=Path, default=ROOT, help="repo root holding results/")
    ap.add_argument("--lang", choices=("pt", "en"), default="pt")
    args = ap.parse_args(argv)
    global TEXT
    TEXT = TEXT_EN if args.lang == "en" else TEXT_PT
    suffix = "" if args.lang == "pt" else f"_{args.lang}"
    setup_matplotlib()
    gaps = load(args.root, "analysis/gaps.json")
    glmm = load(args.root, "analysis/glmm.json")
    claude = load(args.root, "claude/analysis/gaps.json")
    figs = {
        "fig_claude": fig_gap(
            claude, names=CLAUDE_MODELS, mean=False, xlim=(-12, 2), step=2, height=1.3
        ),
        "fig_gap": fig_gap(gaps),
        "fig_size_tokens": fig_size_tokens(gaps),
        "fig_item_corr": fig_item_corr(glmm),
    }
    if suffix:
        plt.close(figs.pop("fig_claude"))
    for stem, fig in figs.items():
        save(fig, args.out / "figures" / f"{stem}{suffix}.pdf")
    print("figures: " + " ".join(f"{stem}{suffix}.pdf" for stem in figs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
