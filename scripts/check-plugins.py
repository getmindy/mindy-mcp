#!/usr/bin/env python3
"""Check that every plugin manifest agrees, points at Mindy, and makes no banned claim.

Run from anywhere: python3 scripts/check-plugins.py [plugin folder]
Exits 1 and lists every problem.
"""
import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "plugins/mindy"
ENDPOINT = "https://mcp.getmindy.ai/mcp"
MANIFESTS = [".claude-plugin", ".grok-plugin", ".cursor-plugin", ".antigravity-plugin"]
MCP_CONFIGS = [".mcp.json", "mcp_config.json"]
BANNED = {
    "a promise to never be wrong": r"never makes? (things|anything) up|never (invents|guesses|hallucinates)\b|grounded every time",
    "a tool count": r"\b\d+\s*\+?\s*(\w+\s+)?tools\b",
    "hand-verified": r"hand[- ]verified",
}
problems = []


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        problems.append(f"{path.relative_to(PLUGIN)}: cannot read: {error}")
        return {}


manifests = {d: load(PLUGIN / d / "plugin.json") for d in MANIFESTS}
for field in ("name", "version", "license", "description"):
    values = {d: m.get(field) for d, m in manifests.items()}
    if None in values.values() or len(set(values.values())) != 1:
        problems.append(f"{field} is missing or differs: {values}")

for name in MCP_CONFIGS:
    urls = [s.get("serverUrl", s.get("url")) for s in load(PLUGIN / name).get("mcpServers", {}).values()]
    if urls != [ENDPOINT]:
        problems.append(f"{name}: expected only {ENDPOINT}, found {urls}")

for folder, manifest in manifests.items():
    for field in ("logo", "icon"):
        if field in manifest and not (PLUGIN / manifest[field]).is_file():
            problems.append(f"{folder}: {field} file {manifest[field]} does not exist")

logo = PLUGIN / "assets/logo.png"
if logo.is_file():
    data = logo.read_bytes()
    width, height = struct.unpack(">II", data[16:24])
    if data[:8] != b"\x89PNG\r\n\x1a\n" or width != height or width < 128 or len(data) >= 256 * 1024:
        problems.append(f"logo must be a square PNG, 128px or more, under 256 KB: {width}x{height}, {len(data)} bytes")
else:
    problems.append("assets/logo.png is missing")

texts = [p for p in PLUGIN.rglob("*") if p.is_file() and p.suffix in (".json", ".md")]
texts += [ROOT / "docs/clients" / name for name in ("antigravity.md", "grok-build.md")]
for path in texts:
    text = path.read_text(encoding="utf-8")
    for label, pattern in BANNED.items():
        for match in re.finditer(pattern, text, re.I):
            problems.append(f"{path.relative_to(PLUGIN) if PLUGIN in path.parents else path.relative_to(ROOT)}: {label}: {match.group(0)!r}")

if problems:
    print("\n".join(f"FAIL {p}" for p in problems))
    sys.exit(1)
print(f"OK: {len(manifests)} manifests, {len(MCP_CONFIGS)} server configs, {len(texts)} text files")
