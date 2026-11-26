"""Reusable diagnostic plots. Every figure is saved under reports/figures/<run_id>/."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

FIG_ROOT = Path(__file__).resolve().parents[2] / "reports" / "figures"


def new_run_id(tag: str = "") -> str:
    """Timestamped id so every figure traces back to one run."""
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    return f"{stamp}_{tag}" if tag else stamp


def save_fig(fig: plt.Figure, name: str, run_id: str, dpi: int = 150) -> Path:
    """Save a figure to reports/figures/<run_id>/<name>.png and return the path."""
    out_dir = FIG_ROOT / run_id
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{name}.png"
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    return path


def plot_missingness(df: pd.DataFrame) -> plt.Figure:
    """Fraction of missing values per column."""
    frac = df.isna().mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, max(3, 0.3 * len(frac))))
    ax.barh(frac.index, frac.values)
    ax.invert_yaxis()
    ax.set_xlabel("Fraction missing")
    ax.set_xlim(0, 1)
    ax.set_title("Missing values by column")
    return fig


def plot_distributions(df: pd.DataFrame, cols: list[str] | None = None, bins: int = 40) -> plt.Figure:
    """Histogram grid for numeric columns."""
    cols = cols or df.select_dtypes("number").columns.tolist()
    n = len(cols)
    ncols = min(3, n)
    nrows = int(np.ceil(n / ncols))
    fig, axes = plt.subplots(nrows, ncols, figsize=(4 * ncols, 3 * nrows), squeeze=False)
    for ax, col in zip(axes.flat, cols):
        ax.hist(df[col].dropna(), bins=bins)
        ax.set_title(col)
    for ax in axes.flat[n:]:
        ax.set_visible(False)
    fig.tight_layout()
    return fig


def plot_before_after(x: np.ndarray, before: np.ndarray, after: np.ndarray,
                      labels: tuple[str, str] = ("before", "after"),
                      xlabel: str = "", ylabel: str = "") -> plt.Figure:
    """Overlay two versions of a quantity plus their difference."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True,
                                   gridspec_kw={"height_ratios": [3, 1]})
    ax1.plot(x, before, label=labels[0])
    ax1.plot(x, after, label=labels[1], linestyle="--")
    ax1.set_ylabel(ylabel)
    ax1.legend()
    ax2.plot(x, np.asarray(after) - np.asarray(before))
    ax2.axhline(0, color="grey", linewidth=0.8)
    ax2.set_ylabel("after - before")
    ax2.set_xlabel(xlabel)
    fig.tight_layout()
    return fig


def plot_parity(y_true: np.ndarray, y_pred: np.ndarray, title: str = "Parity") -> plt.Figure:
    """Predicted vs true with a y = x line and residuals vs prediction."""
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    resid = y_pred - y_true
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    lo, hi = min(y_true.min(), y_pred.min()), max(y_true.max(), y_pred.max())
    ax1.scatter(y_true, y_pred, s=8, alpha=0.6)
    ax1.plot([lo, hi], [lo, hi], color="grey", linewidth=1)
    ax1.set_xlabel("True")
    ax1.set_ylabel("Predicted")
    ax1.set_title(title)
    ax2.scatter(y_pred, resid, s=8, alpha=0.6)
    ax2.axhline(0, color="grey", linewidth=1)
    ax2.set_xlabel("Predicted")
    ax2.set_ylabel("Residual")
    ax2.set_title("Residuals")
    fig.tight_layout()
    return fig
