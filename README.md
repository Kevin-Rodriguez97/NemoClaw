# NemoClaw

A Python project skeleton.

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Usage

```bash
python -m nemoclaw
# or, after install:
nemoclaw
```

## Development

```bash
pytest          # run tests
ruff check      # lint
ruff format     # format
```

## Layout

```
src/nemoclaw/   # package source
tests/          # pytest tests
```

## License

MIT — see [LICENSE](LICENSE).
