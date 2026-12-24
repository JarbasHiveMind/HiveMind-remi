# Get the first answer

<!-- agent-hint
covers: the path from an empty machine to an answer in the Remi page against a local hivemind-core
source: hivemind_remi/__init__.py, hivemind_remi/__main__.py, pyproject.toml
generated: no
verify: grep -q 'allow recognizer_loop:utterance' docs/getting-started.md && grep -q '"recognizer_loop:utterance"' hivemind_remi/__init__.py
see: configuration.md
-->

This page starts a server, adds a client, stores the identity and connects from the browser. The server and the client
can be the same machine. In that case, use `127.0.0.1` as the server address.

## 1. Install the server

The server needs Python 3.11 or later.

```bash
uv venv --python 3.12 server-venv && source server-venv/bin/activate
uv pip install --prerelease=allow hivemind-core
```

Install the prerelease. The stable `hivemind-core` 4.0.0 fails at import with `bitstring` 5 or later.

By default, `hivemind-core` sends messages to an OpenVoiceOS message bus at `127.0.0.1:8181`. To get answers, run
[OpenVoiceOS](https://github.com/OpenVoiceOS/ovos-core) with its skills on the server machine. Remi connects without
it, but the chat gets no answer. For another agent, read
[Install and run a server](https://github.com/JarbasHiveMind/HiveMind-core/blob/dev/docs/install-and-run.md).

## 2. Add a client

A new client may send nothing until you permit message types.

```bash
hivemind-core add-client --name my-remi --allow recognizer_loop:utterance
```

The output ends with these lines:

```text
Node ID: <node_id>
Admin Privileges: False
Friendly Name: my-remi
Access Key: <access_key>
Password: <password>
Allowed Message Types: recognizer_loop:utterance
```

Keep the Node ID. The server commands use it to name this client.

## 3. Start the server

```bash
hivemind-core listen
```

By default, the server listens on port 5678. The log has the line `ws listener started`.

## 4. Install Remi

Open a second terminal. Use Python 3.11 or 3.12.

```bash
uv venv --python 3.12 remi-venv && source remi-venv/bin/activate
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

The page takes the password from this file.

## 6. Start the page

```bash
HiveMind-remi
```

The log shows `Started httpserver http://127.0.0.1:<port>/`, and your default browser opens that address. The port is
random. The page answers only on this machine.

## 7. Connect and chat

1. On the **Connect** tab, set **Host** to `ws://<server_address>` and **Port** to `5678`.
2. Type the access key. Leave **Password** empty.
3. Click **Connect**. The status shows `Connected to HiveMind!`.
4. On the **Chat** tab, type a message and click **Send**. The answer of the agent shows above the input line.

---
[Home](index.md) · [Next →](configuration.md)
