# Listening

<!-- agent-hint
covers: when the plugin acts, the timeout, sounds, bus messages, audio input and listener versions
source: ovos_audio_transformer_plugin_ggwave/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/payloads.md, README.md
-->

The listener is the on and off state of the plugin.
This page tells you how to change that state and which audio the plugin reads.

## On and off

The listener is off when the plugin loads, unless `start_enabled` is `true`.
The plugin decodes the audio in both states.
It runs a command only while the listener is on.

Turn the listener on with the `ovos.ggwave.enable` message.
Turn it off with `ovos.ggwave.disable`.

The skill [ovos-skill-ggwave](https://github.com/OpenVoiceOS/ovos-skill-ggwave) sends the enable message when you say "turn on ggwave".
Its disable sentence does not send the disable message: [issue #97](https://github.com/OpenVoiceOS/ovos-skill-ggwave/issues/97).
The skill waits for `ggwave.enabled`, but the plugin sends `ovos.ggwave.enabled`.
To turn the listener off, send `ovos.ggwave.disable`.
The [timeout](#timeout) also turns it off after an enable message, unless `listen_timeout` is `0` or less.

## Timeout

Each `ovos.ggwave.enable` message starts a timer of `listen_timeout` seconds again.
When the timer ends, the plugin turns the listener off.

An enable message can ask for a shorter time:

```json
{"type": "ovos.ggwave.enable", "data": {"timeout": 60}, "context": {}}
```

- A `timeout` larger than `listen_timeout` counts as `listen_timeout`.
- A `timeout` of `0` or less, or a value that is not a number, counts as `listen_timeout`.
- With a `listen_timeout` of `0` or less, there is no timer, and the plugin ignores `timeout`.
- A `listen_timeout` that is not a number counts as `300`.

The `start_enabled` key starts no timer.
A later enable message starts the timer, also with `start_enabled` set to `true`.

## Bus messages

| Message | Plugin | When |
| :--- | :--- | :--- |
| `ovos.ggwave.enable` | receives | Turns the listener on. |
| `ovos.ggwave.disable` | receives | Turns the listener off. |
| `ovos.ggwave.enabled` | sends | After an enable message. |
| `ovos.ggwave.disabled` | sends | After a disable message or a timeout. |
| `mycroft.audio.play_sound` | sends | For the sounds below, and after each change of state. |

The command messages are on the [Payloads](payloads.md) page.

## Sounds

A change of state plays `snd/acknowledge.mp3`.
The other sounds are keys of the `sounds` section of `mycroft.conf`:

| Key | Default | Plays when |
| :--- | :--- | :--- |
| `ggwave_success` | `snd/acknowledge.mp3` | The plugin decodes a payload. |
| `ggwave_error` | none | The payload has no known prefix. |
| `wifi_ap` | none | The plugin stores a network name. |
| `wifi_error` | `snd/error.mp3` | A password arrives with no stored network name. |
| `json_error` | `snd/error.mp3` | The plugin cannot read a `JSON:` payload. |

The `ggwave_success` and `ggwave_error` sounds also play while the listener is off.

## Audio input

The plugin reads only the audio that the listener passes to it as non-speech audio.
It reads none while you speak a voice command, or while the listener sleeps.
The audio goes through the plugin with no change.

The plugin expects 16-bit mono PCM and converts it to 48 kHz for ggwave.
With a 16 kHz microphone, use an audible ggwave protocol.
The ultrasound protocols do not pass a 16 kHz recording.

## Listener versions

`ovos-dinkum-listener` 0.8.2a2 and later load the plugin from the top-level `audio_transformers` section.

Releases 0.5.0 to 0.8.2a1 load a plugin only when `listener.audio_transformers` names it.
The stable release 0.5.0 is one of them.
The plugin reads its keys from the top-level section.
With these releases, name the plugin in both sections:

```json
{
  "listener": {
    "audio_transformers": {
      "ovos-audio-transformer-plugin-ggwave": {}
    }
  },
  "audio_transformers": {
    "ovos-audio-transformer-plugin-ggwave": {
      "start_enabled": false
    }
  }
}
```

---
[← Prev](payloads.md) · [Home](index.md) · [Next →](prerelease-quirks.md)
