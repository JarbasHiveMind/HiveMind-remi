# HiveMind Remi

<!-- agent-hint
covers: what HiveMind-remi is, how to install it and connect it to hivemind-core
source: hivemind_remi/__init__.py, hivemind_remi/__main__.py, pyproject.toml
generated: no
verify: grep -q 'app_name="remi"' hivemind_remi/__init__.py && grep -q 'hivemind-client --app remi set-identity' readme.md
see: docs/index.md
-->

A web page for tests of a [hivemind-core](https://github.com/JarbasHiveMind/HiveMind-core) server. Type the server
address and the credentials, connect, and chat with your assistant in the browser. It uses the
[Remi](https://github.com/rawpython/remi) framework.

![demo](./remi.gif)

## Install

Use Python 3.11 or 3.12. Remi does not run on 3.13 or later, although uv installs it there.

```bash
uv venv --python 3.12 && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-remi
```

## Quickstart

On the server:

```bash
hivemind-core add-client --name my-remi --allow recognizer_loop:utterance
hivemind-core listen
```

On the client, with the access key and password that `add-client` printed:

```bash
hivemind-client --app remi set-identity --key <access_key> --password <password> --host <server_address>
python -c "from remi import start; from hivemind_remi import HiveMindRemi; start(HiveMindRemi, port=8081)"
```

The page opens at `http://127.0.0.1:8081`. On the **Connect** tab, set **Host** to `ws://<server_address>`, type the
access key and click **Connect**. Then use the **Chat** tab.

The `HiveMind-remi` command opens its own window and needs `pywebview`. See
[Troubleshooting](docs/troubleshooting.md).

## Documentation

| Page | Content |
| :--- | :--- |
| [Getting started](docs/getting-started.md) | From an empty machine to the first answer |
| [Configuration](docs/configuration.md) | The fields of the Connect tab |
| [Architecture](docs/architecture.md) | What goes over the connection |
| [Troubleshooting](docs/troubleshooting.md) | Error messages and their repairs |
| [Testing](docs/testing.md) | Tests and CI |

## License

Apache-2.0. See [LICENSE](./LICENSE).
