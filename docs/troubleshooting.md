# Troubleshooting

<!-- agent-hint
covers: the error messages of HiveMind-remi and their repairs
source: hivemind_remi/__init__.py, hivemind_remi/__main__.py
generated: no
verify: grep -q 'standalone=True' hivemind_remi/__main__.py && grep -q 'PyWebView is missing' docs/troubleshooting.md
see: testing.md
-->

Find the message that you see.

## `ImportError: PyWebView is missing`

The `HiveMind-remi` command opens its own window, and the package does not install `pywebview`. Use the browser form:

```bash
python -c "from remi import start; from hivemind_remi import HiveMindRemi; start(HiveMindRemi, port=8081)"
```

For the window, install `pywebview` and the GUI toolkit that
[its documentation](https://pywebview.flowrl.com/) names for your system.

## `ModuleNotFoundError: No module named 'cgi'`

The Python version of the environment is 3.13 or later. Create the environment with `uv venv --python 3.12`.

## `Connection failed: ...`

| Text after the colon | Repair |
| :--- | :--- |
| `HiveMind refused this identity` | Type the password of this access key, or run `set-identity` again. |
| `NodeIdentity not set` | Type the password, or run `set-identity` with `--app remi`. |

## `client Noise static key contradicts the pinned key`

A different device, or a device with a new home directory, uses this access key. Add a new client for it, or clear the
pin on the server:

```bash
hivemind-core reset-noise-pin <node_id>
```

## The server key changed

Remi pins the server key at the first connection. After a new installation of the server, run:

```bash
hivemind-client --app remi forget-server
```

## No answer in the chat

1. Make sure that the client may send `recognizer_loop:utterance`. On the server:
   `hivemind-core allow-msg recognizer_loop:utterance <node_id>`.
2. Make sure that OpenVoiceOS runs on the server.

---
[← Architecture](architecture.md) · [Home](index.md) · [Next →](testing.md)
