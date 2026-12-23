# Run the tests

<!-- agent-hint
covers: how to run the tests, what they replace and what CI runs
source: tests/, pyproject.toml, .github/workflows/
generated: no
verify: test -f tests/test_smoke.py && test -f tests/test_command.py && test -f tests/e2e/test_remi_hivemind_e2e.py && grep -q "ignore=tests/e2e" .github/workflows/build_tests.yml
see: index.md
-->

This page is for contributors.

```bash
git clone https://github.com/JarbasHiveMind/HiveMind-remi
cd HiveMind-remi
uv venv --python 3.12 && source .venv/bin/activate
uv pip install --prerelease=allow -e '.[e2e]'
pytest tests/
```

| Path | What it examines |
| :--- | :--- |
| `tests/test_smoke.py` | Import, version, `connect()` and `say()` with a mock client |
| `tests/test_identity_app_name.py` | The identity name |
| `tests/test_command.py` | The `python -m hivemind_remi` command serves the page over HTTP |
| `tests/e2e/` | The real `connect()`, `say()` and `handle_speak()` against a real `hivemind-core` over a local WebSocket |

The end-to-end tests use [hivescope](https://github.com/JarbasHiveMind/hivescope). They replace the widgets with plain
objects, so they do not test the web page.

| CI workflow | Tests that it runs |
| :--- | :--- |
| `build_tests.yml` | `tests/` without `tests/e2e`, Python 3.11 and 3.12 |
| `e2e_tests.yml` | `tests/e2e/` |
| `coverage.yml` | `tests/` with coverage |

`pyproject.toml` holds all dependencies. `setuptools` stays below 81, because `remi` imports `pkg_resources`.

---
[← Troubleshooting](troubleshooting.md) · [Home](index.md)
