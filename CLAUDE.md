# CLAUDE.md

## Project
<!-- One or two sentences: the question, the data, and what the output should be. -->

## Environment
- Setup: `uv sync`
- Tests: `uv run pytest -q`
- Lint and format: `uv run ruff check . && uv run ruff format .`
- Add packages with `uv add <pkg>` (dev tools: `uv add --dev <pkg>`), never `pip install`.

## Layout rules
- `data/raw/` is read-only. Never modify, overwrite or delete anything in it.
- Reusable logic lives in `src/dsproj/`. Experiments and notebooks import from it and stay thin.
- Experiments are `experiments/NN_<name>.py` scripts with `# %%` cells, each paired with a design note `journal/NN_<name>.md` (probabl-skills convention).
- `notebooks/` is for throwaway looks only. Anything worth keeping moves into `src/dsproj/` or an experiment.
- `scratch/` is agent-only and gitignored.
- Paths, seeds and hyperparameters come from `config.yaml`, never hardcoded in scripts.
- Plotting helpers live in `src/dsproj/viz.py`. Save figures with `save_fig(fig, name, run_id)`, which writes to `reports/figures/<run_id>/`.
- Logs: `journal/JOURNAL.md` is the experiment index, `journal/YYYY-MM-DD.md` are session logs, `docs/decisions.md` holds decisions, `docs/notes/` holds concepts.

## Known pitfalls
<!-- Add edge cases and intentional workarounds here as you find them, so they don't get "cleaned up". -->
