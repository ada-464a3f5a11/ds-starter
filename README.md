# ds-starter

Reusable data science project template.

Delete .template when starting a real project.

## Starting a new project

1. Copy the template to a new folder.
2. Delete `.template`.
3. Run `uv sync` to create `.venv` with Python 3.12 (from `.python-version`) and the dev tools (pytest, ruff, ipykernel).
4. Run `uv run pytest` to check the setup.
5. Fill in the Project section of `CLAUDE.md`.
6. Initialise git: `git init`.
7. Commit `uv.lock` so the environment is reproducible.
