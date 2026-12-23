# AGENTS.md: HiveMind-remi

## Purpose

A small web page, built with Remi, to test a connection to hivemind-core and to chat over it.

## Map

| Path | Content |
| :--- | :--- |
| `hivemind_remi/__init__.py` | `HiveMindRemi`: widgets, connection and messages |
| `hivemind_remi/__main__.py` | The `HiveMind-remi` command (serves the page and opens a browser) |
| `hivemind_remi/res/` | Images of the page |
| `tests/`, `tests/e2e/` | Smoke, identity, command and end-to-end tests |
| `docs/` | User and contributor pages, start at `docs/index.md` |

## Set up and test

```bash
uv venv --python 3.12 && source .venv/bin/activate
uv pip install --prerelease=allow -e '.[e2e]'
pytest tests/
```

## Rules

- Python 3.11 and 3.12 only, because `remi` imports `cgi`.
- The identity name is `remi` (`tests/test_identity_app_name.py`).
- Do the handshake and encryption with `HiveMessageBusClient` only.
- `connect()` creates a new client on each call. Do not change the settings of a live client.
- Do not put a host, key or password in the code. The user types them.
- A change of a Connect field changes `readme.md` and `docs/` in the same PR.
- Floor pins only, except the caps that `pyproject.toml` explains. No lockfile, no install from git.
- Do not edit `version.py` or `CHANGELOG.md`.
- Branch from `dev` and open a draft PR into `dev`.
