# ggwave audio transformer plugin

<!-- agent-hint
covers: what the plugin does, installation, listener configuration and one payload example
source: ovos_audio_transformer_plugin_ggwave/__init__.py, pyproject.toml, test/end2end/test_ggwave_audio.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) audio transformer plugin receives data over sound with [ggwave](https://github.com/ggerganov/ggwave).
A phone or a computer plays a short sound.
The plugin decodes the sound from the microphone audio of the listener and sends a message on the OVOS messagebus.

A sound message can give the device a Wi-Fi network, an utterance or a sentence to speak.
It can also install or remove software.
The [web page of this repository](https://openvoiceos.github.io/ovos-audio-transformer-plugin-ggwave/) plays such messages from a browser.

> **WARNING** The sound channel has no password and no sender check.
> While the listener is on, any sound source that the microphone hears can send a command.
> The `PIP:`, `RMPIP:`, `GHS:`, `BUS:` and `JSON:` commands can change the device.
> Turn the listener on only when you need it.

## Install

```bash
uv pip install --prerelease=allow ovos-audio-transformer-plugin-ggwave
```

Run the command in the Python environment of the OVOS listener.

The `--prerelease=allow` option is necessary.
The stable release 0.0.5 opens its own microphone stream and needs an `ovos-plugin-manager` older than 2.0.
These pages describe the 1.x releases, which are prereleases.

PyPI has only a source distribution of the `ggwave` dependency.
The installation compiles it, so you need a C++ compiler and the Python headers.

## Configuration

Name the plugin in the `audio_transformers` section of `mycroft.conf`.
The listener does not load the plugin without this entry.
Then restart the listener.

```json
{
  "audio_transformers": {
    "ovos-audio-transformer-plugin-ggwave": {
      "start_enabled": false,
      "listen_timeout": 300
    }
  }
}
```

| Key | Default | Effect |
| :--- | :--- | :--- |
| `start_enabled` | `false` | With `true`, the listener is on when the plugin loads. |
| `listen_timeout` | `300` | Seconds until the listener turns off after `ovos.ggwave.enable`. With `0` or less, there is no timer. |
| `sample_rate` | `listener.sample_rate`, else `16000` | Sample rate in Hz of the audio that the plugin receives. |

`ovos-dinkum-listener` 0.8.2a2 and later read this section.
Releases 0.5.0 to 0.8.2a1, the stable release 0.5.0 included, also need the plugin name in `listener.audio_transformers`.
See [listener versions](docs/listening.md#listener-versions).

## Example

1. Turn the listener on. Set `start_enabled` to `true`, or send `ovos.ggwave.enable` on the messagebus.
2. Open the [web page](https://openvoiceos.github.io/ovos-audio-transformer-plugin-ggwave/) on a device with a speaker.
3. Type `hello world` in the "Say-to" field and press "SAY".

The page plays the payload `UTT:hello world`.
The plugin then sends this message, and OpenVoiceOS answers as if you said the words:

```text
type: recognizer_loop:utterance
data: {"utterances": ["hello world"]}
```

The test `test/end2end/test_ggwave_audio.py` asserts this result for that payload.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Payloads](docs/payloads.md) | Each command, its bus message and the settings it needs |
| [Listening](docs/listening.md) | On and off, the timeout, sounds, bus messages and listener versions |
| [Prerelease behavior](docs/prerelease-quirks.md) | Behavior that differs from the stable release |
| [Audio transformers](https://openvoiceos.github.io/beta-technical-manual/audio-transformers/) | The OVOS technical manual page on audio transformers |

## Related projects

- [ovos-skill-ggwave](https://github.com/OpenVoiceOS/ovos-skill-ggwave) turns this plugin on by voice.
- [ovos-PHAL-plugin-network-manager](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-network-manager) connects to the Wi-Fi network that the plugin receives.
- [ovos-dinkum-listener](https://github.com/OpenVoiceOS/ovos-dinkum-listener) is the listener that loads this plugin.
- [OVOS skills store](https://openvoiceos.github.io/OVOS-skills-store) and [OVOS Hatchery skills](https://ovoshatchery.github.io/OVOS-Hatchery-skills) send install commands as sound.

## Credits

[ggwave](https://github.com/ggerganov/ggwave) by Georgi Gerganov encodes and decodes the sound.

## License

Apache-2.0. See [LICENSE](LICENSE).
