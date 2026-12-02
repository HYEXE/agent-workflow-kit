#!/usr/bin/env python3
"""Verify that native adapters describe the same Agent Skill package."""

import json
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[2]


def main() -> None:
    codex_path = PLUGIN / ".codex-plugin" / "plugin.json"
    codex = json.loads(codex_path.read_text(encoding="utf-8"))
    for host in ("claude", "antigravity"):
        manifest_path = PLUGIN / f".{host}-plugin" / "plugin.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for field in ("name", "version"):
            if manifest.get(field) != codex[field]:
                raise SystemExit(f"{manifest_path}: {field} must match the Codex manifest")
    print("REVERSE PROMPTING NATIVE MANIFESTS MATCH")


if __name__ == "__main__":
    main()
