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

Use Python 3.11 or 3.12. Remi does not run on 3.13 or later.

```bash
uv venv --python 3.12 && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-remi
```

## Quickstart

On the server, with [hivemind-core installed](docs/getting-started.md) in the active environment:

```bash
hivemind-core add-client --name my-remi --allow recognizer_loop:utterance
hivemind-core listen
```

The server also needs an agent. By default, the agent is OpenVoiceOS, on the message bus of the server machine. With no
agent, the chat gets no answer.

On the client, use the access key and password that `add-client` printed:

```bash
hivemind-client --app remi set-identity --key <access_key> --password <password> --host <server_address>
HiveMind-remi
```

`HiveMind-remi` serves the page at `127.0.0.1` on a random port and opens it in your browser. On the **Connect** tab,
set **Host** to `ws://<server_address>`, type the access key and click **Connect**. Then use the **Chat** tab.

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
