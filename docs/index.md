# ggwave audio transformer plugin documentation

<!-- agent-hint
covers: the reading order of the documentation and the path of a sound message
source: ovos_audio_transformer_plugin_ggwave/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: README.md, docs/payloads.md
-->

This plugin lets a sound from a phone or a computer send a command to an OpenVoiceOS device.
The [README](../README.md) gives the installation and the configuration.

```mermaid
flowchart LR
    A[Speaker plays a sound] --> B[Listener reads the microphone]
    B --> C[Plugin decodes the audio]
    C --> D{Listener on?}
    D -- yes --> E[Command goes to the messagebus]
    D -- no --> F[Command is ignored]
```

| Page | What you get there |
| :--- | :--- |
| [Payloads](payloads.md) | Each command, its bus message and the settings it needs |
| [Listening](listening.md) | On and off, the timeout, sounds, bus messages and listener versions |
| [Prerelease behavior](prerelease-quirks.md) | Behavior that differs from the stable release |
