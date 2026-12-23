#!/usr/bin/env python3
"""Check manifests, skill frontmatter, JSON, icon, paste bundles, links and local paths. Args: folder names to skip."""

import json
import re
import struct
import sys
from pathlib import Path

import build_release

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "ai-slop-guard"
SKILL = SKILL_DIR / "SKILL.md"
ICON = "assets/icon.png"
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
USER_PATH = "/" + "Users/"
FRONTMATTER_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
EXCLUDE = {".git", "results", "node_modules", *sys.argv[1:]}
errors = []
warnings = []


def skipped(path):
    return bool(EXCLUDE & set(path.relative_to(ROOT).parts))


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


# All JSON parses
for path in sorted(ROOT.rglob("*.json")):
    if not skipped(path):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
if errors:
    print("\n".join(errors))
    sys.exit(1)

# SKILL.md frontmatter
skill_text = SKILL.read_text(encoding="utf-8")
front = re.match(r"^---\n(.*?)\n---\n", skill_text, re.S)
front = front.group(1) if front else ""
keys = re.findall(r"^([A-Za-z][\w-]*):", front, re.M)
if set(keys) - FRONTMATTER_KEYS:
    errors.append(f"SKILL.md: frontmatter keys not allowed: {sorted(set(keys) - FRONTMATTER_KEYS)}")
name = re.search(r"^name: *(\S+)", front, re.M)
if not name or name.group(1) != SKILL_DIR.name or not NAME_RE.match(name.group(1)):
    errors.append(f"SKILL.md: name must be '{SKILL_DIR.name}'")
desc = re.search(r"^description: *(.+)", front, re.M)
if not desc or len(desc.group(1)) > 1024:
    errors.append("SKILL.md: description missing or over 1,024 characters")
for path in ROOT.rglob("SKILL.md"):
    if not skipped(path) and path != SKILL:
        errors.append(f"{path.relative_to(ROOT)}: extra SKILL.md; keep one canonical skill")
for path in ROOT.rglob("*"):
    if path.is_symlink() and not skipped(path):
        errors.append(f"{path.relative_to(ROOT)}: symlink (hosts read Git blobs; use real files)")

# Versions in sync
match = re.search(r'^  version: "([^"]+)"', front, re.M)
versions = {"SKILL.md": match.group(1) if match else None}
for rel in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".cursor-plugin/plugin.json", "gemini-extension.json"):
    versions[rel] = load(rel).get("version")
changelog = re.search(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
versions["CHANGELOG.md"] = changelog.group(1) if changelog else None
if len(set(versions.values())) != 1:
    errors.append(f"Versions differ: {versions}")
for rel in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
    for entry in load(rel).get("plugins", []):
        if entry.get("version") not in (None, versions["SKILL.md"]):
            errors.append(f"{rel}: entry version {entry['version']} conflicts with {versions['SKILL.md']}")

# Descriptions and names in sync
claude, codex = load(".claude-plugin/plugin.json"), load(".codex-plugin/plugin.json")
cmarket, amarket = load(".claude-plugin/marketplace.json"), load(".agents/plugins/marketplace.json")
description = claude.get("description")
descriptions = {
    ".codex-plugin/plugin.json": codex.get("description"),
    ".cursor-plugin/plugin.json": load(".cursor-plugin/plugin.json").get("description"),
    "gemini-extension.json": load("gemini-extension.json").get("description"),
    ".claude-plugin/marketplace.json": cmarket.get("description"),
    ".claude-plugin/marketplace.json plugins[0]": cmarket["plugins"][0].get("description"),
}
for rel, text in descriptions.items():
    if text != description:
        errors.append(f"{rel}: description differs from .claude-plugin/plugin.json")
names = [claude, codex, load(".cursor-plugin/plugin.json"), load("gemini-extension.json"), cmarket["plugins"][0], amarket["plugins"][0]]
if {m.get("name") for m in names} != {SKILL_DIR.name}:
    errors.append(f"Manifest names must all be '{SKILL_DIR.name}'")
iface = codex.get("interface", {})
yaml_text = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
short = re.search(r'^  short_description: "([^"]*)"', yaml_text, re.M)
if not short or short.group(1) != iface.get("shortDescription"):
    errors.append("agents/openai.yaml short_description differs from .codex-plugin shortDescription")
for field in ("displayName", "shortDescription"):
    if len(iface.get(field, "")) > 30 or not iface.get(field):
        errors.append(f".codex-plugin/plugin.json: interface.{field} must be 1-30 characters")
if len(iface.get("longDescription", "")) > 4000:
    errors.append(".codex-plugin/plugin.json: interface.longDescription over 4,000 characters")
if len(iface.get("defaultPrompt", [])) > 3 or any(len(p) > 128 for p in iface.get("defaultPrompt", [])):
    errors.append(".codex-plugin/plugin.json: at most 3 defaultPrompt entries of 128 characters")

# Icon: every manifest points at assets/icon.png, a square PNG
refs = {claude.get("icon"), iface.get("logo"), iface.get("composerIcon"), load(".cursor-plugin/plugin.json").get("logo")}
if {r.removeprefix("./") if r else r for r in refs} != {ICON}:
    errors.append(f"Manifest icon paths must all point at {ICON}: {sorted(map(str, refs))}")
icon = ROOT / ICON
if not icon.is_file():
    warnings.append(f"{ICON} is missing (needed before any directory submission)")
else:
    head = icon.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        errors.append(f"{ICON}: not a PNG")
    else:
        width, height = struct.unpack(">II", head[16:24])
        if width != height or not 512 <= width <= 2048:
            errors.append(f"{ICON}: {width}x{height}; must be square, 512-2048 px")
        elif width != 1024:
            warnings.append(f"{ICON}: {width}x{height}; 1024x1024 is the target")
        if icon.stat().st_size > 2 * 1024 * 1024:
            errors.append(f"{ICON}: over 2 MB")

# Paste bundles match the skill
errors.extend(f"{rel}: stale paste bundle (run python3 scripts/build_release.py)" for rel in build_release.drift())

# Relative Markdown links resolve
for md in ROOT.rglob("*.md"):
    if skipped(md) or md.parent.name == "dist":
        continue
    for target in LINK.findall(md.read_text(encoding="utf-8")):
        if "://" in target or target.startswith("mailto:"):
            continue
        if not (md.parent / target).resolve().exists():
            errors.append(f"{md.relative_to(ROOT)}: broken link {target}")

# No local user paths
for path in ROOT.rglob("*"):
    if path.is_file() and not skipped(path) and USER_PATH in path.read_text(errors="ignore"):
        errors.append(f"{path.relative_to(ROOT)}: contains a local user path")

for warning in warnings:
    print(f"WARNING: {warning}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: version {versions['SKILL.md']}, manifests in sync, bundles current, links resolve")
