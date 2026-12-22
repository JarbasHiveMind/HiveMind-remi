# Get the first answer

<!-- agent-hint
covers: the path from an empty machine to an answer in the Remi page against a local hivemind-core
source: hivemind_remi/__init__.py, pyproject.toml
generated: no
verify: grep -q 'allow recognizer_loop:utterance' docs/getting-started.md && grep -q '"recognizer_loop:utterance"' hivemind_remi/__init__.py
see: configuration.md
-->

This page starts a server, adds a client, stores the identity and connects from the browser. The server and the client
can be the same machine. In that case, use `127.0.0.1` as the server address.

## 1. Install the server

```bash
uv venv && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-core
```

`hivemind-core` sends messages to an OpenVoiceOS message bus at `127.0.0.1:8181`. To get answers, run
[OpenVoiceOS](https://github.com/OpenVoiceOS/ovos-core) with its skills on the server machine. Remi connects without it.

## 2. Add a client

A new client may send nothing until you permit message types.

```bash
hivemind-core add-client --name my-remi --allow recognizer_loop:utterance
```

The output ends with these lines:

```text
Node ID: 1
Friendly Name: my-remi
Access Key: <access_key>
Password: <password>
Allowed Message Types: recognizer_loop:utterance
```

## 3. Start the server

```bash
hivemind-core listen
```

The server listens on port 5678. The log ends with `ws listener started`.

## 4. Install Remi

Use Python 3.11 or 3.12.

```bash
uv venv --python 3.12 && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-remi
```

## 5. Store the identity

Use the app name `remi`.

```bash
hivemind-client --app remi set-identity \
  --key <access_key> --password <password> --host <server_address>
```

The last line of the output is:

```text
identity saved: /home/<user>/.config/hivemind/remi/_identity.json
```

The page takes the password from this file. You type the access key and the address in the page.

## 6. Start the page

```bash
python -c "from remi import start; from hivemind_remi import HiveMindRemi; start(HiveMindRemi, port=8081)"
```

The log shows `Started httpserver http://127.0.0.1:8081/`, and the browser opens that address. The page answers only on
this machine.

## 7. Connect and chat

1. On the **Connect** tab, set **Host** to `ws://<server_address>` and **Port** to `5678`.
2. Type the access key. Leave **Password** empty.
3. Click **Connect**. The status shows `Connected to HiveMind!`.
4. On the **Chat** tab, type a message and click **Send**. The answer shows above the input line.

---
[Home](index.md) · [Next →](configuration.md)
