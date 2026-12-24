# The Connect tab

<!-- agent-hint
covers: the fields of the Connect tab, the identity file and the page address
source: hivemind_remi/__init__.py, hivemind_remi/__main__.py
generated: no
verify: for f in "Host" "Port" "Access Key" "Password" "Crypto Key" "Language" "Accept self signed"; do grep -q "gui.Label(\"$f\"" hivemind_remi/__init__.py && grep -q "$f" docs/configuration.md || exit 1; done
see: architecture.md
-->

This page lists the settings. You type them in the page. The page does not save the fields to disk.

| Field | Start value | Meaning |
| :--- | :--- | :--- |
| Host | `ws://0.0.0.0` | Server address. `wss://` selects TLS. Without a scheme, the client uses `ws://`. Empty means the host of the identity file. |
| Port | `5678` | Server port. Empty means 5678. |
| Access Key | empty | Access key of the client. Empty means the access key of the identity file. |
| Password | empty | Password of the client. Empty means the password of the identity file. The field shows the text. |
| Crypto Key | empty | Leave it empty. The handshake uses the password. |
| Language | `en-us` | Language tag of each message that you send |
| Accept self signed | off | Do not verify the TLS certificate of the server |

## Identity file

`hivemind-client --app remi set-identity` writes `~/.config/hivemind/remi/_identity.json`. Remi reads the access key,
the password and the host from it when the field is empty. It also keeps its keys in that directory.

When Remi has no identity file of its own, it reads `~/.config/hivemind/_identity.json`, if that file exists. You can
also skip `set-identity` and type the access key and the password in the page.

Each access key belongs to one device. The server pins the key of the first device that connects with it.

## Page address

The `HiveMind-remi` command has no options. It serves the page at `127.0.0.1` on a random port, and the log shows the
address. To select the port, start the class from Python:

```bash
python -c "from remi import start; from hivemind_remi import HiveMindRemi; start(HiveMindRemi, port=8081)"
```

All browsers that open the page share one session. The page has no login, and it shows your credentials. Do not let
other people reach it.

---
[← Getting started](getting-started.md) · [Home](index.md) · [Next →](architecture.md)
