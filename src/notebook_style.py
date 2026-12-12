"""Shared display setup for ML Advent Calendar notebooks.

Call ``setup()`` once in the first code cell of each notebook.  It configures
pandas, matplotlib, and seaborn consistently across all 33 days and returns
an ``outputs/`` directory for saving figures.

Usage::

    from src.notebook_style import setup, save_figure, style_df
    OUT = setup("notebooks/week01-data_foundations/day_01")
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ACCENT = "#4878d0"  # consistent blue used as the default single-colour


def setup(notebook_path: str | Path | None = None) -> Path:
    """Configure display defaults; return the ``outputs/`` directory.

    Parameters
    ----------
    notebook_path:
        Path to the notebook file *or* its parent directory, relative to the
        repo root (e.g. ``"notebooks/week01-data_foundations/day_01"``).
        When *None*, falls back to ``outputs/`` relative to ``cwd``.
    """
    # ── pandas ──────────────────────────────────────────────────────────────
    pd.set_option("display.float_format", "{:.3f}".format)
    pd.set_option("display.max_rows", 20)
    pd.set_option("display.max_columns", 20)
    pd.set_option("display.width", 120)
    pd.set_option("display.precision", 3)

    # ── matplotlib / seaborn ────────────────────────────────────────────────
    sns.set_theme(style="ticks", font_scale=0.95)
    plt.rcParams.update(
        {
            "figure.dpi": 120,
            "savefig.dpi": 150,
            "savefig.bbox": "tight",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.prop_cycle": plt.cycler(
                "color", [ACCENT, "#d65f5f", "#6acc65", "#956cb4", "#8c613c"]
            ),
        }
    )

    # ── outputs directory ───────────────────────────────────────────────────
    if notebook_path is not None:
        p = Path(notebook_path)
        nb_dir = p.parent if p.suffix == ".ipynb" else p
        if not nb_dir.is_absolute():
            repo = next(
                (r for r in [Path.cwd(), *Path.cwd().parents] if (r / "pyproject.toml").exists()),
                Path.cwd(),
            )
            nb_dir = repo / nb_dir
    else:
        nb_dir = Path.cwd()
    out = nb_dir / "outputs"
    out.mkdir(parents=True, exist_ok=True)
    return out


def save_figure(fig: plt.Figure, name: str, out_dir: Path) -> None:
    """Save *fig* as PNG and SVG into *out_dir*."""
    stem = name.lower().replace(" ", "_")
    fig.savefig(out_dir / f"{stem}.png", dpi=150, bbox_inches="tight")
    fig.savefig(out_dir / f"{stem}.svg", bbox_inches="tight")


def style_df(
    df: pd.DataFrame,
    caption: str = "",
    gradient_cols: list[str] | None = None,
    precision: int = 3,
) -> pd.io.formats.style.Styler:
    """Return a styled DataFrame for clean notebook display.

    Parameters
    ----------
    df:         DataFrame to style.
    caption:    Table caption shown above the table.
    gradient_cols: Column names to colour with a blue gradient (highest = darkest).
    precision:  Decimal places for float columns.
    """
    styler = (
        df.style.set_caption(caption)
        .format(precision=precision)
        .set_table_styles(
            [
                {
                    "selector": "caption",
                    "props": "font-weight: bold; font-size: 0.95em; padding-bottom: 4px;",
                },
                {"selector": "th", "props": "background-color: #f0f4ff; font-size: 0.88em;"},
                {"selector": "td", "props": "font-size: 0.88em;"},
            ]
        )
    )
    if gradient_cols:
        styler = styler.background_gradient(subset=gradient_cols, cmap="Blues")
    return styler
