# The Connect tab

<!-- agent-hint
covers: the fields of the Connect tab and the identity file
source: hivemind_remi/__init__.py
generated: no
verify: for f in "Host" "Port" "Access Key" "Password" "Crypto Key" "Language" "Accept self signed"; do grep -q "gui.Label(\"$f\"" hivemind_remi/__init__.py && grep -q "$f" docs/configuration.md || exit 1; done
see: architecture.md
-->

This page lists the settings. You type them in the page. The page does not save them.

| Field | Start value | Meaning |
| :--- | :--- | :--- |
| Host | `ws://0.0.0.0` | Server address with `ws://` or `wss://`. Change it. |
| Port | `5678` | Server port. Empty means 5678. |
| Access Key | empty | Access key of the client |
| Password | empty | Password of the client. Empty means the password of the identity file. The field shows the text. |
| Crypto Key | empty | Leave it empty. The handshake uses the password. |
| Language | `en-us` | Language tag of each message that you send |
| Accept self signed | off | Accept a self-signed TLS certificate |

## Identity file

`hivemind-client --app remi set-identity` writes `~/.config/hivemind/remi/_identity.json`. Remi reads the password
from it and keeps its keys in that directory. You can also skip `set-identity` and type the password in the page.

Each access key belongs to one device. The server pins the key of the first device that connects with it.

## Page address

`start()` serves the page at `127.0.0.1`. Without `port=`, it takes a random port. The log shows the address. Do not let other machines
reach the page: it has no login, and it shows your credentials.

---
[← Getting started](getting-started.md) · [Home](index.md) · [Next →](architecture.md)
