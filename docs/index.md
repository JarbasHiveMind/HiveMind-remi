# HiveMind-remi documentation

<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../readme.md
-->

A browser page that connects to hivemind-core and shows a chat.

```mermaid
flowchart LR
    B[Browser] <--> R[HiveMind-remi] <--> S[hivemind-core] <--> A[Agent]
```

## Quickstart

On the server, with [hivemind-core installed](getting-started.md), add the client and permit its message type:

```bash
hivemind-core add-client --name my-remi --allow recognizer_loop:utterance
hivemind-core listen
```

On the client:

```bash
uv venv --python 3.12 && source .venv/bin/activate
uv pip install --prerelease=allow hivemind-remi
hivemind-client --app remi set-identity --key <access_key> --password <password> --host <server_address>
HiveMind-remi
```

The server needs an agent, for example OpenVoiceOS. Read [Getting started](getting-started.md).

## Pages

| Page | What you get there |
| :--- | :--- |
| [Getting started](getting-started.md) | A local server, a client entry, the identity and the first answer |
| [Configuration](configuration.md) | The fields of the Connect tab, the identity file and the page address |
| [Architecture](architecture.md) | The page, the client and the messages |
| [Troubleshooting](troubleshooting.md) | What the error messages mean and how to repair them |
| [Testing](testing.md) | Run the tests, and what CI runs |
