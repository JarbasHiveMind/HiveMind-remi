# HiveMind-remi documentation

<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../readme.md
-->

A browser page that connects to hivemind-core and shows a chat.

## Quickstart

```bash
uv pip install --prerelease=allow hivemind-remi
hivemind-client --app remi set-identity --key <access_key> --password <password> --host <server_address>
python -c "from remi import start; from hivemind_remi import HiveMindRemi; start(HiveMindRemi, port=8081)"
```

The server part comes first. Read [Getting started](getting-started.md).

## Pages

| Page | What you get there |
| :--- | :--- |
| [Getting started](getting-started.md) | A local server, a client entry, the identity and the first answer |
| [Configuration](configuration.md) | The fields of the Connect tab and the identity file |
| [Architecture](architecture.md) | The page, the client and the messages |
| [Troubleshooting](troubleshooting.md) | What each error message means and how to repair it |
| [Testing](testing.md) | Run the tests, and what CI runs |
