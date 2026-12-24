import importlib
import sys
from unittest import mock

from ovos_bus_client.message import Message

PLUGIN = "ovos_audio_transformer_plugin_ggwave"


def test_plugin_imports_without_ovos_utils_messagebus():
    """ovos-utils 1.0.0 removes ovos_utils.messagebus."""
    with mock.patch.dict(sys.modules, {"ovos_utils.messagebus": None}):
        sys.modules.pop(PLUGIN, None)
        plugin = importlib.import_module(PLUGIN)
    assert plugin.Message is Message
