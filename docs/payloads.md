# Payloads

<!-- agent-hint
covers: each command prefix, the bus message it gives and the components that act on it
source: ovos_audio_transformer_plugin_ggwave/__init__.py, test/end2end/test_ggwave_audio.py
generated: no
verify: python3 docs/check_examples.py
see: docs/listening.md, README.md
-->

A payload is the text in one sound message.
This page tells you what the plugin does with each payload.

## Format

A payload starts with a command prefix, and the rest is the text of the command.
The prefix is case-sensitive.
The plugin runs a command only while the listener is on.
See [Listening](listening.md).

## Examples

| Payload | Result |
| :--- | :--- |
| `UTT:turn on the lights` | OpenVoiceOS handles the sentence as speech from you. |
| `SPEAK:good morning` | The device speaks the sentence. |
| `GHS:OpenVoiceOS/skill-hello-world` | The plugin asks for the installation of `https://github.com/OpenVoiceOS/skill-hello-world`. |
| `PIP:ovos-solver-plugin-foo` | The plugin asks for the installation of that package. |
| `BUS:recognizer_loop:sleep` | The plugin sends a message of the type `recognizer_loop:sleep`. |
| `JSON:{"type": "speak", "data": {"utterance": "hello"}, "context": {}}` | The plugin sends that message. |

## Commands

| Prefix | Text after the prefix | Bus message | Data keys |
| :--- | :--- | :--- | :--- |
| `UTT:` | A sentence | `recognizer_loop:utterance` | `utterances` |
| `SPEAK:` | A sentence | `speak` | `utterance` |
| `SSID:` | A Wi-Fi network name | none | none |
| `PSWD:` | A Wi-Fi password, or nothing | `ovos.phal.nm.connect`, `ovos.phal.nm.connect.open.network` | `connection_name`, `password` |
| `PIP:` | A Python package | `ovos.pip.install` | `packages` |
| `RMPIP:` | A Python package | `ovos.pip.uninstall` | `packages` |
| `GHS:` | A GitHub URL, or `owner/repository` | `ovos.skills.install` | `url` |
| `BUS:` | A message type | the type in the text | none |
| `JSON:` | A serialized message | the type in the JSON | from the JSON |

The `JSON:` message carries the data and the context from the JSON.
The plugin adds no context to the other command messages.

For a payload with no known prefix, the plugin sends no command.
It can play an error sound. See [sounds](listening.md#sounds).

## Wi-Fi setup

1. Send `SSID:` and the network name.
2. Send `PSWD:` and the password. For an open network, send `PSWD:` with no password.

The plugin keeps the network name until the password arrives.
A `PSWD:` payload with no stored name plays an error sound.

With a password, the plugin sends `ovos.phal.nm.connect`.
With no password, it sends `ovos.phal.nm.connect.open.network`, which has no `password` key.
[ovos-PHAL-plugin-network-manager](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-network-manager) handles these messages.

A user reports that the connection needs a Wi-Fi scan first: [issue #23](https://github.com/OpenVoiceOS/ovos-audio-transformer-plugin-ggwave/issues/23).

## Software installation

`ovos-core` handles the `PIP:`, `RMPIP:` and `GHS:` commands.
These services also handle `PIP:` and `RMPIP:`:

- `ovos-dinkum-listener` 0.9.0a1 and later
- `ovos-audio` 2.2.0a1 and later
- `ovos-gui` 1.5.0a1 and later
- `ovos-PHAL` 0.3.0a1 and later

Each service installs or removes the package in its own Python environment.
The services refuse the commands until you set `allow_pip` in `mycroft.conf`:

```json
{
  "skills": {
    "installer": {
      "allow_pip": true
    }
  }
}
```

`allow_alphas` adds `--pre` to an installation.
`break_system_packages` adds `--break-system-packages`.
Both are keys of `skills.installer`.

With `allow_pip`, anyone in earshot can install software while the listener is on.

---
[← Prev](index.md) · [Home](index.md) · [Next →](listening.md)
