from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "reverse-prompting"


class ReversePromptingPackageTests(unittest.TestCase):
    def test_claude_marketplace_loads_shared_bundle(self) -> None:
        market = ROOT / ".claude-plugin" / "marketplace.json"
        entries = json.loads(market.read_text(encoding="utf-8"))["plugins"]
        matches = [entry for entry in entries if entry["name"] == PLUGIN.name]
        self.assertEqual(len(matches), 1)
        path = ROOT / matches[0]["source"]
        self.assertEqual(path.resolve(), PLUGIN)
        self.assertTrue((path / "skills" / PLUGIN.name / "SKILL.md").is_file())
