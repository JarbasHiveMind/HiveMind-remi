# How it works

<!-- agent-hint
covers: the Remi application, the client it builds and the messages
source: hivemind_remi/__init__.py
generated: no
verify: grep -q 'class HiveMindRemi(remi.App)' hivemind_remi/__init__.py && grep -q 'on_mycroft("speak"' hivemind_remi/__init__.py
see: testing.md
-->

This page is for people who want to change the program or write a similar one.

```mermaid
flowchart LR
    B[Browser] <--> R[HiveMindRemi] <--> S[hivemind-core] <--> O[OpenVoiceOS]
```

`HiveMindRemi` is a subclass of `remi.App`. Remi shows its widgets as a web page and calls its Python methods on each
click. `main()` builds a logo and two tabs, **Connect** and **Chat**. The images are in `hivemind_remi/res/`.

## Connection

Each click on **Connect** closes the old client and creates a `HiveMessageBusClient` from
[hivemind-bus-client](https://github.com/JarbasHiveMind/HiveMind-websocket-client). The scheme of the host selects TLS.
The `connected` property is true when the socket is open and the handshake is complete.

## Messages

| Direction | Message | Data |
| :--- | :--- | :--- |
| To the server | `recognizer_loop:utterance` | `utterances`, `lang` |
| From the server | `speak` | `utterance` |

**Send** clears the chat, shows your message and sends it. When there is no connection, the chat shows
`I am not connected to the HiveMind!`.

---
[← Configuration](configuration.md) · [Home](index.md) · [Next →](troubleshooting.md)
