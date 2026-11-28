# Installation

TuViMCP requires **Python 3.10 or newer** and runs entirely locally with zero external API calls or database dependencies.

## Install from PyPI

```bash
pip install tuvi-mcp-server
```

Or with [`uv`](https://docs.astral.sh/uv/):

```bash
uv pip install tuvi-mcp-server
```

## Verify Your Installation

Confirm both the Python library and the `tuvi-mcp` CLI entry point are available:

```bash
python -c "import tuvi_mcp; print(tuvi_mcp.__version__)"
tuvi-mcp --help
```

## Install from Source (Development)

```bash
git clone https://github.com/nmhaaa3218/TuViMCP.git
cd TuViMCP
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -e ".[test]"
```

Run the test suite to verify your local environment:

```bash
.venv/bin/pytest
```

To build these docs locally:

```bash
.venv/bin/pip install -e ".[docs]"
.venv/bin/sphinx-build -b html docs/source docs/source/_build/html
```

## Common Setup Issues

| Issue | Cause | Fix |
|---|---|---|
| `PEP 668: externally-managed-environment` | System Python blocks global `pip install` | Create a virtual environment first (`python3 -m venv .venv`) |
| `tuvi-mcp: command not found` | Virtual environment `bin/` is not on `PATH` | Run `.venv/bin/tuvi-mcp` or `python -m tuvi_mcp` |
| `Pillow` build failure on minimal Linux | Missing C headers for source wheel build | Run `pip install --only-binary=:all: tuvi-mcp-server` |
