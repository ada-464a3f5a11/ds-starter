import numpy as np
import pandas as pd

from dsproj import viz


def test_save_fig_writes_png(tmp_path, monkeypatch):
    monkeypatch.setattr(viz, "FIG_ROOT", tmp_path)
    df = pd.DataFrame({"a": [1.0, np.nan, 3.0], "b": [4.0, 5.0, 6.0]})
    path = viz.save_fig(viz.plot_missingness(df), "missing", "test_run")
    assert path.exists() and path.suffix == ".png"


def test_parity_runs():
    y = np.linspace(0, 1, 50)
    fig = viz.plot_parity(y, y + 0.01)
    assert len(fig.axes) == 2
