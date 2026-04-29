# typed-python-template

A small Python 3.12+ template for basic strict type checking.

## Included

- `src/` package layout
- `mypy --strict`
- `ruff` lint and format
- `pytest`
- `py.typed` for typed package distribution

## Commands

```bash
uv sync --dev
uv run mypy
uv run ruff check .
uv run ruff format .
uv run pytest
```

2VS Code and PyCharm can both use the `.venv` created by `uv sync --dev`.
