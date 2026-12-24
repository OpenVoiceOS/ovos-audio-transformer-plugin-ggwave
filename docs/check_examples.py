#!/usr/bin/env python3
"""Compare the tables in README.md and docs/ with the plugin source.

Reads the source as text and AST. Imports the standard library only.
Exits 1 on a difference.
"""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = (ROOT / "ovos_audio_transformer_plugin_ggwave" / "__init__.py").read_text()
TREE = ast.parse(SOURCE)
FUNCS = {n.name: n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef)}
SOUND = "mycroft.audio.play_sound"
failures = []


def check(label, documented, actual):
    if documented != actual:
        failures.append(f"{label}: pages say {documented!r}, source says {actual!r}")
    print(f"compared {label}")


def page(name):
    return (ROOT / name).read_text()


def table(name, header):
    """Rows of the table whose first header cell is `header`, as lists of cells."""
    rows, inside = [], False
    for line in page(name).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[0] == header:
            inside = True
        elif inside and not cells[0].startswith(":-"):
            rows.append(cells)
    if not rows:
        failures.append(f"{name}: no table '{header}'")
    return rows


def ticks(cell):
    return set(re.findall(r"`([^`]+)`", cell))


def message_calls(func):
    """Message(...) and message.forward(...) calls in a function."""
    for node in ast.walk(func):
        if not isinstance(node, ast.Call):
            continue
        if (isinstance(node.func, ast.Name) and node.func.id == "Message") or (
                isinstance(node.func, ast.Attribute) and node.func.attr == "forward"):
            yield node


def handler_output(name):
    """(bus message cell, data keys) that a command handler produces."""
    func = FUNCS[name]
    dicts = {}
    for node in ast.walk(func):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict):
            dicts.setdefault(node.targets[0].id, set()).update(
                k.value for k in node.value.keys)
    types, keys, dynamic = set(), set(), False
    for call in message_calls(func):
        first = call.args[0]
        if not isinstance(first, ast.Constant):
            dynamic = True
            continue
        if first.value == SOUND:
            continue
        types.add(first.value)
        if len(call.args) > 1:
            data = call.args[1]
            if isinstance(data, ast.Dict):
                keys.update(k.value for k in data.keys)
            else:
                keys.update(dicts[data.id])
    if types:
        return types, keys
    if dynamic:
        return "the type in the text", keys
    if "Message.deserialize" in ast.unparse(func):
        return "the type in the JSON", keys
    return "none", keys


def check_commands():
    opcodes = {}
    for node in ast.walk(TREE):
        if (isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict)
                and ast.unparse(node.targets[0]) == "self.OPCODES"):
            opcodes = {k.value: v.attr for k, v in zip(node.value.keys, node.value.values)}
    rows = {r[0].strip("`"): r for r in table("docs/payloads.md", "Prefix")}
    check("command prefixes", sorted(rows), sorted(opcodes))
    for prefix, handler in opcodes.items():
        if prefix not in rows:
            continue
        types, keys = handler_output(handler)
        cell = rows[prefix][2]
        check(f"{prefix} bus message", ticks(cell) or cell, types)
        check(f"{prefix} data keys", ticks(rows[prefix][3]), keys)


def config_defaults():
    timeout = re.search(r'self\.config\.get\("listen_timeout"\), (\d+)\)', SOURCE)
    start = re.search(r'self\.config\.get\("start_enabled", (\w+)\)', SOURCE)
    rate = re.search(r'listener_conf\.get\("sample_rate", (\d+)\)', SOURCE)
    return {"listen_timeout": int(timeout[1]),
            "start_enabled": ast.literal_eval(start[1]),
            "sample_rate": int(rate[1])}


def check_config():
    defaults = config_defaults()
    keys = set(re.findall(r'self\.config\.get\("(\w+)"', SOURCE))
    rows = {r[0].strip("`"): r[1] for r in table("README.md", "Key")}
    check("configuration keys", sorted(rows), sorted(keys))
    check("start_enabled default", rows.get("start_enabled"),
          f"`{json.dumps(defaults['start_enabled'])}`")
    check("listen_timeout default", rows.get("listen_timeout"),
          f"`{defaults['listen_timeout']}`")
    check("sample_rate default", rows.get("sample_rate"),
          f"`listener.sample_rate`, else `{defaults['sample_rate']}`")

    name = re.search(r'entry-points\."opm\.transformer\.audio"\]\n"([^"]+)"',
                     page("pyproject.toml"))[1]
    for doc in ("README.md", "docs/listening.md"):
        for block in re.findall(r"```json\n(.*?)```", page(doc), re.S):
            conf = json.loads(block)
            for section in (conf, conf.get("listener", {})):
                entries = section.get("audio_transformers")
                if entries is None:
                    continue
                check(f"{doc} plugin name", list(entries), [name])
                for key, value in entries.get(name, {}).items():
                    check(f"{doc} JSON value of {key}", value, defaults.get(key))

    quirks = re.search(r"with a default of `(\d+)`", page("docs/prerelease-quirks.md"))
    check("timeout default on the prerelease page", int(quirks[1]), defaults["listen_timeout"])


def check_sounds():
    pattern = r'get\("sounds", \{\}\)\.get\("(\w+)"(?:, "([^"]+)")?\)'
    actual = {key: default or "none" for key, default in re.findall(pattern, SOURCE)}
    rows = {r[0].strip("`"): r[1].strip("`") for r in table("docs/listening.md", "Key")}
    check("sound keys and defaults", rows, actual)


def check_bus():
    received = {n.args[0].value for n in ast.walk(TREE)
                if isinstance(n, ast.Call) and ast.unparse(n.func) == "self.bus.on"}
    sent = {c.args[0].value
            for name in ("handle_enable", "handle_disable", "_auto_disable")
            for c in message_calls(FUNCS[name])}
    rows = table("docs/listening.md", "Message")
    check("received messages",
          {r[0].strip("`") for r in rows if r[1] == "receives"}, received)
    check("state messages sent",
          {r[0].strip("`") for r in rows if r[1] == "sends"}, sent)


def check_index():
    pages = sorted(p.name for p in (ROOT / "docs").glob("*.md") if p.name != "index.md")
    listed = sorted(ticks_free.strip() for ticks_free in
                    re.findall(r"\]\(([\w-]+\.md)\)", page("docs/index.md")))
    check("pages in the index", listed, pages)


check_commands()
check_config()
check_sounds()
check_bus()
check_index()
for failure in failures:
    print("DIFFERENT", failure)
print(f"differences: {len(failures)}")
sys.exit(1 if failures else 0)
