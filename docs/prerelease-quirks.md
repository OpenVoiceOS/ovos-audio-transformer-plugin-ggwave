# Prerelease behavior

<!-- agent-hint
covers: behavior of the 1.x prereleases that differs from the stable release 0.0.5
source: ovos_audio_transformer_plugin_ggwave/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/listening.md
-->

This page lists the behavior that differs from the stable release 0.0.5.
Each heading names the first release with the behavior.
At each stable release, the list starts again empty.

## 1.0.0a1

The plugin decodes the audio that the listener passes to it.
It opens no microphone stream and does not need PyAudio.
The stable release 0.0.5 opens its own microphone stream with PyAudio.

The stream of 0.0.5 records at 48 kHz and does not stop while the listener sleeps or records a voice command.
With 1.x, the plugin receives no audio in those two states.
The audio has the sample rate of the listener, by default 16 kHz.
A 16 kHz recording cannot carry the ultrasound protocols.
See [Audio input](listening.md#audio-input).

The package has no `ovos-ggwave-listener` command.
The stable release 0.0.5 has this command, which runs the plugin without `ovos-dinkum-listener`.
With 1.x, a listener must load the plugin.
See [Listener versions](listening.md#listener-versions).

## 1.1.0a1

An `ovos.ggwave.enable` message starts a timer of `listen_timeout` seconds, with a default of `300`.
When the timer ends, the listener turns off.
The stable release 0.0.5 keeps the listener on until an `ovos.ggwave.disable` message.

To keep the listener on with no time limit, set `listen_timeout` to `0`.
See [Listening](listening.md#timeout).

---
[← Prev](listening.md) · [Home](index.md)
