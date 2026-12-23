# AGENTS.md

OVOS audio transformer plugin that receives data over sound with ggwave.
It turns a decoded payload into an OVOS messagebus message.

## Map

| Path | Holds |
| :--- | :--- |
| `ovos_audio_transformer_plugin_ggwave/__init__.py` | The whole plugin, class `GGWavePlugin` |
| `ovos_audio_transformer_plugin_ggwave/version.py` | Version, written by the release workflows |
| `pyproject.toml` | Dependencies, `test` extra and the `opm.transformer.audio` entry point |
| `test/test_timeout.py` | Timeout behavior of the listener |
| `test/test_imports.py` | `Message` comes from `ovos-bus-client` |
| `test/end2end/` | Real ggwave audio through the `ovoscope` mini listener |
| `docs/` | Documentation, and `check_examples.py` |
| `.github/workflows/` | Callers of the shared `OpenVoiceOS/gh-automations` workflows |

The web test page is on the `gh-pages` branch.

## Commands

The tests, as in `.github/workflows/build-tests.yml`:

```bash
uv venv .venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest test
```

The lint, as in `.github/workflows/lint.yml`:

```bash
uvx ruff check .
```

The documentation check:

```bash
python3 docs/check_examples.py
```

The installation compiles `ggwave` from source.

## Behavior that the tests enforce

- `test/test_timeout.py` enforces the timeout rules. An enable message cannot set a time longer than `listen_timeout`.
- `test/test_timeout.py` also enforces that `start_enabled` starts no timer.
- `test/end2end/test_ggwave_audio.py` enforces that no command runs while the listener is off.
- `test/test_imports.py` enforces the import without `ovos_utils.messagebus`.

## Rules

- `opm-check.yml` checks the plugin entry point.
- Do not edit `version.py`. `release_workflow.yml` and `publish_stable.yml` write it.
- Change a table in `README.md` or `docs/` together with the code. `check_examples.py` compares them.
- `docs/prerelease-quirks.md` lists behavior that differs from the stable release.
