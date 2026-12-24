# Troubleshooting

<!-- agent-hint
covers: the error messages of HiveMind-remi and their repairs
source: hivemind_remi/__init__.py, hivemind_remi/__main__.py
generated: no
verify: grep -q 'Connection failed' hivemind_remi/__init__.py && grep -q 'Connection failed' docs/troubleshooting.md
see: testing.md
-->

This page lists error messages and their repairs. Find the message that you see.

## `ImportError: PyWebView is missing`

The `HiveMind-remi` command of releases before 1.0.3a1 opens its own window and needs `pywebview`. Upgrade the
package:

```bash
uv pip install -U --prerelease=allow hivemind-remi
```

## `ModuleNotFoundError: No module named 'cgi'`

The Python version of the environment is 3.13 or later. Create the environment with `uv venv --python 3.12`.

## `Connection failed: ...`

The status of the **Connect** tab shows this text.

| Text after the colon | Repair |
| :--- | :--- |
| `HiveMind refused this identity: invalid api key` | Type the access key that `add-client` printed. |
| `HiveMind refused this identity: too many failed handshakes` | The password is wrong. Wait for one minute, type the password of this access key and click **Connect** again. |
| `HiveMind refused this identity: the server Noise static key for ...` | Read [The server key changed](#the-server-key-changed). |
| `NodeIdentity not set, ...` | Type the access key and the password, or run `set-identity` with `--app remi`. |

## The status does not change to `Connected to HiveMind!`

The client retries until the server or the client refuses the connection. Read the terminal of `HiveMind-remi`.

| Log text | Repair |
| :--- | :--- |
| `protocol v3 Noise handshake FAILED (wrong password or tampered negotiation)` | The password is wrong. By default, after five failures in one minute, the server refuses the access key and the status shows `Connection failed: ...`. Wait for one minute, then use the password of this access key. |
| `Can't start handshake because websocket connection is not yet open...` | Check Host and Port. Make sure that the server runs. The click on **Connect** does not end while the server does not answer. When the server starts, the client connects by itself. If Host or Port is wrong, close the terminal of `HiveMind-remi`. Ctrl+C does not end the program while it waits. Then start `HiveMind-remi` again and click **Connect**. |

## The server log shows `client Noise static key contradicts the pinned key`

A different device, or a device with a new home directory, uses this access key. Add a new client for it, or clear the
pin on the server:

```bash
hivemind-core reset-noise-pin <node_id>
```

## The server key changed

Remi pins the server key at the first connection. If you installed the server again or replaced it, forget the pin on
the client. If you did not, do not forget the pin: another machine can answer at that address.

```bash
hivemind-client --app remi forget-server --host <server_address> --port 5678
```

A new server installation has no clients. Add the client again, as in [Getting started](getting-started.md).

## No answer in the chat

1. Make sure that the client may send `recognizer_loop:utterance`. On the server:
   `hivemind-core allow-msg recognizer_loop:utterance <node_id>`.
2. Make sure that OpenVoiceOS, or another agent, runs for the server. The server log shows
   `the agent bus is unreachable` when OpenVoiceOS does not run.

---
[← Architecture](architecture.md) · [Home](index.md) · [Next →](testing.md)
